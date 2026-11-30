"""
Script de Aprovisionamiento Integral para Demostración Académica (Expo / Sustentación).
Preparado para la presentación del 30 de noviembre de 2026 (19:10 a 21:40 hora Perú, UTC-5).

Perfiles oficiales:
  1. Mentoreado principal: jm2022074255@virtual.upt.pe (Ciclo V, SOLO mentoreado, SIN consentimiento inicial)
  2. Mentoreado respaldo:  ra2022073504@virtual.upt.pe (Ciclo IV, consentimiento vigente)
  3. Mentor acreditado:    mentor.avanzado@upt.pe      (Ciclo IX, 22h visadas, certificado oficial)
  4. Administrador EPIS:   admin.epis@upt.pe           (SOLO administrador)
  5. Candidato a mentor:   candidato.mentor@upt.pe     (Ciclo VIII, SOLO mentoreado -> promovible en vivo RN-03)

Cubre todos los casos de uso (CUS01–CUS24) y requerimientos funcionales (RF01–RF26):
- Ventanas de asistencia en vivo (TOTP/QR) cubriendo de forma continua 19:05 a 22:15 (hora Perú).
- Enlaces Google Meet estrictamente conformes al estándar https://meet.google.com/[a-z]{3}-[a-z]{4}-[a-z]{3}.
- Bitácoras pendientes en estado BITACORA_REGISTRADA para visado y observación administrativa.
- Encuesta de calidad con asistencia registrada en asistencias_sesion y ventana de 24h vigente.
"""

import hashlib
import re
from datetime import UTC, datetime, timedelta, timezone

from sqlalchemy import text
from sqlalchemy.orm import sessionmaker

from app.db.session import get_engine
from app.models.attendance import AsistenciaSesion, TokenAsistenciaActivo
from app.models.auth import AuthChallenge, AuthRateLimit
from app.models.bitacora import BitacoraPedagogica
from app.models.booking import ReservaCupo, SolicitudDemanda
from app.models.certificate import CertificadoHoras
from app.models.consent import ConsentimientoLegal
from app.models.offer import SesionMentoria
from app.models.profile import DisponibilidadHoraria, PerfilAcademico
from app.models.roles import Rol, UsuarioRol
from app.models.survey import EncuestaCalidad
from app.services.virtual_room_service import VirtualRoomService

PERU_TZ = timezone(timedelta(hours=-5))
MEET_STRICT_RE = re.compile(r"^https://meet\.google\.com/[a-z]{3}-[a-z]{4}-[a-z]{3}$")


def generate_ticket_hash(codigo_reserva: str, id_sesion: int, estudiante_email: str, fecha_iso: str) -> str:
    raw = f"{codigo_reserva}:{id_sesion}:{estudiante_email}:{fecha_iso}:UPT_P2P_SECRET"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def upsert_session(db, codigo_sesion: str, fields: dict) -> SesionMentoria:
    s_obj = db.query(SesionMentoria).filter(SesionMentoria.codigo_sesion == codigo_sesion).first()
    if not s_obj:
        s_obj = SesionMentoria(codigo_sesion=codigo_sesion, **fields)
        db.add(s_obj)
    else:
        for k, v in fields.items():
            setattr(s_obj, k, v)
    db.commit()
    db.refresh(s_obj)
    return s_obj


def upsert_booking(
    db,
    codigo_reserva: str,
    id_sesion: int,
    estudiante_email: str,
    estado: str,
    fecha_reserva: datetime,
    fecha_ratificacion: datetime | None = None,
) -> ReservaCupo:
    r_obj = (
        db.query(ReservaCupo)
        .filter(ReservaCupo.id_sesion == id_sesion, ReservaCupo.estudiante_email == estudiante_email)
        .first()
    )
    if not r_obj:
        r_obj = db.query(ReservaCupo).filter(ReservaCupo.codigo_reserva == codigo_reserva).first()

    t_hash = generate_ticket_hash(codigo_reserva, id_sesion, estudiante_email, fecha_reserva.isoformat())
    if not r_obj:
        r_obj = ReservaCupo(
            codigo_reserva=codigo_reserva,
            id_sesion=id_sesion,
            estudiante_email=estudiante_email,
            estado=estado,
            fecha_reserva=fecha_reserva,
            fecha_ratificacion=fecha_ratificacion,
            motivo_cancelacion=None,
            ticket_hash=t_hash,
        )
        db.add(r_obj)
    else:
        r_obj.codigo_reserva = codigo_reserva
        r_obj.id_sesion = id_sesion
        r_obj.estudiante_email = estudiante_email
        r_obj.estado = estado
        r_obj.fecha_reserva = fecha_reserva
        r_obj.fecha_ratificacion = fecha_ratificacion
        r_obj.motivo_cancelacion = None
        r_obj.ticket_hash = t_hash
    return r_obj


