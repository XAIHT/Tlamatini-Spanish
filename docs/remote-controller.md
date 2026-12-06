<!-- Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1 -->
# Tlamatini y Remote-Controller

> Última versión publicada: **[v1.102.0-beta.1](changes/2026-12-05-v1.102.0-beta.1.md)**.

La integración en código fuente del 13 de noviembre conecta tu cuenta de Tlamatini
con **Tlachihuani-RC Server**, un servidor independiente administrado en XT como
**Remote-Controller**. Incluye conversaciones de texto vinculadas a la cuenta,
aprobaciones de ejecución, cancelación y el inicio de la aplicación instalada.
Las ediciones en inglés y español tienen el mismo comportamiento y mantienen
identidades de cuenta separadas.

El cliente RC directo utiliza una conexión local, normalmente en
`http://127.0.0.1:12481`. La **página Tlamatini-RC de xaiht.org** también transmite
instrucciones y respuestas mediante la conexión autorizada de XT con el sitio.
Así, el teléfono puede utilizar una cuenta de Tlamatini que ya está abierta sin
exponer su servidor web local a Internet. Usa versiones compatibles del sitio,
XT, Remote-Controller y Tlamatini.

La conexión con el sitio utiliza HTTPS. El servidor intermediario procesa el
contenido de las instrucciones y respuestas: esta ruta **no ofrece cifrado de
extremo a extremo ni poscuántico**. Esta integración de texto no incorpora la
captura del micrófono del teléfono ni la distribución de un cliente nativo con
confianza independiente. Las pruebas del código fuente y del modelo real son
distintas de la aceptación de un paquete instalado y un teléfono físico.

## Alcance de Ask Execs y evidencia actual

Ask Execs conserva una política selectiva, no una confirmación para todas las
herramientas. Monitor Netstat y Netstat directo son consultas exentas. También
existen excepciones deliberadas para escritorio/hardware y mensajería. La página
publicada anteriormente puede conservar la etiqueta antigua; la corrección del
texto está en el código fuente y su candidata no se desplegó. Consulta el
[registro del 23 de noviembre](changes/2026-11-23-hosted-remote-prompts.md) para
distinguir pruebas de código, producción, teléfono y comprobaciones pendientes.

## Enviar instrucciones desde el sitio en tu teléfono

Inicia sesión con la cuenta de Google autorizada por la administración del sitio.
Iniciar sesión por sí solo no otorga acceso remoto: el administrador gestiona ese
permiso en la base de datos del sitio. Cada persona autorizada registra sus propias
computadoras. Una dirección de Google no selecciona una cuenta local de Tlamatini,
y dos personas con el mismo nombre de usuario local en computadoras distintas
no comparten permisos.
El sitio distingue acceso pendiente, autorizado y revocado. Tras una revocación,
volver a iniciar sesión o recibir autorización de nuevo no reactiva la clave
anterior de la computadora. Elimina su registro anterior, agrégala otra vez,
guarda su nueva clave en XT y vuelve a autorizar sus cuentas locales de forma
explícita. Las acciones ya completadas no se deshacen.

1. Inicia Tlamatini normalmente en la computadora e inicia sesión en la cuenta
   deseada. Inicia **Remote-Controller** en XT y habilita la cuenta en
   **Paneles → Tlachihuani · Remote-Controller** con su contraseña actual.
