# DOC-ADM-01 — Guía de presentación del perfil Administrador

**Proyecto:** Sistema Web P2P de Mentorías Académicas — EPIS UPT.
**Revisión:** DOC-ADM-03 incorpora la vista de desarrollo. Las narrativas conservan la revisión DOC-ADM-02.

**Propósito:** estudiar, demostrar y sustentar las funciones del Administrador institucional.

## 3.1. Perfil Administrador

El Administrador institucional mantiene las condiciones para ofrecer mentorías y supervisa su ejecución. Gestiona el rol Mentor, mantiene asignaturas y temas, incorpora cronogramas de aulas, revisa el quórum y visa u observa bitácoras. Su visado permite computar horas para la constancia del mentor.

| Área | Permisos y alcance |
|---|---|
| Acceso y consentimiento | Comparte el inicio de sesión institucional con mentores y mentoreados. El consentimiento vigente habilita la navegación y el rol institucional determina el panel. |
| Gestión de roles | Consulta roles de otra cuenta, concede y revoca el rol Mentor. Un usuario autenticado también puede consultar sus propios roles. La gestión disponible no concede roles de Administrador o Coordinador. |
| Supervisión y visado | Consulta el avance de quórum. Revisa bitácoras, visa horas o registra observaciones. El sistema evalúa el corte y el mentor titular dispone del flujo de contingencia. |
| Catálogo y espacios | Registra, edita y desactiva asignaturas y temas. Importa cronogramas y consulta franjas físicas. «Cursos» es de consulta pública y el mentor selecciona el ambiente al programar. |
| Constancias | El Administrador acredita horas mediante el visado. La pantalla «Mis constancias» pertenece al Mentor. Existe permiso de emisión administrativa para otro mentor sin una acción equivalente en el panel. |
| Estado operativo | «Salud del Sistema» en «Administración» y «Estado del sistema» en la navegación permiten consultar el estado de servicios. Se describen como apoyo de operación, sin asociarlos a un CUS administrativo propio. |

Las acciones de otros perfiles conservan su finalidad y responsabilidad. La publicación de ofertas y el registro de asistencia y bitácora corresponden a la navegación del Mentor; el visado es una revisión posterior. El Mentoreado gestiona sus reservas y ratificaciones. Los roles de Comité, Tutor y responsable de seguridad aparecen en propuestas con atribuciones pendientes de definición o validación.

La guía utiliza los **códigos, nombres y módulos del catálogo vigente de trabajo**, reproducido en el apartado 6.2.3 del SRS v4.0 provisional. Algunas tablas del SRS, el SAD y el catálogo de pruebas conservan agrupaciones o identificadores anteriores; se contrastan por función.

- **Verificado** significa que una prueba o evidencia previa documenta el comportamiento bajo condiciones concretas. El catálogo Excel describe escenarios y criterios, cuyo registro por sí solo no demuestra su ejecución.
- **Implementado identificado** significa que se localizaron las acciones y controles del alcance descrito. La revisión de esta guía es documental y estática, sin ejecución de una nueva demostración ni pruebas funcionales.
- **Parcial** identifica lo disponible dentro de un caso de alcance más amplio. **Propuesta** identifica una función especificada para implementación o validación posterior.

### Diagrama general de paquetes del sistema

![Diagrama UML de paquetes funcionales del Sistema Web P2P — DOC-ADM-02](docs/doc-adm-02/img/paquetes_sistema.png)

El diagrama representa el sistema completo con las cinco agrupaciones del catálogo vigente. El acceso institucional habilita rutas según rol y «Cursos» permite consulta pública. Oferta y recomendación utilizan los datos de perfil y catálogo. Reservas y sesiones alimentan el quórum y la asistencia. Administración consume esos resultados para supervisar y visar bitácoras, y el Mentor utiliza las horas visadas para su constancia. El bloque amarillo agrupa capacidades previstas.

Mapa de origen: [flujos por perfil y paquetes](docs/analisis/flujos_por_perfil_y_diagrama_paquetes.md) y [diagrama de paquetes anterior](docs/dise%C3%B1o/diagramas/srs/puml/diag_006_sec621_paquetes_arquitecturales.puml). [Fuente PlantUML de DOC-ADM-02](docs/doc-adm-02/plantuml/paquetes_sistema.puml).

### Vista de Desarrollo y Organización de Paquetes de Software

La vista representa los directorios del sistema completo y una selección de sus archivos principales. El mapa funcional anterior agrupa casos de uso de los cinco módulos del catálogo. Esta vista agrupa archivos por su ubicación real y resalta en amarillo los que intervienen en operaciones del Administrador, varios de ellos compartidos con otros perfiles.

[![Vista de Desarrollo y Organización de Paquetes de Software — DOC-ADM-03](docs/doc-adm-03/img/vista_desarrollo_paquetes.png)](docs/doc-adm-03/img/vista_desarrollo_paquetes.png)

[Fuente PlantUML de DOC-ADM-03](docs/doc-adm-03/plantuml/vista_desarrollo_paquetes.puml) · [SAD, sección 2.4](SAD.md) · [Figura 4 original](docs/dise%C3%B1o/diagramas/sad/img/diag_004_sec02_vista_desarrollo_paquetes.png).

| Paquete o punto de entrada | Ruta en el repositorio | Responsabilidad |
|---|---|---|
| Entrada web | [`aplicacion/frontend/index.html`](aplicacion/frontend/index.html), [`src/main.tsx`](aplicacion/frontend/src/main.tsx) y [`src/App.tsx`](aplicacion/frontend/src/App.tsx) | El HTML carga `main.tsx`, que monta `App`. `App.tsx` compone las vistas y el proveedor de autenticación. |
| Interfaz | [`frontend/src/components/`](aplicacion/frontend/src/components), [`layout/`](aplicacion/frontend/src/components/layout) y [`auth/`](aplicacion/frontend/src/components/auth) | Vistas de estudiantes y Administración. `AppLayout.tsx` integra encabezado, navegación y pie. `ProtectedView.tsx` aplica el acceso a las vistas según perfil. |
| Estado y navegación | [`frontend/src/context/`](aplicacion/frontend/src/context) y [`frontend/src/navigation/`](aplicacion/frontend/src/navigation) | `AuthContext.tsx` gestiona sesión y consentimiento. `navigationConfig.ts` define las pestañas y `navigationPermissions.ts` comprueba su disponibilidad. |
| Adaptadores y tipos web | [`frontend/src/services/`](aplicacion/frontend/src/services) y [`frontend/src/data/`](aplicacion/frontend/src/data) | Los adaptadores por función hacen llamadas HTTP. `apiClient.ts` atiende catálogo y salud. `types.ts` contiene tipos de salud y los contratos de otras funciones se declaran en sus adaptadores. |
| Entrada y controladores | [`backend/app/main.py`](aplicacion/backend/app/main.py), [`app/api/v1/api.py`](aplicacion/backend/app/api/v1/api.py) y [`app/api/v1/endpoints/`](aplicacion/backend/app/api/v1/endpoints) | `main.py` crea la aplicación FastAPI y registra `api_router`. Los controladores atienden rutas, aplican dependencias de acceso y sesión cuando corresponden y delegan operaciones. |
| Seguridad y contratos | [`backend/app/core/`](aplicacion/backend/app/core) y [`backend/app/schemas/`](aplicacion/backend/app/schemas) | Configuración, identidad y controles de acceso. Los esquemas Pydantic estructuran los datos de entrada y salida. |
| Servicios | [`backend/app/services/`](aplicacion/backend/app/services) | Implementan autenticación, perfiles, ofertas, reservas, recomendación, quórum, asistencia y certificación. Apoyan la gestión administrativa de roles, catálogo, bitácoras y cronogramas. Quórum reutiliza `BookingService`. |
| Modelos y persistencia | [`backend/app/models/`](aplicacion/backend/app/models) y [`backend/app/db/session.py`](aplicacion/backend/app/db/session.py) | Los modelos SQLAlchemy importan `Base` de `session.py`. El mismo archivo gestiona la conexión y las sesiones con PostgreSQL. |

**Recorrido de una solicitud: importar un cronograma de aulas.**

1. En «Administración» > «Cronograma de Aulas (RF10)», `AdminScheduleUploadView.tsx` invoca `spacesService.uploadSchedule`. `spacesService.ts` envía el archivo como formulario multipart a `POST /api/v1/spaces/import-schedule`, con la autorización de la sesión.
2. `app/main.py` registra el router de `app/api/v1/api.py`, que monta las rutas de `endpoints/spaces.py`. El controlador `import_academic_schedule` exige rol Administrador, obtiene la sesión mediante `get_required_session` y delega el procesamiento a `ScheduleParserService`.
3. `schedule_parser_service.py` valida el archivo, extrae las franjas y, cuando hay sesión de base de datos, guarda una `VersionCronograma` y la asocia al `CronogramaActivo` usando los modelos de `models/schedule.py`. La operación confirma los cambios en PostgreSQL mediante la sesión de SQLAlchemy.
4. El controlador devuelve `ScheduleImportResponse`, definido en `schemas/spaces.py`. La interfaz muestra el resultado y actualiza la tabla con las franjas devueltas.

Las integraciones dependen del entorno. El navegador carga Google Identity cuando se habilita esa vía y `auth_service.py` valida el token de Google. `email_service.py` envía correo por SMTP cuando está configurado. `storage_service.py` usa disco local o Supabase Storage, separado de la conexión SQL de `db/session.py`.

La Figura 4 citaba componentes como `NotificationBell` y contratos separados en `src/data/`, que no se localizaron en esas rutas. La revisión muestra `layout/`, `auth/`, `context/` y `navigation/`, mantiene `data/types.ts` para salud y añade los controladores existentes `spaces.py`, `health.py` y `simulation.py`. Distingue la base relacional y los servicios externos a partir de sus llamadas en el código.

## 3.2. Cuadro de módulos y casos de uso

**Módulos del catálogo:** MOD-01 Seguridad, Autenticación y Gobernanza. MOD-02 Ofertas de Mentoría y Gestión de Recursos. MOD-03 Recomendaciones, Reservas y Quórum. MOD-04 Ejecución y Seguimiento Académico. MOD-05 Administración y Analítica Institucional.

Los ocho primeros casos aportan una acción visible o una participación administrativa relacionada. Los seis restantes se estudian como propuestas. La prioridad indica el orden para exponer, no el valor institucional del requisito.

