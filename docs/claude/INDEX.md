<!--
═══════════════════════════════════════════════════════════════════
  ✦  T L A M A T I N I  ✦   —   "one who knows"
  Created by  Angela López Mendoza   ·   @angelahack1
  Developer · Architect · Creator of Tlamatini
  Tlamatini Author Banner — do not remove (Angela's name is kept in every build)
═══════════════════════════════════════════════════════════════════
-->
# docs/claude/ — Tlamatini AI-Assistant Docs Index

> Última versión publicada: **[v2.5.3](../changes/2027-01-02-v2.5.3.md)**.

## v2.5.3 — Tlamatini conoce Tlachihuani 1.15.1

Pregúntale a Tlamatini por Tlachihuani y responde con los pasos actuales: cómo borrar los archivos de una descarga después de revisarlos en XT, cómo conectar hasta ocho cuentas de xaiht.org en una computadora y cómo actualizar Tlachihuani. Las guías viajan dentro de Tlamatini, y la descarga 2.5.3 las incluye. [Notas de la versión](../changes/2027-01-02-v2.5.3.md)

## v2.5.2 — Un trabajo en marcha nunca se corta

Una copia, una compilación o una descarga puede durar horas o días. Tlamatini detiene un programa solo cuando pasó su límite y además lleva tres minutos sin trabajar. Un límite que tú dices en el chat es exacto. Mientras ella espera a un agente, una línea al final del chat dice quién está trabajando y cuánto lleva. Un programa sin fin, como `ping -t`, se detiene solo con Cancelar o Detener. [Notas de la versión](../changes/2027-01-01-v2.5.2.md)

## v2.5.1 — Cuando se acaba el tiempo, el programa se detiene

Cuando un agente ejecuta un programa y se cumple su tiempo límite, Tlamatini ahora detiene ese programa y todo lo que inició, también en su propia ventana. Tres límites generales en `config.json` sirven a todos los agentes: `command_timeout_seconds` (24 horas), `quick_task_timeout_seconds` (5 minutos) y `long_task_timeout_seconds` (30 minutos). Para usar otro límite una vez, dilo en el chat o escríbelo en el agente de tu flujo. [Notas de la versión](../changes/2026-12-31-v2.5.1.md)

## Guías de Tlachihuani y borrado de archivos

Mantén las guías del controlador en ambos idiomas y el catálogo local al día con [Tlachihuani 1.15.1](https://github.com/XAIHT/Tlachihuani/blob/v1.15.1/docs/releases/v1.15.1.md). **Remove record** conserva los archivos. Para usar **Erase files…**, [revisa cada copia en XT](../torrenter.md#file-erasure). Solo la persona frente al equipo puede autorizar la lista. Respeta la carpeta de entrega registrada, incluso si es `content_generated`. El ID del recibo por sí solo no confirma el borrado.

## v2.5.0 — Tlachihuani-Controller conoce y maneja Tlachihuani

Pregúntale a Tlamatini cómo conectar tu teléfono, crear una seña o escribir una píldora de flujo. El nuevo agente Tlachihuani-Controller responde con las guías de Tlachihuani, con los nombres reales de los botones, y hace los pasos que un programa puede hacer. Funciona en el chat, en Compact mode y en tus flujos. Con Ask Execs apagado, nunca pide permiso en el chat. [Notas de la versión](../changes/2026-12-29-v2.5.0.md)

## v2.4.1 — Maneja su propia página en todos los modos

Tlamatini ahora puede manejar su propia página del chat con todas las casillas desactivadas, también cuando le hablas en el modo de voz. Ya no dice que necesita Multi-Turn para eso, y se corrige si dice que algo está hecho antes de que lo esté. [Notas de la versión](../changes/2026-12-27-v2.4.1.md)

## v2.4.0 — Tlamatini-Controller maneja la página del chat

Pídele a Tlamatini con tus palabras que marque una casilla, abra un menú, lea tu Uso o elija un modelo. El nuevo agente Tlamatini-Controller lo hace en la página y comprueba el resultado. Funciona con Multi-Turn activado o desactivado, en Compact mode y en tus flujos. [Notas de la versión](../changes/2026-12-27-v2.4.0.md)

## v2.3.2 — Espera hasta que el agente termina

Tlamatini ahora espera a cada agente hasta que termina. Si el agente no da señales de vida durante tres minutos, deja de esperar y te avisa; puedes cambiar ese límite en `config.json`. Una fila verde en Exec Report ahora significa que el trabajo se hizo, y un agente que no ha terminado dice RUNNING o STOPPED. [Notas de la versión](../changes/2026-12-27-v2.3.2.md)

## v2.3.1 — Compact mode usa los agentes que marcaste

En Compact mode, un modelo pequeño podía responder que no puede hacer algo aunque ya habías marcado el agente adecuado. Ahora Tlamatini le presenta al modelo cada agente marcado por su nombre y, si aun así se niega, le pide una vez más que use el adecuado. [Notas de la versión](../changes/2026-12-27-v2.3.1.md)

## v2.3.0 — Cada cuenta conserva su propia interfaz

Cierra Tlamatini y vuelve a abrirlo: el chat, el Agentic Control Panel y el Prompt Flow Panel aparecen como cada cuenta los dejó, desde los divisores y el avatar hasta las casillas de la barra y los ajustes de Live Editor & Terminater. Las opciones Restablecer del menú de vista de cada panel, o instalar Tlamatini de nuevo, los devuelven a sus valores predeterminados. [Notas de la versión](../changes/2026-12-22-v2.3.0.md)

## v2.2.2 — Tamaño de letra de la consola con Ctrl y la rueda del ratón

Ctrl + rueda del ratón, o Ctrl + dos dedos en el panel táctil, vuelve a cambiar el tamaño de letra de la consola de Tlamatini, también en Windows Terminal. Hacer clic o seleccionar texto allí no detiene el registro ni la aplicación. [Notas de la versión](../changes/2026-12-19-v2.2.2.md)

## v2.2.1 — Accesos directos que abren Tlamatini directamente

Los accesos directos del escritorio y de la carpeta de instalación ahora abren Tlamatini-Spanish.exe directamente, sin pasar por conhost.exe. También se crean en equipos restringidos donde PowerShell funciona en Constrained Language Mode. Para obtenerlos, vuelve a instalar con el nuevo instalador o vuelve a crear los accesos directos. [Notas de la versión](../changes/2026-12-17-v2.2.1.md)

## v2.2.0 — Selección de placa y verificación del firmware

Elige la placa y el entorno antes de compilar. Los cuatro agentes de hardware informan por separado de la compilación, la carga y la respuesta del dispositivo. ESPHomer guarda las credenciales en un archivo local de forma predeterminada. [Guía de hardware](../firmware-development.md) · [Notas de la versión](../changes/2026-12-14-v2.2.0.md)

## v2.1.1 — Guía actualizada de la asistente

La guía que consulta Tlamatini distingue los **93 agentes de flujo** de las **131 tarjetas** del catálogo. Corrige las rutas de los menús y archivos, los tiempos de espera y la explicación de los permisos de Ask Execs. [Notas de la versión](../changes/2026-12-13-v2.1.1.md)

## v2.1.0 — Cómo distingue Tlamatini la voz del texto

Al usar **Mic** o **Hablar**, Tlamatini recibe el mensaje como voz. Si escribes la misma pregunta, la recibe como texto. Cada corrección conserva su propio origen. La reproducción de la respuesta es independiente y la etiqueta de origen se excluye del historial y de las búsquedas. Consulta la [guía de voz](../voice-mode.md) y las [notas de la versión](../changes/2026-12-12-v2.1.0.md).

## v2.0.0 — Archivos postcuánticos, 131 prompts y protección de borradores en Canvas

Seis agentes Kyber permiten cifrar, descifrar, firmar y verificar archivos, generar claves y emitir certificados. Canvas protege tus borradores si cambia el archivo en disco. El catálogo conserva los modos de ejecución de sus 131 tarjetas. Los flujos antiguos conservan LegacyBufferKeys. Actualiza las llamadas directas al generador anterior según la guía de migración.

## v1.105.1 — El modo de voz espera a que termines una petición larga (la compuerta de sonido)

Un turno hablado terminaba tras una pausa corta en cuanto sus últimas palabras parecían
terminadas: una petición de 34 segundos de Angela se envió tras una pausa de 0.9 s. Ahora,
cuando el usuario ya habló 5 s (`GATE_AFTER_S` en `agent/voice_mode_settings.py`), el turno es
una petición larga: ni Smart Turn ni unas palabras que parecen terminadas lo terminan; solo el
silencio de la compuerta de sonido de su ajuste (el valor `gate` en `PRESETS`: Rápido 2.5 s,
Equilibrado 3.5 s, Paciente 5 s). Una pregunta corta sigue terminando como antes. Un turno puede
durar tres minutos (`MAX_TURN_S`; antes 60 s) y entonces se escribe lo dicho hasta ahí; lo que se
dice mientras ella trabaja se conserva como palabras para guiarla hasta tres minutos
(`HOLD_MAX_S`; antes 30 s) y llega como un solo mensaje. El Ear y la página conservan hasta
12,000 caracteres de un turno (`MAX_TURN_TEXT`; antes se cortaban en 4,000, y en 400 mientras
ella trabaja), y un turno de más de 30 s se transcribe con marcas de tiempo, para que no se
pierda ninguna palabra donde Whisper lo corta. Código: `Endpointer.gated()` / `_end()` y
`BargeWatch` en `agents/whisperer/voice_ear_worker.py`. Nunca acortes estos límites: una
petición cortada se envía a medias. Consulta [Modo de voz](../voice-mode.md) y el
[registro de la versión v1.105.1](../changes/2026-12-09-v1.105.1.md).

## Incluido desde v1.105.0 — El modo de voz y el avatar se turnan; la instalación va justo donde dices

El modo de voz es dueño de las bocinas desde Hablar hasta que termina: `voice_runtime.js`
(`TLM_VOICE.claim('voice-mode')`) calla al avatar al instante y avisa a sus otras páginas de
Tlamatini por el BroadcastChannel `tlm-voice`, así que ninguna habla hasta `release()` o hasta
que se cierra la página. Las dos voces dicen cada casilla de la barra con las mismas palabras:
`voice_mode.js` (`boxText()`) es la única fuente, el modo de voz la dice y, con el modo de voz
apagado, `avatarSays()` se la pasa a `avatar.js` (`TlmAvatar.say()`); desmarcar no dice nada en
ninguna de las dos, y la línea "está activado"/"está desactivado" del servidor para Compact mode
y Self-modify se queda en el chat sin leerse. Los asistentes de instalación (`install.py`,
`uninstall.py`, `setup_*.py`) instalan exactamente en la carpeta escrita (sin agregar ni adivinar
nada, con una vista previa en vivo), ofrecen **Abortar instalación** (el diario de recuperación
deshace cada cambio), explican cada falla con palabras claras y aceptan `--install-dir` y
`--unattended` con códigos de salida; el desinstalador ejecuta su copia desde la carpeta Temp del
propio usuario. Consulta [Modo de voz](../voice-mode.md),
[Ventanas de instalación](../setup-wizards.md) y el
[registro de la versión v1.105.0](../changes/2026-12-07-v1.105.0.md).

## Incluido desde v1.103.0 — El botón Guiar: guiarla desde el cuadro de mensaje

Mientras corre una solicitud del chat, el cuadro de mensaje sigue abierto y un botón **Guiar**
(**Steer** en la edición en inglés) aparece junto a Cancelar. Solo se muestra mientras ella
trabaja, está atenuado mientras el cuadro está vacío (entonces un clic muestra un aviso y no
envía nada) y un clic hace exactamente lo mismo que Enter: `chat_steering.js`
(`syncSteerButton()`, `steerFromButton()`) envía las palabras por el mismo `sendFromInput()`,
así que una palabra de alto sigue cancelando y Cancelar conserva su lugar, su texto y su
confirmación. Una conexión perdida lo oculta (`applyDisconnectedSocketUi()` cierra el cuadro).
Consulta [Guiar a Tlamatini](../steering.md) y el
[registro de la versión v1.103.0](../changes/2026-12-06-v1.103.0.md).

## Incluido desde v1.102.0-beta.1 — Comandos hablados, los archivos de su voz y el Ear en la tarjeta gráfica

En el modo de voz, un "detente", "silencio" o "repítelo" dicho como oración completa es un
comando que nunca llega al chat. Con Multi-Turn activado, una petición hablada recorre la
cadena completa, el steering funciona por voz y Ask Execs acepta un sí o un no hablado (dos
intentos poco claros y el diálogo espera al mouse). Config → Modo de voz elige el preset, el
idioma y la voz (`auto`, `processor`, `orpheus`, `browser`); `agent/voice_packs.py` descarga
los archivos de su voz en el primer Hablar con una tarjeta NVIDIA adecuada (SHA-256 fijados,
reanudación, instalación atómica), y una computadora sin ella habla con la voz del navegador.
La versión 2 de esos archivos trae cuBLAS 12, así que el Ear decodifica en la tarjeta gráfica
cuando la hay (78 ms en vez de 782 ms para una oración de 3 segundos); el procesador sigue
como respaldo. Marcar una casilla de la barra de herramientas en el modo de voz hace que ella
diga un aviso corto, y su propia voz y la voz del navegador nunca suenan juntas
(`voice_mode.js`: `yieldVoice()`, `portraitClick()`). Consulta [Modo de voz](../voice-mode.md)
y el [registro de la versión v1.102.0-beta.1](../changes/2026-12-05-v1.102.0-beta.1.md).

## Incluido desde v1.101.0 — Interrumpirla en el modo de voz y el modelo de voz desde el disco

Mientras ella habla con su propia voz, el Ear sigue escuchando: una voz más fuerte que lo que
queda de su eco la pausa en aproximadamente un cuarto de segundo (el tiempo `barge` del preset
en `agent/voice_mode_settings.py`), y si las palabras siguen, la interrumpen. Un "ajá", "sí" o
"claro" corto (`is_backchannel`) la deja continuar; su propio eco (`is_self_echo`) y los
sonidos fantasma se descartan. Una respuesta cortada se guarda como lo que se escuchó, más la
marca `[interrumpida por la persona]`, que `agent/voice_brain.py` quita de lo que lee el modelo
(una nota dice dónde la cortaron). Smart Turn v3.2 puede terminar un turno antes, sus labios
siguen la envolvente de volumen de 20 ms del Mouth, `FramePace` evita que un servidor detenido
cierre la sesión, y las respuestas habladas sin herramientas omiten el barrido de procesos
huérfanos Tier-2. Con la voz del navegador los turnos siguen siendo semidúplex. El Ear, el
botón Mic, el agente Whisperer y Video-Analyzer cargan primero el modelo de faster-whisper
desde esta computadora (`whisperer.local_model_source`); con una ruta IPv6 rota las primeras
palabras habían esperado 170 s. Consulta [Modo de voz](../voice-mode.md) y el
[registro de la versión v1.101.0](../changes/2026-12-03-v1.101.0.md).

## Incluido desde v1.100.0 — Steering y respuestas del modo de voz oración por oración

Mientras corre una solicitud del chat, el cuadro de mensaje sigue abierto: Enter pone un
mensaje en la cola de `agent/steering.py` y el ejecutor de Multi-Turn lo lee en su
siguiente paso (consulta [Steering](../steering.md)). En el modo de voz con Multi-Turn
desactivado, un turno hablado toma la vía de conversación (`agent/voice_brain.py`): la
respuesta pasa por `agent/voice_speakable.py` (divide en oraciones y quita lo que no debe
leerse) hacia el Mouth residente (`agents/talker/voice_mouth_worker.py`), que dice cada
oración con Kokoro en la tarjeta gráfica o, si no, con Supertonic en el procesador; si no,
la página usa la voz del navegador. Las tramas de voz llegan a la página por
`/ws/voice-mode/` y suenan con Web Audio. Las versiones instaladas hablan con la voz del
navegador mientras los archivos de voz no se empaqueten. Con Multi-Turn activado, un turno
hablado sigue pasando por la cadena completa. Consulta [Modo de voz](../voice-mode.md) y el
[registro de la versión v1.100.0](../changes/2026-12-01-v1.100.0.md).

## Incluido desde v1.99.0 — Modo de voz, configuración guiada de xaiht.org y nombres canónicos

**Hablar** (entre Mic y Enviar, o Ctrl+Alt+V) mantiene una conversación sin manos por
`/ws/voice-mode/`: el navegador envía tramas de 16 kHz sólo durante el turno del
usuario, el Ear residente en el Python incluido (`agents/whisperer/voice_ear_worker.py`:
Silero VAD y faster-whisper) decide el fin del turno, y las palabras pasan por el
formulario normal del chat, nunca por una segunda vía de envío. El proceso web no
importa ninguna biblioteca de voz y el audio nunca se escribe en disco. La página local
de Remote-Controller empieza con la configuración del teléfono en xaiht.org. El
ejecutor de Multi-Turn resuelve un nombre corto o con otras mayúsculas a la herramienta
vinculada antes de que Ask Execs, el bloqueo del tutorial en vivo, la deduplicación y
las cuotas lo evalúen. Consulta [Modo de voz](../voice-mode.md) y el
[registro de la versión v1.99.0](../changes/2026-11-30-v1.99.0.md).

## Conversaciones desde el teléfono · revisión del 23 de noviembre

El sitio **xaiht.org → Tlamatini-RC** envía instrucciones a una cuenta local
autorizada y lista mediante XT y Remote-Controller; conserva recibos y respuestas
al recargar. El sitio no inicia aplicaciones ni captura el micrófono del teléfono.
**Ask Execs es selectivo**: Monitor Netstat no pide autorización. HTTPS protege el
transporte, pero el sitio procesa el contenido; no hay cifrado de extremo a extremo
ni poscuántico en esta ruta. La instrucción/respuesta, recarga y aparición de permiso
se comprobaron en un teléfono con la cuenta inglesa; denegación y cancelación
siguen pendientes. Consulta [uso, límites y evidencia](../changes/2026-11-23-hosted-remote-prompts.md).

## Ruta actual: Canvas con varios documentos

El [contrato de pestañas](../changes/2026-11-21-canvas-document-tabs.md) reúne
identidad, guardado, contexto explícito y evidencia sin cambiar la versión.
Para modificarlo, lee [frontend](frontend.md), [arquitectura](architecture.md)
y [riesgos conocidos](gotchas.md). Para usarlo, consulta
[editar el Canvas](../canvas-editing.md), [Markdown](../markdown-canvas.md),
[PDF](../pdf-canvas.md), [actualizar desde disco](../canvas-refresh.md) e
[Interactor](../interactor.md). Los registros históricos inferiores conservan
los contratos y resultados de su fecha; el contrato actual admite hasta 32
documentos y separa expresamente las pestañas abiertas del contexto elegido.

## Incluido desde v1.96.1 — Comandos de voz sale del Catálogo de prompts

- La sección **Comandos de voz** sale del Catálogo de prompts: el botón de micrófono junto a Enviar la sustituye. La migración 0228 oculta sus dos tarjetas (prompts 121 y 122) sin renumerar, y el catálogo empieza ahora por Primeros pasos.
- Incluye el trabajo de Tlamatini-RC publicado como v1.94.0, v1.95.0 y v1.96.0: control remoto alojado, sincronización de aprobaciones y endurecimiento. [Remote-Controller](../remote-controller.md).
- El modelo predeterminado de Talker es `legraphista/Orpheus:latest`. [Cambios completos](../changes/2026-11-21-v1.96.1.md).

## Incluido desde v1.93.5 — Selección del canvas, voz continua y ejecución correcta

- **Explicar selección** usa el texto sin guardar seleccionado al pulsar el botón, conserva el borrador del chat y funciona con cualquier combinación de casillas, incluso sin Live editor. Una selección pequeña no requiere enviar todo el archivo. [Canvas](../canvas-editing.md).
- La voz puede continuar al cubrir o minimizar la ventana. El navegador reintenta los fragmentos interrumpidos y puede entregar el texto restante a la voz del equipo Windows. Detener y silencio siguen bajo tu control. [Voz](../voice-playback.md).
- Executer devuelve el resultado cuando termina el comando principal aunque un programa lanzado por separado siga abierto. Los programas ejecutados directamente siguen esperando su finalización. [Corrección y evidencia](../changes/2026-11-12-executer-output-capture.md).
- Torrenter incorpora ordenación y progreso más claros; el asistente de cuentas y las [consultas de directorios permitidos](../available-directories.md) tienen rutas definidas. [Cambios completos y pruebas](../changes/2026-11-12-v1.93.5.md).

## Incluido desde v1.92.4 — Versiones coincidentes, identidad explícita y Markdown legible

El compilador combinado anticipa el número que informará cada edición antes de compilar, fija una versión común, ejecuta las parejas Privada/Pública en paralelo con `--self-modify` y archiva los ZIP verificados por edición, modalidad y minuto. El registro identifica la modalidad incorporada en el paquete. La preparación de dependencias usa cachés aisladas dentro de ubicaciones de la aplicación y se detiene si no existe un entorno válido. El Markdown legible con controles aislados se abre conservando sus bytes; el contenido binario sigue rechazándose. Consulta las [notas de 1.92.4](../changes/2026-11-08-v1.92.4.md).

## Conservado de v1.92.3 — Descargas, actualizaciones y aislamiento de compilaciones

Torrenter permite gestionar las descargas de cada cuenta desde el chat y el panel de control agéntico. El Editor en vivo y Terminater admiten hasta 250 WPM. El actualizador distribuye el desinstalador y conserva la bóveda. Cada compilación mantiene un bloqueo sobre el entorno de Python correspondiente a sus dependencias. Consulta el [registro de v1.92.3](../changes/2026-11-01-v1.92.3.md).

## v1.91.1 — Prompt Flow fixes and short tool names

**v1.91.1** was the English release of that date (2026-10-27). Its annotated tag resolves to
`9915938a` and was present on origin; it was published on GitHub as the then-Latest
release, replacing v1.91.0 (published 2026-10-23). It is a patch release: no agent,
tool, skill or migration was added, so the catalog stays **86 workflow agents, 67
wrapped chat agents, 110 built-in tools, 29 skills and 220 migrations**.

- **Prompt Flow history:** every chain loads the history of the request's own
  `conversation_user_id`; a Prompt Flow run uses only its own in-memory history.
- **YES/NO Decisions:** an `equals` Decision accepts an answer that opens with the
  value (`## YES - ...` equals `YES`; `Yesterday` does not), and the Prompt before it
  asks for that short answer alone on the first line.
- **Usage:** a Prompt Flow run is recorded for the account that owns it.
- **Telegrammer:** "using the bot ..." anywhere in the request (outside quoted values)
  sends as the bot; an explicit `provider` still wins.
- **Short tool names:** a wrapped agent called by its short name (`terminater`) is
  resolved to `chat_agent_terminater` and logged as `[TOOL-ALIAS]`.
- **Prompt Flow tab title:** an Untitled flow shows the name of its file.

See the [v1.91.1 release record](../changes/2026-10-27-v1.91.1.md).

## Carried from v1.91.0 — Live Editor and Terminater configuration

**v1.91.0** was the release of 2026-10-23. Its existing annotated tag
resolves to `a771d27c` and is present on origin. The catalog remains **86 workflow
agents, 67 wrapped chat agents and 110 built-in tools** (21 + 67 + 12 + 10), with
**29 skills and 220 migrations**. The frontend has **64 JS modules and 29 CSS
files** in the counted `static/agent/js` and `static/agent/css` directories.

**Config → Live Editor & Terminater** opens one dialog with Live Editor,
Terminater and Voice tabs, also available from the canvas and terminal Settings
buttons on the chat and control-panel surfaces. Saved account preferences control
real action pacing, teaching suggestions, shell defaults, manual Enter, waits and
narration; editor/terminal appearance stays local to the account and browser.
Presets and previews are drafts until Save; Stop, mute and tab access are immediate.

Migration **0220** stores account preferences and revisions. One TerminalHub applies
them across chat, ACP and Prompt Flow; legacy explicit flow values remain compatible.
Speech uses the shared browser queue, selects one focused tab and can wait for a
real completion receipt before typing. User interruption wins and private input is
not narrated. The offline editor bundle and runtime/source carriers include the new
UI and backend modules.

Source evidence on October 23: **17/17 visible browser checks passed; 929 of 931
regression tests passed**, with two existing README documentation assertions failing
before this documentation sweep. These are dated source results, not a new installed
package acceptance. v1.91.0 was published on GitHub on 2026-10-23.
See the [release record](../changes/2026-10-23-v1.91.0.md) and
[settings guide](../interaction-settings.md).

## Carried from v1.90.0 — editable canvas and Interactor


The v1.90.0 source line had **86 workflow agents, 67 wrapped chat agents, 110 built-in tools (21 direct/module + 67 wrapped + 12 ACPX/Skills + 10 supervisors), and 219 migrations** after migration 0219. Interactor added a module/tool, not an Agent. The annotated tag resolves to `ebc5c3b4` and its GitHub release was published on 2026-10-22. Later commits in that line carried the account wizard’s local Notifier checkpoints. This section preserves v1.90.0 history; current configuration and counts are described above. Dated source and frozen runs remain separate.

- **Editor:** `agent_page_editing.js` owns the CodeMirror document, dirty baseline, encoding and save snapshot. `agent_page_canvas.js` owns load/refresh generation and cancellation. Markdown Preview and Source share the buffer; HTML/SVG remain inert source; PDF saving copies the original PDF. Never read a hidden compatibility element instead of the editor.
- **Native files:** `canvas_file_views.py` and `native_dialogs.py` provide local Save As/read/save. Authentication, CSRF, loopback-only host access, account/session-bound capabilities and full revision checks prevent a browser name from becoming an arbitrary host path. Existing Windows replacement preserves metadata; DB backup/restore mechanics are unchanged.
- **Interactor:** `agent/interactor/` connects the synchronous tool loop to the browser through session-authenticated `ws/interactor/`. Server-issued tab identity travels through ContextVar; bounded commands and receipts verify document/revision and full buffer. Browser messages acknowledge/access/stop; they cannot request arbitrary host-path commands.
- **Tutor:** read fresh unsaved text, type a small segment, guide the next field and end mutations for the turn. Continue begins a fresh chat/read. Prepared choices match locally, with no per-key model call. User input and Stop win; hidden tabs pause with bounded recovery rather than repeating edits.
- **Carriage:** migration 0218 seeds the Tool/catalog rows; `tool_gate_table()` supplies binding, Compact selection and cost labels. The offline editor bundle, Interactor browser files, frozen imports and source/static inventories must travel together.
- **Intent:** password input is not ownership of every command; a wizard email field or DONE reply is not notification consent. Preserve genuine user-runs tutorials. The catalog wizard uses createsuperuser and therefore creates an administrative account.

Contracts and evidence: [v1.90.0](../changes/2026-10-22-v1.90.0.md), [Canvas editing](../canvas-editing.md), [Interactor](../interactor.md), [Account wizard](../user-creation-wizard.md). Source/frozen rendering tests do not certify a rebuilt installed executable.


> **Carried from v1.88.0 (tagged 2026-10-20):** [Terminater](../terminater.md) (workflow agent #86 and the Terminals area) and a private release that carries the builder's own data. Counts: 86 workflow agents, 67 wrapped chat agents, 109 built-in tools, 217 migrations. See the [v1.88.0 release record](../changes/2026-10-20-v1.88.0.md) and the change records [Terminater](../changes/2026-10-19-terminater.md) and [private-release data](../changes/2026-10-19-private-release-data.md).


- **[v1.88.0 release record](../changes/2026-10-20-v1.88.0.md)** — Terminater, the Terminals area, the data-bearing private release, release facts (tag `83e0cbe6`, work in `6e129563`), counts and evidence.
- **[v1.87.0 release record](../changes/2026-10-18-v1.87.0.md)** — the 85-agent catalog, the recoverable Uninstaller, the smaller payload.
- **[v1.85.0 release record](../changes/2026-10-16-v1.85.0.md)** — Refresh, Views/Reset, centered avatar, implementation matrix, current counts and dated evidence.
- **[Interactor live editor tutor](../interactor.md)** — module-based unsaved-buffer reads, visible typing, learner handoff, local field completions and native saving; shipped in v1.90.0.
- **[Canvas Refresh](../canvas-refresh.md)** — original-source rereading, state feedback, Markdown/PDF preservation, cancellation and visible verification.
- **[Terminater](../terminater.md)** — visible, user-supervised terminals (workflow agent #86, `chat_agent_terminater`, the Terminals area on three pages, the 8th Prompt Flow Panel operation): typing rules, actions, hub/WebSocket/loopback API, verdict words, carriage, the `check_terminater` build gate. *New in v1.88.0.*
- **[2026-10-19 Terminater record](../changes/2026-10-19-terminater.md)** and **[private-release data record](../changes/2026-10-19-private-release-data.md)** — what changed, defects found while validating, dated evidence and its limits; the private (keyed) release now carries every External MCP server of the install and the whole `data.keys`.


> **HEADLESS IS FORBIDDEN. ALL EXECUTION MUST BE VISIBLE.** Every automated test, command, diagnostic, script, build, agent, prompt and browser must run in a visible, forked foreground window on Angela's real desktop. Use visible CMD/PowerShell consoles and headed browsers (`headless=False`); keep output on screen and monitor live. No hidden/background execution, including CI or quick checks. If visibility cannot be confirmed, do not run. Mandatory policy: [visible execution](../../TestsVisiblesAndVisibleExecutionFromClaude2Codex.md).

> **Developer/product boundary (Angela, 2026-09-27):** these visibility requirements govern development and verification. They must not create extra windows, steal focus or expose internal diagnostics in the shipped UX. Direct chat dictation keeps status in chat and uses only Tlamatini's main console/log.

This directory holds the specialized onboarding documents that back the root `CLAUDE.md`. The root file imports each of these via `@docs/claude/<name>.md` so that every assistant session loads the full set automatically.

- **[Usage dashboard](../usage-dashboard.md)** — About → Usage, actual credits/refill, plan-sensitive layouts, rolling cloud versus local recorded activity, unavailable fields, refresh/privacy, packaging and 2026-10-10 source verification.

One-line descriptions:

- **[Whole-site appearance and resize sweep](../changes/2026-10-11-ui-sweep.md)** — complete HTML/resize inventory, shared theme ownership, visible 25–400% zoom and pane/dialog/commentary checks, source validation and local evidence.

- **[Setup windows](../setup-wizards.md)** — the shared Installer/Uninstaller window (`setup_wizard.py`), its recovery transaction (`setup_recovery.py`), Windows-state scope (`setup_windows.py`), logs, preservation contract and the dated visible campaign (2026-10-11/12, shipped in `v1.82.0`); research and primary sources in [setup-lifecycle-research.md](../setup-lifecycle-research.md).

- **[Markdown canvas](../markdown-canvas.md)** — `.md` / `.markdown` Preview/Source in the chat canvas, vendored Marked + DOMPurify, source-preserving Copy / Use as context / Save, packaging and 30/30 visible verification (2026-10-11, shipped in `v1.82.0`).

- **[../build-root-assets-verification.md](../build-root-assets-verification.md)** — shared required-file build carrier, missing voice-helper repair, update/rebuild inclusion checks and dated verification limits.

- **[../dependency-coverage-audit.md](../dependency-coverage-audit.md)** - whole-repository Python dependency coverage, required manifests, private ESPHome runtime boundary and visible regression checks.

- **[../chat-microphone-design.md](../chat-microphone-design.md)** — direct Whisperer chat dictation: user steps, Config → Mic automatic Send/editable draft choices, capture preferences, host microphone, windowless worker/main logging, gate/ASR/configuration, authenticated protocol, packaging, troubleshooting and dated verification.

- **[../visual-analysis-errors.md](../visual-analysis-errors.md)** — strict configured image/video models, accumulated themed errors, preserved retries/recovery routes, PDF context behavior and visible verification.

- **[../model_configuration.md](../model_configuration.md)** — all 38 model/engine/voice settings, 21 agent mappings, defaults, inheritance, API, compatibility, frozen/source paths and release checks.
- **[../model-configuration-verification.md](../model-configuration-verification.md)** — dated source/frozen/installed execution evidence and its limits.

- **architecture.md** — Configuration, system prompt & identity, **Compact mode** (`context_fitter.py`: every request fitted to the model's REAL window, 2026-10-01, `v1.74.0`; since 2026-10-02 (`v1.75.0`) a real toolbar **switch** — `compact_mode.py` + `CompactState` — that rewrites the real Configure rows, locks ON for a model that cannot hold everything activated, prices every row, and reads ONE gate list, `tools.tool_gate_table()`; since 2026-10-08 a model's verdict (`compact_mode.VERDICT_KINDS`) only updates the box and never re-measures), **Self-Knowledge & Self-Modification** (`Tlamatini.md` → `{self_knowledge}` injection, optional `TlamatiniSourceCode/` self-modify tree — generated fresh by `copy_source_assets.py` on `build.py --self-modify`, loaded-context priority) and **The Self-modify switch** (2026-10-03: a toolbar box rendered only where self-modify exists — always in a source run, a frozen build only with `--self-modify` — ON by default, locked OFF when the model cannot hold the self-knowledge document), the Five Layers of the system, application log (`tlamatini.log`), doc generation pipeline, **`agent/services/` layer** (response post-processing + agent contracts + flow compiler), database models. Also the **Prompt Flow Panel runtime** (separate WebSocket, per-run isolation, version 2 static notes and legacy input migration). Also the **binary-content guard for context loading** (`agent/rag/binary_guard.py`) — byte-level binary detection that drops binary files from the embedding chain and logs every omission as `--- [BINARY-GUARD]` in `tlamatini.log`. And **the REAL context gauge** (2026-09-28, `v1.72.1`): Ollama's own `prompt_eval_count` on the ring, the at-rest probe of the next request, and exact byte accounting in one-shot and Multi-Turn. And **chat history and the Drop button** (2026-09-30): the history the model reads is the `AgentMessage` table, re-read on every request, so dropping a card's row makes her forget it with no reconnect. And **the Model Brain** (2026-10-08, `v1.76.0`): every model's sampling, thinking level and `num_ctx` from formal sources (`model_brain.py` + `model_profiles.json`), the learned-profile cache, `BrainChatOllama`, and the sampler triple kept as the legacy set used only with `model_brain: off`. And **console colours and the console TYPE** (2026-10-08): the window is painted by level while `tlamatini.log` stays plain text, and startup logs which program draws the window.
- **multi-turn.md** — Multi-Turn mode, **waiting for an agent until it finishes or shows no sign of life** (v2.3.2), the **line in the chat that names the agent she waits for** (2026-12-31), **full-surface tool binding** (every enabled tool/agent/skill is bound — the fix for the starved-operator loop — plus the system-prompt + `keep_alive` cost trims), **Step-by-Step mode** (`step_by_step_enabled`, one-action-at-a-time runtime modifier), short follow-up message scoring, "Create Flow" pipeline (now backend-normalized via `/agent/flow_from_tool_calls/`), what a dropped message means for Multi-Turn (2026-09-30), **Multi-Turn on a small model** (with the Compact mode box ON it binds exactly the rows the user ticked; the self-knowledge document rides only while the Self-modify switch is ON and the model can hold it), the **Model Brain in the tool loop** (2026-10-08: `BrainChatOllama` hands a thinking model its own reasoning back between the tool calls of one answer; the self-healing watchdog stays), unified section format used by Parametrizer.
- **exec-report.md** — The Exec Report feature end-to-end: scope map, capture/render pipeline, strict ordering contract, styling, how to add a new agent to the report (capture is automatic for EVERY Multi-Turn agent since 2026-06-07), and the **deterministic verdict engine** `agent_verdict.py` whose ordered rules classify a CLOSED five-set status vocabulary from the agent's own `INI_SECTION` self-report, which OUTRANKS the process exit code. Diagnostic/work-completed rows are green; degraded/not-done/error rows are red; `test_status_vocabulary.py` prevents invented tokens and numeric-status regressions. Since v2.3.2 it also covers rows that follow their run to the end (RUNNING / STOPPED) and errors an agent only logged.
- **agents.md** — Backend Agent Contract registry (`agent/services/agent_contracts.py`), 8-step guide for creating a new workflow agent, naming convention transforms, agent lifecycle, connection fields, catalog of all 95 agent types (including PPTXer, PDFer, LaTeXer, NetSpeed-Calculator, and Googler's structured dork/file-discovery surface), FlowCreator AI skill, FlowHypervisor monitoring.
- **[Archivos poscuánticos](../post-quantum-agents.md)** — KyberKeyGen, KyberEncryptor, KyberDecryptor, KyberSigner, KyberVerifSign y KyberCertIssuer. Consulta los [nombres en stdio y chat](../../TLAMATINI_MCP.md), los [contratos de Parametrizer](multi-turn.md), el [informe de ejecución](exec-report.md) y la [evidencia de verificación](../verification/2026-12-11-post-quantum-agents.md).
- **acpx.md** — ACPX (Agent Communication Protocol eXtension): authoritative definition, the 14-agent registry with transport profiles, all 12 LLM-facing tools, canonical flows (spawn-and-go, multi-CLI relay, harvest-transcript, skill-routing), runtime drain mechanics, permission model, the **ACPX toolbar toggle** (per-request enable/disable via `agent.acpx.filter_acpx_tools()`, defaults to OFF), and the "when the user says ACPX" decision matrix. (Note: the **External MCP** supervisor tools are a separate surface — NOT ACPX tools, NOT gated by the ACPX checkbox — documented in `mcp-tools.md`.)
- **mcp-tools.md** — How to add a new MCP-backed context provider, a unified-agent tool (registered in `tools.tool_gate_table()`, the ONE gate list binding, Compact mode and the Configure-dialog prices read; while Compact mode is ON a gate with no Tool row reads OFF), a wrapped chat-agent tool, **OR** a Skill (`agent/skills_pkg/<name>/SKILL.md` driven by `SkillHarness`); the **External MCPs** config-driven universal MCP client (`external_mcp_manager.py` + sanitized/preserved `external_mcps.json`, 4 transports, 10 supervisor tools, private runtime provisioner, inactive Memory/Sequential-Thinking defaults, the "External ▸ MCPs" dialog + 4 endpoints, the bulletproof contract, MCP Doctor, the `adding-external-mcp` lifecycle skill, and the contrast vs `Mcp`-model checkboxes / ACPX / inline per-agent clients); plus the hardcoded-assumption warnings around `factory.py` and the MCP UI; plus the **ACPX-Skills navbar dropdown** (Browse / Configure / Diagnostics / Reload — admin surface for the 29 SKILL.md packages).
- **[Catálogo de prompts](../prompt-catalog.md)** documenta las 136 tareas visibles, los campos, las actualizaciones por coincidencia exacta y las pruebas de Playwright en Chrome.
- **frontend.md** — the shared site theme and the five pane dividers (`ui_tokens.css` / `ui_shell.css` / `ui_splitters.css` / `ui_splitters.js`, 2026-10-11, shipped in `v1.80.0`); the Markdown canvas (`agent_page_markdown.js`, shipped in `v1.82.0`); the page-wide file-drop router (`file_drop_router.js`, 2026-10-14) and the docked avatar that follows both composer dividers (2026-10-13), both shipped in `v1.83.0`; **About ▸ Usage** (`usage_dashboard.js`) and the message box that shrinks when the avatar is undocked (both 2026-10-10, shipped in `v1.78.0`); direct microphone UI and avatar handoff; the Copy + **Drop** buttons on every chat card (2026-09-30); the toolbar's **Compact mode** box (`model_capacity.js`), the per-row prices in the Configure dialogs (`compact_costs.js`) and the **Self-modify** box (`self_modify_switch.js`, rendered only where self-modify exists); the Model Brain's **Auto-tuning** dialog after Config ▸ Models ▸ Save (`model_brain_tuning.js`, 2026-10-08) and the PDF progress dialog's **Failed** step; all 59 JavaScript modules (25 chat + 15 ACP + 1 ACP entry + 15 shared + 1 welcome + 2 Prompt Flow Panel); the **chat navbar layout** (since 2026-09-25: **Panels** = Agentic Control Panel / Prompt Flow Panel / Admin Panel, and **Configure MCPs / Configure Agents** live in **Config**; the old MCPs / Agents / Admin menus are gone) and the one menu re-arm path `restoreMenuControlsAfterOperation()`; the **ACP flow-editor toolbar** (`acp-editor-tools.js`: Undo/Redo, Configure, Duplicate, Delete, Starters, Flow settings, zoom/Fit, agent search) and the edit lock `ACP.canEdit()`; the **Prompt Flow Panel** page (`.fpmt`, User Input/static User Commentary split, mixed-style floating editor and 5–95% Run output divider); the centralized dialog theme + dismissal policy (**since 2026-08-16 Escape dismisses EVERY dialog and means exactly what the titlebar ✕ means, while an outside click still never dismisses**; the dispatcher activates each dialog's own dismiss control, so Deny / resolve-false / scroll-unlock / sealed-updater-refusal all survive; `closeOnEscape: false` is a forbidden pattern, and the themed `tlmAlert` / `tlmConfirm` popups replace the last native `alert()` / `confirm()` calls); long-operation navigation locks; safe update-note rendering; chat and ACP modules; the **ACP Canvas DOM Contract** (now zoom-aware: every pointer delta is divided by `ACP.zoom`); and the shared Flow Compiler pipeline.
- **[../prompting-flow-designer.md](../prompting-flow-designer.md)** — *(NOT in this directory; consult-on-demand; ships to users beside the executable)* The **Prompt Flow Panel** user and maintainer guide: eight executable operations (seven prompting plus Terminater, on `main`), static User Commentary (inline rich text, a floating selection toolbar, all-border resizing, no configuration dialog and automatic containment without internal scrollbars), version 2 `.fpmt` files and version 1 User Input migration (and why `.pmt` stays with the system prompts), the 5–95% Run output divider with independent scrolling, shortcuts, playback/pause/stop semantics, per-run isolation, tests and release/self-modify carriage. Its filename keeps the first draft's name because `build.py`, `build_runtime_assets.py` and `copy_source_assets.py` reference that exact path.
- **gotchas.md** — Claude API client, build/packaging/linting commands, versioning quick-map, known hardcoded assumptions (items 22-38: a small model gets a COMPACT request; Compact mode rewrites the REAL Configure rows and a new built-in tool goes into `tools.tool_gate_table()`; the self-knowledge is a switch and dev mode always has it; `build.py` erases `db.sqlite3` and wipes `dist/`; the sampler keys are the legacy set and the stall clocks are gone; two accounts in one browser share one session cookie; a model's verdict never re-measures; the `v1.76.0` tag sits one commit before the Model Brain commit; Claude Code sets `NO_COLOR` and Windows Terminal is the default console; fixed chat lines are recognised by their words; an in-app update keeps the old `Uninstaller.exe`; the `v1.78.0` tag sits one commit before the Usage commit and its GitHub title still says v1.77.0; `v1.83.0` carries `91ff8453`, `63a62cc1` and `a2914019`, and no `v1.81.0` tag exists; one listener claims every dropped file; a registry read from a development console can differ from what an Explorer-launched process sees), roadmap of recommended new agents, work-style preferences for AI assistants. (The dated fix log that used to live here was split out into `recent-fixes.md` — see below.)
- **recent-fixes.md** — *(NOT auto-imported; consult-on-demand)* The chronological "Recent Fixes / Gotchas" log: dated "do NOT revert this / keep these surfaces aligned" contracts for ACPX, the Flow Compiler, the planner, the Exec Report pipeline, the ACP canvas, wrapped chat-agent parsing, the desktop-UI agents, `prompt.pmt`, `regen_secrets.py`, the logging filters, and more — newest first: **2026-10-16** (v1.85.0, Views/Reset and centered avatar), **2026-10-15** (canvas Refresh), **2026-10-14** (v1.83.0 released; one smart listener recognises every file dropped on any page), **2026-10-13** (the composer divider shrinks the docked avatar), **2026-10-12** (v1.82.0 published; the setup windows recover; a wrongly worded image/video request no longer raises the fatal dialog), **2026-10-11** (Markdown files open as a page; Video-Analyzer transcribes web links; the whole-site theme and resize sweep), **2026-10-10** (About ▸ Usage reports real balances; v1.78.0 published, the message box shrinks when the avatar is undocked, Image-Interpreter takes a comma-separated list), **2026-10-09** (first-person chat lines, the uninstaller keeps `Templates/`, the full v1.77.0 sweep), **2026-10-08** (the Model Brain replaces the stall timers; the console is coloured by level and knows its host; two chat pages on two models no longer ping-pong and a refused PDF says why; LaTeXer's `.DEGRADED.pdf` naming and region repair), **2026-10-07** (Mover preserves destinations; LaTeXer verifies the delivered PDF and reports layout overflow; the Windows access scripts include the real agent interpreters), **2026-10-05** (the uninstaller no longer fails on its own `Uninstaller.exe`; a time limit on the context sidecars' own Ollama calls), **2026-10-04** (graphical rich-text commentary, Run output resizing and the full documentation/PDF/PPTX refresh) and **2026-10-03** (the static User Commentary/User Input split, automatic containment without internal scrollbars, the four-stop-sequence limit and the Self-modify switch) and **2026-10-02** (the Compact mode switch, shipped in `v1.75.0`). It was split off `gotchas.md` (and removed from the `@`-import set) so every session's auto-loaded context stays lean. **Read it before modifying or reverting code in any of those subsystems**, and prepend new fix entries there.
- **`docs/external_mcp_bulletproof_architecture.md`** — *(NOT in this directory; NOT auto-imported; consult-on-demand)* The original design contract for the **External MCPs** universal client: 4 transports, lazy background connect, negative cache, and "never crash / never hang the chat build" invariants. Read it with `mcp-tools.md` and the 2026-08-15 section of `recent-fixes.md`, which extend the design to 10 supervisors, private runtimes, default seeding/tombstones, and public/private catalog separation.

- **[PPTXer styles and visibility](../../Tlamatini/agent/agents/pptxer/STYLES.md)** — Canonical guide for 36 named treatments, the 12 explicit styles, 17 font pairings, complete-text pagination, native audit interpretation, dated verification scope, reproduction commands, and disposable output cleanup.

- **[PDFer signature collection](../../Tlamatini/agent/agents/pdfer/STYLES.md)** — Canonical guide to 24 explicit styles in five families, the separate 20-theme semantic classifier, catalog mode, configuration precedence, vector artwork, output/audit fields, long-text handling and reproducible validation. Preview assets are optional ignored outputs. Integration details: `agents.md`, `architecture.md`, `multi-turn.md`, `exec-report.md`; dated evidence: `recent-fixes.md`.

- **[LaTeXer signature collection](../../Tlamatini/agent/agents/latexer/STYLES.md)** — Canonical guide for all 30 styles, six families, eight independent structures, engine-free discovery, screen/print and cover controls, LaTeX body helpers, output contract and real-engine verification. Integration details are in `agents.md`, `architecture.md`, `multi-turn.md`, `frontend.md` and `exec-report.md`; the 2026-09-15 entry in `recent-fixes.md` records the validation snapshot.

Read order when joining the project cold: root `CLAUDE.md` → `architecture.md` → `multi-turn.md` → `exec-report.md` → `agents.md` → `acpx.md` → `mcp-tools.md` → `frontend.md` → `gotchas.md`. Then consult `recent-fixes.md` on demand whenever you touch one of the subsystems it covers.

## Desktop control and flow contracts — 2026-09-15

Mouser now resolves explicit physical, window and screenshot coordinates; Keyboarder binds Unicode/key delivery to a verified window; Shoter publishes capture geometry. `input_sent` is delivery evidence, not application success, and a failed or interrupted input segment must be observed before replay.

Parametrizer derives its parser registry from current contracts and validates complete typed mappings. FlowCreator selects from all 95 installed agents and validates the generated graph before publishing; FlowHypervisor separates execution, kill and observation relationships and uses current desktop receipts/timing. GUI-Manager remains design only.

See [configuration, examples and limitations](../desktop-input-and-flow-contracts.md), the [complete generated coverage inventory](../agent-coverage.md), and the [GUI-Manager design](../GUI-Manager-design.md).

- **[Windows flow files](../windows-flow-files.md)** — `.flw` / `.fpmt` registration, repair, ownership-aware removal, Default Apps, source/frozen startup, authenticated file handoff, chat routing and visible validation (2026-10-04, shipped in `v1.76.0`).

- **[October 4 release validation](../changes/2026-10-04-release-validation.md)** — installation repair, owned-worker cleanup, source/frozen panel and agent checks, real model execution, package evidence and explicitly blocked cases.
