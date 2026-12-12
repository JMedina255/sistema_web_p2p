# Portabilidad del Sistema Web P2P en Windows

## Instalación inicial

1. Instala Git para Windows, Python 3.13 y Node.js 22.13 o posterior de la rama 22, o Node.js 24 o posterior, con npm. Abre PowerShell desde la raíz del clon que contiene [los scripts operativos](scripts/p2p/).
2. Configura `aplicacion/backend/.env` para [Supabase](#supabase-compartido) o para [PostgreSQL local](#postgresql-local-opcional). El archivo `aplicacion/frontend/.env` es opcional. Si necesitas fijar el origen de la API, usa `VITE_API_BASE_URL=http://127.0.0.1:8000` en el frontend. Guarda la conexión de BD exclusivamente en la configuración privada del backend.
3. Instala las dependencias y revisa el estado local.

   ```powershell
   .\scripts\p2p\setup.ps1
   .\scripts\p2p\diagnostico.ps1
   ```

[Setup](scripts/p2p/setup.ps1) crea `aplicacion/backend/.venv`, instala desde [requirements.txt](aplicacion/backend/requirements.txt) y ejecuta `npm ci` con [package-lock.json](aplicacion/frontend/package-lock.json). Ejecuta el setup con el sistema detenido. Si un entorno virtual se copió desde otra computadora, recréalo en el nuevo clon.

Si Windows bloquea la ejecución del script, consulta la política de PowerShell de tu equipo o usa una instalación autorizada de PowerShell 7.

## Configurar la base de datos

### Supabase compartido

Supabase es el destino principal para compartir datos entre computadoras. Solicita al responsable del proyecto la cadena de conexión PostgreSQL del entorno autorizado por un canal seguro y configura `DATABASE_URL` en `aplicacion/backend/.env`.

- En una red solo IPv4, selecciona **Session pooler** en el cuadro **Connect** del proyecto. Usa la conexión directa si la red tiene IPv6 o el proyecto dispone del complemento IPv4. Conserva el host, el puerto y el usuario de la modalidad elegida. [Conexiones PostgreSQL en Supabase](https://supabase.com/docs/guides/database/connecting-to-postgres)
- Usa `sslmode=require` como mínimo para exigir cifrado, o la configuración de verificación de certificados aprobada para tu equipo. La cadena PostgreSQL se autentica con credenciales de BD. [SSL en Supabase](https://supabase.com/docs/guides/database/connecting-to-postgres#ssl)
- Para validar conectividad, ejecuta `diagnostico.ps1` con el backend en modo desarrollo o pruebas. El [chequeo de BD](http://127.0.0.1:8000/api/v1/health/db) debe responder HTTP 200 con `database` igual a `connected`. El chequeo comprueba `SELECT 1` en la BD configurada.

### PostgreSQL local opcional

Para trabajar con una base ya preparada en tu computadora, usa en el mismo archivo una cadena autorizada con la dirección y el puerto en que escucha esa instancia. Comprueba el puerto antes de usar `5432` como valor predeterminado. Si la instancia usa `5433`, especifícalo en la cadena. Repite el chequeo de BD para confirmar que la conexión, el usuario y la base corresponden a ese perfil.

### Precedencia de la configuración

El arranque operativo ejecuta el backend desde `aplicacion/backend`. Una variable de proceso `DATABASE_URL` tiene prioridad sobre el valor de `aplicacion/backend/.env`. Puedes verificar su presencia con `Test-Path Env:DATABASE_URL`. Los archivos de perfil como `.env.staging` quedan excluidos de Git y requieren selección explícita fuera de este arranque. El backend activo conserva el perfil leído al iniciar. Para probar otro perfil mientras el sistema sigue en uso, valida la conexión en un proceso aislado con el planificador desactivado. Si aparece un HTTP 503, comprueba primero el destino efectivo, la disponibilidad del puerto y el acceso de ese entorno.

## Operación diaria

```powershell
# Actualiza la rama actual si corresponde.
.\scripts\p2p\sync.ps1
# Si cambiaron requirements.txt, package.json o package-lock.json, repite setup.
.\scripts\p2p\start.ps1
.\scripts\p2p\diagnostico.ps1

# Cuando termines de usar el sistema.
.\scripts\p2p\stop.ps1
```

- [Sync](scripts/p2p/sync.ps1) requiere una rama con seguimiento remoto y un directorio de trabajo limpio. Detén primero los servicios de este clon, incluidos los iniciados manualmente. La actualización avanza por fast-forward cuando el remoto contiene el commit local. Si encuentra cambios pendientes, historia divergente o una colisión con archivos ignorados, conserva el contenido local. En una rama privada sin seguimiento, omite este paso.
- [Start](scripts/p2p/start.ps1) comprueba los puertos antes de iniciar. El backend queda en [127.0.0.1:8000](http://127.0.0.1:8000/docs) y el frontend en [localhost:5173](http://localhost:5173/) mediante el Vite instalado en el clon. El planificador de quórum queda desactivado durante esta ejecución local para evitar tareas automáticas en la base configurada.
- [Diagnóstico](scripts/p2p/diagnostico.ps1) comprueba herramientas, dependencias, presencia de los archivos de entorno y puertos ocupados. Con el backend activo en modo desarrollo o pruebas, verifica PostgreSQL/Supabase mediante `SELECT 1`. Comunica el resultado sin mostrar valores de configuración o cuerpos de respuestas. Si el backend está apagado, la conexión queda pendiente de verificación.
- [Stop](scripts/p2p/stop.ps1) termina los procesos que inició el script de este clon, identificados por PID y hora de creación. Espera a que terminen las operaciones de la aplicación antes de ejecutarlo. Detén desde su propia terminal cualquier servicio que se haya iniciado manualmente.

Si un puerto está ocupado, identifica el servicio antes de liberar el puerto. El inicio mantiene los puertos fijos y deja activo cualquier servicio existente. Si la instalación falla, comprueba que los índices de paquetes estén disponibles para tu computadora y que ambos manifiestos del frontend correspondan al mismo commit.

El planificador revisa el quórum cada 15 minutos por defecto, dentro de la ventana previa de 24 horas. Puede cambiar el estado de sesiones, cancelar reservas sin confirmar y enviar avisos. `start.ps1` lo desactiva para todo el arranque local. Habilítalo con `ENABLE_BACKGROUND_SCHEDULER=true` en un despliegue autorizado que tenga BD verificada y permisos para esas operaciones y notificaciones.

## Traslado entre computadoras

| Datos locales | Qué respaldar |
| --- | --- |
| Archivos subidos | Copia `aplicacion/backend/uploads/`, incluida su estructura de subcarpetas. Si usas `STORAGE_LOCAL_DIR` personalizado, respalda ese directorio. Git no transfiere las cargas locales. |
| Configuración privada | Transfiere los `.env` necesarios por un canal autorizado o solicita credenciales para el equipo nuevo. Git conserva solo las plantillas públicas. |
| Cambios de trabajo | Revisa `git status` y respalda los commits locales y archivos pendientes de versionar. |

1. Clona la rama de trabajo en la computadora nueva y restaura los archivos subidos en la misma ruta relativa o en el destino personalizado.
2. Configura el perfil de BD autorizado para el equipo nuevo. Con Supabase, ambos equipos comparten la BD a través del mismo proyecto. Con PostgreSQL local, usa una instancia ya preparada para ese equipo.
3. Ejecuta `setup.ps1` para recrear el entorno virtual y las dependencias de Node.js. Ejecuta `start.ps1` y `diagnostico.ps1` para verificar los servicios y la conexión.