| Módulo | CUS | Denominación oficial del catálogo de trabajo | Participación | Prioridad para la exposición |
|---|---|---|---|---|
| MOD-01 | CUS-001 | [Iniciar sesión institucional con 2FA](#cus-001) | Compartida con estudiantes | Alta · abrir la demo |
| MOD-01 | CUS-010 | [Gestionar asignación de roles de usuario](#cus-010) | Directa y exclusiva para los cambios de rol Mentor | Alta · operación principal |
| MOD-03 | CUS-023 | [Evaluar quórum y ejecutar corte automático (T-24h)](#cus-023) | Compartida · supervisión administrativa, corte automático y contingencia del mentor | Alta · mostrar supervisión |
| MOD-04 | CUS-019 | [Consultar bitácoras de mentoría por tutor](#cus-019) | Directa para consulta, visado y observación · Tutor previsto | Alta · operación principal |
| MOD-04 | CUS-014 | [Emitir constancia de horas de mentoría](#cus-014) | Compartida · Administrador visa, Mentor emite en su pantalla | Media · mostrar dependencia |
| MOD-05 | CUS-017 | [Configurar ambientes físicos y virtuales](#cus-017) | Directa en importación · Mentor usa disponibilidad al publicar | Alta · operación principal |
| MOD-05 | CUS-020 | [Gestionar catálogo curricular y asignaturas](#cus-020) | Directa en mantenimiento · consulta compartida y pública | Alta · operación principal |
| MOD-05 | CUS-009 | [Consultar analítica institucional de mentorías](#cus-009) | Directa · consulta de monitoreo disponible | Media · explicar alcance |
| MOD-02 | CUS-021 | [Evaluar postulaciones a mentor por comité](#cus-021) | Prevista · Comité y Administrador | Baja · explicación documental |
| MOD-04 | CUS-018 | [Gestionar justificación de inasistencia a sesión](#cus-018) | Prevista · Estudiante y responsable académico, eventualmente Administrador | Baja · explicación documental |
| MOD-05 | CUS-011 | [Exportar reportes ejecutivos consolidados](#cus-011) | Directa prevista | Baja · explicación documental |
| MOD-05 | CUS-015 | [Configurar parámetros del algoritmo de recomendación](#cus-015) | Directa prevista | Baja · explicación documental |
| MOD-05 | CUS-016 | [Gestionar auditoría de eventos de seguridad](#cus-016) | Directa prevista · responsable de seguridad por definir | Baja · explicación documental |
| MOD-05 | CUS-022 | [Configurar parámetros de corte y penalización](#cus-022) | Directa prevista | Baja · explicación documental |

## 3.3. Desarrollo por caso de uso

Las fichas conservan la identificación del catálogo. La narrativa describe la navegación y los resultados visibles, y cada variante o excepción identifica su origen, condición y desenlace. Las figuras de DOC-ADM-02 mantienen la numeración y enlazan las originales. El amarillo en las figuras identifica alcance previsto cuando se indica en la leyenda.

<a id="cus-001" name="cus-001"></a>

### CUS-001 — Iniciar sesión institucional con 2FA

**Participación:** Compartida con estudiantes.

**Alcance contrastado:** Flujo de acceso y consentimiento identificado. El correo real y Google requieren validar el entorno de la exposición.

**Pantallas y controles:** «Iniciar sesión», «Correo Electrónico Institucional UPT», «Continuar con Código OTP», «Código de 6 dígitos», «Verificar y Acceder», reenvío y «Aceptar y Continuar». La opción «Continuar con Google» depende del entorno.

**Reglas de negocio:** RN-01 y RN-02. OTP de seis dígitos, cinco minutos de vigencia y 60 segundos antes del reenvío según el catálogo. El consentimiento vigente habilita la navegación del rol asignado. El flujo documenta hasta ocho horas de sesión.

**Explicación oral:** «Primero verifico mi cuenta institucional y el consentimiento. El sistema abre Administración según mi rol, que no se elige en el formulario».

**Prueba relacionada:** CUS01-F01, fila 9 del catálogo de pruebas. La validación externa sigue pendiente en la matriz H01.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-001** (CUS-001) |
| **Nombre** | Iniciar sesión institucional con 2FA |
| **Tipo** | Obligatorio |
| **Requisito ID (RF)** | RF-001, RF-002; RN-01, RN-02 |
| **Versión** | 2.3 (H01-CUS001) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Estudiante mentoreado, estudiante mentor, administrador institucional; servicio de correo institucional y, cuando está disponible, servicio de identidad de Google |
| **Interacción** | Acceso web mediante un código temporal enviado al correo institucional o mediante el botón oficial de Google habilitado por la configuración del entorno. |
| **Descripción** | Permite verificar una cuenta `@virtual.upt.pe` o `@upt.pe`, consultar el consentimiento informado bajo la Ley N.° 29733 y abrir el panel inicial correspondiente al rol. El acceso por correo utiliza un código de seis dígitos con vigencia de cinco minutos; la credencial de sesión emitida tiene una vigencia máxima de ocho horas. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, Ley N.° 29733 |
| **Precondiciones** | El usuario dispone de una cuenta institucional y acceso al buzón correspondiente. Para usar Google, el entorno debe tener habilitado el servicio de identidad y una cuenta institucional válida. |
| **Postcondiciones** | La identidad queda verificada y, si existe consentimiento vigente, el sistema abre el panel del rol asignado. Si el consentimiento se rechaza o el usuario cierra la sesión, el sistema retorna al acceso sin mantener una sesión activa. |

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Solicitud del código de verificación** | |
| **1.** El usuario accede al Sistema Web P2P y selecciona «Iniciar sesión». | |
| | **2.** Presenta «Iniciar Sesión Institucional» y el campo «Correo Electrónico Institucional UPT». Debajo indica @virtual.upt.pe para alumnos y @upt.pe para docentes y directivos. «Continuar con Código OTP →» está inactivo con el campo vacío. Si se carga el acceso de Google, aparece «Continuar con Google» y el separador «O con código OTP por correo» (A001). |
| **3.** El usuario ingresa una dirección institucional y presiona «Continuar con Código OTP →». | |
| | **4.** Comprueba el correo y muestra «Enviando código OTP...» mientras solicita el envío. Si lo acepta, presenta el aviso de envío y «Destino de verificación» con el correo utilizado. Muestra «Código de 6 dígitos», el contador «Expira en», «Cambiar correo», «Verificar y Acceder», reenvío y «Cancelar». El código dura cinco minutos con la configuración de referencia. Para reemisión, A002. Para cambiar correo o salir, A004. Para rechazos, E001, E002 o E006. |
| **Fase 2: Verificación del código temporal** | |
| **5.** El usuario introduce los seis números del mensaje, incluidos los ceros iniciales. Cuando «Verificar y Acceder» se habilita, lo pulsa. | |
| | **6.** El campo admite hasta seis números. «Verificar y Acceder» permanece inactivo si faltan dígitos, el plazo vence o hay una operación en curso. Durante la comprobación cambia a «Verificando...». Si el código es incorrecto, está vencido o el desafío queda bloqueado, E003–E005. Con identidad verificada, comprueba el consentimiento vigente (A003). |
| **Fase 3: Consentimiento informado** | |
| | **7.** Si el consentimiento no está vigente, abre «Consentimiento Informado Digital» con el estado «PENDIENTE DE FIRMA». La política, en un área desplazable, explica el tratamiento de los datos. Debajo aparecen la casilla de aceptación expresa con la versión del texto, «Rechazar y Salir» y «Aceptar y Continuar». La aceptación permanece inactiva hasta marcar la casilla. |
| **8.** El usuario marca la casilla y presiona «✓ Aceptar y Continuar». Si decide no aceptar, continúa en E007. | |
| | **9.** «Aceptar y Continuar» cambia a «Registrando...» y ambas acciones quedan inactivas durante el envío. Si se registra la aceptación, queda asociada a la versión y fecha, y la navegación puede continuar. Si falla el registro, E008. |
| **Fase 4: Acceso al panel del rol** | |
| | **10.** Abre «Administración» para el Administrador, «Mis sesiones» para el Mentor o «Explorar mentorías» para el Mentoreado. En el encabezado aparecen el correo de la sesión, el rol y «Consentimiento OK». «Cerrar Sesión» devuelve al acceso (A005). La vigencia máxima documentada de la sesión es de ocho horas. |

**Referencia visual:** [pantalla de autenticación institucional](docs/revision_srs/CUS-001/evidencias/02_interfaz_autenticacion.png). La captura sirve para ubicar los controles, sin acreditar el envío real de correo ni el acceso con Google.

##### 7.3. Flujos alternativos

###### A001: Acceso mediante Google institucional
* **Paso origen:** 2.
* **Condición de activación:** El botón oficial de Google está disponible y el usuario lo selecciona.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** El usuario pulsa «Continuar con Google» en la pantalla de inicio institucional. |  |
|  | **A001-2.** Google presenta su selector de cuenta o solicita la autenticación. La selección depende de las cuentas disponibles en el navegador. |
| **A001-3.** El usuario selecciona o autentica su cuenta institucional. |  |
|  | **A001-4.** El Sistema Web P2P comprueba la identidad verificada y el dominio. Si son válidos, abre el consentimiento del paso 7 o continúa por A003. Si el dominio no corresponde, E001. Si falla la comunicación o la validación con Google, E008. La autenticación completa con una cuenta institucional real queda pendiente de verificar. |

**Desenlace:** Retoma en 7 si la identidad es válida. Si Google rechaza la cuenta o la autorización, permanece en el acceso y puede elegir otra cuenta o usar el correo.

###### A002: Reenvío del código de verificación
* **Paso origen:** 4 o E004.
* **Condición de activación:** El usuario no recibió el código y terminó el periodo de espera, o el código ya expiró.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **A002-1.** Bajo «Verificar y Acceder» muestra «Reenviar código en …s» durante la espera de referencia de 60 segundos. Cuando se habilita el control, el texto pasa a «Reenviar nuevo código». |
| **A002-2.** El usuario mantiene a la vista el «Destino de verificación» y pulsa «Reenviar nuevo código». | |
| | **A002-3.** El sistema invalida el código anterior, genera y envía uno nuevo, reinicia la vigencia a cinco minutos y restablece la espera de reenvío. Si la solicitud excede los límites permitidos, continúa en E006. |

**Desenlace:** El código anterior deja de ser válido. Vuelve al paso 5 con el nuevo código. Si el reenvío falla, sigue E002 o E006 según el mensaje.

###### A003: Acceso con consentimiento vigente
* **Paso origen:** 6 o A001.
* **Condición de activación:** La identidad fue verificada y existe un consentimiento vigente.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **A003-1.** Si la aceptación vigente satisface el requisito, conserva la constancia anterior y abre el panel del paso 10 sin solicitar otra firma. |

**Desenlace:** Salta la solicitud de consentimiento y continúa en el panel del rol, paso 10.

###### A004: Cambiar correo o cancelar el desafío visible
* **Paso origen:** 4.
* **Condición de activación:** El usuario desea corregir la dirección o abandonar la verificación actual.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A004-1.** El usuario presiona «Cambiar correo» o «Cancelar». | |
| | **A004-2.** Vuelve al campo de correo y borra el código y los contadores visibles. «Cambiar correo» permite corregir la dirección; «Cancelar» permite abandonar o iniciar otra solicitud desde la pantalla de acceso. |

**Desenlace:** Vuelve al paso 2. Si abandona la verificación, el caso termina sin acceso.

###### A005: Cierre voluntario de sesión
* **Paso origen:** 10.
* **Condición de activación:** El usuario decide finalizar su acceso.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A005-1.** El usuario presiona «Cerrar Sesión». | |
| | **A005-2.** Retira la identificación y los controles del rol del encabezado, restablece la vista de visitante y muestra «Iniciar Sesión Institucional». |

**Desenlace:** Termina la sesión visible y vuelve a «Iniciar sesión».

##### 7.4. Flujos de excepción

###### E001: Correo no institucional o no válido
* **Paso origen:** 4 o A001.
* **Condición de activación:** La dirección tiene un formato no válido o no pertenece a `@virtual.upt.pe` ni `@upt.pe`.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E001-1.** Para dominio ajeno muestra «Acceso restringido: Solo se permiten correos institucionales con dominio @virtual.upt.pe o @upt.pe.» y conserva la pantalla de correo. La vía de Google tampoco abre el panel cuando falla la comprobación institucional. |
| **E001-2.** El usuario corrige la dirección y vuelve a presionar «Continuar con Código OTP →». | |
| | **E001-3.** El sistema retoma el Paso 4 del Flujo Normal. |

**Desenlace:** Vuelve al ingreso de correo, paso 2, o elige otra cuenta de Google.

###### E002: No se puede emitir o enviar el código
* **Paso origen:** 4 o A002.
* **Condición de activación:** El servicio no puede registrar el desafío o entregar el correo institucional.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E002-1.** Muestra el error de envío o generación y deja el control disponible al terminar la solicitud. Si falla la solicitud inicial, conserva el campo de correo; si falla el reenvío, conserva la pantalla del desafío. |

**Desenlace:** Permanece en la pantalla desde la que se solicitó el código. Reintenta desde el paso 3 o A002 cuando corresponda.

###### E003: Código incorrecto
* **Paso origen:** 6.
* **Condición de activación:** El código ingresado no coincide con el código activo.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E003-1.** Presenta el aviso de código incorrecto con los intentos restantes cuando la respuesta los indica. Si el código sigue vigente y el desafío está activo, permanece en la pantalla de verificación. |
| **E003-2.** El usuario corrige el código y vuelve a presionar «Verificar y Acceder». | |
| | **E003-3.** El sistema retoma el Paso 6 del Flujo Normal. |

**Desenlace:** Si quedan intentos, permanece en el paso 5. Si se agotan, sigue E005.

###### E004: Código vencido
* **Paso origen:** 6.
* **Condición de activación:** Transcurrieron cinco minutos desde la emisión del código.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E004-1.** Al llegar «Expira en» a 00:00 inhabilita el campo y «Verificar y Acceder». Presenta «El código OTP ha expirado (5 minutos). Por favor solicita un nuevo código.». El usuario puede solicitar otro código cuando el reenvío está habilitado o volver al campo de correo. |
| **E004-2.** El usuario solicita un nuevo código. | |
| | **E004-3.** El sistema continúa en A002. |

**Desenlace:** Deshabilita la verificación del código vencido. Continúa por A002 o vuelve al acceso por A004.

###### E005: Máximo de intentos de verificación alcanzado
* **Paso origen:** 6 o E003.
* **Condición de activación:** El usuario registra cinco códigos incorrectos para el mismo desafío.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E005-1.** El aviso indica que se alcanzó el máximo de cinco intentos con la configuración de referencia. El bloqueo se aplica a ese desafío y volver a introducir sus seis dígitos no permite acceder. Se requiere un desafío nuevo. |

**Desenlace:** El desafío bloqueado no se puede verificar. Solicita uno nuevo cuando se habilite el reenvío o vuelve al acceso.

###### E006: Espera obligatoria o límite de solicitudes
* **Paso origen:** 4 o A002.
* **Condición de activación:** Se intenta solicitar o reenviar un código durante la espera, o se supera el límite de solicitudes permitido en la ventana de seguridad.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E006-1.** Presenta el motivo del rechazo temporal. En la pantalla de verificación, el contador de reenvío muestra cuánto falta para que el control vuelva a estar disponible. |
| **E006-2.** El usuario espera el periodo indicado y vuelve a solicitar el código. | |
| | **E006-3.** El sistema retoma el Paso 4 o A002, según corresponda. |

**Desenlace:** Permanece en la pantalla actual. Solo reintenta cuando se habilite la acción.

###### E007: Rechazo del consentimiento informado
* **Paso origen:** 8.
* **Condición de activación:** El usuario presiona «🚫 Rechazar y Salir».

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **E007-1.** Sin marcar la conformidad, o antes de aceptar, el usuario pulsa «Rechazar y Salir» en la ventana de consentimiento. | |
| | **E007-2.** Mientras registra el rechazo, mantiene los controles de la ventana inactivos. Si termina, cierra la sesión y retorna a «Iniciar Sesión Institucional». Si falla el registro, muestra el error en la ventana y sigue E008. |

**Desenlace:** Si se registra el rechazo, vuelve al acceso sin una sesión institucional activa. Ante fallo, queda en la ventana de consentimiento (E008).

###### E008: Fallo de comunicación o servicio no disponible
* **Paso origen:** 4, 6, A001, A002 o 8.
* **Condición de activación:** La red, la base de datos o un servicio requerido no responde.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| | **E008-1.** Si falla la solicitud, la verificación o Google, muestra el aviso en la pantalla de autenticación correspondiente. Si falla el registro de consentimiento, muestra el motivo en la propia ventana. El fallo no abre el panel protegido. |
| **E008-2.** El usuario comprueba su conexión y reintenta la acción. | |
| | **E008-3.** Si el servicio se restablece, el sistema retoma el paso correspondiente. |

**Desenlace:** Permanece en la etapa fallida. Puede reintentar esa operación cuando vuelva el servicio. El panel requiere identidad y consentimiento válidos.

##### 7.5. Diagrama de flujo de actividades

**Figura 1. Diagrama de actividades — CUS-001: Iniciar sesión institucional con 2FA.**

![Figura 1. Diagrama de actividades — CUS-001: Iniciar sesión institucional con 2FA.](docs/doc-adm-02/img/CUS-001_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-001_actividades.puml](docs/doc-adm-02/plantuml/CUS-001_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-001_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-001_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 2. Diagrama de caso de uso — CUS-001: Iniciar sesión institucional con 2FA.**

![Figura 2. Diagrama de caso de uso — CUS-001: Iniciar sesión institucional con 2FA.](docs/doc-adm-02/img/CUS-001_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-001_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-001_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-001_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-001_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-010" name="cus-010"></a>

### CUS-010 — Gestionar asignación de roles de usuario

**Participación:** Directa y exclusiva para los cambios de rol Mentor.

**Alcance contrastado:** Consulta, promoción y revocación identificadas. Hay evidencia histórica de pruebas de ciclo y autorización. El buscador y el alcance del mérito requieren revisión.

**Pantallas y controles:** «Administración» > «Gestión de Roles». Correo institucional, «Buscar Estudiante», «Expediente Institucional», distintivos de rol, «Promover a Mentor (Verificar Mérito Académico)» y «Revocar Rol de Mentor».

**Reglas de negocio:** RN-03. La promoción exige ciclo VII o superior y privilegio administrativo. La interfaz no acredita la nota mínima. Un distintivo de rol por defecto no confirma que exista un expediente completo.

**Explicación oral:** «La promoción y la revocación se realizan por cuenta. Compruebo el ciclo y el resultado en los distintivos del expediente».

**Prueba relacionada:** CUS10-U03 y CUS10-F01, filas 68–69. El Excel menciona Comité en F01; la matriz histórica reporta controles de promoción administrativa. Ninguna de esas referencias acredita una bandeja de comité.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-010** (CUS-010) |
| **Nombre** | Gestionar asignación de roles de usuario |
| **Tipo** | Obligatorio |
| **Requisito ID (RF)** | RF-003; RN-03 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite consultar los roles asociados a un correo institucional, promover al estudiante a Mentor o revocar esa condición. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Sesión administrativa vigente; correo del estudiante conocido. Para promover, información de ciclo disponible. |
| **Postcondiciones** | Se muestran los roles consultados; si la operación es exitosa, se incorpora o retira Mentor y se conserva Mentoreado. |

**Estado de evidencia:** Aprobado en conversación; consolidado.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Acceso y consulta** |  |
| **1.** Selecciona «Administración». |  |
|  | **2.** Abre «Panel de Administración y Supervisión EPIS» e identifica la sesión administrativa. Presenta «Gestión de Roles», «Monitoreo de Quórum», «Auditoría de Bitácoras», «Catálogo Curricular (RF05)», «Cronograma de Aulas (RF10)» y «Salud del Sistema». Cuando la cuenta carece de autorización, E001. |
| **3.** Selecciona «Gestión de Roles». |  |
|  | **4.** Resalta «Gestión de Roles». En «Asignación y Validación de Mérito de Mentores» indica el requisito de ciclo VII o superior y presenta un campo de correo con ejemplo de dominio @upt.pe. «Buscar Estudiante» inicia la consulta. Los accesos rápidos de prueba solo aparecen en desarrollo. |
| **5.** El Administrador escribe el correo de la cuenta que desea consultar. Pulsa «Buscar Estudiante» o presiona Enter desde el campo. |  |
|  | **6.** Si el campo pasa la comprobación inicial, cambia el botón a «Consultando...» y lo deshabilita mientras recibe la respuesta. El buscador actual rechaza @virtual.upt.pe, aunque el inicio de sesión admite ese dominio. Ante campo no admitido, E002. Ante fallo de consulta, E004. |
| **7.** El Administrador espera a que termine la consulta antes de decidir si necesita cambiar un rol. |  |
|  | **8.** Muestra «Expediente Institucional» con el correo consultado y los distintivos de rol devueltos, como MENTOREADO, MENTOR o ADMINISTRADOR. Si figura MENTOR aparece «Revocar Rol de Mentor» (A001); en caso contrario aparece «Promover a Mentor (Verificar Mérito Académico)». Puede consultar y salir sin modificar (A002). |
| **Fase 2: Promoción y confirmación** |  |
| **9.** Presiona «⭐ Promover a Mentor (Verificar Mérito Académico)». |  |
|  | **10.** Deshabilita temporalmente la búsqueda y la acción de cambio mientras procesa la solicitud. Comprueba autorización y ciclo VII o superior (E001/E003). El clic inicia la operación de inmediato, sin confirmación adicional ni campos para notas o adjuntos. |
| **11.** Espera la respuesta. |  |
|  | **12.** Si la promoción se acepta, muestra «Rol de Mentor asignado exitosamente tras verificar mérito académico (RN-03).», actualiza los distintivos de la ficha y ofrece «Revocar Rol de Mentor». Si falla, conserva la ficha con el error de E004. |
| **13.** Verifica los roles y decide finalizar o consultar otro correo. |  |
|  | **14.** Conserva la ficha del correo consultado y vuelve a habilitar las acciones. El mismo campo permite escribir otro correo para repetir la consulta (A003). |

**Referencia visual:** [gestión de roles tras una promoción de prueba](docs/qa/evidencias/15_admin_usuarios_roles.png).

##### 7.3. Flujos alternativos

###### A001: Revocación del rol Mentor

* **Paso origen:** 8.
* **Condición de activación:** Expediente con Mentor.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Presiona «🚫 Revocar Rol de Mentor». |  |
|  | **A001-2.** Deshabilita temporalmente la acción, comprueba el permiso administrativo y procesa el retiro. Si se acepta, muestra «Rol de Mentor revocado exitosamente.», retira MENTOR de la ficha y vuelve a mostrar «Promover a Mentor (Verificar Mérito Académico)». Si falla, E004. |
| **A001-3.** Verifica el expediente actualizado. |  |

**Desenlace:** Actualiza los distintivos sin Mentor y vuelve al expediente, paso 8. Si falla, sigue E004.

###### A002: Consulta sin modificación

* **Paso origen:** 8.
* **Condición de activación:** Expediente disponible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Revisa los distintivos sin presionar las acciones de cambio. |  |
|  | **A002-2.** La ficha mantiene el correo y los distintivos. Abrir el expediente por sí solo no cambia los roles ni acredita la verificación de notas. |
| **A002-3.** Finaliza o busca otro correo. |  |

**Desenlace:** El expediente permanece visible con sus distintivos. Puede terminar o buscar otro correo por A003.

###### A003: Consulta de otro estudiante

* **Paso origen:** 8 o 14.
* **Condición de activación:** Consulta terminada.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Sustituye el correo y busca nuevamente. |  |
|  | **A003-2.** Al admitir otro correo, retira el aviso anterior y muestra «Consultando...». Al terminar reemplaza correo y distintivos por los de la nueva consulta. Si falla, E004. |
| **A003-3.** Retorna a la revisión del expediente. |  |

**Desenlace:** Vuelve al paso 5 usando el mismo campo de búsqueda.

##### 7.4. Flujos de excepción

###### E001: Acceso no autorizado

* **Paso origen:** 2 o 10.
* **Condición de activación:** Sesión ausente o sin privilegios.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** Con una sesión sin privilegios, «Administración» no está disponible para el perfil. Si la solicitud de promoción o revocación llega sin autorización, rechaza el cambio. |
| **E001-2.** Inicia sesión con una cuenta autorizada. |  |

**Desenlace:** Se rechaza el acceso o la operación protegida. Termina ese intento y vuelve al paso 1 si dispone de una cuenta autorizada.

###### E002: Correo no admitido

* **Paso origen:** 6.
* **Condición de activación:** Campo vacío o comprobación inicial fallida.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Muestra «Ingrese un correo institucional válido con dominio @upt.pe.» junto al buscador. No inicia una consulta nueva ni reemplaza la ficha por una del correo rechazado. |
| **E002-2.** Corrige el correo y repite la búsqueda. |  |

**Desenlace:** Conserva el campo de correo para corregirlo y volver al paso 5.

###### E003: Ciclo inferior a VII

* **Paso origen:** 10.
* **Condición de activación:** Promoción no elegible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Muestra el aviso de RN-03, que reserva la promoción para estudiantes de ciclos VII a X. La ficha conserva los distintivos previos y se vuelve a habilitar la acción al terminar. |
| **E003-2.** Revisa el resultado o consulta otro estudiante. |  |

**Desenlace:** Conserva el rol previo y vuelve al expediente, paso 8.

###### E004: Fallo de consulta o modificación

* **Paso origen:** 6, 12 o A001.
* **Condición de activación:** Problema de comunicación o registro.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E004-1.** Muestra un aviso de error en «Gestión de Roles». Si falla la búsqueda, deja de mostrar los distintivos anteriores. Si falla el cambio, conserva la ficha y no muestra la confirmación de promoción o revocación. |
| **E004-2.** Consulta de nuevo antes de repetir la operación. |  |

**Desenlace:** Si falla la consulta, se retira el resultado y se vuelve al paso 5. Si falla un cambio, se muestra el error y se vuelve al expediente sin confirmar el cambio.

##### 7.5. Diagrama de flujo de actividades

**Figura 3. Diagrama de actividades — CUS-010: Gestionar asignación de roles de usuario.**

![Figura 3. Diagrama de actividades — CUS-010: Gestionar asignación de roles de usuario.](docs/doc-adm-02/img/CUS-010_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-010_actividades.puml](docs/doc-adm-02/plantuml/CUS-010_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-010_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-010_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 4. Diagrama de caso de uso — CUS-010: Gestionar asignación de roles de usuario.**

![Figura 4. Diagrama de caso de uso — CUS-010: Gestionar asignación de roles de usuario.](docs/doc-adm-02/img/CUS-010_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-010_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-010_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-010_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-010_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-023" name="cus-023"></a>

#### CUS-023 — Evaluar quórum y ejecutar corte automático (T-24h)

**Participación:** Compartida · supervisión administrativa, corte automático y contingencia del mentor.

**Alcance contrastado:** La consulta administrativa y el cálculo de corte están identificados. La ejecución periódica y las notificaciones externas en el entorno real quedan por validar.

**Pantallas y controles:** «Administración» > «Monitoreo de Quórum» > «Supervisión de Quórum y Sesiones EPIS». Tarjetas con inscritos, ratificados, mínimo y porcentaje; «Actualizar». Las opciones de contingencia del flujo corresponden al titular en «Mis sesiones».

**Reglas de negocio:** RN-08, RN-09 y RN-10. Se cuentan reservas ratificadas, no asistencias efectivas. El corte de referencia es T−24 h y el mínimo se calcula a partir del porcentaje configurado, redondeando hacia arriba. Al 50 %, aforos de 10 y 20 requieren 5 y 10 ratificaciones.

**Explicación oral:** «El panel me permite ver qué sesiones alcanzan el mínimo. Consultar el panel no ejecuta el corte. La contingencia se resuelve desde la sesión del mentor».

**Prueba relacionada:** CUS23-U03, CUS23-F01 y CUS23-A01, filas 133, 135–136. CUS07-F01 y CUS07-F02 describen la rama del mentor, filas 53–54.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-023** (CUS-023) |
| **Nombre** | Evaluar quórum y ejecutar corte automático (T-24h) |
| **Tipo** | Obligatorio |
| **Requisito ID (RF)** | RF-015, RF-016; RN-08, RN-09, RN-10 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Sistema (proceso automático); Administrador institucional (supervisión); Estudiante Mentor (resolución posterior) |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Determina al corte de 24 horas si una sesión alcanza el mínimo de reservas ratificadas, invalida reservas no confirmadas y deriva contingencias al mentor. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Sesión en estado evaluable; fecha de inicio y reservas disponibles; porcentaje mínimo configurado (referencia 50 %). |
| **Postcondiciones** | Sesión CONFIRMADA o QUORUM_INSUFICIENTE según evaluación; reservas sin ratificación canceladas según reglas; evaluación registrada sin repetir efectos. |

**Estado de evidencia:** Evaluación identificada; ejecución periódica en entorno real no certificada.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Inicio del corte** |  |
| **1.** Alcanzado el corte T−24 h, el proceso previsto inicia la evaluación; el funcionamiento periódico en el entorno real está pendiente de comprobación. |  |
|  | **2.** Comprueba que la sesión siga en un estado que admite corte, que haya alcanzado su ventana y que no exista una evaluación registrada. Si ya fue evaluada, A001. Para una sesión anticipada o no evaluable, E001. |
| **3.** Para cada sesión elegible, el proceso comprueba cuántas reservas se ratificaron antes del corte. |  |
|  | **4.** El mínimo corresponde al porcentaje configurado del aforo, redondeado hacia arriba. Con 50 %, el mínimo es 5 de 10 en presencial y 10 de 20 en virtual. En el cálculo se incluyen las reservas ratificadas; los inscritos pendientes se cuentan aparte en el monitor. |
| **Fase 2: Resultado del quórum** |  |
| **5.** Al comparar el número de ratificaciones con el mínimo, el proceso determina el estado de la sesión. |  |
|  | **6.** Cuando se alcanza el mínimo, la sesión queda «Confirmada». Si no se alcanza, queda «Quórum insuficiente» (A002). En ambos resultados, el corte cancela las reservas provisionales que seguían sin ratificación. La decisión posterior del Mentor no sustituye ese paso. |
| **7.** El proceso intenta registrar el nuevo estado y los efectos del corte. |  |
|  | **8.** Registra la decisión y sus efectos para esa sesión. Una evaluación posterior conserva el resultado en lugar de repetir el cambio (A001). Si el proceso falla, E002. El panel se consulta por separado; no sirve para comprobar que el planificador esté activo. |
| **Fase 3: Supervisión** |  |
| **9.** El administrador abre «Administración» > «Monitoreo de Quórum». |  |
|  | **10.** Presenta «Supervisión de Quórum y Sesiones EPIS» y «Actualizar». Cada tarjeta encabeza con asignatura y código, seguida de modalidad, tema, mentor y «Horario» con el espacio asignado. Al otro lado muestra el estado y la línea «Inscritos · Ratificados · Mínimo», con el mínimo sobre el aforo y su porcentaje (A003). |
| **11.** El mentor revisa «Mis sesiones» y el estado de sus ofertas. |  |
|  | **12.** En «Mis sesiones», el Mentor titular ve la sesión con su estado y «Resolver Contingencia» si corresponde (A002). La decisión y su formulario pertenecen a esa vista. El estudiante consulta su propia reserva en «Mis reservas»; el Administrador vuelve al monitor para ver el estado. |

##### 7.3. Flujos alternativos

###### A001: Sesión ya evaluada

* **Paso origen:** 2.
* **Condición de activación:** Existe resultado de corte.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** El proceso vuelve a solicitar evaluación. |  |
|  | **A001-2.** Conserva el estado ya evaluado, sin volver a cancelar reservas ni aplicar el corte. Una nueva lectura del monitor refleja el mismo resultado mientras no ocurra una operación posterior. |
| **A001-3.** Continúa con otras sesiones. |  |

**Desenlace:** Se omite esta sesión y se continúa con otras sesiones evaluables.

###### A002: Quórum insuficiente

* **Paso origen:** 6 y 12.
* **Condición de activación:** Ratificados por debajo del mínimo.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** El Mentor titular abre «Mis sesiones», busca la sesión con quórum insuficiente y pulsa «Resolver Contingencia». |  |
|  | **A002-2.** Abre «Resolución de Quórum Insuficiente» con el código y la asignatura. Las tres opciones son «Dictar de Todas Formas» para continuar con quienes ratificaron, «Reprogramar Sesión» para elegir otro horario y «Cancelar Sesión Definitivamente». «Cancelar» o × permiten cerrar la ventana. |
| **A002-3.** El Mentor selecciona una opción. Reprogramar despliega «Nueva Fecha y Hora»; cancelar despliega «Motivo de Cancelación» y exige la justificación académica. Después pulsa «Confirmar Decisión». |  |
|  | **A002-4.** Deshabilita las acciones de envío mientras verifica la decisión. Para reprogramar exige más de 24 horas y un espacio libre si es presencial; para cancelar comprueba el motivo. Al aceptar, cierra la ventana y refresca la sesión; si falla, conserva la ventana y sigue E003. |

**Desenlace:** Se registra «Quórum insuficiente». El mentor titular puede resolver desde «Mis sesiones». Si la decisión es inválida, sigue E003.

###### A003: Supervisar sin modificar

* **Paso origen:** 9 o 10.
* **Condición de activación:** El Administrador abre el monitoreo o pulsa «Actualizar» para una consulta de solo lectura.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Pulsa «Actualizar». |  |
|  | **A003-2.** Muestra el aviso de carga y desactiva «Actualizar» mientras consulta. Después presenta las tarjetas con el estado y los conteos disponibles. Esta lectura deja intactas las sesiones y reservas. |
| **A003-3.** Revisa resultados. |  |

**Desenlace:** «Actualizar» repite la lectura del paso 10. Salir del panel termina la consulta.

##### 7.4. Flujos de excepción

###### E001: Evaluación no procedente

* **Paso origen:** 2.
* **Condición de activación:** Antes del corte o estado no evaluable.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La evaluación no cambia el estado si aún no corresponde el corte o si la sesión no es evaluable. La tarjeta conserva el último estado registrado. |
| **E001-2.** Consulta más tarde el estado correspondiente. |  |

**Desenlace:** Omite esa sesión sin aplicar el corte. Se considera en otra ejecución solo si cambia su elegibilidad.

###### E002: Fallo de evaluación

* **Paso origen:** 8.
* **Condición de activación:** Error durante procesamiento.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Un fallo del proceso no constituye una evaluación confirmada. El monitor puede volver a consultar el último estado disponible; no muestra por sí solo un diagnóstico del planificador. |
| **E002-2.** Verifica estado y registros antes de reejecutar. |  |

**Desenlace:** Finaliza el intento sobre la sesión sin confirmar el resultado. Una ejecución posterior puede volver a evaluarla si sigue siendo elegible.

###### E003: Contingencia inválida

* **Paso origen:** 12 o A002.
* **Condición de activación:** El mentor no está autorizado, la fecha no deja más de 24 horas, el aula está ocupada o falta el motivo de cancelación.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Muestra el aviso dentro de «Resolución de Quórum Insuficiente». Por ejemplo, indica que la reprogramación exige una antelación mayor a 24 horas o que la cancelación requiere una justificación. Conserva la sesión y permite corregir la decisión. |
| **E003-2.** Corrige la opción y revisa la sesión. |  |

**Desenlace:** Mantiene el resultado de quórum y el mentor puede corregir su decisión en la misma ventana.

##### 7.5. Diagrama de flujo de actividades

**Figura 19. Diagrama de actividades — CUS-023: Evaluar quórum y ejecutar corte automático (T-24h).**

![Figura 19. Diagrama de actividades — CUS-023: Evaluar quórum y ejecutar corte automático (T-24h).](docs/doc-adm-02/img/CUS-023_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-023_actividades.puml](docs/doc-adm-02/plantuml/CUS-023_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-023_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-023_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 20. Diagrama de caso de uso — CUS-023: Evaluar quórum y ejecutar corte automático (T-24h).**

![Figura 20. Diagrama de caso de uso — CUS-023: Evaluar quórum y ejecutar corte automático (T-24h).](docs/doc-adm-02/img/CUS-023_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-023_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-023_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-023_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-023_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-019" name="cus-019"></a>

#### CUS-019 — Consultar bitácoras de mentoría por tutor

**Participación:** Directa para consulta, visado y observación · Tutor previsto.

**Alcance contrastado:** La bandeja administrativa está identificada y dispone de escenarios de prueba de filtro, visado y observación. El acceso por Tutor sigue pendiente.

**Pantallas y controles:** «Administración» > «Auditoría de Bitácoras». Filtros «Todas las Bitácoras», «Pendientes de Visado», «Horas Visadas y Acreditadas» y «Observadas para Corrección». Identificador, mentor, horas y estado. «Ver Detalle Pedagógico», «Aprobar y Visar Horas», «Observar Bitácora», motivo y «Confirmar Observación».

**Reglas de negocio:** RN-12 y RN-14. El mentor aporta su registro pedagógico y el Administrador revisa su conformidad. Las horas visadas pasan al cómputo de acreditación. Una observación requiere motivo y queda diferenciada de un visado.

**Explicación oral:** «Reviso temas y observaciones de una sesión. Si la bitácora es conforme, viso sus horas. Si requiere corrección, registro el motivo».

**Prueba relacionada:** CUS22-F01, fila 128, sirve como escenario relacionado de revisión pedagógica. Su mención al Comité difiere de la bandeja administrativa visible.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-019** (CUS-019) |
| **Nombre** | Consultar bitácoras de mentoría por tutor |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-018, RF-026; RN-12, RN-14 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Tutor académico (actor previsto); Administrador institucional (función existente) |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite revisar el contenido y estado de las bitácoras. Actualmente la interfaz administrativa ofrece consulta, visado y observación; la función específica de tutor requiere definición. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Sesión administrativa vigente para la función existente; bitácoras registradas. Para tutor, permisos y alcance por definir. |
| **Postcondiciones** | Se consultan las bitácoras; si el administrador visa u observa, se actualiza el estado según la operación. El acceso de tutor no está acreditado. |

**Estado de evidencia:** Implementación parcial: auditoría por Administrador; tutor no identificado.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Consulta administrativa (disponible)** |  |
| **1.** El administrador selecciona «Administración» > «Auditoría de Bitácoras». |  |
|  | **2.** Abre «Bandeja de Auditoría de Bitácoras y Visado Institucional de Horas». La explicación indica que solo el visado administrativo acredita horas para certificación. Presenta filtros por estado y, mientras consulta, «Cargando bitácoras pedagógicas...». El acceso acreditado es administrativo (E002). |
| **3.** El Administrador cambia el conjunto visible con «Todas las Bitácoras», «Pendientes de Visado», «Horas Visadas y Acreditadas» u «Observadas para Corrección». |  |
|  | **4.** La tabla muestra «Código / Sesión», «Mentor Titular», «Horas», «Estado» y «Acciones». La fila identifica la sesión, el correo del mentor y las horas declaradas con un decimal. El distintivo muestra «Horas Acreditadas», «Observada» o «Pendiente de Visado». «Ver Detalle Pedagógico» abre la ficha. «Aprobar y Visar Horas» solo aparece cuando la fila aún no está visada; «Observar Bitácora» abre la revisión. Para bandeja vacía, A001; para error, E001. |
| **5.** El Administrador pulsa «Ver Detalle Pedagógico» en la fila que quiere examinar. |  |
|  | **6.** Abre «Detalle de Bitácora Pedagógica». Muestra «Mentor», lista de «Temas Cubiertos», «Nivel de Dificultad Percibido», «Observaciones Docentes» y el valor identificado como «Firma Criptográfica SHA-256». El cierre de la ventana devuelve a la lista filtrada (A003). |
| **Fase 2: Revisión y visado administrativo (relacionado)** |  |
| **7.** Al volver a la fila, el Administrador pulsa «Aprobar y Visar Horas» si el contenido es conforme. Si necesita dejar un reparo, selecciona «Observar Bitácora» (A002). |  |
|  | **8.** Mientras se tramita el cambio, deshabilita las acciones de visado y observación. Al aceptar el visado, reemplaza el estado por «Horas Acreditadas» y retira el botón «Aprobar y Visar Horas» de esa fila. Si falla, muestra el aviso en la bandeja y conserva el estado previo (E001). |
| **9.** Consulta el resultado mediante el filtro correspondiente. |  |
|  | **10.** «Horas Visadas y Acreditadas» permite comprobar la aprobación. Si se registra un reparo, «Observadas para Corrección» reúne la fila con el distintivo «Observada». El conteo de horas provisionales y visadas se consulta en «Mis constancias» con el perfil Mentor. |
| **Fase 3: Consulta por tutor (propuesta)** |  |
| **11.** Un tutor autorizado consulta las bitácoras de sus estudiantes o sesiones asignadas. |  |
|  | **12.** La propuesta limita la consulta del Tutor a las sesiones o estudiantes asignados. Su alcance previsto es la lectura del detalle pedagógico. La bandeja y las operaciones de visado aquí descritas corresponden al Administrador. |

**Referencia visual:** [bandeja de bitácoras tras un visado de prueba](docs/qa/evidencias/16_admin_visado_bitacora.png).

##### 7.3. Flujos alternativos

###### A001: Sin bitácoras

* **Paso origen:** 4.
* **Condición de activación:** Filtro sin resultados.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** El Administrador aplica uno de los filtros de estado disponibles en la bandeja. |  |
|  | **A001-2.** Conserva los cuatro filtros y muestra «No se registraron bitácoras bajo el filtro seleccionado». Las acciones por fila aparecen solo si el filtro devuelve registros. |
| **A001-3.** Consulta otro conjunto. |  |

**Desenlace:** La bandeja queda abierta y permite cambiar el filtro, paso 3.

###### A002: Observar bitácora

* **Paso origen:** 6 o 8.
* **Condición de activación:** Administrador detecta discrepancia.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Desde la fila que requiere revisión, el Administrador pulsa «Observar Bitácora». |  |
|  | **A002-2.** Abre «Observar Bitácora Pedagógica» con un área de texto para el motivo, contador de caracteres, «Cancelar» y «Confirmar Observación». El botón de confirmación se habilita a partir de 15 caracteres útiles; los espacios de los extremos no cuentan (E003). |
| **A002-3.** Escribe el reparo técnico y pulsa «Confirmar Observación». Antes del envío puede salir con «Cancelar» o Escape. |  |
|  | **A002-4.** Durante el envío bloquea la confirmación. Si el reparo se registra, cierra la ventana y actualiza la fila a «Observada». Si falla, conserva la ventana y muestra el error en la bandeja (E001). |

**Desenlace:** Vuelve a la bandeja. El filtro «Observadas para Corrección» permite localizar el resultado. Si se cierra antes de enviar, conserva el estado.

###### A003: Consulta sin visado

* **Paso origen:** 6.
* **Condición de activación:** Solo requiere lectura.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Abre y cierra el detalle. |  |
|  | **A003-2.** Al cerrar «Detalle de Bitácora Pedagógica», vuelve a mostrar la bandeja con el filtro vigente, la fila y sus horas intactas. |
| **A003-3.** Retorna a tabla. |  |

**Desenlace:** Cierra el detalle y vuelve a la lista filtrada, paso 4, con las horas y el estado intactos.

##### 7.4. Flujos de excepción

###### E001: Fallo de consulta o visado

* **Paso origen:** 4, 8 o A002.
* **Condición de activación:** Servicio no disponible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** Si falla la consulta, muestra el aviso en la bandeja. Si falla el visado o la observación, muestra el error sin acreditar horas ni aplicar el nuevo estado. Las acciones vuelven a estar disponibles al terminar. |
| **E001-2.** Revisa estado y reintenta si corresponde. |  |

**Desenlace:** Conserva el contexto en la bandeja y muestra el error. Se puede repetir la consulta o la operación disponible sin darla por confirmada.

###### E002: Acceso o alcance no permitido

* **Paso origen:** 2 u 11.
* **Condición de activación:** Rol no autorizado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Una cuenta sin rol administrativo no tiene habilitada la bandeja de Administración. El acceso del Tutor permanece previsto y requeriría delimitar las sesiones consultables. |
| **E002-2.** Solicita autorización institucional. |  |

**Desenlace:** Termina el acceso fuera de alcance. La consulta de Tutor sigue prevista.

###### E003: Observación sin motivo

* **Paso origen:** A002, al intentar confirmar.
* **Condición de activación:** El motivo está vacío o contiene menos de 15 caracteres útiles.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** El contador indica los caracteres útiles del motivo. Con menos de 15, «Confirmar Observación» permanece inactivo y «Cancelar» permite abandonar la ventana. |
| **E003-2.** Completa el motivo. |  |

**Desenlace:** Con menos de 15 caracteres útiles, «Confirmar Observación» queda inactivo. Se puede completar el motivo o cancelar la ventana.

##### 7.5. Diagrama de flujo de actividades

**Figura 33. Diagrama de actividades — CUS-019: Consultar bitácoras de mentoría por tutor.**

![Figura 33. Diagrama de actividades — CUS-019: Consultar bitácoras de mentoría por tutor.](docs/doc-adm-02/img/CUS-019_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-019_actividades.puml](docs/doc-adm-02/plantuml/CUS-019_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-019_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-019_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 34. Diagrama de caso de uso — CUS-019: Consultar bitácoras de mentoría por tutor.**

![Figura 34. Diagrama de caso de uso — CUS-019: Consultar bitácoras de mentoría por tutor.](docs/doc-adm-02/img/CUS-019_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-019_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-019_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-019_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-019_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-014" name="cus-014"></a>

#### CUS-014 — Emitir constancia de horas de mentoría

**Participación:** Compartida · Administrador visa, Mentor emite en su pantalla.

**Alcance contrastado:** El flujo de constancia y un permiso de emisión administrativa para otro mentor están identificados. La navegación administrativa no ofrece un botón de emisión. La validez institucional de un PDF en modo DEMO queda pendiente.

**Pantallas y controles:** Administrador: «Auditoría de Bitácoras» > «Aprobar y Visar Horas». Mentor: «Mis constancias», periodo, horas acreditadas y provisionales, «Emitir Constancia Oficial», «Descargar Constancia en PDF» y «Verificar QR».

**Reglas de negocio:** RN-14. Se computan horas visadas, con umbral de referencia de 20 horas en el periodo. La elegibilidad y la existencia de una constancia previa se comprueban al emitir. El folio permite verificación en el sistema.

**Explicación oral:** «Mi papel en esta demostración termina con el visado. El mentor entra a su propia pantalla para consultar el avance y, si corresponde, emitir y descargar».

**Prueba relacionada:** CUS09-U02 y CUS13-F01, filas 63 y 85. La parametrización del umbral y emisión administrativa que describe F01 no están acreditadas como pantalla.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-014** (CUS-014) |
| **Nombre** | Emitir constancia de horas de mentoría |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-022, RF-023; RN-14 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Estudiante Mentor; Administrador institucional (visado previo) |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite consultar horas acreditadas, comprobar el umbral de certificación, emitir una constancia digital y descargarla o verificarla por folio. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Mentor autenticado; horas declaradas en bitácoras y visadas por Dirección; umbral de referencia de 20 h acreditadas en el periodo. |
| **Postcondiciones** | Constancia emitida con folio, horas acreditadas y código de verificación; documento PDF disponible si se genera correctamente. |

**Estado de evidencia:** Implementación identificada; constancia DEMO y validación real pendiente.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Consulta de horas** |  |
| **1.** El Mentor selecciona «Mis constancias». El visado que hace el Administrador en CUS-019 alimenta el resumen de horas. |  |
|  | **2.** Mientras consulta, informa que está calculando el cómputo de horas. Luego muestra «Acreditación y Constancias Oficiales de Mentoría» y la tarjeta «Avance hacia el Umbral de Acreditación (Regla RN-14)». La tarjeta presenta horas visadas frente al umbral, porcentaje, barra de avance y desglose de acreditadas y provisionales. Ante fallo de consulta, E001. |
| **3.** El Mentor compara «Horas Acreditadas (Visadas por Dirección)» con «Horas en Revisión Provisional». Revisa si le faltan horas para emitir o si ya tiene constancia guardada. |  |
|  | **4.** Indica «ELEGIBLE PARA CERTIFICACIÓN» o «FALTAN … HORAS VISADAS». Solo las acreditadas cuentan para el umbral de referencia de 20 horas (A001/A003). «Emitir Constancia Oficial» se habilita si es elegible y no hay constancia mostrada. Si la constancia del periodo ya está en el resumen, se muestran directamente sus acciones (A002). |
| **Fase 2: Emisión** |  |
| **5.** Si el periodo del resumen admite una emisión y es elegible, pulsa «Emitir Constancia Oficial». |  |
|  | **6.** Reemplaza el texto del botón por «Generando PDF Oficial y QR...» y evita otro envío mientras procesa. Comprueba identidad, periodo y horas visadas. Si no cumple, E002. Si detecta una emisión previa para el periodo, A002. |
| **7.** Espera la respuesta. |  |
|  | **8.** Presenta «CONSTANCIA EMITIDA», estado documental, folio, horas acreditadas y periodo lectivo. Ofrece «Descargar Constancia en PDF» y «Verificar QR». Si se emitió en modo de demostración, muestra «DEMO - FINES ACADÉMICOS» como marca de agua. Intenta descargar el PDF y conserva la acción manual. Ante fallo de emisión, E003. |
| **Fase 3: Descarga y autenticidad** |  |
| **9.** Pulsa «Descargar Constancia en PDF». |  |
|  | **10.** Muestra «Descargando...» y deshabilita esa acción durante la descarga. Si la obtiene, entrega el PDF y presenta el aviso de descarga en la misma vista. Si no logra descargarlo, E003. |
| **11.** Pulsa «Verificar QR». |  |
|  | **12.** Abre «Verificación de Autenticidad Institucional» y consulta el folio de la constancia mostrada, sin pedir que el usuario lo vuelva a escribir. Si lo reconoce, muestra «Folio», «Mentor Titular», «Horas Acreditadas», «Período Lectivo», «Estado Documental» y «Firma SHA-256». Si la consulta falla, E003. «Cerrar» vuelve a la constancia. |
| **13.** Cierra la ventana de verificación. |  |
|  | **14.** Retorna a la constancia sin modificar las horas ni emitir otro documento. |

##### 7.3. Flujos alternativos

###### A001: Horas insuficientes

* **Paso origen:** 4.
* **Condición de activación:** Menos del umbral de horas visadas.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Consulta las horas faltantes. |  |
|  | **A001-2.** Muestra «FALTAN … HORAS VISADAS» y el «Aviso Pedagógico RN-14». «Emitir Constancia Oficial» permanece inactivo hasta cumplir el umbral. El aviso recuerda el plazo de registro de bitácoras para su revisión. |
| **A001-3.** Regresa a Mis sesiones o consulta más adelante. |  |

**Desenlace:** Permanece en el resumen sin opción de emitir hasta acreditar las horas faltantes.

###### A002: Constancia ya emitida

* **Paso origen:** 6.
* **Condición de activación:** Existe documento para el periodo.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Consulta la constancia mostrada. |  |
|  | **A002-2.** Si el resumen trae una constancia del periodo, muestra «CONSTANCIA EMITIDA» con su folio y las opciones de descarga y verificación, en lugar del botón de emisión. Si se detecta una duplicidad al emitir, informa el rechazo. |
| **A002-3.** Descarga o verifica. |  |

**Desenlace:** Finaliza el intento de nueva emisión para el mismo periodo. Descarga o consulta si la constancia está accesible.

###### A003: Revisar horas pendientes

* **Paso origen:** 3 o 4.
* **Condición de activación:** Existen bitácoras sin visado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Consulta el desglose de horas. |  |
|  | **A003-2.** El desglose mantiene dos valores y la barra solo utiliza horas visadas. Las horas provisionales se consultan allí; su revisión administrativa se realiza en la bandeja de CUS-019. |
| **A003-3.** Consulta con Dirección según CUS-019. |  |

**Desenlace:** Vuelve al resumen, paso 4. Las horas provisionales no se suman al umbral.

##### 7.4. Flujos de excepción

###### E001: Resumen no disponible

* **Paso origen:** 2.
* **Condición de activación:** Error al consultar horas.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** En «Mis constancias» muestra «Aviso de Validación» con el error de consulta. Sin un resumen válido, la acción de emisión permanece inactiva. |
| **E001-2.** Reintenta la consulta. |  |

**Desenlace:** Muestra el error de resumen. El mentor puede volver a abrir «Mis constancias».

###### E002: No elegible o no autorizado

* **Paso origen:** 6.
* **Condición de activación:** Horas insuficientes, periodo o identidad incompatible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Si la validación de identidad, periodo u horas no se supera, muestra el aviso y no acredita una nueva constancia. El botón vuelve a quedar disponible únicamente si los datos visibles todavía indican elegibilidad. |
| **E002-2.** Regulariza las horas o sesión. |  |

**Desenlace:** No acredita la emisión. Vuelve al resumen, paso 4, y revisa identidad, periodo o horas según el mensaje.

###### E003: Fallo de emisión/descarga/verificación

* **Paso origen:** 8, 10 o 12.
* **Condición de activación:** Servicio o archivo no disponible, folio no reconocido.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Si falla la emisión, muestra «Aviso de Validación» sin presentar un folio nuevo. Si falla la descarga, conserva la constancia y muestra el error. Si se rechaza la consulta del folio, cierra la ventana de verificación y muestra el motivo en la pantalla de constancias. |
| **E003-2.** Si la constancia sigue visible, repite «Descargar Constancia en PDF» o «Verificar QR» según el caso. Antes de repetir una emisión, comprueba si ya existe un folio. |  |

**Desenlace:** Si falla la emisión, vuelve al resumen. Si falla la descarga o la consulta de folio, conserva la constancia y permite repetir esa misma operación.

##### 7.5. Diagrama de flujo de actividades

**Figura 29. Diagrama de actividades — CUS-014: Emitir constancia de horas de mentoría.**

![Figura 29. Diagrama de actividades — CUS-014: Emitir constancia de horas de mentoría.](docs/doc-adm-02/img/CUS-014_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-014_actividades.puml](docs/doc-adm-02/plantuml/CUS-014_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-014_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-014_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 30. Diagrama de caso de uso — CUS-014: Emitir constancia de horas de mentoría.**

![Figura 30. Diagrama de caso de uso — CUS-014: Emitir constancia de horas de mentoría.](docs/doc-adm-02/img/CUS-014_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-014_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-014_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-014_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-014_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-017" name="cus-017"></a>

#### CUS-017 — Configurar ambientes físicos y virtuales

**Participación:** Directa en importación · Mentor usa disponibilidad al publicar.

**Alcance contrastado:** Importación y consulta de franjas identificadas, con escenarios de prueba de carga autorizada y rechazo. La gestión administrativa de proveedores virtuales queda pendiente.

**Pantallas y controles:** «Administración» > «Cronograma de Aulas (RF10)». Selector o arrastre de archivo, «Procesar Cronograma con Parser», resumen y filtros «Todas las Aulas» y «Todos los Días». Tabla con aula, día, horas y referencia de origen cuando existe.

**Reglas de negocio:** RN-06 y RN-07. La disponibilidad depende de la franja y la ocupación. El catálogo documenta PDF, XLS y XLSX, hasta 15 MB. La revalidación se realiza cuando el mentor programa su sesión.

**Explicación oral:** «Cargo el cronograma oficial de prueba y compruebo las franjas por aula y día. Esas franjas sirven para planificar las mentorías presenciales».

**Prueba relacionada:** CUS11-F01, fila 75. En el Excel, CUS11 identifica cronogramas, mientras que CUS-011 del catálogo vigente identifica reportes.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-017** (CUS-017) |
| **Nombre** | Configurar ambientes físicos y virtuales |
| **Tipo** | Obligatorio |
| **Requisito ID (RF)** | RF-009, RF-010; RN-06, RN-07 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional; Estudiante Mentor (selección de infraestructura en CUS-006) |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite actualizar el banco de disponibilidad física a partir de cronogramas oficiales y consultar las franjas libres para programar mentorías; la asignación virtual se realiza en CUS-006. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Sesión administrativa; archivo oficial de horarios compatible, con franjas y recintos identificables. |
| **Postcondiciones** | Cronograma procesado y franjas disponibles actualizadas si la importación termina correctamente; reservas vigentes preservadas según resultado del servicio. |

**Estado de evidencia:** Implementación parcial: importación y consulta de cronogramas; configuración virtual pendiente.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Acceso a cronogramas** |  |
| **1.** El administrador abre «Administración» > «Cronograma de Aulas (RF10)». |  |
|  | **2.** Abre «Procesamiento de Cronogramas Institucionales (Parser de Horarios)». Presenta el área «Cargar Archivo Oficial de Distribución Horaria», los indicadores de franjas y recintos y «Disponibilidad de Aulas y Laboratorios Extraídos». Inicia la consulta de franjas vigentes. «Procesar Cronograma con Parser» queda inactivo hasta seleccionar un archivo. Para fallo de consulta, E003; sin permiso de importación, E004. |
| **Fase 2: Carga de archivo** |  |
| **3.** El Administrador arrastra un único archivo oficial al área de carga o pulsa el área para abrir el selector y elegirlo. |  |
|  | **4.** Presenta el nombre y el tamaño del archivo seleccionado. El recuadro indica Excel (.xlsx, .xls), PDF (.pdf) y un máximo anunciado de 15 MB. Aparece «Cancelar» para retirar la selección (A001). Elegir el archivo aún no cambia las franjas. |
| **5.** Revisa archivo y pulsa «Procesar Cronograma con Parser». |  |
|  | **6.** El botón pasa a «Procesando Cronograma con Parser...» y no admite otro envío mientras trabaja. Comprueba el formato y tamaño (E001), lee el cronograma y obtiene las franjas. Si el archivo no puede procesarse, E002. |
| **Fase 3: Consulta del resultado** |  |
| **7.** Espera la confirmación. |  |
|  | **8.** Muestra «¡Cronograma oficial procesado exitosamente por el Parser de Horarios!», el nombre del archivo y el total de franjas identificadas. Retira la selección, deshabilita de nuevo el botón de procesamiento y refresca los contadores «Bloques / Franjas Libres Detectadas» y «Recintos Físicos Únicos (Aulas / Labs)», junto con la tabla. |
| **9.** Consulta la tabla de franjas libres. |  |
|  | **10.** «Disponibilidad de Aulas y Laboratorios Extraídos» muestra «Recinto / Aula», «Día», «Franja Horaria», «Estado» y «Trazabilidad». La franja presenta inicio y fin. La última columna indica fila de Excel, página de PDF o «Catálogo Oficial». El icono de actualización vuelve a consultar las franjas; mientras carga, muestra «Consultando disponibilidad de infraestructura física...» (E003). |
| **11.** El Administrador escribe un recinto o día en «Buscar aula o día...», o restringe por aula o día en los selectores disponibles. «Todas las Aulas» y «Todos los Días» eliminan la restricción de cada selector. |  |
|  | **12.** El texto y los selectores se aplican a la tabla visible. Si no hay coincidencias, muestra «No se encontraron ambientes disponibles bajo los criterios de filtrado seleccionados» (A002). Los filtros dejan intacto el cronograma importado. |
| **Fase 4: Asignación posterior** |  |
| **13.** El Mentor entra en «Publicar mentoría» (CUS-006) y selecciona la modalidad y el horario. |  |
|  | **14.** Para modalidad presencial, «Aula / Laboratorio» presenta los recintos disponibles para la fecha y toda la duración; la disponibilidad se vuelve a validar al publicar. Para modalidad virtual aparece el campo de enlace (A003). Estas opciones corresponden al formulario del Mentor. |

##### 7.3. Flujos alternativos

###### A001: Cancelar archivo

* **Paso origen:** 4 o 5, antes de enviar.
* **Condición de activación:** Antes de procesar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Pulsa «Cancelar». |  |
|  | **A001-2.** Retira nombre y tamaño, vuelve a mostrar la invitación a arrastrar o explorar archivos e inhabilita «Procesar Cronograma con Parser». La tabla conserva las franjas vigentes. |
| **A001-3.** Selecciona otro documento si corresponde. |  |

**Desenlace:** Quita la selección y vuelve al paso 3. La consulta de franjas sigue disponible.

###### A002: Filtrar franjas

* **Paso origen:** 11 o 12.
* **Condición de activación:** Consulta de disponibilidad.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Busca por recinto o día o ajusta filtros. |  |
|  | **A002-2.** Aplica el texto y los selectores a la tabla. Si no hay coincidencias, muestra el aviso de ausencia de ambientes con esos criterios. Para recuperar resultados, se puede borrar el texto o volver a «Todas las Aulas» y «Todos los Días». |
| **A002-3.** Retira filtros o actualiza. |  |

**Desenlace:** Mantiene los filtros y la tabla en la misma pantalla. Se pueden limpiar los criterios o consultar de nuevo.

###### A003: Consultar infraestructura virtual

* **Paso origen:** 13 o 14.
* **Condición de activación:** Publicación en modalidad virtual.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Selecciona Virtual en CUS-006. |  |
|  | **A003-2.** En «Aprovisionamiento Virtual» muestra el campo «Enlace de teleconferencia virtual». El Mentor puede introducir un enlace propio o generar uno desde el formulario. La operación no acredita disponibilidad de una reunión ni configuración institucional del proveedor. |
| **A003-3.** Continúa el caso de publicación. |  |

**Desenlace:** El Mentor sigue en «Publicar mentoría» con la modalidad virtual. La administración de proveedores queda pendiente.

##### 7.4. Flujos de excepción

###### E001: Archivo no admitido

* **Paso origen:** 6, al validar el archivo seleccionado.
* **Condición de activación:** El archivo seleccionado tiene formato no admitido o supera el límite anunciado de 15 MB.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** Al procesar el archivo seleccionado, muestra el rechazo de formato o tamaño en el área de carga. Mantiene disponible el selector para reemplazarlo y no muestra el resumen de éxito. |
| **E001-2.** Selecciona un archivo compatible. |  |

**Desenlace:** Muestra el rechazo de formato o tamaño. Se vuelve al paso 3 con un archivo compatible.

###### E002: Procesamiento fallido

* **Paso origen:** 6.
* **Condición de activación:** Documento inválido, estructura no reconocida o fallo del servicio.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Si el documento no se puede leer o procesar, muestra la alerta devuelta y vuelve a habilitar el botón si el archivo sigue seleccionado. No confirma nuevas franjas. |
| **E002-2.** Corrige documento y verifica cronograma vigente antes de reintentar. |  |

**Desenlace:** Mantiene la pantalla sin confirmación exitosa. El administrador puede reemplazar el archivo o reintentar el paso 5.

###### E003: Consulta fallida

* **Paso origen:** 2 o 10.
* **Condición de activación:** No se pueden recuperar franjas.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Muestra el error de consulta de franjas, por ejemplo «No se pudo consultar el cronograma vigente.». El icono de actualización vuelve a solicitar los datos cuando termina el intento. |
| **E003-2.** Actualiza o reintenta cuando se restablezca. |  |

**Desenlace:** La consulta termina con error. Se puede reabrir la pestaña o volver a solicitar las franjas.

###### E004: Sin autorización

* **Paso origen:** 2 o 6.
* **Condición de activación:** Acceso no administrativo.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E004-1.** La vista de Administración requiere el perfil autorizado. Si se intenta importar sin ese permiso, el sistema rechaza la operación y no muestra la confirmación de procesamiento. |
| **E004-2.** Inicia sesión como administrador. |  |

**Desenlace:** Termina el intento de acceso o importación. Se vuelve al paso 1 con sesión administrativa.

##### 7.5. Diagrama de flujo de actividades

**Figura 43. Diagrama de actividades — CUS-017: Configurar ambientes físicos y virtuales.**

![Figura 43. Diagrama de actividades — CUS-017: Configurar ambientes físicos y virtuales.](docs/doc-adm-02/img/CUS-017_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-017_actividades.puml](docs/doc-adm-02/plantuml/CUS-017_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-017_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-017_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 44. Diagrama de caso de uso — CUS-017: Configurar ambientes físicos y virtuales.**

![Figura 44. Diagrama de caso de uso — CUS-017: Configurar ambientes físicos y virtuales.](docs/doc-adm-02/img/CUS-017_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-017_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-017_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-017_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-017_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-020" name="cus-020"></a>

#### CUS-020 — Gestionar catálogo curricular y asignaturas

**Participación:** Directa en mantenimiento · consulta compartida y pública.

**Alcance contrastado:** Se identifican operaciones administrativas de alta, edición y desactivación de asignaturas y temas. La vista pública «Cursos» permite consultar.

**Pantallas y controles:** «Administración» > «Catálogo Curricular (RF05)». Buscador, ciclo, «Nueva Asignatura Crítica», código, nombre, ciclo, créditos, ponderación y prioridad. «Nuevo Tema», título, unidad y descripción. Opciones para editar o desactivar.

**Reglas de negocio:** RF-005 y relación con RN-11. El tema pertenece a una asignatura. El mantenimiento exige rol administrador. El filtro visible I–IV y el formulario de ciclo 1–10 ofrecen alcances distintos.

**Explicación oral:** «Mantengo el temario oficial ordenado por asignatura y unidad. Desde Cursos se consulta el contenido y desde Administración se controla su mantenimiento».

**Prueba relacionada:** CUS21-F01, fila 123. El rótulo funcional de mantenimiento coincide y el identificador difiere.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-020** (CUS-020) |
| **Nombre** | Gestionar catálogo curricular y asignaturas |
| **Tipo** | Obligatorio |
| **Requisito ID (RF)** | RF-005; relacionado con RF-006, RF-007, RF-008 y RN-11 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional; visitantes, mentores y mentoreados (consulta pública relacionada) |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite gestionar asignaturas y temas del catálogo curricular para que los procesos de perfil, demanda, oferta y recomendación utilicen contenidos institucionales. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Para modificaciones, sesión administrativa y consentimiento; catálogo disponible. La consulta de Cursos puede ser pública. |
| **Postcondiciones** | Asignaturas y temas registrados, editados o desactivados según la operación exitosa; la consulta no modifica datos. |

**Estado de evidencia:** Implementación identificada; revisión estática.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Acceso y consulta** |  |
| **1.** El administrador abre «Administración» > «Catálogo Curricular (RF05)». |  |
|  | **2.** Abre «Gestión y Mantenimiento del Catálogo Curricular Oficial (RF05 / CUS21)». El rótulo CUS21 pertenece a la numeración anterior. Presenta «Buscar por curso, código o tema silábico», «Ciclo Formativo», «Actualizar» y «Solo Materias Filtro Críticas de Deserción (EPIS-UPT)». A la izquierda aparece «Asignaturas del Plan Curricular» con contador; al seleccionar un registro, a la derecha se abre «Temario Silábico Oficial». El mantenimiento exige privilegios (E002). |
| **3.** El Administrador escribe en el buscador, elige «Todos los Ciclos (I - IV)» o uno de los cuatro ciclos, o cambia la casilla de materias críticas, marcada inicialmente. Selecciona una asignatura de la lista resultante. |  |
|  | **4.** Muestra las coincidencias por nombre o código y puede buscar temas en los detalles ya consultados. Cada asignatura presenta nombre, código, ciclo y, cuando corresponde, el distintivo «Filtro Crítica». El detalle muestra ciclo, créditos, ponderación y temas identificados por unidad, con título y descripción cuando existe. Para consulta sin cambio o filtros sin coincidencias, A001. |
| **Fase 2: Registrar asignatura** |  |
| **5.** Pulsa «Nueva Asignatura Crítica». |  |
|  | **6.** Abre «Registrar Asignatura Crítica (RF05)». Solicita «Código de Asignatura» (2 a 20 caracteres), nombre oficial (3 a 150), ciclo y créditos de 1 a 10, y factor de ponderación de 1,0 a 2,0, con incremento de 0,1 en el campo. La casilla «Materia Filtro Crítica» marca prioridad. Ofrece «Registrar Asignatura», «Cancelar» y cierre por × (A004). |
| **7.** El Administrador completa los datos requeridos, revisa si corresponde marcar la asignatura como crítica y pulsa «Registrar Asignatura». |  |
|  | **8.** Mientras guarda, cambia el botón a «Guardando...» y lo deshabilita. Valida los valores y registra el código en mayúsculas. Si acepta, cierra la ventana, muestra la confirmación con el nombre de la asignatura y vuelve a consultar el listado. Para datos o código duplicado, E001; permiso o fallo, E002/E003. |
| **9.** Busca la asignatura registrada y la selecciona. Si no aparece por los criterios activos, revisa el texto, ciclo o condición de prioridad. |  |
|  | **10.** Al seleccionar la asignatura, abre su detalle con nombre, código, ciclo, créditos y unidades disponibles. Si no tiene temas aún, muestra «No hay temas silábicos registrados para este curso». |
| **Fase 3: Registrar tema silábico** |  |
| **11.** Pulsa «Nuevo Tema». |  |
|  | **12.** Abre «Incorporar Tema al Sílabo (RF05)». El «Título del Concepto o Tema Silábico» admite de 3 a 150 caracteres y la «Unidad Silábica Oficial» va de 1 a 10. La «Descripción Analítica del Contenido (Sílabo)» es opcional. Ofrece «Incorporar Tema», «Cancelar» y cierre por × (A004). |
| **13.** El Administrador escribe el título, indica la unidad, agrega una descripción si corresponde y pulsa «Incorporar Tema». |  |
|  | **14.** Muestra «Guardando...» mientras verifica los datos y deshabilita el envío. Al aceptar, cierra la ventana, confirma la incorporación con el nombre del tema y recarga el detalle de la asignatura. Si los datos o la operación fallan, E001, E002 o E003. |
| **Fase 4: Verificación del catálogo** |  |
| **15.** Revisa la información registrada. |  |
|  | **16.** Muestra el tema en su ficha y actualiza el contador de temas del temario. Los botones «Editar Asignatura» y «Editar Tema» abren los datos vigentes (A002). «Desactivar Asignatura» y «Desactivar Tema» solicitan confirmación indicando qué registro se afectará (A003). |

**Referencia visual:** [captura histórica de la consulta curricular](docs/sprints/sprint-02/05-evidencias/capturas/02_curriculum_advanced_search.png). Conserva rótulos de la versión anterior. Para la ruta actual se sigue la narrativa.

##### 7.3. Flujos alternativos

###### A001: Buscar o consultar sin modificación

* **Paso origen:** 3 o 4.
* **Condición de activación:** Catálogo abierto.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Escribe un término, cambia ciclo o pulsa «Actualizar». |  |
|  | **A001-2.** Aplica los filtros o recarga el listado. Si queda vacío, muestra «No se encontraron materias con el criterio especificado» y «Restablecer Filtros», que limpia texto, ciclo y prioridad. Si una asignatura no tiene temas, el aviso aparece en su temario. |
| **A001-3.** Selecciona otra asignatura o cierra. |  |

**Desenlace:** Permanece en la consulta. Ajusta búsqueda o ciclo en el paso 3. Si consulta desde «Cursos», conserva acceso de lectura.

###### A002: Editar asignatura o tema

* **Paso origen:** 10 o 16.
* **Condición de activación:** El Administrador selecciona una asignatura o tema ya registrado y elige editar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Pulsa «Editar Asignatura» en la tarjeta que desea modificar o «Editar Tema» junto al tema correspondiente. |  |
|  | **A002-2.** Abre «Editar Asignatura Curricular» o «Editar Tema Silábico». Precarga los valores actuales en los mismos campos del registro y presenta «Guardar Cambios», «Cancelar» y ×. |
| **A002-3.** Corrige los valores y pulsa «Guardar Cambios», o cierra el formulario para continuar sin modificación (A004). |  |
|  | **A002-4.** Muestra «Guardando...» y deshabilita el envío. Si acepta, cierra la ventana, informa qué registro se actualizó y recarga el listado o el temario. Si falla, deja el formulario abierto (E001/E003/E004). |

**Desenlace:** Si se guarda, vuelve al listado o al temario actualizado. Si falla, puede corregir los datos en la ventana.

###### A003: Desactivar registro

* **Paso origen:** 16.
* **Condición de activación:** Asignatura o tema seleccionado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A003-1.** Pulsa «Desactivar Asignatura» o «Desactivar Tema» junto al registro que desea retirar. |  |
|  | **A003-2.** El navegador muestra una confirmación. Identifica la asignatura por código y nombre, o el tema por su título, y pide confirmar la desactivación del catálogo o sílabo oficial. |
| **A003-3.** Confirma para continuar o cancela para volver a la consulta. |  |
|  | **A003-4.** Si confirma y la operación se acepta, muestra el aviso de desactivación y actualiza el listado o el temario. Si cancela, conserva el registro. Si se rechaza, E002/E004. |

**Desenlace:** Vuelve a la lista o al temario. El registro deja de aparecer como activo solo cuando se confirma la operación y el sistema la acepta.

###### A004: Cancelar edición

* **Paso origen:** 6 o 12, antes del envío, o A002.
* **Condición de activación:** Formulario abierto antes del envío.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A004-1.** Pulsa «Cancelar». |  |
|  | **A004-2.** Cierra el formulario y devuelve a la asignatura o al temario que estaba en revisión. El cierre por × o Escape también descarta la edición sin enviarla. |
| **A004-3.** Retorna al catálogo. |  |

**Desenlace:** Cierra el formulario y vuelve a la asignatura o al temario sin registrar la edición.

##### 7.4. Flujos de excepción

###### E001: Datos inválidos o duplicados

* **Paso origen:** 8, 14 o A002.
* **Condición de activación:** No cumplen requisitos del registro.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** Los campos obligatorios y rangos del formulario se comprueban al enviar. Si se rechaza el código por duplicado u otro dato inválido, aparece el aviso y el formulario permanece abierto para corregir. |
| **E001-2.** Corrige código, nombre, ciclo, unidad u otro campo afectado. |  |

**Desenlace:** Mantiene el formulario en edición y señala el problema. Se puede corregir y repetir el envío.

###### E002: Acceso sin privilegios

* **Paso origen:** 2, 8, 14, A002 o A003.
* **Condición de activación:** Usuario de consulta intenta modificar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Una sesión sin permiso puede usar la consulta pública de «Cursos». Los controles de alta, edición y desactivación requieren privilegios. Una modificación no autorizada se rechaza sin mostrar éxito. |
| **E002-2.** Consulta como visitante o inicia sesión autorizada. |  |

**Desenlace:** Se deniega la escritura. El usuario puede continuar en la consulta pública de «Cursos».

###### E003: Fallo de consulta o guardado

* **Paso origen:** 2, 8, 14 o A002.
* **Condición de activación:** Catálogo no disponible o persistencia fallida.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Si falla la consulta, presenta el aviso en la vista de catálogo, desde donde puede usarse «Actualizar». Si falla un guardado, muestra el error y deja el formulario abierto. |
| **E003-2.** Actualiza y verifica datos antes de reintentar. |  |

**Desenlace:** Para consulta puede usar «Actualizar». Para guardado conserva el formulario si sigue abierto y verifica el resultado antes de repetir.

###### E004: Registro no modificable

* **Paso origen:** A002 o A003.
* **Condición de activación:** Inexistente o restricción de relaciones.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E004-1.** Si el registro ya no existe o la operación se rechaza, muestra el motivo disponible y no confirma la edición o desactivación. Se puede actualizar el listado antes de repetir. |
| **E004-2.** Revisa registro vigente y relaciones. |  |

**Desenlace:** Se comunica el rechazo y se retorna al listado con el estado devuelto por el sistema.

##### 7.5. Diagrama de flujo de actividades

**Figura 45. Diagrama de actividades — CUS-020: Gestionar catálogo curricular y asignaturas.**

![Figura 45. Diagrama de actividades — CUS-020: Gestionar catálogo curricular y asignaturas.](docs/doc-adm-02/img/CUS-020_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-020_actividades.puml](docs/doc-adm-02/plantuml/CUS-020_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-020_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-020_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 46. Diagrama de caso de uso — CUS-020: Gestionar catálogo curricular y asignaturas.**

![Figura 46. Diagrama de caso de uso — CUS-020: Gestionar catálogo curricular y asignaturas.](docs/doc-adm-02/img/CUS-020_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-020_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-020_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-020_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-020_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-009" name="cus-009"></a>

#### CUS-009 — Consultar analítica institucional de mentorías

**Participación:** Directa · consulta de monitoreo disponible.

**Alcance contrastado:** El monitoreo de quórum da una vista operativa. El tablero de participación, retención, demanda y calidad integral permanece especificado.

**Pantallas y controles:** «Administración» > «Monitoreo de Quórum». Tarjetas con estado y conteos, más «Actualizar». Los filtros de periodo e indicadores agregados del flujo propuesto carecen de pantalla acreditada.

**Reglas de negocio:** RF-025. La consulta conserva intactos los registros de sesión. El dato operativo de ratificación no mide por sí solo retención ni impacto académico.

**Explicación oral:** «Puedo supervisar el quórum de las sesiones. Los indicadores institucionales agregados pertenecen al alcance pendiente».

**Prueba relacionada:** CUS14-F01, fila 90, describe un tablero institucional objetivo. El monitoreo disponible cubre parte del caso vigente.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-009** (CUS-009) |
| **Nombre** | Consultar analítica institucional de mentorías |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-025; relacionado con RF-015, RF-026, RN-09 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional |
| **Interacción** | Interacción web institucional; comportamiento descrito conforme a la evidencia identificada. |
| **Descripción** | Permite supervisar información operativa de mentorías y propone consolidar indicadores institucionales de participación, retención y calidad. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Sesión administrativa vigente; datos de sesiones y reservas disponibles. Para analítica integral, métricas y periodo definidos. |
| **Postcondiciones** | Se presentan indicadores consultados; no se modifican sesiones por consultar. Indicadores integrales quedan sujetos a implementación. |

**Estado de evidencia:** Implementación parcial: monitoreo de quórum; analítica integral pendiente.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Acceso al monitoreo existente** |  |
| **1.** Selecciona «Administración» y «Monitoreo de Quórum». |  |
|  | **2.** Abre «Supervisión de Quórum y Sesiones EPIS». La explicación indica que el mínimo se calcula sobre el aforo y se contrasta con las reservas ratificadas. «Actualizar» vuelve a solicitar las sesiones y queda inactivo mientras carga. Si el perfil carece de acceso, E002. |
| **3.** Espera la consulta de sesiones. |  |
|  | **4.** Muestra «Cargando sesiones y estados de quórum...» y luego las tarjetas. Cada una identifica asignatura, código, modalidad, tema, mentor, horario y lugar. Si no aparecen ofertas activas, A001. Si se muestra un error, E001. |
| **5.** Compara los indicadores entre sesiones. |  |
|  | **6.** Cada tarjeta muestra el estado y la línea con inscritos, ratificados y mínimo sobre el aforo, incluido su porcentaje. «Quórum viable» es un indicador del conteo; «Confirmada» es el estado de la sesión. Se pueden comparar tarjetas en la misma vista (A002). |
| **7.** Presiona «Actualizar». |  |
|  | **8.** Mientras consulta de nuevo, oculta las tarjetas y muestra el aviso de carga. Al terminar, vuelve a presentar los datos disponibles y habilita «Actualizar». La consulta no cambia sesiones, reservas ni la configuración del corte. |
| **Fase 2: Analítica consolidada (propuesta)** |  |
| **9.** Selecciona periodo e indicadores institucionales de interés. |  |
|  | **10.** En el alcance previsto, la consulta agregaría oferta, demanda, participación y calidad para el periodo. Cada indicador requeriría unidad, fuente, periodo y definición. Sin ellos, E003. El monitoreo operativo disponible corresponde a las tarjetas de quórum. |
| **11.** Revisa resultados y solicita el reporte cuando corresponda. |  |
|  | **12.** Deberá presentar valores contextualizados por periodo, sin confundir simulación algorítmica con datos operativos reales; exportación corresponde a CUS-011. |

##### 7.3. Flujos alternativos

###### A001: Sin sesiones

* **Paso origen:** 4 u 8.
* **Condición de activación:** No hay ofertas disponibles.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **A001-1.** Muestra «No se registraron ofertas de mentoría activas en la plataforma.» en el espacio de las tarjetas. El botón «Actualizar» sigue disponible después de la carga. |
| **A001-2.** El Administrador permanece en la misma vista y puede pulsar «Actualizar» más tarde. |  |

**Desenlace:** La vista queda abierta con el aviso de ausencia de ofertas activas. Puede volver a pulsar «Actualizar».

###### A002: Consulta específica

* **Paso origen:** 4 o 6.
* **Condición de activación:** El Administrador quiere revisar los datos de una tarjeta de sesión en particular.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Localiza la tarjeta por asignatura y código de sesión. |  |
|  | **A002-2.** La tarjeta muestra modalidad, tema, mentor y horario junto al estado y la línea de inscritos, ratificados y mínimo. La consulta específica se realiza leyendo la tarjeta; no abre otra ventana. |
| **A002-3.** Compara con otras sesiones. |  |

**Desenlace:** Lee una tarjeta de sesión en el mismo panel, sin abrir detalle adicional. Puede comparar otra tarjeta.

##### 7.4. Flujos de excepción

###### E001: Fallo de consulta

* **Paso origen:** 4 u 8.
* **Condición de activación:** No se obtienen indicadores.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** Muestra el aviso de fallo, por ejemplo «Error al cargar ofertas», y habilita «Actualizar» cuando termina. Sin una respuesta válida, la ausencia de tarjetas no debe interpretarse como cero sesiones. |
| **E001-2.** Actualiza y revisa la conexión. |  |

**Desenlace:** Muestra el aviso de consulta. Puede volver al paso 7 con «Actualizar».

###### E002: Acceso no autorizado

* **Paso origen:** 2.
* **Condición de activación:** Sesión sin privilegios.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** El perfil sin privilegios no tiene acceso al monitor de «Administración». El intento no habilita las tarjetas ni permite consultar sus indicadores. |
| **E002-2.** Inicia sesión como administrador. |  |

**Desenlace:** No abre el monitoreo con el perfil activo. Termina el intento de consulta.

###### E003: Indicador no definido

* **Paso origen:** 10, en la fase propuesta.
* **Condición de activación:** Métrica o periodo sin datos suficientes (propuesta).

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** En la propuesta, una métrica sin definición o cobertura suficiente se señalaría como no disponible para ese periodo. La consulta operativa del quórum sigue siendo independiente. |
| **E003-2.** Ajusta el periodo o solicita definición. |  |

**Desenlace:** El indicador queda sin resultado publicable. Se requeriría redefinir el periodo o la métrica antes del paso 9.

##### 7.5. Diagrama de flujo de actividades

**Figura 35. Diagrama de actividades — CUS-009: Consultar analítica institucional de mentorías.**

![Figura 35. Diagrama de actividades — CUS-009: Consultar analítica institucional de mentorías.](docs/doc-adm-02/img/CUS-009_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-009_actividades.puml](docs/doc-adm-02/plantuml/CUS-009_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-009_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-009_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 36. Diagrama de caso de uso — CUS-009: Consultar analítica institucional de mentorías.**

![Figura 36. Diagrama de caso de uso — CUS-009: Consultar analítica institucional de mentorías.](docs/doc-adm-02/img/CUS-009_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-009_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-009_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-009_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-009_caso_de_uso.puml).

Fuente: Elaboración propia.

---

### Casos previstos para explicación documental

<a id="cus-021" name="cus-021"></a>

#### CUS-021 — Evaluar postulaciones a mentor por comité

**Participación:** Prevista · Comité y Administrador.

**Alcance contrastado:** Propuesta. La preferencia de mentor y la promoción del CUS-010 son operaciones relacionadas, de alcance distinto.

**Pantallas y controles:** El flujo prevé revisión de expediente y decisión. La bandeja, el expediente de evaluación y los controles del Comité siguen pendientes.

**Reglas de negocio:** RN-03. La propuesta exige acreditar mérito y registrar una decisión. El ciclo VII o superior de la promoción actual no acredita por sí mismo nota, votación ni resolución.

**Explicación oral:** «La operación actual es la promoción administrativa. La evaluación formal por Comité requiere su propio flujo y evidencia de mérito».

**Prueba relacionada:** CUS10-F01, fila 69, menciona Comité. Es un escenario esperado, no evidencia de la existencia de esa interfaz.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-021** (CUS-021) |
| **Nombre** | Evaluar postulaciones a mentor por comité |
| **Tipo** | Obligatorio según proceso propuesto |
| **Requisito ID (RF)** | RF-003; RN-03 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Comité evaluador (actor previsto); Administrador institucional |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone que la evaluación de las postulaciones compruebe el mérito académico antes de habilitar al estudiante como mentor. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: comité autorizado, postulación registrada, información académica verificable y criterios institucionales aprobados. |
| **Postcondiciones** | Propuesta: decisión motivada y trazable; si se aprueba, habilitación mediante CUS-010 por actor autorizado. |

**Estado de evidencia:** Pendiente: sin flujo de comité identificado.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Recepción de la postulación (propuesto)** |  |
| **1.** El evaluador accede a la bandeja de postulaciones pendientes. |  |
|  | **2.** La bandeja propuesta debería distinguir las postulaciones pendientes con identidad, fecha, ciclo y asignaturas declaradas. En el sistema actual se identifica «Gestión de Roles», que cubre la promoción, no esta evaluación. |
| **3.** Selecciona una postulación. |  |
|  | **4.** La revisión propuesta reuniría el ciclo declarado, las asignaturas a enseñar y la evidencia pertinente. El Comité consultaría el expediente antes de registrar su decisión; el alcance actual de «Gestión de Roles» no incluye ese expediente evaluador. |
| **Fase 2: Evaluación (propuesto)** |  |
| **5.** Comprueba el ciclo VII a X y el mérito en las asignaturas a enseñar. |  |
|  | **6.** Deberá permitir registrar el resultado de cada criterio, incluyendo la nota mínima de 14 indicada en RN-03. Si falta evidencia, A001. |
| **7.** Registra la decisión y justificación. |  |
|  | **8.** La propuesta debería conservar criterio, evidencia y motivo de decisión. Si el evaluador carece de atribución, E001. Si el expediente ya se resolvió o está incompleto, E002. |
| **Fase 3: Resolución (propuesto)** |  |
| **9.** Confirma la evaluación aprobatoria. |  |
|  | **10.** La propuesta debería registrar la resolución, la fecha y el evaluador. Tras una aprobación, el Administrador otorgaría el rol por CUS-010; la decisión del comité no lo asignaría automáticamente. Si falla el registro, E003. |
| **11.** Consulta el resultado. |  |
|  | **12.** La propuesta permitiría comprobar si la evaluación queda aprobada, rechazada o pendiente de subsanación. La aprobación solo habilitaría la intervención administrativa de CUS-010. |

##### 7.3. Flujos alternativos

###### A001: Solicitar subsanación

* **Paso origen:** 6.
* **Condición de activación:** Evidencia insuficiente.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Registra qué información requiere aclaración. |  |
|  | **A001-2.** La evaluación propuesta quedaría pendiente con el criterio sin acreditar y la información requerida. La subsanación no concedería el rol Mentor. |
| **A001-3.** Retoma cuando exista evidencia. |  |

**Desenlace:** La evaluación queda pendiente. Retomaría el paso 3 con evidencia nueva.

###### A002: Rechazar postulación

* **Paso origen:** 8.
* **Condición de activación:** Incumplimiento de mérito.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Registra motivo y confirma rechazo. |  |
|  | **A002-2.** La resolución propuesta conservaría el criterio incumplido y su motivo. La asignación de CUS-010 no se iniciaría por ese expediente. |
| **A002-3.** Finaliza la evaluación. |  |

**Desenlace:** Cerraría la evaluación con rechazo motivado. No se ejecuta CUS-010 por esa postulación.

##### 7.4. Flujos de excepción

###### E001: Evaluador sin autorización

* **Paso origen:** 1 u 8.
* **Condición de activación:** No dispone de atribuciones.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta limitaría la revisión y la decisión a quienes tengan atribuciones sobre el expediente. El intento no cambiaría su estado. |
| **E001-2.** Solicita acceso por canal institucional. |  |

**Desenlace:** Terminaría el intento sin acceso o decisión. El evaluador debe acreditar autorización antes de volver.

###### E002: Expediente o decisión inválida

* **Paso origen:** 4 u 8.
* **Condición de activación:** Información incompleta o evaluación ya resuelta.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Un expediente incompleto seguiría pendiente; si ya tiene resolución, se consultaría la existente antes de tramitar otra. |
| **E002-2.** Revisa información o consulta estado actualizado. |  |

**Desenlace:** Se revisaría el expediente en el paso 3, o se consultaría su resolución previa si ya está cerrado.

###### E003: Fallo de registro

* **Paso origen:** 10.
* **Condición de activación:** No se puede conservar resolución.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Si no queda registrada la resolución, la propuesta no la mostraría como confirmada ni iniciaría la asignación del rol. |
| **E003-2.** Comprueba el estado antes de repetir. |  |

**Desenlace:** El evaluador comprobaría el estado en el paso 11. Solo repetiría si la evaluación sigue abierta.

##### 7.5. Diagrama de flujo de actividades

**Figura 11. Diagrama de actividades — CUS-021: Evaluar postulaciones a mentor por comité.**

![Figura 11. Diagrama de actividades — CUS-021: Evaluar postulaciones a mentor por comité.](docs/doc-adm-02/img/CUS-021_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-021_actividades.puml](docs/doc-adm-02/plantuml/CUS-021_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-021_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-021_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 12. Diagrama de caso de uso — CUS-021: Evaluar postulaciones a mentor por comité.**

![Figura 12. Diagrama de caso de uso — CUS-021: Evaluar postulaciones a mentor por comité.](docs/doc-adm-02/img/CUS-021_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-021_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-021_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-021_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-021_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-018" name="cus-018"></a>

#### CUS-018 — Gestionar justificación de inasistencia a sesión

**Participación:** Prevista · Estudiante y responsable académico, eventualmente Administrador.

**Alcance contrastado:** Propuesta. El responsable definitivo, los plazos y el efecto de la resolución quedan por formalizar.

**Pantallas y controles:** La narrativa prevé registrar evidencia y resolver la solicitud. El trámite, su bandeja y sus botones están pendientes de implementación.

**Reglas de negocio:** RF-014 y RF-017 se citan por relación. La justificación propuesta ocurre después de una inasistencia; el desistimiento CUS-024 ocurre antes del corte y tiene reglas propias.

**Explicación oral:** «El trámite propuesto revisaría una ausencia ya registrada. Hoy puedo explicar la diferencia con un desistimiento previo».

**Prueba relacionada:** Sin prueba funcional directa identificada. CUS18 del Excel corresponde a cambios en una oferta por imprevisto y CUS22-F01 trata revisión de bitácoras.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-018** (CUS-018) |
| **Nombre** | Gestionar justificación de inasistencia a sesión |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-014, RF-017 (relación funcional); requisito específico por formalizar |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Estudiante Mentoreado; Administrador o responsable académico (actor previsto) |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone gestionar una justificación de ausencia posterior a una sesión, diferenciándola de la cancelación voluntaria antes del corte. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: reserva con estado INASISTENCIA, solicitante titular, plazo y responsable institucional definidos. |
| **Postcondiciones** | Propuesta: justificación registrada y resolución trazable; efecto académico conforme a política aprobada. |

**Estado de evidencia:** Pendiente: no se identificó trámite específico.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Identificación de inasistencia (parcialmente disponible)** |  |
| **1.** El mentoreado abre «Mis reservas» y consulta el histórico. |  |
|  | **2.** «Mis reservas» muestra el distintivo «Inasistencia Registrada» cuando procede. El registro de justificación de los pasos siguientes es una propuesta y no tiene control visible acreditado. |
| **Fase 2: Registro de justificación (propuesto)** |  |
| **3.** Selecciona la reserva ausente y solicita registrar una justificación. |  |
|  | **4.** El trámite previsto vincularía la sesión, el registro de inasistencia y el motivo declarado. El plazo y la evidencia admisible quedan por definir. En «Mis reservas» se acredita la consulta del estado, no el envío de la justificación. |
| **5.** Describe la circunstancia y envía. |  |
|  | **6.** La propuesta debería comprobar que la reserva pertenece al solicitante, que la inasistencia admite trámite y que contiene motivo sin duplicidad (E001/E002). El envío no cambiaría por sí solo la asistencia. |
| **Fase 3: Revisión institucional (propuesto)** |  |
| **7.** El responsable autorizado consulta la justificación y analiza el motivo. |  |
|  | **8.** Deberá mostrar antecedentes y permitir una decisión motivada (A001/A002). |
| **9.** Registra la decisión. |  |
|  | **10.** La propuesta debería guardar resultado, fecha y responsable antes de informar la resolución. Solo se aplicarían efectos definidos por la política institucional. Si no se guarda, E003. |
| **11.** El solicitante consulta su resultado. |  |
|  | **12.** La resolución propuesta indicaría el estado del trámite y los efectos que determine el reglamento. La justificación y la asistencia efectiva seguirían siendo conceptos distintos. |

##### 7.3. Flujos alternativos

###### A001: Solicitar información adicional

* **Paso origen:** 8.
* **Condición de activación:** Motivo insuficiente.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** El responsable solicita aclaración. |  |
|  | **A001-2.** La solicitud prevista quedaría pendiente de información adicional. El registro de asistencia conservaría su estado mientras se completa el trámite. |
| **A001-3.** El estudiante subsana si la política lo permite. |  |

**Desenlace:** La solicitud seguiría pendiente de información. La revisión se retomaría en el paso 7.

###### A002: Rechazar justificación

* **Paso origen:** 8.
* **Condición de activación:** No cumple los criterios.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** El responsable registra el motivo. |  |
|  | **A002-2.** El rechazo motivado quedaría asociado a la solicitud. Solo el reglamento aprobado definiría un efecto sobre el registro académico. |
| **A002-3.** Finaliza el trámite. |  |

**Desenlace:** Quedaría registrada una resolución motivada. El estudiante podría consultarla en el paso 11.

##### 7.4. Flujos de excepción

###### E001: Reserva no elegible

* **Paso origen:** 4 o 6.
* **Condición de activación:** No es inasistencia propia o está fuera de plazo definido.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta impediría justificar una reserva ajena, inelegible o fuera del plazo que se apruebe. La consulta de «Mis reservas» seguiría disponible. |
| **E001-2.** Consulta estado o canal institucional. |  |

**Desenlace:** Terminaría el intento de registro para esa reserva. El estudiante vuelve a «Mis reservas».

###### E002: Justificación incompleta o duplicada

* **Paso origen:** 6.
* **Condición de activación:** Falta motivo o existe trámite incompatible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** La solicitud prevista exigiría un motivo y evitaría un segundo trámite incompatible. Si ya existe uno, se consultaría su estado. |
| **E002-2.** Revisa los datos. |  |

**Desenlace:** Se podría corregir el motivo en el paso 5 o consultar la solicitud previa si hay duplicidad.

###### E003: Fallo de registro

* **Paso origen:** 6 o 10.
* **Condición de activación:** No se puede conservar solicitud o resolución.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** El envío o la decisión quedarían sin confirmar si no se conservan. Se debería verificar el estado antes de repetir la operación. |
| **E003-2.** Verifica estado antes de reintentar. |  |

**Desenlace:** El actor comprobaría el estado antes de repetir desde el paso 5 o 9.

##### 7.5. Diagrama de flujo de actividades

**Figura 31. Diagrama de actividades — CUS-018: Gestionar justificación de inasistencia a sesión.**

![Figura 31. Diagrama de actividades — CUS-018: Gestionar justificación de inasistencia a sesión.](docs/doc-adm-02/img/CUS-018_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-018_actividades.puml](docs/doc-adm-02/plantuml/CUS-018_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-018_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-018_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 32. Diagrama de caso de uso — CUS-018: Gestionar justificación de inasistencia a sesión.**

![Figura 32. Diagrama de caso de uso — CUS-018: Gestionar justificación de inasistencia a sesión.](docs/doc-adm-02/img/CUS-018_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-018_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-018_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-018_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-018_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-011" name="cus-011"></a>

#### CUS-011 — Exportar reportes ejecutivos consolidados

**Participación:** Directa prevista.

**Alcance contrastado:** Propuesta. Quedan por definir formato, métricas y permisos de exportación.

**Pantallas y controles:** La propuesta prevé filtros de periodo y formato y una descarga consolidada. La pantalla de exportación sigue pendiente.

**Reglas de negocio:** RF-025 y RF-026. El reporte debe indicar periodo, alcance, fecha y métricas trazables. La generación conserva los datos operativos.

**Explicación oral:** «El reporte ejecutivo sería una salida agregada para Dirección. La carga de horarios y la descarga de constancias son operaciones distintas».

**Prueba relacionada:** CUS14-F01 aporta contexto de indicadores. CUS11-F01 del Excel corresponde a cronogramas, no a exportación ejecutiva.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-011** (CUS-011) |
| **Nombre** | Exportar reportes ejecutivos consolidados |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-025; relacionado con RF-026 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone generar un archivo de reporte institucional consolidado a partir de indicadores y filtros aprobados. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: actor autorizado, datos de analítica disponibles, periodo y formato definidos. |
| **Postcondiciones** | Propuesta: reporte descargable con fecha, periodo, alcance y métricas verificables; no altera datos operativos. |

**Estado de evidencia:** Pendiente: no se identificó exportación ejecutiva.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Preparación del reporte (propuesto)** |  |
| **1.** El administrador accede a la analítica institucional y selecciona un periodo. |  |
|  | **2.** La propuesta debería ofrecer periodo, alcance e indicadores autorizados. En el sistema actual se identifica «Monitoreo de Quórum», sin exportación ejecutiva acreditada. Si el usuario no tiene permiso, E001. |
| **3.** Selecciona las métricas que requiere consolidar. |  |
|  | **4.** La preparación propuesta permitiría contrastar qué sesiones entran en el periodo, qué indicadores se incluirían y en qué unidades se expresan. Esta información forma parte del diseño del reporte. |
| **Fase 2: Generación (propuesto)** |  |
| **5.** Elige el formato de salida que haya sido aprobado y solicita la generación. |  |
|  | **6.** La propuesta debería verificar autorización, datos del periodo y formato aprobado (E001/E003), limitar los datos personales y omitir la generación si el periodo no tiene información (A002). |
| **7.** Revisa la vista previa. |  |
|  | **8.** La vista previa propuesta debería mostrar alcance, periodo, unidades y totales. Permitiría ajustar filtros antes de confirmar (A001). |
| **9.** Confirma la descarga. |  |
|  | **10.** La generación prevista produciría un archivo con el periodo, fecha, alcance y métricas autorizadas. La opción de descarga quedaría disponible solo cuando la generación termine correctamente (E002). |
| **11.** Verifica el reporte. |  |
|  | **12.** Deberá conservar los indicadores consultados y permitir una nueva generación con filtros distintos. |

##### 7.3. Flujos alternativos

###### A001: Cambiar filtros

* **Paso origen:** 4 u 8, antes de generar.
* **Condición de activación:** El Administrador necesita cambiar el periodo o los indicadores antes de generar el reporte.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Modifica periodo o indicadores. |  |
|  | **A001-2.** La propuesta recalcularía la cobertura, las unidades y los totales con los nuevos criterios antes de generar el archivo. |
| **A001-3.** Revisa y genera. |  |

**Desenlace:** Volvería al paso 1 o 3 y se recalcularía la vista previa.

###### A002: Sin información

* **Paso origen:** 4 u 8.
* **Condición de activación:** Periodo sin registros.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Selecciona otro periodo. |  |
|  | **A002-2.** Un periodo sin información suficiente quedaría identificado como tal. La propuesta permitiría ajustar el alcance sin generar un reporte vacío. |
| **A002-3.** Revisa el nuevo resultado. |  |

**Desenlace:** No se generaría un reporte. Se podría ajustar el periodo en el paso 1.

##### 7.4. Flujos de excepción

###### E001: Acceso restringido

* **Paso origen:** 2 o 6.
* **Condición de activación:** Usuario sin permiso.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta limitaría los indicadores y su exportación al ámbito autorizado. El intento no entregaría el archivo. |
| **E001-2.** Solicita acceso autorizado. |  |

**Desenlace:** Concluiría el intento sin acceso a datos o descarga.

###### E002: Fallo de generación

* **Paso origen:** 10.
* **Condición de activación:** Datos o archivo no disponible.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** El reporte no se presentaría como descargable si fallan la obtención de datos o la generación. Los registros de las sesiones quedarían intactos. |
| **E002-2.** Corrige filtros o reintenta. |  |

**Desenlace:** No confirmaría un archivo generado. Se podría volver a la validación del paso 6.

###### E003: Formato no definido

* **Paso origen:** 6.
* **Condición de activación:** Formato o conjunto de datos no aprobado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** La propuesta requeriría elegir un formato aprobado para el conjunto de datos y explicitaría su alcance antes de generar. |
| **E003-2.** Selecciona formato autorizado. |  |

**Desenlace:** Bloquearía la generación y permitiría seleccionar un formato aprobado en el paso 5.

##### 7.5. Diagrama de flujo de actividades

**Figura 37. Diagrama de actividades — CUS-011: Exportar reportes ejecutivos consolidados.**

![Figura 37. Diagrama de actividades — CUS-011: Exportar reportes ejecutivos consolidados.](docs/doc-adm-02/img/CUS-011_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-011_actividades.puml](docs/doc-adm-02/plantuml/CUS-011_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-011_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-011_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 38. Diagrama de caso de uso — CUS-011: Exportar reportes ejecutivos consolidados.**

![Figura 38. Diagrama de caso de uso — CUS-011: Exportar reportes ejecutivos consolidados.](docs/doc-adm-02/img/CUS-011_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-011_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-011_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-011_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-011_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-015" name="cus-015"></a>

#### CUS-015 — Configurar parámetros del algoritmo de recomendación

**Participación:** Directa prevista.

**Alcance contrastado:** Propuesta. El recomendador y la prioridad curricular existen, mientras la configuración administrativa de pesos o umbrales sigue pendiente.

**Pantallas y controles:** El diseño propone consultar parámetros, probar cambios y confirmar una configuración. Los controles administrativos de pesos, simulación y restauración no están acreditados.

**Reglas de negocio:** RF-006, RF-024 y RN-11. Rangos, versiones y efectos de los cambios deben aprobarse. El selector Top 3/4/5 es de consulta y la prioridad de una asignatura pertenece a CUS-020.

**Explicación oral:** «Puedo mantener la prioridad de una asignatura. La edición de pesos globales del recomendador es una función prevista».

**Prueba relacionada:** Sin prueba directa de edición de parámetros en el catálogo consultado. CUS15 del Excel trata el perfil y la disponibilidad horaria.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-015** (CUS-015) |
| **Nombre** | Configurar parámetros del algoritmo de recomendación |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-006, RF-024; RN-11 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone permitir al administrador consultar y ajustar criterios autorizados que intervienen en el orden de recomendaciones, sin modificar directamente la programación de mentorías. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: sesión administrativa, parámetros configurables y rangos aprobados, criterios de evaluación definidos. |
| **Postcondiciones** | Propuesta: configuración versionada, validada y aplicable a recomendaciones futuras; no afecta reservas existentes. |

**Estado de evidencia:** Pendiente: interfaz de parametrización no identificada.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Consulta de configuración (propuesto)** |  |
| **1.** Accede a la configuración de recomendaciones. |  |
|  | **2.** La propuesta debería mostrar la configuración vigente de afinidad curricular, reputación, carga y prioridad de materia. «Catálogo Curricular (RF05)» permite mantener la prioridad de una asignatura, una función distinta de editar pesos globales. |
| **3.** Revisa el alcance de cada parámetro. |  |
|  | **4.** La propuesta diferenciaría la prioridad de una asignatura, que se gestiona en el catálogo, del peso global que influiría en el orden de todas las recomendaciones. El selector del número de candidatos pertenece a la consulta del Mentoreado. |
| **Fase 2: Edición (propuesto)** |  |
| **5.** Modifica los parámetros permitidos. |  |
|  | **6.** La propuesta debería señalar qué parámetro incumple el tipo, rango o coherencia admitidos (E001) y permitir revisar la edición antes de aplicarla. |
| **7.** Solicita una comprobación previa. |  |
|  | **8.** Si se autoriza una comprobación, la propuesta compararía resultados bajo los valores vigentes y los propuestos con datos de prueba. Los nuevos valores solo entrarían en vigor tras validación y aprobación. |
| **Fase 3: Aplicación (propuesto)** |  |
| **9.** Confirma la nueva configuración. |  |
|  | **10.** La propuesta debería comprobar autorización, conservar responsable, fecha y valores anteriores, y mostrar qué configuración quedó vigente (E002/E003). |
| **11.** Consulta la configuración vigente. |  |
|  | **12.** Deberá mostrar los valores aplicados y permitir revisar cambios posteriores. |

##### 7.3. Flujos alternativos

###### A001: Cancelar edición

* **Paso origen:** 8 o 9, antes de confirmar.
* **Condición de activación:** Cambios sin confirmar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Abandona la edición. |  |
|  | **A001-2.** La edición prevista se descartaría y se volverían a consultar los valores vigentes. La recomendación continuaría con esos valores. |
| **A001-3.** Retorna a consulta. |  |

**Desenlace:** Descartaría la edición y regresaría a la consulta del paso 3.

###### A002: Restaurar valores aprobados

* **Paso origen:** 4 o 8.
* **Condición de activación:** Existe configuración previa autorizada.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Solicita restauración y confirma. |  |
|  | **A002-2.** La versión anterior solo se restauraría si está autorizada y pasa la validación prevista. La operación conservaría la referencia a los valores sustituidos. |
| **A002-3.** Consulta valores vigentes. |  |

**Desenlace:** Cargaría una versión autorizada y retomaría la validación del paso 6.

##### 7.4. Flujos de excepción

###### E001: Valores fuera de rango

* **Paso origen:** 6.
* **Condición de activación:** Parámetros inválidos.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta señalaría el parámetro fuera de rango y conservaría los valores vigentes hasta obtener una edición válida. |
| **E001-2.** Corrige valores. |  |

**Desenlace:** Conservaría los valores vigentes y permitiría corregir la edición en el paso 5.

###### E002: Permisos insuficientes

* **Paso origen:** 2 o 10.
* **Condición de activación:** Usuario no autorizado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** La consulta o la modificación se limitarían a las atribuciones autorizadas. El intento no aplicaría valores nuevos. |
| **E002-2.** Solicita acceso. |  |

**Desenlace:** Terminaría el intento de consulta o edición sin aplicar cambios.

###### E003: Fallo de aplicación

* **Paso origen:** 8 o 10.
* **Condición de activación:** No se puede validar o guardar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Una validación o aplicación fallida dejaría los valores vigentes como referencia hasta comprobar el resultado. |
| **E003-2.** Verifica estado antes de repetir. |  |

**Desenlace:** Los parámetros vigentes seguirían siendo la referencia. Se revisaría el estado antes de repetir la validación.

##### 7.5. Diagrama de flujo de actividades

**Figura 39. Diagrama de actividades — CUS-015: Configurar parámetros del algoritmo de recomendación.**

![Figura 39. Diagrama de actividades — CUS-015: Configurar parámetros del algoritmo de recomendación.](docs/doc-adm-02/img/CUS-015_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-015_actividades.puml](docs/doc-adm-02/plantuml/CUS-015_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-015_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-015_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 40. Diagrama de caso de uso — CUS-015: Configurar parámetros del algoritmo de recomendación.**

![Figura 40. Diagrama de caso de uso — CUS-015: Configurar parámetros del algoritmo de recomendación.](docs/doc-adm-02/img/CUS-015_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-015_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-015_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-015_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-015_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-016" name="cus-016"></a>

#### CUS-016 — Gestionar auditoría de eventos de seguridad

**Participación:** Directa prevista · responsable de seguridad por definir.

**Alcance contrastado:** Propuesta. Hay controles de acceso, consentimiento y roles. La bandeja transversal de eventos, su cobertura y exportación siguen pendientes.

**Pantallas y controles:** La propuesta incluye criterios de consulta y detalle de eventos. «Auditoría de Bitácoras» es una pantalla pedagógica con otro propósito.

**Reglas de negocio:** RF-002, RF-026, RN-01 y RN-02. El acceso a eventos debe limitarse a actores autorizados y la consulta debe preservar el contenido. Retención y alcance requieren definición.

**Explicación oral:** «La auditoría de seguridad buscaría trazas de acceso, consentimiento y privilegios. La bandeja que hoy puedo mostrar revisa evidencia pedagógica».

**Prueba relacionada:** CUS10-A01, fila 70, ofrece un criterio de trazabilidad para roles. No acredita una auditoría integral.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-016** (CUS-016) |
| **Nombre** | Gestionar auditoría de eventos de seguridad |
| **Tipo** | Obligatorio según alcance previsto |
| **Requisito ID (RF)** | RF-002, RF-026; RN-01, RN-02 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional; responsable de seguridad (actor previsto) |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone consultar eventos de autenticación, consentimiento y cambios de privilegios para supervisar el acceso y tratamiento de información institucional. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: responsable autorizado, registros de eventos disponibles y política de acceso, retención y privacidad definida. |
| **Postcondiciones** | Propuesta: consulta de eventos trazables sin modificar su contenido; incidentes derivados por el canal institucional. |

**Estado de evidencia:** Pendiente: bandeja integral de seguridad no identificada.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Acceso a registros (propuesto)** |  |
| **1.** El responsable autorizado selecciona la función de auditoría de seguridad. |  |
|  | **2.** La propuesta debería ofrecer filtros de periodo, tipo y resultado dentro del ámbito autorizado (E001). «Auditoría de Bitácoras» se mantiene como consulta pedagógica. |
| **3.** Selecciona un periodo y una categoría, por ejemplo acceso, consentimiento o cambio de rol. |  |
|  | **4.** La lista propuesta mostraría fecha, categoría y resultado. Si el criterio es inválido, E003; si falla la recuperación, E002; si no hay coincidencias, A002. |
| **Fase 2: Revisión (propuesto)** |  |
| **5.** Selecciona un evento para consultar su detalle. |  |
|  | **6.** La revisión prevista limitaría el detalle al contexto autorizado de acceso, consentimiento o cambio de rol. El consentimiento, cuando corresponda, se examinaría por su versión y resultado sin alterar la evidencia de origen (A001). |
| **7.** Identifica una anomalía o consulta otro conjunto. |  |
|  | **8.** Deberá permitir filtrar nuevamente y conservar la evidencia de origen; la gestión de incidentes externos deberá definirse por separado. |
| **Fase 3: Finalización (propuesto)** |  |
| **9.** Cierra la consulta. |  |
|  | **10.** Al concluir la consulta prevista, los eventos conservarían su contenido. El alcance de retención, gestión de incidentes y acceso institucional queda por definir. |

##### 7.3. Flujos alternativos

###### A001: Consulta de consentimiento

* **Paso origen:** 3 o 5.
* **Condición de activación:** Evento relacionado con aceptación o rechazo.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Selecciona el evento de consentimiento. |  |
|  | **A001-2.** La revisión prevista de consentimiento consultaría versión y resultado dentro del ámbito autorizado, conservando el registro. |
| **A001-3.** Retorna al listado. |  |

**Desenlace:** La vista mostraría el contexto de consentimiento autorizado y permitiría retomar filtros en el paso 3.

###### A002: Sin resultados

* **Paso origen:** 4.
* **Condición de activación:** Filtro sin eventos.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Cambia filtros. |  |
|  | **A002-2.** Se distinguiría una consulta sin coincidencias de la ausencia comprobada de incidentes. La propuesta permitiría ajustar periodo o categoría. |
| **A002-3.** Consulta otro periodo. |  |

**Desenlace:** Mostraría una lista vacía. Se podría ajustar filtros en el paso 3 o cerrar en el paso 9.

##### 7.4. Flujos de excepción

###### E001: Acceso no autorizado

* **Paso origen:** 2 o 6.
* **Condición de activación:** Rol o ámbito insuficiente.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta restringiría eventos y detalle al ámbito autorizado del actor. No se mostrarían registros fuera de ese alcance. |
| **E001-2.** Solicita permisos institucionales. |  |

**Desenlace:** Restringiría el acceso a la consulta o al detalle. Puede volver a una consulta dentro de su alcance.

###### E002: Registros no disponibles

* **Paso origen:** 4 o 6.
* **Condición de activación:** Fallo o información incompleta.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** Un fallo de recuperación se distinguiría de una consulta vacía. Se requeriría verificar disponibilidad o cobertura antes de volver a consultar. |
| **E002-2.** Reintenta o deriva al responsable. |  |

**Desenlace:** Se informaría de la falta de registros y se podría volver al paso 3 cuando estén disponibles.

###### E003: Filtro inválido

* **Paso origen:** 4.
* **Condición de activación:** Periodo o criterio inválido.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** La propuesta señalaría el periodo o criterio inválido antes de buscar y conservaría los criterios editables. |
| **E003-2.** Ajusta filtros. |  |

**Desenlace:** Se conservarían los criterios editables para corregirlos en el paso 3.

##### 7.5. Diagrama de flujo de actividades

**Figura 41. Diagrama de actividades — CUS-016: Gestionar auditoría de eventos de seguridad.**

![Figura 41. Diagrama de actividades — CUS-016: Gestionar auditoría de eventos de seguridad.](docs/doc-adm-02/img/CUS-016_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-016_actividades.puml](docs/doc-adm-02/plantuml/CUS-016_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-016_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-016_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 42. Diagrama de caso de uso — CUS-016: Gestionar auditoría de eventos de seguridad.**

![Figura 42. Diagrama de caso de uso — CUS-016: Gestionar auditoría de eventos de seguridad.](docs/doc-adm-02/img/CUS-016_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-016_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-016_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-016_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-016_caso_de_uso.puml).

Fuente: Elaboración propia.

---

<a id="cus-022" name="cus-022"></a>

#### CUS-022 — Configurar parámetros de corte y penalización

**Participación:** Directa prevista.

**Alcance contrastado:** Propuesta. Hay reglas de corte y quórum aplicadas en el flujo operativo, sin editor de parámetros o sanciones identificado en el panel.

**Pantallas y controles:** La propuesta prevé consultar valores, revisar el impacto de un cambio y confirmarlo. «Monitoreo de Quórum» muestra los valores operativos y permite actualizar su lectura.

**Reglas de negocio:** RN-08, RN-09 y RN-10. T−24 h y 50 % son referencias de operación, no permisos de edición. Las sanciones y la aplicación de cambios a reservas existentes requieren política aprobada.

**Explicación oral:** «El panel muestra el umbral aplicado. Configurarlo o definir penalizaciones pertenece al alcance pendiente».

**Prueba relacionada:** CUS23-U03, fila 133, cubre el cálculo programado por tema. CUS22-F01 del Excel trata auditoría pedagógica.

##### 7.1. Ficha descriptiva

| Atributo | Detalle |
|---|---|
| **Id Caso de Uso** | **UC-022** (CUS-022) |
| **Nombre** | Configurar parámetros de corte y penalización |
| **Tipo** | Opcional |
| **Requisito ID (RF)** | RF-013, RF-014, RF-015, RF-024; RN-08, RN-09, RN-10 |
| **Versión** | 2.3 (DOC-H02 — consolidación) |
| **Autor** | Antayhua Mamani, Renzo Antonio / Medina Quispe, Joan Cristian |
| **Actores** | Administrador institucional |
| **Interacción** | Interacción web institucional; flujo propuesto pendiente de implementación. |
| **Descripción** | Propone que el administrador consulte y gestione los parámetros institucionales que rigen corte, quórum y consecuencias académicas, preservando la coherencia de reservas ya registradas. |
| **Referencias** | SWEBOK v3.0, ISO/IEC/IEEE 29148:2018, SRS y reglas de negocio EPIS-UPT. |
| **Precondiciones** | Propuesta: actor autorizado, reglamento aprobado y parámetros/efectos formalmente definidos. |
| **Postcondiciones** | Propuesta: configuración registrada y vigente para el ámbito definido; no modifica retroactivamente estados sin política explícita. |

**Estado de evidencia:** Pendiente: edición administrativa no identificada.

##### 7.2. Flujo normal de eventos

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **Fase 1: Consulta de parámetros (propuesto)** |  |
| **1.** El administrador accede a la configuración de corte y penalización. |  |
|  | **2.** La propuesta debería mostrar los parámetros vigentes y su significado. «Monitoreo de Quórum» muestra el mínimo y porcentaje por sesión, sin un editor de corte o penalizaciones. |
| **3.** Revisa las condiciones de ratificación, desistimiento y quórum. |  |
|  | **4.** Deberá distinguir restricciones obligatorias de los valores realmente editables. No existe interfaz de configuración acreditada. |
| **Fase 2: Edición y validación (propuesto)** |  |
| **5.** Selecciona los parámetros autorizados que necesita ajustar. |  |
|  | **6.** La propuesta debería validar valores, rangos y compatibilidad con ratificación, desistimiento y quórum (E001). Para penalizaciones se requiere una política institucional aprobada. |
| **7.** Revisa el alcance temporal del cambio. |  |
|  | **8.** La propuesta debería indicar la fecha de vigencia y las sesiones a las que se aplicaría el cambio. Los efectos sobre reservas ya registradas dependerían de una política institucional aprobada. |
| **9.** Confirma la actualización. |  |
|  | **10.** La propuesta debería verificar el permiso y registrar los nuevos valores, quién los aplicó y su fecha de vigencia (E002/E003). Consultar el panel no ejecuta el corte. |
| **11.** Consulta el resultado. |  |
|  | **12.** La consulta propuesta mostraría qué valores quedaron vigentes. La comprobación de su aplicación operativa correspondería al corte de CUS-023. |

##### 7.3. Flujos alternativos

###### A001: Cancelar modificación

* **Paso origen:** 8 o 9, antes de confirmar.
* **Condición de activación:** Antes de confirmar.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A001-1.** Abandona los cambios. |  |
|  | **A001-2.** La propuesta descartaría los valores en edición. Las reglas vigentes seguirían aplicándose a las sesiones con el alcance ya aprobado. |
| **A001-3.** Retorna al monitoreo. |  |

**Desenlace:** Descartaría los valores en edición y volvería a la consulta del paso 3.

###### A002: Consultar sin modificar

* **Paso origen:** 4.
* **Condición de activación:** Solo requiere comprobar corte y porcentaje.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
| **A002-1.** Revisa los parámetros. |  |
|  | **A002-2.** La consulta prevista mostraría valores y alcance vigentes sin ejecutarlos. El «Monitoreo de Quórum» solo muestra los indicadores de sus sesiones. |
| **A002-3.** Cierra la consulta. |  |

**Desenlace:** Concluiría la consulta en el paso 11. La configuración y las reservas quedarían intactas.

##### 7.4. Flujos de excepción

###### E001: Valores incompatibles

* **Paso origen:** 6 u 8.
* **Condición de activación:** Rango o regla institucional no permitida.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E001-1.** La propuesta señalaría la incompatibilidad con la regla institucional y permitiría revisar los valores antes de aplicarlos. |
| **E001-2.** Corrige datos. |  |

**Desenlace:** Bloquearía la aplicación. Se podrían corregir los valores en el paso 5.

###### E002: Sin permiso

* **Paso origen:** 2 o 10.
* **Condición de activación:** Actor no autorizado.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E002-1.** La propuesta impediría registrar cambios sin atribuciones. El intento dejaría intactas la configuración vigente y las reservas. |
| **E002-2.** Solicita acceso institucional. |  |

**Desenlace:** Terminaría el intento sin registrar cambios.

###### E003: Fallo al aplicar

* **Paso origen:** 10.
* **Condición de activación:** No se puede registrar la configuración.

| **Acción del Actor** | **Respuesta del Sistema** |
|---|---|
|  | **E003-1.** Si falla el registro, no se declararía vigente la modificación. Se comprobaría qué valores quedaron aplicados antes de reintentar. |
| **E003-2.** Comprueba antes de reintentar. |  |

**Desenlace:** No daría el cambio por vigente. Se comprobaría el resultado en el paso 11 antes de reintentar.

##### 7.5. Diagrama de flujo de actividades

**Figura 47. Diagrama de actividades — CUS-022: Configurar parámetros de corte y penalización.**

![Figura 47. Diagrama de actividades — CUS-022: Configurar parámetros de corte y penalización.](docs/doc-adm-02/img/CUS-022_actividades.png)

Fuente PlantUML de DOC-ADM-02: [CUS-022_actividades.puml](docs/doc-adm-02/plantuml/CUS-022_actividades.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-022_actividades.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-022_actividades.puml).

Fuente: Elaboración propia.

##### 7.6. Diagrama de caso de uso

**Figura 48. Diagrama de caso de uso — CUS-022: Configurar parámetros de corte y penalización.**

![Figura 48. Diagrama de caso de uso — CUS-022: Configurar parámetros de corte y penalización.](docs/doc-adm-02/img/CUS-022_caso_de_uso.png)

Fuente PlantUML de DOC-ADM-02: [CUS-022_caso_de_uso.puml](docs/doc-adm-02/plantuml/CUS-022_caso_de_uso.puml).

Referencia original: [PNG](docs/narrativas/diagramas/img/CUS-022_caso_de_uso.png) · [PlantUML](docs/narrativas/diagramas/plantuml/CUS-022_caso_de_uso.puml).

Fuente: Elaboración propia.

---

## 3.4. Guion de demostración funcional

**Preparación.** Tener una cuenta administrativa de prueba con acceso real al método de autenticación, estudiantes de prueba con ciclos conocidos, sesiones con ratificaciones de ejemplo, una bitácora pendiente y un cronograma de prueba autorizado. Para mostrar la constancia, disponer también de una cuenta Mentor con horas visadas suficientes y un periodo sin una emisión previa. Reservar los cambios para un entorno de demostración con datos de prueba.

| Orden | Navegación y operación | Resultado que se debe mostrar |
|---|---|---|
| 1 | «Iniciar sesión» > ingresar correo institucional > «Continuar con Código OTP» > «Verificar y Acceder». Aceptar el consentimiento si se solicita. | Rol Administrador visible y acceso a «Administración». Verificar antes de la exposición el envío de OTP. Google queda como variante si está habilitado y validado. |
| 2 | «Administración» > «Gestión de Roles». Buscar una cuenta de prueba reconocida por el buscador y observar sus distintivos. Promover al usuario elegible o revocar un rol en una cuenta preparada, según el escenario. | Cambio del distintivo para el usuario de prueba. Explicar el control de ciclo y la restricción de autopromoción. El mensaje de mérito por sí solo no acredita una nota. |
| 3 | «Catálogo Curricular (RF05)». Buscar una asignatura y abrir su temario. Con datos de prueba, registrar o editar una asignatura o un tema y revisar el listado. | Temario actualizado en el panel. Para demostrar el acceso de solo lectura, abrir «Cursos» con una sesión no administrativa o como visitante. |
| 4 | «Cronograma de Aulas (RF10)». Seleccionar un archivo de prueba, pulsar «Procesar Cronograma con Parser» y consultar una franja por aula y día. | Resumen del procesamiento y tabla de franjas libres. Si el entorno no admite importación durante la exposición, mostrar las franjas ya cargadas y explicar la carga con el diagrama. |
| 5 | «Monitoreo de Quórum» > «Actualizar». Comparar una sesión viable y una con quórum insuficiente. | Inscritos, ratificados, mínimo y estado. Explicar qué ejecuta el sistema al corte y qué decisión queda para el mentor. |
| 6 | «Auditoría de Bitácoras» > «Pendientes de Visado» > «Ver Detalle Pedagógico». Visar una bitácora preparada o aplicar «Observar Bitácora» con el motivo del escenario. | Cambio de bandeja y estado. Mostrar las horas acreditadas tras el visado. Si se quiere enseñar ambas decisiones, usar registros distintos. |
| 7 | Opcional: «Cerrar Sesión», entrar en una cuenta Mentor de prueba y abrir «Mis constancias». | Separación de horas provisionales y acreditadas. Si cumple el umbral, mostrar folio, descarga y verificación. Identificar el PDF como demostración si aparece la marca DEMO. |
| 8 | Cerrar sesión y presentar las propuestas con los diagramas de la guía. | Separar las operaciones mostradas de comité, justificaciones, analítica integral, reportes y configuración futura. |

## 3.5. Preparación para la sustentación

| Pregunta probable | Respuesta breve |
|---|---|
| ¿Qué problema resuelve el perfil Administrador? | Da control institucional sobre quién puede ejercer como mentor, qué contenidos y aulas están disponibles y qué horas pueden acreditarse. |
| ¿Cómo se diferencia autenticación de autorización? | La autenticación verifica la identidad institucional. La autorización determina qué acciones habilita el rol. El consentimiento es además condición para continuar en la navegación institucional. |
| ¿Qué puede cambiar el Administrador en Gestión de Roles? | Puede conceder o revocar Mentor. La promoción exige privilegio administrativo y ciclo VII o superior. La acreditación integral de mérito, incluida la nota, queda pendiente. |
| ¿Puede un mentoreado autopromoverse o modificar el catálogo? | El control de permisos rechaza la promoción sin rol administrador y reserva el mantenimiento al Administrador. «Cursos» sigue disponible para consulta. |
| ¿Quién decide si una sesión sigue con quórum insuficiente? | El sistema calcula el quórum, el Administrador supervisa y el Mentor resuelve la contingencia en su flujo. Actualizar el tablero solo renueva la consulta. |
| ¿Cómo se calcula el mínimo? | Se aplica el porcentaje configurado al aforo y se redondea hacia arriba. Con 50 % y 10 plazas, se requieren 5 reservas ratificadas. Una reserva ratificada anticipa intención de asistir. La asistencia efectiva se registra después. |
| ¿Por qué se revisa una bitácora antes de emitir una constancia? | La bitácora aporta evidencia pedagógica. El visado acredita las horas que se suman para el umbral de 20 horas. |
| ¿El QR acredita por sí solo reconocimiento oficial? | Permite consultar en el sistema el folio y sus datos. La validez institucional de la emisión requiere evidencia adicional, especialmente para documentos con marca DEMO. |
| ¿Qué aporta el cronograma y quién lo usa? | El Administrador importa los horarios para identificar franjas físicas libres. El Mentor usa esas franjas al programar y el sistema verifica disponibilidad para el horario completo. |
| ¿Por qué separar auditoría pedagógica y auditoría de seguridad? | Una revisa bitácoras y horas. La otra seguiría eventos de acceso, consentimiento y cambios de privilegios. Sus datos, actores y permisos requieren tratamientos distintos. |
| ¿Qué evidencia respalda la exposición? | Los flujos y figuras provienen del catálogo vigente. Las pruebas documentan situaciones y controles concretos. La entrega de correo real, el corte periódico y otros puntos externos requieren evidencia del entorno utilizado. |
| ¿Por qué el mismo código puede tener otro nombre en el SAD o el Excel? | Conservan numeraciones de líneas base anteriores. En la exposición se usa el código del catálogo vigente y se vinculan las pruebas por su propósito. |

## 3.6. Observaciones

| Tema | Diferencia y estado | Criterio para la exposición |
|---|---|---|
| Numeración y módulos | El apartado 6.2.3 del SRS v4.0 incorpora cinco agrupaciones provisionales y el SAD §5 conserva el catálogo de ocho módulos. El SAD usa CUS-018 para constancia, CUS-022 para visado y CUS-008 para espacios. La guía usa CUS-014, CUS-019 y CUS-017 para esos flujos. | Mantener el identificador del catálogo vigente y mencionar la equivalencia cuando se cite material anterior. |
| Catálogo de pruebas | El Excel CUS11-F01 prueba cronogramas, CUS21-F01 mantenimiento curricular y CUS22-F01 revisión de bitácoras por Comité. Coinciden parcialmente con los actuales CUS-017, CUS-020 y CUS-019. | Citar el código exacto del Excel y el CUS vigente por separado. Un escenario de aceptación describe lo que se debe probar. |
| Acceso y rol · CUS-001 | La entrega real de OTP y Google dependen del entorno. Durante la selección inicial del destino de navegación se identificó una regla basada en el prefijo del correo. Las operaciones administrativas contrastadas comprueban el rol institucional. | Verificar el inicio con una cuenta administrativa de prueba. La vista del panel por sí sola no demuestra privilegios. |
| Roles y Comité · CUS-010 / CUS-021 | El buscador del panel comprueba el dominio de forma más limitada que el acceso, lo que afecta correos `@virtual.upt.pe`. El resultado por defecto no acredita cuenta existente. El ciclo se comprueba, mientras nota, expediente, comité, auditoría integral y propagación inmediata de cambios a sesiones abiertas quedan por acreditar. | Mostrar promoción o revocación de una cuenta adecuada de prueba. Explicar la evaluación por Comité como propuesta. |
| Permisos sin navegación propia · CUS-006 / CUS-007 | La publicación admite el rol Administrador en parte de sus controles y existe permiso administrativo para registrar una bitácora. «Publicar mentoría» y «Mis sesiones» se reservan al Mentor en la navegación. También se identificó permiso administrativo para consultar la nómina de una sesión. | Tratar estos casos como dependencias del Mentor y permisos de apoyo. El flujo administrativo visible es supervisar y visar. |
| Umbral y ejecución · CUS-023 / CUS-022 | El catálogo documenta T−24 h y 50 % de referencia. El SRS conserva ejemplos distintos para los mínimos. El umbral visible depende del aforo y porcentaje aplicados. No se acredita edición en el panel, ni ejecución periódica o notificaciones externas en el entorno de exposición. | Mostrar los datos del panel y explicar el cálculo usando la configuración que presenta. |
| Bitácoras y constancias · CUS-019 / CUS-014 | El título de CUS-019 menciona un Tutor previsto y su figura distingue la auditoría administrativa disponible. Las figuras originales de CUS-014 se centran en el Mentor. La revisión muestra el visado del Administrador como dependencia previa del CUS-019. El permiso de emitir para otro mentor no tiene acción en el panel. La impresión DEMO y la verificación por folio no acreditan una emisión institucional real. | Mostrar el visado en CUS-019 y cambiar al perfil Mentor para la descarga de CUS-014. |
| Analítica y seguridad · CUS-009 / CUS-011 / CUS-016 | Existe monitoreo de quórum. Quedan pendientes la analítica agregada, la exportación ejecutiva y la bandeja integral de eventos de seguridad, aunque las figuras describen su flujo objetivo. | Enseñar monitoreo y usar las figuras de propuestas solo para explicar el alcance. |
| Ambientes y catálogo · CUS-017 / CUS-020 / CUS-015 | Se identifica importación de horarios y consulta de aulas. La administración de proveedores virtuales y la edición de pesos globales quedan pendientes. El filtro curricular ofrece ciclos I–IV y el formulario admite 1–10. | Demostrar aulas, asignaturas y temas con datos de prueba. Exponer por separado el alcance de virtualidad, ponderación y ciclos. |
| Acceso a «Cursos» · CUS-020 | «Cursos» es público para consultar. Con un rol administrador reconocido, la misma vista también puede ofrecer mantenimiento por privilegio de la sesión. | Comparar la vista de un visitante con la de la cuenta administrativa. |
| Inasistencia · CUS-018 | El flujo y sus figuras presentan un responsable académico previsto. No se identificó el trámite ni una política implementada para justificar una ausencia posterior. | Diferenciarlo del desistimiento de reserva anterior al corte. |

### Fuentes consultadas

- [Catálogo vigente de narrativas, figuras y anexos A–B](NARRATIVAS_CASOS_DE_USO.md). De aquí se toman las fichas y la numeración. Esta guía desarrolla los flujos y enlaza tanto los diagramas revisados como los originales.
- [SRS v4.0 consolidado provisional](SRS_V4.0_CONSOLIDADO.md), apartados 5 y 6.2.3, y [SAD](SAD.md), apartados 5 y 6. Para diferencias de numeración, [matriz de homologación](docs/revision_srs/MATRIZ_HOMOLOGACION_SRS_V4.md).
- [Fuentes PlantUML de las narrativas](docs/narrativas/diagramas/plantuml) y [control de avance de figuras](docs/narrativas/CONTROL_AVANCE.md).
- [Catálogo de pruebas funcionales](docs/analisis/Catalogo_Pruebas_P2P_Mentorias_EPIS.xlsx), hoja «Catálogo de Pruebas», y [matriz de pruebas del Sprint 02](docs/sprints/sprint-02/06-pruebas/MATRIZ_PRUEBAS_CATALOGO_OFICIAL.md). Los números de fila citados corresponden al Excel.
- [Matriz de revisión del inicio de sesión H01](docs/revision_srs/CUS-001/MATRIZ_REVISION_H01.md).
