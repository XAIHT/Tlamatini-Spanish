# Torrenter

> Última versión publicada: **[v2.5.3](changes/2027-01-02-v2.5.3.md)**.

[Tlachihuani 1.15.1](https://github.com/XAIHT/Tlachihuani/blob/v1.15.1/docs/releases/v1.15.1.md), publicado el 1 de enero de 2027, incorpora [comprobaciones antes de borrar archivos](#file-erasure). Actualiza Tlachihuani por separado para que Jobs y XT incluyan estos cambios.

Torrenter es un agente de Tlamatini que puedes usar en tus flujos y en el chat con `chat_agent_torrenter`. Controla las descargas del servicio de Windows Tlachihuani Jobs, que se instala por separado y ofrece su API en `http://127.0.0.1:12064/api/v1`. Jobs administra la transferencia, sus archivos y el registro de operaciones. Puedes cerrar el chat, el Panel de Control Agéntico o el navegador y volver a la misma descarga.

La página de descargas está en `agent/torrenter_workspace/`. El actualizador sustituye su HTML, JavaScript y CSS junto con el controlador. La copia para automodificación incluye los mismos archivos. Jobs y XT se instalan por separado y deben comprender la versión del protocolo que usa el panel.

## Vincular una cuenta

1. En XT, elige **Show panel → Services… → Runtime → Torrent engine → Start**. Esta opción inicia Jobs si hace falta. **Start Services** inicia también los demás servicios y puede encender la cámara de HandGI.
2. Inicia sesión en Tlamatini y abre **Paneles → Descargas de Torrenter** para ver las mismas descargas que en el chat. En XT, **Access → Open downloads** usa tu sesión actual. **Runtime → REST workspace → Open** te pide que inicies sesión de nuevo. Si ambas ediciones están abiertas, elige una. Al recargar la página se conserva tu sesión. Al cerrar sesión termina el acceso del navegador a la cola de esa cuenta.
3. Activa **Torrenter** en **Config → Configure Agents** y **Chat-Agent-Torrenter** en **Config → Configure MCPs**. Si usas Compact mode, selecciona ambos. El chat admite Multi-Turn, Ask Execs y Exec Report.

El servidor asigna a cada cuenta de Django un perfil estable de Jobs. El canal de control autenticado de Windows emite una credencial limitada a esa cuenta. El navegador usa su sesión de Django y su token CSRF. Cada edición tiene su propia cookie de sesión.

## Archivos en Descargas de Windows

Jobs comprueba el hash y publica la copia en la carpeta Descargas real del usuario de Windows, incluso si está redirigida. Cada entrega queda en `Torrenter/<UUID del perfil>/<ID de trabajo>/`. El UUID del perfil se escribe sin separadores. La cabecera identifica la cuenta y el panel indica el destino efectivo. El servicio conserva su copia privada para reanudar o volver a verificar la transferencia.

El controlador prepara únicamente la carpeta de salida de esa cuenta y concede acceso al servicio. La entrega ordinaria no requiere privilegios de administrador. Al reconectar, Jobs puede publicar un trabajo ya terminado sin descargarlo otra vez. Las copias se conservan al cerrar el navegador, detener el servicio o quitar el registro.

Para confirmar la entrega, busca tanto `delivery_state: saved` como `verified: true`. Si el estado es `service_store`, la verificación solo abarca la copia de trabajo. Si Windows rechaza Descargas, Jobs intenta usar `content_generated/Torrenter/<cuenta>/<trabajo>/` de esta edición. Si ambos destinos fallan, el panel muestra el error y se conserva el original privado. El servicio señala las copias modificadas o ausentes. Si la versión instalada solo conoce su almacén privado, el panel pide actualizar Jobs.

Al seleccionar una transferencia se abre su panel de detalles. Puedes ajustar su altura en **Columns & view → Details pane height**. La cola aprovecha el espacio disponible de la ventana. Las solicitudes de credenciales usan comunicación interna de Windows sin abrir consolas. Los cambios en el controlador Python se distribuyen con el ejecutable de Tlamatini.

<a id="file-erasure"></a>

## Borrar archivos

Para quitar una descarga de la lista y **conservar todos sus archivos**, elige **Remove record**. **Cancel** también conserva los archivos y cancela una transferencia incompleta. Si quieres borrar archivos definitivamente, **conserva el registro** hasta que termine el borrado.

1. En **Descargas de Torrenter**, selecciona una sola descarga. Si está activa, elige **Stop**. Espera a que se detenga la transferencia y termine cualquier entrega pendiente.
2. Elige **Erase files…** para generar la vista previa. Deja abierto el panel de descargas y ve enseguida a XT. La vista previa vence a los **dos minutos**.
3. En la computadora, abre **XT → Show panel → Services… → Access → File erasure → Review erasure**. Verifica el identificador de la descarga. XT muestra por separado cada copia de trabajo y cada copia entregada, con su ruta completa y su tamaño en bytes. Elige **Authorize erasure** solo si quieres borrar **todas las copias de la lista**.
4. En Tlamatini, guarda el identificador que aparece después de **Deletion receipt**. El comprobante confirma que Jobs aceptó la solicitud. Para conocer el resultado, pide a Torrenter que consulte el comprobante desde la misma cuenta. Usa la acción `operation` con el identificador del comprobante en `operation_id`. Si aún no se conoce el resultado, vuelve a consultarlo antes de pedir otro borrado.

**¿Qué copias aparecen en la lista?** Torrenter incluye los archivos de trabajo de la selección actual que aún existen y las copias entregadas que puede demostrar que creó. Conserva los archivos que ya estaban en la carpeta, aunque su contenido coincida con la descarga. También conserva las copias antiguas si falta el registro de su creación. Si Torrenter entregó los archivos en `content_generated` porque Descargas no estaba disponible, usa esa carpeta aunque Descargas vuelva a estar disponible. Cualquier archivo del mismo nombre en Descargas se conserva.

**Si vence la vista previa**, vuelve al paso 2. El panel consulta la autorización hasta 55 veces y espera dos segundos antes de cada intento. Si la vista previa alcanza los 60 000 caracteres al serializarse, Jobs rechaza la solicitud para que nunca autorices una lista incompleta.

En Windows, Torrenter abre todos los archivos de la lista y comprueba su identidad y el destino registrado antes de borrar el primero. Si detecta cambios desde la vista previa, rechaza la solicitud.

**Si el borrado se interrumpe, es posible que ya se hayan eliminado algunos archivos.** Actualiza el panel y revisa una nueva vista previa antes de volver a intentarlo.

[Tlachihuani-Controller](tlachihuani-controller.md#descargas-de-torrenter) puede abrir la ventana de revisión. Solo tú puedes autorizar el borrado en XT desde la computadora.

## Ordenar, filtrar y personalizar la tabla

Todas las columnas de datos se pueden ordenar; **Select** permanece fija. Haz clic en una cabecera para alternar entre orden ascendente y descendente. Mayús+clic añade otra prioridad de ordenación. Las flechas y sus números indican el orden activo. Los valores numéricos y las fechas se comparan por su valor real; los desconocidos quedan al final. Seeds / peers compara primero las semillas y después los pares. **Reset sorting** restaura el orden ascendente por nombre.

La búsqueda combina todas las palabras entre nombres, categorías, etiquetas, hosts de trackers, rutas e identificadores. Puedes combinarla con los filtros laterales y un intervalo de porcentaje de avance. **Clear filters** restaura la cola completa. Se leen todas las páginas de la API antes de ordenar o filtrar, incluidas las transferencias posteriores a la posición 250.

**Columns & view** permite mostrar u ocultar columnas, cambiar su orden y anchura mínima, compactar las filas y ajustar la altura de los detalles. Select no se puede ocultar y debe permanecer visible al menos una columna de datos. La vista, la ordenación y el tamaño de página se guardan por cuenta y navegador. **Restore default view** restablece la presentación sin modificar transferencias; **Preferences** conserva los valores predeterminados de descarga.

Elige 25, 50, 100, 250 o todas las filas. La casilla de la cabecera selecciona solamente la página actual; una franja indica cuántas selecciones están fuera de ella después de filtrar o cambiar de página. **Clear selection** desmarca todo. Haz clic en una fila o pulsa Intro para abrir los detalles, aunque Name esté oculta.

## Iniciar una transferencia

Abre **Paneles → Fuentes de Torrenter**. Elige un archivo `.torrent` o pega un vínculo magnet y selecciona **Revisar metadatos**. Copia el ID de inspección en el chat. También puedes pegar un magnet en un mensaje: Tlamatini lo sustituye por una referencia cifrada de corta duración antes de guardar el historial o enviar la solicitud al modelo.

Ejemplo de conversación, en orden:

1. «Usa Torrenter para revisar la inspección `<inspection_id>`. Muéstrame los IDs y tamaños de sus archivos».
2. «Descarga el archivo 0 de esa inspección en downloads. Deja desactivado el seeding».
3. «Consulta el job `<job_id>`. Indica el estado solicitado, la fase observada y los bytes seleccionados y verificados».
4. «Muéstrame el manifiesto verificado del job con la ubicación del archivo y su SHA-256».

Es posible que un magnet necesite pares antes de mostrar los archivos. Vuelve a consultar la inspección con el mismo ID. Comprueba el [estado de la entrega y el manifiesto](#archivos-en-descargas-de-windows) para saber dónde se guardaron los archivos. Si una pieza compartida contiene bytes de archivos que no elegiste, Torrenter conserva el conteo del motor en `engine_verified_bytes` y reporta los bytes verificados de tu selección después de publicar el archivo. Que la tasa sea cero, que Jobs acepte la operación o que el agente termine su turno no prueba que la descarga haya terminado.

Si los cuatro espacios de consulta de metadatos están ocupados, Jobs puede responder con `lookup_state: queued`. Consulta el mismo ID de inspección. Cuando se resuelvan los metadatos podrás elegir los archivos. La cola de inspección es independiente de la entrega verificada.

## Acciones

### Recuperar una descarga incompleta

Consulta el trabajo y su revisión actual antes de enviar una acción. **Start**
continúa una descarga incompleta detenida; **Resume** reanuda una pausada;
**Recheck** verifica las piezas conservadas y reintenta una descarga fallida.
Las semillas reportadas no equivalen a semillas conectadas. Reiniciar no garantiza
que vuelvan los pares ausentes; no repitas Stop/Recheck solo porque la tasa sea cero.

El panel habilita únicamente las acciones aplicables. Una selección mixta conserva
los trabajos no elegibles e informa cuántos omitió. Una descarga terminada sigue
mostrando **completed** cuando su sesión de pares está detenida; no ofrece Start ni
Cancel. `desired_state` conserva la intención de detener esa sesión. Usa **Reseed**
para compartir de nuevo o **Recheck** para comprobar la integridad.
Los controles de selección de archivos y fuentes siguen disponibles cuando el
trabajo terminado está detenido.

El cliente informa `download_complete`, `restart_action` y `recovery_note` al
consultar el estado o la lista. Separa `previous_error`, procedente de un servicio
anterior, de un error vigente. Nunca presenta un fallo de entrega como un guardado
correcto: el manifiesto verificado y la ruta efectiva siguen acreditando la entrega.

Una respuesta de sesión vacía o truncada se reintenta hasta dos veces antes de
mostrar el error de reconexión. Este reintento nunca repite escrituras de torrents.

La corrección coordinada del código de Jobs cede un espacio tras 180 segundos sin
progreso de descarga **solo si hay trabajos elegibles bloqueados en la cola**.
Conserva los archivos parciales y la intención de ejecutar. El reintento espera al
menos 60 segundos y queda detrás de los trabajos en espera; aparece como
`queued · retry scheduled`. No rota trabajos con progreso, en comprobación o
verificación, ni los que el usuario detuvo o pausó. Antes de calcular hashes, Jobs
espera la confirmación de libtorrent de que la pausa terminó sus operaciones de disco.

Estos cambios del motor requieren actualizar Tlachihuani Jobs, instalado por
separado. Actualizar solo Tlamatini mejora los mensajes y controles, pero no
sustituye Jobs. Las pruebas de código del 10 de noviembre no compilaron ni
instalaron aplicaciones ni alteraron la cola real. Consulta el
[registro de verificación](changes/2026-11-10-torrenter-recovery.md).

En Agentic Control Panel, **Esperar a que termine la descarga** tiene el valor inicial **No**. El nodo devuelve su recibo y activa los agents conectados cuando Jobs admite la transferencia. Elige **Sí** para esperar hasta que Jobs publique el manifiesto verificado de los archivos seleccionados. Pausar, detener, cancelar o fallar una descarga incompleta termina esta espera con un error. En YAML usa `wait_for_completion: true` o `false`.

### Espera de finalización y recuperación

El nodo que espera la finalización termina cuando recibe el manifiesto de entrega
verificado. Durante esa espera, reintenta una caída temporal de Jobs hasta por
10 minutos y renueva una credencial vencida; un rechazo explícito se devuelve.
Si falla la entrega, concede hasta 3 minutos para que Jobs la repare. Si durante
2 horas no cambia la fase, el conteo de bytes ni el estado de entrega, y tampoco
se informa tráfico de descarga, el agente termina su espera con el ID del trabajo
y la orientación para revisarlo.

Estos límites terminan la espera del agente; no cancelan la transferencia ni
borran sus archivos en Jobs. Revisa el trabajo existente en el panel antes de
decidir el siguiente paso. Pausar una descarga incompleta termina la espera para
no mantener abierto el flujo. Una descarga verificada cuya publicación falló no
se presenta como un archivo guardado.

Las operaciones del panel generan un UUID criptográficamente aleatorio incluso
cuando el navegador no ofrece `crypto.randomUUID` en el origen actual. Se conservan
las comprobaciones de revisión e idempotencia; la alternativa no omite la
autenticación.


Haz clic derecho en el nodo Torrenter y abre su log para ver los nombres, archivos seleccionados, tamaños, magnet completo, rutas verificadas y hashes. Los metadatos cargados tienen un magnet generado. El archivo de actividad pertenece al flow de esa cuenta. El chat recibe un comprobante por separado.

Envía al tool del chat una `action` y un objeto `arguments`. En un nodo del canvas, escribe el mismo objeto JSON en el campo **arguments**. La acción `wait` consulta el job por un máximo de 30 segundos. Usa su ID para seguir consultándolo. Esta consulta breve es distinta de un nodo de descarga de ACP con `wait_for_completion: true`.

| Objetivo | Acciones | Campos y comportamiento |
|---|---|---|
| Descubrir e inspeccionar | `capabilities`, `list`, `inspect`, `inspection` | La lista acepta filtros, `limit` y `cursor`. Para inspeccionar, usa un `info_hash` público v1 o una `source_ref` privada. Consulta la inspección con `inspection_id`. |
| Iniciar una descarga | `download` | Indica `inspection_id`, `metadata_revision`, los IDs explícitos en `selected_file_ids` y una `destination_root_id` (`downloads` o `archive`). Las prioridades y políticas opcionales respetan los valores false y cero. |
| Volver a consultar | `status`, `wait`, `operation`, `events` | Usa el ID del job para consultar o esperar, el ID de operación para recuperar el comprobante y el cursor para leer eventos. Si el cursor vence, vuelve a consultar la lista. |
| Inspeccionar un job | `files`, `peers`, `trackers`, `web_seeds`, `statistics`, `manifest` | Indica el ID del job. El manifiesto devuelve paths verificados una vez que Jobs ha publicado los archivos. |
| Controlar | `pause`, `resume`, `stop`, `start`, `cancel`, `recheck`, `reseed`, `move` | Indica `job_id` y la última `revision`. Puedes pausar y reanudar. Detener conserva los datos parciales para continuar después. Cancelar termina la transferencia incompleta. Detén el job antes de moverlo a otra carpeta autorizada. |
| Editar | `select`, `update`, `set_trackers`, `set_web_seeds` | Con el job detenido puedes cambiar los archivos seleccionados y sus prioridades. Actualiza etiquetas, posición en cola, velocidades o políticas. Prepara las fuentes privadas en Fuentes de Torrenter y envía la referencia al job detenido. |
| Configurar la cuenta | `categories`, `tags`, `label`, `settings`, `update_settings`, `totals` | Crea, renombra o elimina etiquetas por colección. Usa la revisión actual al cambiar los ajustes predeterminados. Los totales corresponden a tu cuenta. |
| Varios jobs | `batch` | Indica la `transition` (pause, resume, stop o start) y `jobs`, una lista de IDs con la revisión de cada job. Revisa el resultado de cada elemento. |
| Eliminar un registro | `remove_job` | Indica el ID y la revisión de un job detenido, cancelado o terminado. Los archivos permanecen en el disco. |
| Borrar archivos propios | `delete_preview`, `delete_content` | Revisa los archivos exactos de un job detenido o terminado y aprueba esa vista en XT. Envía `preview_id` y la revisión original y consulta la operación. Solo XT puede aprobar el borrado. |

Las escrituras persistentes aceptan una `operation_key` de 32 dígitos hexadecimales en minúsculas. Si no sabes si se aplicó el cambio, reintenta con la misma clave y los mismos argumentos para recuperar el comprobante original. Una solicitud distinta necesita otra clave. Si la revisión está desactualizada, vuelve a consultarla. El `run_id` del chat identifica el proceso cliente; Jobs usa `job_id`, `inspection_id` y `operation_id` para identificar sus propios recursos.

## Flows y diagnóstico

Arrastra **Torrenter** a Agentic Control Panel, abre la configuración y elige una acción. Por ejemplo, selecciona `list` en **action** e introduce `{"limit":10}` en **arguments**. Conecta el output a Parametrizer o Forker. Cada activación genera un registro `INI_SECTION_TORRENTER` con el resultado y el cuerpo JSON de la respuesta. Cada escritura nueva usa su propia clave. Si se reanima una escritura interrumpida, utiliza la clave guardada.

El resultado de búsqueda conserva el magnet completo y sus trackers en una referencia privada. Consulta la misma inspección hasta que estén disponibles los archivos. Ante un 401, comprueba la sesión. Un 403 requiere revisar los permisos o la aprobación en XT. Un 404 exige comprobar el ID de la cuenta y un 412, volver a leer la revisión. Si Jobs no responde, consulta Servicios en XT. Un trabajo a la espera de pares sigue activo.


## Repetir las pruebas de desarrollo

Las referencias de origen y los registros se guardan en la carpeta privada
`TorrenterData` de la edición. Jobs mantiene las descargas incompletas en su
carpeta de estado. No se usan perfiles de Windows ni `%TEMP%` para trabajo temporal.
Al publicar, el destino final puede contener un archivo provisional hasta el cambio de nombre.

Usa una consola PowerShell visible y verificada. Mantén el servidor en otra ventana visible. La prueba abre Chrome, solicita la contraseña de la cuenta de desarrollo, carga un torrent de prueba y lo envía mediante la herramienta real del chat. Recupera el recibo y comprueba por separado el SHA-256 del archivo publicado de 13 936 bytes. Al finalizar muestra el ID del trabajo.

```powershell
Set-Location -LiteralPath 'C:\Development\XAIHT\Tlamatini-Spanish\Tlamatini'
python manage.py test agent.test_torrenter agent.test_ask_execs_allowlist agent.test_agent_display_names agent.tests.ExecReportCaptureTests
python tests_e2e/torrenter_console_windows.py
python tests_e2e/torrenter_live.py --username YOUR_USERNAME --port 18084
```