def upsert_attendance(db, id_sesion: int, estudiante_email: str, fecha_checkin: datetime) -> None:
    att = (
        db.query(AsistenciaSesion)
        .filter(
            AsistenciaSesion.id_sesion == id_sesion, AsistenciaSesion.estudiante_email == estudiante_email
        )
        .first()
    )
    if not att:
        db.add(
            AsistenciaSesion(
                id_sesion=id_sesion,
                estudiante_email=estudiante_email,
                asistio=True,
                fecha_checkin=fecha_checkin,
                ip_origen="127.0.0.1",
            )
        )
    else:
        att.asistio = True
        att.fecha_checkin = fecha_checkin


def seed_expo_dataset():
    engine = get_engine()
    if engine is None:
        print("[EXPO_SEED] Error: Motor de base de datos no disponible.")
        return

    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    now = datetime.now(UTC)

    # Ventana oficial de presentación: 30 de noviembre de 2026, 19:10–21:40 hora Perú (UTC-5)
    expo_day = datetime(2026, 11, 30, 0, 0, tzinfo=PERU_TZ)
    dt_live_1 = expo_day.replace(hour=19, minute=20).astimezone(UTC)  # Check-in abierto 19:05 - 21:20 Perú
    dt_live_2 = expo_day.replace(hour=20, minute=15).astimezone(UTC)  # Check-in abierto 20:00 - 22:15 Perú
    dt_bitacora = expo_day.replace(hour=15, minute=0).astimezone(UTC)  # Culminó 16:00 (ventana 48h vigente)
    dt_survey = expo_day.replace(hour=14, minute=0).astimezone(UTC)  # Culminó 15:00 (ventana 24h vigente)
    dt_audit_1 = (expo_day - timedelta(days=1)).replace(hour=16, minute=0).astimezone(UTC)
    dt_audit_2 = expo_day.replace(hour=10, minute=0).astimezone(UTC)
    dt_quorum = (expo_day + timedelta(days=1)).replace(hour=16, minute=0).astimezone(UTC)  # ~18-22h restante
    dt_recom_1 = (expo_day + timedelta(days=3)).replace(hour=10, minute=0).astimezone(UTC)  # Jue 3 dic 10:00
    dt_recom_2 = (expo_day + timedelta(days=4)).replace(hour=14, minute=0).astimezone(UTC)  # Vie 4 dic 14:00
    dt_future = (expo_day + timedelta(days=4)).replace(hour=10, minute=0).astimezone(UTC)  # Vie 4 dic 10:00

    try:
        print("==================================================================")
        print("  INICIANDO APROVISIONAMIENTO EXPO — 30 NOV 2026 (19:10 - 21:40)  ")
        print("==================================================================")

        # ------------------------------------------------------------------
        # 1. Roles institucionales y Consentimiento Informado (RF01 / RF02 / RF03)
        # ------------------------------------------------------------------
        print("\n[1/8] Configurando roles estrictos y consentimientos Ley 29733...")
        db_roles = {}
        for r_name in ["mentoreado", "mentor", "administrador"]:
            r_obj = db.query(Rol).filter(Rol.nombre_rol == r_name).first()
            if not r_obj:
                r_obj = Rol(nombre_rol=r_name, descripcion=f"Rol de {r_name}")
                db.add(r_obj)
                db.commit()
                db.refresh(r_obj)
            db_roles[r_name] = r_obj

        # Roles exactos (elimina roles no deseados para cada cuenta oficial)
        strict_roles_map = {
            "jm2022074255@virtual.upt.pe": ["mentoreado"],
            "2022074255@upt.pe": ["mentoreado"],
            "ra2022073504@virtual.upt.pe": ["mentoreado", "mentor"],
            "2022073504@upt.pe": ["mentoreado", "mentor"],
            "mentor.avanzado@upt.pe": ["mentor", "mentoreado"],
            "admin.epis@upt.pe": ["administrador"],
            "candidato.mentor@upt.pe": ["mentoreado"],
            "mentoreado@upt.pe": ["mentoreado"],
            "mentor@upt.pe": ["mentor", "mentoreado"],
        }

        for email, allowed_roles in strict_roles_map.items():
            allowed_ids = {db_roles[r].id_rol for r in allowed_roles}
            # Eliminar roles que no correspondan a la cuenta
            existing_urs = db.query(UsuarioRol).filter(UsuarioRol.email == email).all()
            for ur in existing_urs:
                if ur.id_rol not in allowed_ids:
                    db.delete(ur)
                else:
                    ur.activo = True

            existing_ids = {ur.id_rol for ur in existing_urs if ur.id_rol in allowed_ids}
            for r_name in allowed_roles:
                r_id = db_roles[r_name].id_rol
                if r_id not in existing_ids:
                    db.add(
                        UsuarioRol(
                            email=email,
                            id_rol=r_id,
                            activo=True,
                            fecha_asignacion=now,
                            asignado_por="expo_seed",
                        )
                    )

        # Consentimiento: jm2022074255@virtual.upt.pe (y alias 2022074255@upt.pe) SIN consentimiento
        # para demostrar en vivo el modal obligatorio Ley N° 29733 (RF02 / RN-02).
        no_consent_emails = {"jm2022074255@virtual.upt.pe", "2022074255@upt.pe"}
        db.query(ConsentimientoLegal).filter(ConsentimientoLegal.email.in_(no_consent_emails)).delete(
            synchronize_session=False
        )

        # Resto de cuentas oficiales CON consentimiento vigente
        for email in strict_roles_map:
            if email in no_consent_emails:
                continue
            c = (
                db.query(ConsentimientoLegal)
                .filter(ConsentimientoLegal.email == email)
                .order_by(ConsentimientoLegal.consented_at.desc())
                .first()
            )
            if not c or not c.accepted:
                db.add(
                    ConsentimientoLegal(
                        email=email,
                        terms_version="2026-II-v1.0",
                        accepted=True,
                        consented_at=now,
                        ip_address="127.0.0.1",
                        user_agent="ExpoSeedScript",
                    )
                )

        db.commit()

        # ------------------------------------------------------------------
        # 2. Perfiles Académicos y Disponibilidad Horaria (RF04)
        # ------------------------------------------------------------------
        print("\n[2/8] Aprovisionando perfiles académicos, disponibilidades y limpiando perfiles basura...")
        db.query(PerfilAcademico).filter(
            PerfilAcademico.email.in_(
                ["hacker@virtual.upt.pe", "expirado@virtual.upt.pe", "alumno@virtual.upt.pe"]
            )
        ).delete(synchronize_session=False)

        profiles_to_seed = [
            {
                "email": "mentor.avanzado@upt.pe",
                "codigo_estudiante": "mentor.avanzado",
                "nombres": "Carlos Alberto",
                "apellidos": "Mendoza Dávila",
                "ciclo_actual": 9,
                "rol_postulacion": "mentor",
                "materias_interes": [1, 2, 3, 4, 5, 6],
                "temas_seleccionados": [1, 2, 5, 9, 10, 14, 15, 22, 23],
                "biografia": "Mentor Acreditado de IX ciclo EPIS-UPT. Especialista en Algoritmos, Cálculo y POO.",
                "modalidad_preferida": "presencial",
            },
            {
                "email": "jm2022074255@virtual.upt.pe",
                "codigo_estudiante": "2022074255",
                "nombres": "Joan Cristian",
                "apellidos": "Medina Quispe",
                "ciclo_actual": 5,
                "rol_postulacion": "mentoreado",
                "materias_interes": [1, 2, 3, 4, 5],
                "temas_seleccionados": [1, 2, 5, 9, 10, 14, 18],
                "biografia": "Estudiante de V ciclo EPIS-UPT enfocado en desarrollo de software, algoritmos y bases de datos.",
                "modalidad_preferida": "presencial",
            },
            {
                "email": "ra2022073504@virtual.upt.pe",
                "codigo_estudiante": "2022073504",
                "nombres": "Renzo Antonio",
                "apellidos": "Antayhua Mamani",
                "ciclo_actual": 4,
                "rol_postulacion": "mentoreado",
                "materias_interes": [1, 3, 4],
                "temas_seleccionados": [1, 2, 9, 14],
                "biografia": "Estudiante de IV ciclo en preparación para asignaturas críticas y proyectos.",
                "modalidad_preferida": "presencial",
            },
            {
                "email": "admin.epis@upt.pe",
                "codigo_estudiante": "admin.epis",
                "nombres": "Dirección de Escuela",
                "apellidos": "EPIS-UPT",
                "ciclo_actual": 10,
                "rol_postulacion": "administrador",
                "materias_interes": [1, 2, 3, 4, 5, 6],
                "temas_seleccionados": [1, 2, 9],
                "biografia": "Dirección y Coordinación de Tutorías y Mentorías Académicas EPIS-UPT.",
                "modalidad_preferida": "presencial",
            },
            {
                "email": "candidato.mentor@upt.pe",
                "codigo_estudiante": "2021071100",
                "nombres": "Lucía Fernanda",
                "apellidos": "Quispe Vargas",
                "ciclo_actual": 8,
                "rol_postulacion": "mentoreado",
                "materias_interes": [1, 3, 4, 5],
                "temas_seleccionados": [1, 9, 14, 18],
                "biografia": "Estudiante de VIII ciclo con promedio sobresaliente en cursos filtro, postulante a Mentor EPIS.",
                "modalidad_preferida": "presencial",
            },
            {
                "email": "mentoreado@upt.pe",
                "codigo_estudiante": "2024071001",
                "nombres": "Ana Lucía",
                "apellidos": "Pérez Ramos",
                "ciclo_actual": 2,
                "rol_postulacion": "mentoreado",
                "materias_interes": [1, 3],
                "temas_seleccionados": [1, 9],
                "biografia": "Estudiante de II ciclo EPIS-UPT.",
                "modalidad_preferida": "presencial",
            },
        ]

        for p_data in profiles_to_seed:
            p_obj = db.query(PerfilAcademico).filter(PerfilAcademico.email == p_data["email"]).first()
            if not p_obj:
                db.add(PerfilAcademico(**p_data))
            else:
                for k, v in p_data.items():
                    setattr(p_obj, k, v)

        # Disponibilidad horaria Lunes a Viernes (08:00-18:00) para matching óptimo en EdRecSys
        for email in [
            "mentor.avanzado@upt.pe",
            "jm2022074255@virtual.upt.pe",
            "ra2022073504@virtual.upt.pe",
            "candidato.mentor@upt.pe",
        ]:
            db.query(DisponibilidadHoraria).filter(DisponibilidadHoraria.email == email).delete(
                synchronize_session=False
            )
            for dia in range(1, 6):
                for h_ini, h_fin in [
                    ("08:00", "10:00"),
                    ("10:00", "12:00"),
                    ("14:00", "16:00"),
                    ("16:00", "18:00"),
                ]:
                    db.add(
                        DisponibilidadHoraria(email=email, dia_semana=dia, hora_inicio=h_ini, hora_fin=h_fin)
                    )

        db.commit()

        # ------------------------------------------------------------------
        # 3. Banco de Solicitudes por Demanda (RF07 / CUS03)
        # ------------------------------------------------------------------
        print("\n[3/8] Aprovisionando Banco de Solicitudes por Demanda (RF07)...")
        db.query(SolicitudDemanda).filter(
            SolicitudDemanda.estudiante_email.in_(
                ["ra2022073504@virtual.upt.pe", "jm2022074255@virtual.upt.pe"]
            )
        ).delete(synchronize_session=False)
        db.add(
            SolicitudDemanda(
                estudiante_email="jm2022074255@virtual.upt.pe",
                id_asignatura=3,  # Algoritmos y Estructuras de Datos
                id_tema=10,  # Recursividad y Relaciones de Recurrencia
                observaciones="Solicito sesión práctica de árboles de recursión, método inductivo y análisis de complejidad para el examen final.",
                estado="PENDIENTE",
                created_at=now - timedelta(hours=3),
            )
        )
        db.add(
            SolicitudDemanda(
                estudiante_email="ra2022073504@virtual.upt.pe",
                id_asignatura=3,
                id_tema=10,
                observaciones="Requiero asesoría pedagógica urgente para la resolución de árboles de recursión y el teorema maestro.",
                estado="PENDIENTE",
                created_at=now - timedelta(hours=5),
            )
        )
        db.commit()

        # ------------------------------------------------------------------
        # 4. Sesiones Estratégicas de la Expo (fechas calibradas para 30 NOV 2026 19:10-21:40)
        # ------------------------------------------------------------------
        print("\n[4/8] Configurando escenarios estratégicos para 30 NOV 2026 (19:10-21:40)...")
        students_expo = [
            ("jm2022074255@virtual.upt.pe", "JOAN"),
            ("ra2022073504@virtual.upt.pe", "RENZO"),
        ]

        # A) Sesiones Recomendadas Top-k EdRecSys (RF06 / RF08 / RF12) — SIN reservas de Joan/Renzo
        s_recom_1 = upsert_session(
            db,
            "SES-EXPO-01-RECOM",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 1,  # Cálculo I
                "id_tema": 1,  # Límites y Continuidad
                "fecha_inicio": dt_recom_1,
                "duracion_minutos": 60,
                "modalidad": "virtual",
                "aforo_maximo": 20,
                "espacio_asignado": "https://meet.google.com/cal-limi-tes",
                "notas_adicionales": "Sesión de nivelación teórica y resolución de límites algebraicos y trigonométricos.",
                "estado": "PUBLICADA",
                "quorumevaluated_at": None,
            },
        )
        s_recom_2 = upsert_session(
            db,
            "SES-EXPO-09-RECOM2",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 4,  # POO
                "id_tema": 15,  # Herencia, Polimorfismo e Interfaces
                "fecha_inicio": dt_recom_2,
                "duracion_minutos": 60,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Lab 01",
                "notas_adicionales": "Taller práctico de interfaces, polimorfismo y principios de diseño orientado a objetos.",
                "estado": "PUBLICADA",
                "quorumevaluated_at": None,
            },
        )
        for s_open in (s_recom_1, s_recom_2):
            db.query(ReservaCupo).filter(
                ReservaCupo.id_sesion == s_open.id_sesion,
                ReservaCupo.estudiante_email.in_(
                    ["jm2022074255@virtual.upt.pe", "ra2022073504@virtual.upt.pe"]
                ),
            ).delete(synchronize_session=False)
        db.commit()

        # B) Sesión en Alerta de Quórum Insuficiente (RF15 / RF16 / CUS07)
        s_quorum = upsert_session(
            db,
            "SES-EXPO-02-QUORUM",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 3,  # Algoritmos
                "id_tema": 9,  # Notación Big-O
                "fecha_inicio": dt_quorum,
                "duracion_minutos": 60,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Lab 01",
                "notas_adicionales": "Práctica guiada en laboratorio sobre análisis asintótico de algoritmos de ordenamiento.",
                "estado": "QUORUM_INSUFICIENTE",
                "quorumevaluated_at": expo_day.replace(hour=16, minute=0).astimezone(UTC),
            },
        )
        upsert_booking(
            db,
            "RES-EXPO-Q01",
            s_quorum.id_sesion,
            "mentoreado@upt.pe",
            "CONFIRMADA",
            now - timedelta(days=2),
            now - timedelta(days=1),
        )
        db.commit()

        # C1) Sesión EN VIVO Bloque 1 (Check-in QR/TOTP abierto 19:05 - 21:20 hora Perú)
        s_live_1 = upsert_session(
            db,
            "SES-EXPO-03-LIVE",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 4,  # POO
                "id_tema": 14,  # Clases, Objetos y Encapsulamiento
                "fecha_inicio": dt_live_1,
                "duracion_minutos": 90,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Lab 02",
                "notas_adicionales": "Implementación orientada a objetos con encapsulamiento y polimorfismo en C++ (Bloque 19:20).",
                "estado": "CONFIRMADA",
                "quorumevaluated_at": now - timedelta(days=1),
            },
        )
        # C2) Sesión EN VIVO Bloque 2 (Check-in QR/TOTP abierto 20:00 - 22:15 hora Perú, virtual con Meet válido)
        s_live_2 = upsert_session(
            db,
            "SES-EXPO-03B-LIVE",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 1,  # Cálculo I
                "id_tema": 3,  # Aplicaciones de la Derivada
                "fecha_inicio": dt_live_2,
                "duracion_minutos": 90,
                "modalidad": "virtual",
                "aforo_maximo": 20,
                "espacio_asignado": "https://meet.google.com/der-ivad-asx",
                "notas_adicionales": "Resolución en vivo de optimización y razón de cambio con derivadas (Bloque 20:15).",
                "estado": "CONFIRMADA",
                "quorumevaluated_at": now - timedelta(days=1),
            },
        )
        for s_live_obj, prefix in ((s_live_1, "RES-EXPO-LIVE"), (s_live_2, "RES-EXPO-LIVE2")):
            db.query(AsistenciaSesion).filter(AsistenciaSesion.id_sesion == s_live_obj.id_sesion).delete(
                synchronize_session=False
            )
            db.query(TokenAsistenciaActivo).filter(
                TokenAsistenciaActivo.id_sesion == s_live_obj.id_sesion
            ).delete(synchronize_session=False)
            for s_email, s_tag in students_expo:
                upsert_booking(
                    db,
                    f"{prefix}-{s_tag}",
                    s_live_obj.id_sesion,
                    s_email,
                    "CONFIRMADA",
                    now - timedelta(days=2),
                    now - timedelta(days=1),
                )
        db.commit()

        # D) Sesión Concluida Lista para que el Mentor Registre y Firme Bitácora SHA-256 (RF17 / RN-12)
        s_bitacora = upsert_session(
            db,
            "SES-EXPO-04-BITACORA",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 1,  # Cálculo I
                "id_tema": 2,  # Derivadas
                "fecha_inicio": dt_bitacora,
                "duracion_minutos": 60,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Aula 101",
                "notas_adicionales": "Ejercicios prácticos de derivación implícita y regla de la cadena.",
                "estado": "CONCLUIDA",
                "quorumevaluated_at": now - timedelta(days=1),
            },
        )
        db.query(BitacoraPedagogica).filter(BitacoraPedagogica.id_sesion == s_bitacora.id_sesion).delete(
            synchronize_session=False
        )
        for s_email, s_tag in students_expo:
            upsert_booking(
                db,
                f"RES-EXPO-BIT-{s_tag}",
                s_bitacora.id_sesion,
                s_email,
                "ASISTIDA",
                now - timedelta(days=2),
                now - timedelta(days=1),
            )
            upsert_attendance(db, s_bitacora.id_sesion, s_email, dt_bitacora + timedelta(minutes=5))
        db.commit()

        # E) Sesión Concluida Lista para Encuesta de Calidad 5 Estrellas del Mentoreado (RF18 / RN-13)
        s_survey = upsert_session(
            db,
            "SES-EXPO-05-SURVEY",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 3,  # Algoritmos
                "id_tema": 10,  # Recursividad
                "fecha_inicio": dt_survey,
                "duracion_minutos": 60,
                "modalidad": "virtual",
                "aforo_maximo": 20,
                "espacio_asignado": "https://meet.google.com/rec-ursi-vos",
                "notas_adicionales": "Estrategias recursivas de divide y vencerás.",
                "estado": "BITACORA_REGISTRADA",
                "quorumevaluated_at": now - timedelta(days=1),
            },
        )
        # Limpiar encuestas previas para que Joan/Renzo puedan evaluar en vivo
        db.query(EncuestaCalidad).filter(EncuestaCalidad.id_sesion == s_survey.id_sesion).delete(
            synchronize_session=False
        )
        b_surv = (
            db.query(BitacoraPedagogica).filter(BitacoraPedagogica.id_sesion == s_survey.id_sesion).first()
        )
        if not b_surv:
            db.add(
                BitacoraPedagogica(
                    id_sesion=s_survey.id_sesion,
                    id_mentor="mentor.avanzado@upt.pe",
                    temas_cubiertos=[9, 10],
                    observaciones="Sesión formativa concluida exitosamente con resolución guiada de recurrencias y participación activa.",
                    nivel_dificultad="Medio",
                    hash_firma=hashlib.sha256(f"survey:{s_survey.id_sesion}".encode()).hexdigest(),
                    horas_declaradas=1.0,
                    visado_administrador=False,
                    created_at=dt_survey + timedelta(hours=1, minutes=15),
                )
            )
        else:
            b_surv.visado_administrador = False
            b_surv.created_at = dt_survey + timedelta(hours=1, minutes=15)

        for s_email, s_tag in students_expo:
            upsert_booking(
                db,
                f"RES-EXPO-SURV-{s_tag}",
                s_survey.id_sesion,
                s_email,
                "ASISTIDA",
                now - timedelta(days=2),
                now - timedelta(days=1),
            )
            upsert_attendance(db, s_survey.id_sesion, s_email, dt_survey + timedelta(minutes=5))
        db.commit()

        # F1) Bitácora Pendiente para que el Admin demuestre VISAR BITÁCORA (RF26)
        s_audit = upsert_session(
            db,
            "SES-EXPO-06-AUDIT",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 2,  # Cálculo II
                "id_tema": 5,  # Métodos Avanzados de Integración
                "fecha_inicio": dt_audit_1,
                "duracion_minutos": 60,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Aula 202",
                "notas_adicionales": "Resolución integral de integrales por sustitución trigonométrica.",
                "estado": "BITACORA_REGISTRADA",
                "quorumevaluated_at": dt_audit_1 - timedelta(days=1),
            },
        )
        b_audit = (
            db.query(BitacoraPedagogica).filter(BitacoraPedagogica.id_sesion == s_audit.id_sesion).first()
        )
        if not b_audit:
            db.add(
                BitacoraPedagogica(
                    id_sesion=s_audit.id_sesion,
                    id_mentor="mentor.avanzado@upt.pe",
                    temas_cubiertos=[5, 6],
                    observaciones="Desarrollo completo de integración por fracciones parciales y sustitución trigonométrica con participación plena.",
                    nivel_dificultad="Alto",
                    hash_firma=hashlib.sha256(f"audit:{s_audit.id_sesion}".encode()).hexdigest(),
                    horas_declaradas=1.0,
                    visado_administrador=False,
                    created_at=dt_audit_1 + timedelta(hours=2),
                )
            )
        else:
            b_audit.visado_administrador = False
            b_audit.created_at = dt_audit_1 + timedelta(hours=2)

        # F2) Segunda Bitácora Pendiente para que el Admin demuestre OBSERVAR BITÁCORA (RF26)
        s_obs = upsert_session(
            db,
            "SES-EXPO-08-OBSERVAR",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 5,  # Base de Datos
                "id_tema": 18,  # Modelo ER
                "fecha_inicio": dt_audit_2,
                "duracion_minutos": 60,
                "modalidad": "virtual",
                "aforo_maximo": 20,
                "espacio_asignado": "https://meet.google.com/bdd-mode-los",
                "notas_adicionales": "Modelado entidad-relación y cardinalidades para casos académicos EPIS.",
                "estado": "BITACORA_REGISTRADA",
                "quorumevaluated_at": dt_audit_2 - timedelta(days=1),
            },
        )
        b_obs = db.query(BitacoraPedagogica).filter(BitacoraPedagogica.id_sesion == s_obs.id_sesion).first()
        if not b_obs:
            db.add(
                BitacoraPedagogica(
                    id_sesion=s_obs.id_sesion,
                    id_mentor="mentor.avanzado@upt.pe",
                    temas_cubiertos=[18],
                    observaciones="Se revisaron entidades fuertes, débiles y cardinalidades; queda pendiente adjuntar evidencia de ejercicios resueltos.",
                    nivel_dificultad="Medio",
                    hash_firma=hashlib.sha256(f"obs:{s_obs.id_sesion}".encode()).hexdigest(),
                    horas_declaradas=1.0,
                    visado_administrador=False,
                    created_at=dt_audit_2 + timedelta(hours=1, minutes=30),
                )
            )
        else:
            b_obs.visado_administrador = False
            b_obs.created_at = dt_audit_2 + timedelta(hours=1, minutes=30)
        db.commit()

        # G) Reserva Futura Pendiente de Ratificación (> T-24h) para Confirmar y Desistir (RF13 / RF14)
        s_future = upsert_session(
            db,
            "SES-EXPO-07-FUTURE",
            {
                "mentor_email": "mentor.avanzado@upt.pe",
                "id_asignatura": 5,  # Base de Datos
                "id_tema": 18,  # Modelo ER
                "fecha_inicio": dt_future,
                "duracion_minutos": 60,
                "modalidad": "presencial",
                "aforo_maximo": 10,
                "espacio_asignado": "Lab 03",
                "notas_adicionales": "Transformación de diagramas ER a esquema relacional normalizado.",
                "estado": "PUBLICADA",
                "quorumevaluated_at": None,
            },
        )
        for s_email, s_tag in students_expo:
            upsert_booking(
                db,
                f"RES-EXPO-FUT-{s_tag}",
                s_future.id_sesion,
                s_email,
                "PENDIENTE_CONFIRMACION",
                now - timedelta(hours=3),
                None,
            )
        db.commit()

        # ------------------------------------------------------------------
        # 5. Histórico de 22 Horas Visadas para Certificación Oficial (RF22 / RF23 / RN-14)
        # ------------------------------------------------------------------
        print("\n[5/8] Actualizando histórico de 22 sesiones visadas (HORAS_VISADAS)...")
        hist_meet_codes = [
            "abc-defg-hij",
            "klm-nopq-rst",
            "uvw-xyza-bcd",
            "efg-hijk-lmn",
            "opq-rstu-vwx",
            "yza-bcde-fgh",
            "ijk-lmno-pqr",
            "stu-vwxy-zab",
            "cde-fghi-jkl",
            "mno-pqrs-tuv",
            "wxy-zabc-def",
        ]
        for i in range(1, 23):
            s_code = f"SES-EXPO-HIST-{i:02d}"
            p_date = now - timedelta(days=10 + i, hours=i % 4)
            is_presencial = i % 2 == 0
            meet_url = f"https://meet.google.com/{hist_meet_codes[(i // 2) % len(hist_meet_codes)]}"
            s_hist = upsert_session(
                db,
                s_code,
                {
                    "mentor_email": "mentor.avanzado@upt.pe",
                    "id_asignatura": 1 if is_presencial else 3,
                    "id_tema": 1 if is_presencial else 9,
                    "fecha_inicio": p_date,
                    "duracion_minutos": 60,
                    "modalidad": "presencial" if is_presencial else "virtual",
                    "aforo_maximo": 10 if is_presencial else 20,
                    "espacio_asignado": "Lab 01" if is_presencial else meet_url,
                    "notas_adicionales": f"Sesión formativa correlativa #{i} del semestre 2026-II.",
                    "estado": "HORAS_VISADAS",
                    "quorumevaluated_at": p_date - timedelta(days=1),
                },
            )

            b_hist = (
                db.query(BitacoraPedagogica).filter(BitacoraPedagogica.id_sesion == s_hist.id_sesion).first()
            )
            if not b_hist:
                db.add(
                    BitacoraPedagogica(
                        id_sesion=s_hist.id_sesion,
                        id_mentor="mentor.avanzado@upt.pe",
                        temas_cubiertos=[1, 2] if is_presencial else [9, 10],
                        observaciones=f"Sesión formativa #{i} concluida con desarrollo exhaustivo y conformidad de asistencia.",
                        nivel_dificultad="Medio",
                        hash_firma=hashlib.sha256(f"hist:{s_hist.id_sesion}".encode()).hexdigest(),
                        horas_declaradas=1.0,
                        visado_administrador=True,
                        created_at=p_date + timedelta(hours=2),
                    )
                )
            else:
                b_hist.visado_administrador = True
                b_hist.horas_declaradas = 1.0

            upsert_booking(
                db,
                f"RES-EXPO-HIST-{i:02d}",
                s_hist.id_sesion,
                "ra2022073504@virtual.upt.pe",
                "ASISTIDA",
                p_date - timedelta(days=2),
                p_date - timedelta(days=1),
            )
            upsert_attendance(db, s_hist.id_sesion, "ra2022073504@virtual.upt.pe", p_date)

            e_hist = db.query(EncuestaCalidad).filter(EncuestaCalidad.id_sesion == s_hist.id_sesion).first()
            if not e_hist:
                db.add(
                    EncuestaCalidad(
                        id_sesion=s_hist.id_sesion,
                        estudiante_email="ra2022073504@virtual.upt.pe",
                        calificacion_general=5,
                        dominio_tema=5,
                        claridad_explicacion=5,
                        puntualidad=5,
                        comentarios="Excelente dominio pedagógico y claridad conceptual del mentor.",
                        created_at=p_date + timedelta(hours=4),
                    )
                )

        db.commit()

        # ------------------------------------------------------------------
        # 6. Certificado Oficial Emitido (RF22 / RF23 / RN-14)
        # ------------------------------------------------------------------
        print("\n[6/8] Verificando certificado oficial para mentor.avanzado@upt.pe...")
        cert_exist = (
            db.query(CertificadoHoras)
            .filter(
                CertificadoHoras.id_mentor == "mentor.avanzado@upt.pe",
                CertificadoHoras.periodo_academico == "2026-II",
            )
            .first()
        )
        cert_hash = hashlib.sha256(b"CERT-UPT-EXPO-MA01:mentor.avanzado@upt.pe:22.0:2026-II").hexdigest()
        if not cert_exist:
            db.add(
                CertificadoHoras(
                    id_mentor="mentor.avanzado@upt.pe",
                    codigo_folio="UPT-EPIS-2026-II-0012",
                    periodo_academico="2026-II",
                    horas_acreditadas=22.0,
                    hash_firma=cert_hash,
                    estado="EMITIDO",
                    created_at=now - timedelta(days=2),
                )
            )
        else:
            cert_exist.horas_acreditadas = 22.0
            cert_exist.estado = "EMITIDO"
            cert_exist.hash_firma = cert_hash
        db.commit()

        # ------------------------------------------------------------------
        # 7. Saneamiento Global de Enlaces de Google Meet Malformados en BD
        # ------------------------------------------------------------------
        print("\n[7/8] Saneando todos los enlaces Google Meet de sesiones virtuales en BD...")
        virtual_sessions = (
            db.query(SesionMentoria)
            .filter(
                (SesionMentoria.modalidad == "virtual")
                | (SesionMentoria.espacio_asignado.ilike("%meet.google.com%"))
            )
            .all()
        )
        fixed_meet_count = 0
        for vs in virtual_sessions:
            space = (vs.espacio_asignado or "").strip()
            if "meet.google.com" in space.lower() and not MEET_STRICT_RE.match(space):
                vs.espacio_asignado = VirtualRoomService.generate_google_meet_url(vs.codigo_sesion)
                fixed_meet_count += 1
        print(f"   -> Enlaces Meet corregidos a formato 3-4-3 minúsculas: {fixed_meet_count}")
        db.commit()

        # ------------------------------------------------------------------
        # 8. Limpieza de Rate Limits / Cooldowns OTP y Sincronización de Secuencias
        # ------------------------------------------------------------------
        print("\n[8/8] Limpiando auth_rate_limits, cooldowns OTP y sincronizando secuencias...")
        db.query(AuthRateLimit).delete(synchronize_session=False)
        db.query(AuthChallenge).filter(AuthChallenge.consumed.is_(False)).update(
            {"consumed": True}, synchronize_session=False
        )
        db.commit()

        find_seqs_sql = """
        SELECT
            c.table_name,
            c.column_name,
            pg_get_serial_sequence(c.table_name, c.column_name) AS seq_name
        FROM information_schema.tables t
        JOIN information_schema.columns c
            ON t.table_name = c.table_name AND t.table_schema = c.table_schema
        WHERE t.table_schema = 'public'
          AND t.table_type = 'BASE TABLE'
          AND pg_get_serial_sequence(c.table_name, c.column_name) IS NOT NULL;
        """
        for table_name, col_name, seq_name in db.execute(text(find_seqs_sql)).fetchall():
            max_val = db.execute(text(f"SELECT COALESCE(MAX({col_name}), 0) FROM {table_name}")).scalar()
            if max_val > 0:
                db.execute(text(f"SELECT setval('{seq_name}', {max_val}, true)"))
        db.commit()

        print("\n==================================================================")
        print("  ¡BASE DE DATOS LISTA PARA PRESENTACIÓN (30 NOV 19:10 - 21:40)!  ")
        print("==================================================================")
    except Exception as exc:
        db.rollback()
        print(f"[EXPO_SEED] Error crítico durante el aprovisionamiento: {exc}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_expo_dataset()
