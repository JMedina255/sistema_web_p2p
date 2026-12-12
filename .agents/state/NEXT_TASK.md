# Siguiente microincremento autorizado

## Certificación de Supabase pendiente

1. Obtén la cadena autorizada del entorno compartido por un canal privado.
2. Valida la conexión a Supabase en un proceso aislado, con TLS y el planificador de quórum desactivado. Ejecuta `SELECT 1` y confirma HTTP 200 con `database=connected` en `/api/v1/health/db`.
3. Registra el resultado sanitizado y confirma el perfil que se usará en el siguiente arranque. Mantén la validación en modo de lectura.

## Contexto documental previo

DOC-H05-R concluyó con la depuración y la verificación de la rama documental. La publicación manual corresponde al responsable.

La homologación definitiva, DOC-H06 y cualquier eliminación adicional requieren autorización expresa. Consultar el informe de depuración y la matriz de homologación antes de retomar el trabajo.
