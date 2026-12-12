# Reanudación breve

## OPS-P2P desde otra computadora

1. Recupera `codex/ops-p2p-01` desde `origin` y sigue la [guía de portabilidad](../../GUIA_PORTABILIDAD.md). Recrea las dependencias con `setup.ps1`.
2. Restaura `aplicacion/backend/uploads/` o el directorio de almacenamiento local configurado. Transfiere por un canal autorizado los `.env` privados que necesites, incluidos los del backend y frontend. Git solo transporta las plantillas públicas.
3. Retoma la certificación cuando dispongas de una cadena de Supabase autorizada. Puedes guardar `DATABASE_URL` en `aplicacion/backend/.env.ops-p2p-supabase` para la prueba aislada. El arranque normal carga `aplicacion/backend/.env` y da prioridad a la variable de proceso `DATABASE_URL`.

La instalación limpia, la sincronización y la gestión de procesos se validaron en pruebas aisladas. La configuración local se diagnosticó por separado. El HTTP 503 correspondía al puerto local `5432`, donde no había un servicio en escucha. PostgreSQL estaba en `5433` y rechazó la autenticación de la sonda.

## Contexto documental previo

DOC-H05-R depuró la rama `docs/p2p-srs-diagramacion-integral` sobre `6f7dcdb`. Los 20 retiros por SHA-256 y los enlaces canónicos están en `docs/revision_srs/INFORME_DEPURACION_DOC_H05_R.md`. El paquete DOC-H03 se archivó fuera de la raíz Git, en el directorio hermano `DOC-H03_P2P_Diagramas_PlantUML`.

Se conservaron las versiones SRS/SAD, las 24 narrativas, los 48 pares PlantUML/PNG y las 119 figuras de diseño. La matriz provisional recoge las decisiones pendientes. La publicación es manual y DOC-H06 espera autorización.
