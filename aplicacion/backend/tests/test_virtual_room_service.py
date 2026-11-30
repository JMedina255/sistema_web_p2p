"""
Pruebas Unitarias para el Servicio de Aprovisionamiento de Aulas Virtuales (VirtualRoomService).
Valida:
- Reconocimiento y validación estricta de URLs de plataformas soportadas (Google Meet, MS Teams, Zoom, Discord).
- Rechazo y normalización de entradas vacías, marcadores 'auto' o enlaces de Meet fuera del estándar 3-4-3.
- Generación de enlaces Google Meet estándar con formato 'https://meet.google.com/[a-z]{3}-[a-z]{4}-[a-z]{3}'.
- Integración en OfferService.publish_offer para aprovisionamiento desatendido sin APIs institucionales.
"""

import re

from app.schemas.offer import PublishOfferPayload
from app.services.offer_service import OfferService
from app.services.virtual_room_service import VirtualRoomService

MEET_URL_RE = re.compile(r"^https://meet\.google\.com/[a-z]{3}-[a-z]{4}-[a-z]{3}$")


def test_virtual_room_service_url_validation():
    """Valida que reconozca enlaces reales de plataformas de teleconferencia y rechace Meet malformados."""
    # Google Meet válido (10 letras minúsculas en bloques 3-4-3)
    assert VirtualRoomService.is_valid_meeting_url("https://meet.google.com/abc-defg-hij") is True
    assert VirtualRoomService.is_valid_meeting_url("http://meet.google.com/xyz-uvwx-rst") is True

    # Google Meet malformado (números, bloques de longitud distinta o mayúsculas) -> rechazado
    assert VirtualRoomService.is_valid_meeting_url("http://meet.google.com/upt-algo-1234") is False
    assert VirtualRoomService.is_valid_meeting_url("https://meet.google.com/upt-si914-36a9") is False
    assert VirtualRoomService.is_valid_meeting_url("https://meet.google.com/ABC-DEFG-HIJ") is False
    assert VirtualRoomService.is_valid_meeting_url("https://meet.google.com/upt-hist") is False

    # MS Teams
    assert (
        VirtualRoomService.is_valid_meeting_url(
            "https://teams.microsoft.com/l/meetup-join/19%3ameeting_xyz%40thread.v2/0?context=demo"
        )
        is True
    )

    # Zoom
    assert VirtualRoomService.is_valid_meeting_url("https://zoom.us/j/123456789") is True
    assert VirtualRoomService.is_valid_meeting_url("https://us04web.zoom.us/my/profe.epis") is True

    # Discord
    assert VirtualRoomService.is_valid_meeting_url("https://discord.gg/epis-upt-room") is True
    assert VirtualRoomService.is_valid_meeting_url("https://discord.com/channels/123/456") is True

    # Enlaces no válidos / vacíos
    assert VirtualRoomService.is_valid_meeting_url("") is False
    assert VirtualRoomService.is_valid_meeting_url("   ") is False


def test_virtual_room_service_generate_meet_url():
    """Verifica que la generación de URL Meet cumpla el estándar oficial 3-4-3 de letras minúsculas."""
    for _ in range(20):
        url = VirtualRoomService.generate_google_meet_url("SES-42")
        assert MEET_URL_RE.match(url), f"URL Meet fuera de estándar: {url}"


def test_virtual_room_service_resolve_virtual_room_behaviors():
    """Verifica la resolución según enlace provisto, disparador automático o fallback."""
    # 1. Sin enlace provisto -> Genera automáticamente Meet 3-4-3
    r1 = VirtualRoomService.resolve_virtual_room(None, "SES-10")
    assert MEET_URL_RE.match(r1)

    # 2. Trigger 'auto' o 'generar' -> Genera automáticamente Meet 3-4-3
    r2 = VirtualRoomService.resolve_virtual_room("auto", "SES-20")
    assert MEET_URL_RE.match(r2)
    r2_bis = VirtualRoomService.resolve_virtual_room("generar automáticamente", "SES-21")
    assert MEET_URL_RE.match(r2_bis)

    # 3. Enlace propio válido del mentor (ej. Zoom) -> Se preserva íntegro
    custom_zoom = "https://zoom.us/j/9876543210"
    r3 = VirtualRoomService.resolve_virtual_room(custom_zoom, "SES-30")
    assert r3 == custom_zoom

    # 4. Enlace propio válido de Google Meet (3-4-3 minúsculas) -> Se preserva íntegro
    custom_meet = "https://meet.google.com/xyz-uvwx-rst"
    r4 = VirtualRoomService.resolve_virtual_room(custom_meet, "SES-40")
    assert r4 == custom_meet

    # 5. Enlace malformado de Google Meet -> Reemplazado por enlace estándar 3-4-3
    r4_bad = VirtualRoomService.resolve_virtual_room("https://meet.google.com/upt-si914-36a9", "SES-41")
    assert MEET_URL_RE.match(r4_bad)

    # 6. Texto inválido no URL -> Aplica fallback a enlace Meet estándar 3-4-3
    r5 = VirtualRoomService.resolve_virtual_room("sala 101 sin internet", "SES-50")
    assert MEET_URL_RE.match(r5)


def test_offer_service_virtual_room_auto_provisioning():
    """
    Verifica que al publicar una oferta en modalidad 'virtual':
    - Si espacio_asignado está vacío o es 'auto', OfferService genera y persiste la sala virtual en espacio_asignado.
    """
    from datetime import UTC, datetime, timedelta

    start_dt = (datetime.now(UTC) + timedelta(hours=48)).isoformat()

    payload = PublishOfferPayload(
        id_asignatura=1,
        codigo_asignatura="CI-101",
        nombre_asignatura="Cálculo I",
        id_tema=1,
        nombre_tema="Límites",
        fecha_inicio=start_dt,
        duracion_minutos=60,
        modalidad="virtual",
        aforo_maximo=20,
        espacio_asignado="auto",
        mentor_email="mentor.virtual@upt.pe",
        mentor_nombre="Mentor Virtual Test",
    )

    res = OfferService.publish_offer(
        db=None,
        payload=payload,
        caller_email="mentor.virtual@upt.pe",
    )

    assert res.estado == "PUBLICADA"
    assert MEET_URL_RE.match(res.espacio_asignado)
    assert MEET_URL_RE.match(res.offer.espacio_asignado)