2. Inicia sesión con tu cuenta de Google autorizada en [Tlamatini-RC de xaiht.org](https://xaiht.org/tlamatini-rc),
   agrega la computadora y crea su clave de conexión. En la computadora, abre
   **XT → Services → xaiht.org → Connect…** para guardar esa clave del sitio.
   Una computadora que ya está conectada puede conservar su conexión existente.
3. En **XT → Services → xaiht.org → Accounts…**, autoriza explícitamente las
   cuentas locales de Tlamatini que podrá utilizar esa conexión. Compartir el
   nombre visible no vincula cuentas automáticamente. Inglés y español mantienen
   sus identidades separadas.
4. En el teléfono, elige la computadora y selecciona expresamente la cuenta
   deseada en **Habla con Tlamatini**. El envío permanece deshabilitado hasta
   seleccionar una cuenta autorizada y lista. El sitio no inicia Tlamatini ni
   sus servicios.
5. Escribe una instrucción y pulsa **Enviar instrucción**. **Multi-Turn**,
   **Pedir permiso antes de acciones protegidas** e **Informe de ejecución**
   conservan el comportamiento normal de Tlamatini. Revisa las acciones pendientes
   antes de aprobarlas o rechazarlas; **Cancelar instrucción** solicita detener
   esa operación concreta.

En el teléfono, usa la misma cuenta de Google que registró la computadora. La
clave de conexión pertenece a esa computadora y a su propietario; no la compartas
con otros usuarios. Habilitar una cuenta local no autoriza su uso desde el sitio:
sigue siendo necesaria la selección independiente en **Accounts…** de XT. Las
cuentas de inglés y español conservan identidades separadas aunque sus nombres
visibles sean iguales.

La página local de Remote-Controller ahora muestra primero estos pasos para el
sitio, con un enlace directo a xaiht.org que no envía el identificador de cuenta
local ni la contraseña. Las instrucciones opcionales del cliente directo quedan
en una sección desplegable cerrada. Conserva el servidor local en loopback: la
ruta del sitio usa la conexión HTTPS saliente de XT y no requiere abrir puertos
de entrada ni configurar reenvíos en el router.

La página distingue el envío en cola, la aceptación, la ejecución y la finalización.
Conserva las solicitudes recientes del sitio y sus respuestas para la cuenta
seleccionada. Al recargar consulta el recibo existente; reintentar una entrega
conserva su identificador y evita crear otra instrucción. Un resultado desconocido
no demuestra que el trabajo terminó: revísalo antes de enviar otra solicitud.

Las respuestas largas muestran una vista previa explícita y **Obtener respuesta
completa**. La recuperación utiliza el permiso firmado original vinculado a la
cuenta y comprueba la respuesta completa recibida por fragmentos antes de
mostrarla. Si falta el contenido o caducó su permiso, se indica el error en lugar
de presentar la vista previa como respuesta completa. El sitio muestra las
respuestas como texto que no ejecuta código.

Mantén XT abierto para conservar la conexión saliente con el sitio. Retira la
autorización de una cuenta en **Accounts…**, desconecta el sitio o deshabilita
el acceso remoto de la cuenta local para revocar su autoridad. Siguen vigentes
las reglas de cancelación y pertenencia de cada operación; revocar el acceso no
deshace acciones ya completadas.

## Habilitar tu cuenta y conectar el cliente RC directo

1. Abre **XT → Show panel → Services → Remote-Controller** e inicia el servicio.
   La instalación lo deja con inicio Manual y detenido. Torrenter conserva sus
   propios controles.
2. En esta PC, inicia sesión en la cuenta deseada de Tlamatini y abre
   **Paneles → Tlachihuani · Remote-Controller**. La página de cuenta se abre en otra
   pestaña y permanece disponible mientras el chat principal está ocupado.
3. Confirma tu contraseña actual de Tlamatini y pulsa **Habilitar esta cuenta**.
   Esto hace que la cuenta esté disponible en XT; no aprueba dispositivos ni inicia
   servicios. Tlamatini comprueba la contraseña y no la envía al cliente RC.
4. En la pestaña **Access** de Remote-Controller en XT, selecciona la cuenta, elige
   sus permisos y crea una invitación. Abre el cliente RC desde XT, introduce la
   invitación y compara la **huella completa del dispositivo** en ambos lugares.
   Aprueba en XT el dispositivo cuya huella coincida.

La invitación dura cinco minutos y solo puede usarse una vez. El dispositivo
aprobado puede reconectarse con su clave de firma sin otra invitación. El nombre
visible es una etiqueta: la autorización utiliza identificadores inmutables y la
edición. Una cuenta en inglés y otra en español con el mismo nombre son distintas.

La dirección del cliente directo es local: abrirla en un teléfono apunta al propio
teléfono. Para enviar instrucciones mediante el sitio, utiliza la página de
xaiht.org y la conexión saliente de XT descritas arriba; no expongas públicamente
la dirección local.

## Conversación y control de ejecución

Envía texto en la vista **Conversation** del cliente RC. Se utilizan el motor de
chat, el historial y la configuración existentes de esa cuenta de Tlamatini. Una
solicitud aceptada se distingue de una respuesta terminada. El chat de escritorio
y el remoto no pueden ejecutar simultáneamente solicitudes al modelo para la
misma cuenta.

Pulsa **Load recent conversation** para recuperar los mensajes guardados de esta
cuenta sin enviar un prompt nuevo. La respuesta incluye como máximo 40 mensajes
dentro de un límite de 24,000 bytes JSON e indica cualquier contenido truncado.
El contenido anterior permanece disponible en Tlamatini; nunca se incluye el
historial de otra cuenta.

Cuando una operación necesite aprobación, revisa los detalles y elige **Proceed**
para continuar o **Deny** para rechazarla. La decisión pertenece únicamente a esa
conversación y a esa solicitud pendiente. Un mensaje posterior de progreso no
oculta la aprobación. Si sus detalles están incompletos o exceden el límite, la
ejecución se rechaza; no se autoriza silenciosamente un comando. Perder el canal
de aprobación o la autorización cierra el consentimiento y solicita la cancelación.

Cancelar solicita detener la operación existente. La confirmación de que el
trabajo terminó es un resultado separado; cancelar no deshace acciones completadas.
El adaptador conserva la propiedad hasta que termina el trabajo activo, de modo
que otra solicitud no pueda apropiarse de una conversación que sigue ejecutándose.

## Iniciar Tlamatini desde el cliente RC directo

Otorga **Start Tlamatini** al crear la invitación del dispositivo. La bandeja XT
normal debe estar abierta en la sesión iniciada del usuario de Windows delegado,
sin elevación administrativa. Bloquear el escritorio o desconectar la sesión no
deshabilita esta función del producto. XT no desbloquea Windows ni selecciona otro
usuario de Windows.

XT localiza el ejecutable instalado de la edición seleccionada y verifica su
identidad. En esta edición es `Tlamatini-Spanish.exe`; la edición en inglés utiliza
`Tlamatini.exe`. El cliente no puede proporcionar un comando, una ruta, un PID ni
un nombre de servicio. Una instancia de desarrollo ya abierta puede proporcionar
su adaptador de cuenta, pero el intermediario de inicio no busca ni inicia copias
del código fuente.

El inicio del proceso y su disponibilidad son observaciones diferentes. **Starting**
significa que el proceso existe y su adaptador de cuenta todavía carga o no está
disponible. El estado listo requiere una señal de actividad vigente del adaptador.
La aplicación conserva su consola principal normal; los ayudantes internos de RC
no abren otra. El almacenamiento temporal del inicio debe estar en una ubicación
escribible de la aplicación fuera de los perfiles de usuario de Windows.

## Deshabilitar el acceso o detener el servidor

En la página de cuenta, pulsa **Deshabilitar acceso remoto**. Primero se guarda la
denegación local; después el adaptador solicita cancelar el trabajo remoto de esa
cuenta y revoca su vínculo con el servicio, sus dispositivos y sus invitaciones
pendientes. Si Remote-Controller no está disponible, la página indica que falta
completar la revocación del servicio. Se reintentará cuando vuelva; también está
disponible **Reintentar revocación del servicio**.

Eliminar la cuenta local también guarda una intención de revocación duradera.
Sobrevive a la indisponibilidad del servicio RC y a un reinicio de la aplicación,
por lo que borrar la cuenta no pierde la obligación de revocar sus dispositivos
cuando vuelva el servicio.

Al habilitar de nuevo la cuenta se conserva su identidad inmutable, pero sus
dispositivos e invitaciones anteriores no recuperan validez. Inscribe y aprueba
el dispositivo otra vez.

Usa la pestaña **Runtime** de Remote-Controller en XT para detener o reiniciar el
servidor. Detener RC desconecta sus clientes y suspende su planificador; Tlamatini
permanece abierto y Torrenter sigue siendo independiente. Cerrar la pestaña de
cuenta o salir de XT no detiene el servicio RC. Un servidor detenido no puede ser
reiniciado por su propio cliente desconectado.

## Implementación y verificación

`RemoteControllerProfile`, `RemoteControllerRevocation` y la migración
`0224_remote_controller` guardan el consentimiento explícito de la cuenta, UUID
inmutables separados para cuenta y adaptador, y registros duraderos de su eliminación.
La integración no reutiliza identidades de Torrenter, no agrega un
agente de workflow ni modifica la mecánica de respaldo y restauración de la base.

Esta migración depende de `0227_create_superuser_console_handoff` en español.
La edición inglesa utiliza `0223_create_superuser_console_handoff`. Conserva el
predecesor real de cada edición: la paridad de comportamiento no exige números
de migración idénticos. [Corrección y verificación de la compilación](changes/2026-11-13-build-migration-preflight.md).

La página local en `/agent/remote-controller/` utiliza `remote_controller_views.py`,
`templates/agent/remote_controller.html` y `static/agent/css/remote_controller.css`.
Exige cuenta autenticada, conexión local, formularios del mismo origen y protección
CSRF. `remote_controller_bridge.py` utiliza exclusivamente el controlador nativo
instalado en su ruta fija y mensajes tipados con límites. El trabajador de cuenta
mantiene la propiedad exclusiva de su adaptador y solicita cancelar el trabajo
remoto cuando se pierde la autorización o el transporte.

El transporte nativo y la consulta de cuentas tienen cuatro espacios concurrentes.
El trabajo activo vigila su autorización con un plazo de 20 segundos, para que una
llamada nativa bloqueada no conserve indefinidamente el consentimiento. El servicio
cambia un recibo en ejecución a `outcome_unknown` tras 20 segundos sin actividad
de su aplicación, o 45 segundos sin actividad del intermediario de inicio. Ese
estado no demuestra que el trabajo haya terminado. Impide repetirlo automáticamente;
el adaptador propietario puede conciliar después el resultado real.

`remote_controller_runtime.py` reutiliza `AgentConsumer`, con el control de
propiedad en `remote_controller_guard.py`. El chat remoto transmite los seis modos
seleccionados: **Multiturn, Exec-Report, ACPX, Self-Modify, Ask Execs y Step by step**.
Su disponibilidad procede de la edición activa; se conservan los límites del
modelo y el consentimiento. El recibo registra los valores efectivos.
El canal propietario conserva texto de respaldo y transmite el mismo HTML
preparado que utiliza el historial principal. RC elimina contenido ejecutable
y conserva la presentación de la respuesta y su informe de ejecución separado.
Solo se reenvía la salida del consumidor propio. El empaquetado debe incluir estos
módulos, `services/response_parser.py`, la migración, la página, los estilos y esta guía.

El espacio completo adapta Chat, Canvas, Downloads, Settings y More al uso táctil,
incluyendo Torrenter Sources y Torrenter Workspace. Solo se excluyen Agentic
Control Panel, Prompt Flow Panel y Admin Panel. Los controles de voz y micrófono
operan en la computadora anfitriona; no capturan el micrófono del teléfono.

El espacio renueva la sesión aprobada al abrirse, antes de caducar y al volver
a él. Las solicitudes simultáneas comparten una renovación; nunca se repite
automáticamente una acción interrumpida. Revocar el dispositivo sigue bloqueando
el acceso.

Con el permiso independiente **Stop Tlamatini**, el cliente solicita el cierre
normal de la edición instalada. XT verifica la identidad del proceso y señala
su consola dedicada, sin aceptar un PID proporcionado por el navegador. Un
reinicio inmediato verifica un nuevo proceso vivo y no acepta la observación
de actividad que dejó el proceso anterior.

Las ejecuciones registradas del 13 de noviembre aprobaron **159/159 pruebas
unitarias aisladas por edición**, antes de los últimos ajustes de revocación
duradera e historial. El servicio aprobó 195 pruebas del núcleo, 54 de HTTP/canal
nativo y una campaña de 14 verificaciones aisladas bajo SCM. Las pruebas y cambios
agregados después esperan su propia ejecución completa; estas cifras no certifican
las modificaciones más recientes. Las pruebas reales con navegador visible y la
aceptación integral instalada siguen siendo etapas separadas. El registro autoritativo es
`docs/verification/2026-11-13-remote-controller.md` en el repositorio de Tlachihuani.

La validación posterior de conservación de respuestas aprobó **242/242 pruebas
de código por edición**. El par compilado `20261114-0255` se instaló con todos los
hashes verificados y sin cambiar los bytes de base de datos o configuración.
Los resultados instalados de prompts, interfaz móvil y ciclo de vida, incluidos
los fallos de formato de respuesta, se registran en
`docs/verification/2026-11-13-installed-rc-acceptance.md` en el repositorio de Tlachihuani.

La aceptación local instalada final completó **50 prompts en inglés y 50 en
español**, con **99/100 verificaciones de respuesta exacta**, **170/170 pruebas
móviles** e inicio, reinicio y cierre remotos independientes en ambas ediciones.
Se conserva un fallo de formato de respuesta en español. La compilación del
controlador `20261114-033543-1abcb41e` se instaló después de desinstalar la anterior,
con 1,475 archivos coincidentes. Español usa `spanish-20261114-0457`, que corrige
el rechazo de instrucciones de una sola vuelta como «Devuelve»; sus **247/247
pruebas de código** aprobaron. La prueba instalada ES016 devolvió `verde` con
los seis modos desactivados. El registro de aceptación anterior contiene la
procedencia exacta y los límites de la validación; el trabajo de red sigue pendiente.

## Respuestas con formato y descargas de RC · 14 de noviembre de 2026

RC muestra el mismo contenido con formato que el historial del chat principal,
tanto en las respuestas nuevas como al cargar la conversación. Pulsa **Guardar
archivo** para descargar un adjunto al dispositivo mediante el navegador. Esta
acción también sustituye **Load in canvas** en el espacio móvil completo. Si una
descarga falla, puedes reintentar; cargar la conversación reciente renueva los
enlaces caducados. El límite de descarga es 64 MiB.

La migración 0225_response_files añade registros de adjuntos propios de
cada mensaje. Los programas y fragmentos generados, y las herramientas compatibles
que terminan correctamente, registran la identidad y SHA-256 de sus archivos.
Un enlace o nombre escrito por el modelo no concede acceso. Los adjuntos antiguos
sin estos registros deben generarse de nuevo. Se rechazan archivos modificados
después de la respuesta. Torrenter y los mecanismos de copia/restauración de la
base de datos conservan su funcionamiento.

Empaqueta remote_response_files.py, la migración, el analizador de respuestas,
los recibos de herramientas y los recursos coincidentes de Tlachihuani RC.
Recompila e instala las aplicaciones principales en inglés/español antes del
controlador correspondiente. Evidencia de desarrollo en el repositorio de
Tlachihuani: `docs/verification/2026-11-14-rc-rich-responses.md`.

## Correcciones · 15 de noviembre de 2026

- La página de la cuenta vuelve a mostrar la etiqueta de la contraseña e indica
  un solo lugar para administrar el servidor: **clic derecho en el icono XT →
  Remote-Controller**.
- Al habilitar una cuenta cuya revocación anterior no llegó al servicio, primero
  se completa esa revocación para que no regresen los permisos antiguos de los
  dispositivos. Si el servicio no responde, la página pide iniciar
  Remote-Controller e intentarlo de nuevo.
- Una cuenta de Tlamatini desactivada se revoca una sola vez y se borra su
  vínculo. Después de reactivarla, debe habilitar de nuevo el acceso remoto.
- El adaptador consulta una cuenta inactiva cada 3 segundos y una conversación
  activa cada segundo. Mientras el servicio sigue fallando, espera 2, 4, 8 y luego
  15 segundos entre intentos; los reintentos de revocación usan los mismos tiempos.
- El estado indica que Tlamatini está listo en cuanto termina de cargar. Una
  conversación remota crea su propia cadena aunque no haya un chat de escritorio
  abierto.
- RC envía Self-Modify solo después de que cambias esa casilla en el
  dispositivo, y el interruptor del escritorio solo se reescribe cuando la
  elección cambia de verdad.
- Paso a paso requiere Multiturno, igual que en el escritorio.
- Si falla el registro de adjuntos, la respuesta se guarda de todos modos.
- Los mensajes del teléfono y los errores de las solicitudes usan el idioma de la
  edición, y la puerta de enlace del teléfono ya no reenvía la API local de
  Terminater.
- El modo de anexar de File-Creator informa `appended`, un estado de trabajo
  completado.

La siguiente migración debe depender de la última migración actual,
`0225_response_files`. `Tests/test_migration_graph.py` falla cuando el grafo
tiene más de una hoja de agent.

## Sincronización de aprobaciones · 15 de noviembre de 2026

Cada aprobación de ejecución se identifica por su ID de solicitud. Cuando el
usuario responde en RC o en una pestaña del chat principal, el intermediario
acepta una sola vez la primera respuesta y envía exec-permission-resolved a las
pestañas de esa cuenta. La aprobación, denegación, cancelación, finalización
del intermediario y continuación automática retiran el diálogo correspondiente
sin recargar la página. Una respuesta antigua no cierra un diálogo más reciente.
El adaptador RC conserva la misma identidad en el progreso de la aprobación.

Si se pierde la conexión del chat, se cierra el diálogo inutilizable y permanece
la indicación de desconexión. Esto no confirma que la ejecución haya terminado.
Al reconectar se deben conservar la identidad de la operación y los resultados
aún desconocidos, sin repetir automáticamente el comando.

Recompila ambas ediciones y Tlachihuani para las pruebas instaladas. Con Ask Execs
activo, aprueba en RC un comando de solo lectura mientras el diálogo principal
está visible: debe desaparecer automáticamente. Repite en sentido contrario y
prueba denegación, cancelación y respuestas desde varias pestañas. Las regresiones
están en agent/test_exec_permission_sync.py y rc_approval_browser.mjs del controlador.
