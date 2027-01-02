<!--
Tlamatini — "one who knows"
Created by Angela López Mendoza · @angelahack1
Tlamatini Author Banner — do not remove
-->


## Conversaciones desde el teléfono · revisión del 23 de noviembre

El sitio **xaiht.org → Tlamatini-RC** envía instrucciones a una cuenta local
autorizada y lista mediante XT y Remote-Controller; conserva recibos y respuestas
al recargar. El sitio no inicia aplicaciones ni captura el micrófono del teléfono.
**Ask Execs es selectivo**: Monitor Netstat no pide autorización. HTTPS protege el
transporte, pero el sitio procesa el contenido; no hay cifrado de extremo a extremo
ni poscuántico en esta ruta. La instrucción/respuesta, recarga y aparición de permiso
se comprobaron en un teléfono con la cuenta inglesa; denegación y cancelación
siguen pendientes. Consulta [uso, límites y evidencia](docs/changes/2026-11-23-hosted-remote-prompts.md).

## Regla obligatoria de paridad — Angela, 2026-11-08

**TLAMATINI-SPANISH DEBE EJECUTARSE COMPLETAMENTE Y DE FORMA DETERMINISTICA EN TODO DE FORMA IDENTICA QUE TLAMATINI-ENGLISH**
Esta regla se aplica a prompts, agentes, herramientas, interfaces, instalación y
flujos completos. Traducir no autoriza añadir esperas, confirmaciones, pasos,
restricciones ni mecanismos distintos. Conserva las mismas acciones, orden,
puntos de interacción y resultados. Solo adapta el idioma y la identidad propia
de cada edición (rutas, ejecutable, puertos y sesión), sin cruzar instalaciones.
Compara contra el comportamiento inglés y verifica visualmente los flujos
interactivos afectados. Una prueba de clasificación o un lanzamiento aceptado no
acreditan que la operación real haya terminado. No declares paridad completa si
solo comprobaste una parte. Esta instrucción prevalece sobre preferencias de
traducción anteriores que introduzcan diferencias de comportamiento.

# Tlamatini instructions for Codex and every coding agent

> Última versión publicada: **[v2.5.3](docs/changes/2027-01-02-v2.5.3.md)**.

## Archivos y firmas poscuánticas

La [guía de los agentes Kyber](docs/post-quantum-agents.md) explica las seis operaciones.
KyberKeyGen genera un par de claves para cada uso. KyberEncryptor y KyberDecryptor
usan ML-KEM-1024 con cifrado autenticado CMS. KyberSigner y KyberVerifSign
usan ML-DSA-87 para las firmas separadas. KyberCertIssuer firma certificados
X.509 de una autoridad privada con ML-DSA-87. Distingue la validez de la firma
de la confianza en la autoridad certificadora.

LegacyBufferKeys (`legacybufferkeys`) usa el formato de búfer anterior. Conserva los nombres exactos en archivos,
herramientas MCP, flujos y documentación. Contrasta las 95 plantillas, los 76
agentes de chat, las 119 herramientas integradas de Multi-Turn y las 111 de
MCP por stdio con sus respectivos registros. Ejecuta `scripts/run_pqc_regressions.py`
para probar el código aislado y revisar la inclusión en automodificación y
actualización. Tras regenerar los documentos, ejecuta
`scripts/check_pqc_documentation.py` para comprobar los nombres que verá el usuario.

## v2.5.3 — Tlamatini conoce Tlachihuani 1.15.1

Pregúntale a Tlamatini por Tlachihuani y responde con los pasos actuales: cómo borrar los archivos de una descarga después de revisarlos en XT, cómo conectar hasta ocho cuentas de xaiht.org en una computadora y cómo actualizar Tlachihuani. Las guías viajan dentro de Tlamatini, y la descarga 2.5.3 las incluye. [Notas de la versión](docs/changes/2027-01-02-v2.5.3.md)

## v2.5.2 — Un trabajo en marcha nunca se corta

Una copia, una compilación o una descarga puede durar horas o días. Tlamatini detiene un programa solo cuando pasó su límite y además lleva tres minutos sin trabajar. Un límite que tú dices en el chat es exacto. Mientras ella espera a un agente, una línea al final del chat dice quién está trabajando y cuánto lleva. Un programa sin fin, como `ping -t`, se detiene solo con Cancelar o Detener. [Notas de la versión](docs/changes/2027-01-01-v2.5.2.md)

### Muestra a quién está esperando

Mientras Tlamatini espera a un agente, una línea al final del chat dice cada 30 segundos, más o menos, qué agente está trabajando, por dónde va y cuánto lleva. La línea nunca se guarda y el modelo no la lee. Cada línea `[CONTEXT]` de `tlamatini.log` lleva ahora la etiqueta de su propio mensaje. Reglas para cambiarlo: [Waiting for an agent](docs/claude/multi-turn.md). [Detalles](docs/changes/2026-12-31-wait-progress-line.md)

## v2.5.1 — Cuando se acaba el tiempo, el programa se detiene

Cuando un agente ejecuta un programa y se cumple su tiempo límite, Tlamatini ahora detiene ese programa y todo lo que inició, también en su propia ventana. Tres límites generales en `config.json` sirven a todos los agentes: `command_timeout_seconds` (24 horas), `quick_task_timeout_seconds` (5 minutos) y `long_task_timeout_seconds` (30 minutos). Para usar otro límite una vez, dilo en el chat o escríbelo en el agente de tu flujo. [Notas de la versión](docs/changes/2026-12-31-v2.5.1.md)

## Guías de Tlachihuani y borrado de archivos

Mantén las guías del controlador en ambos idiomas y el catálogo local al día con [Tlachihuani 1.15.1](https://github.com/XAIHT/Tlachihuani/blob/v1.15.1/docs/releases/v1.15.1.md). **Remove record** conserva los archivos. Para usar **Erase files…**, [revisa cada copia en XT](docs/torrenter.md#file-erasure). Solo la persona frente al equipo puede autorizar la lista. Respeta la carpeta de entrega registrada, incluso si es `content_generated`. El ID del recibo por sí solo no confirma el borrado.

## v2.5.0 — Tlachihuani-Controller conoce y maneja Tlachihuani

Pregúntale a Tlamatini cómo conectar tu teléfono, crear una seña o escribir una píldora de flujo. El nuevo agente Tlachihuani-Controller responde con las guías de Tlachihuani, con los nombres reales de los botones, y hace los pasos que un programa puede hacer. Funciona en el chat, en Compact mode y en tus flujos. Con Ask Execs apagado, nunca pide permiso en el chat. [Notas de la versión](docs/changes/2026-12-29-v2.5.0.md)

## v2.4.1 — Maneja su propia página en todos los modos

Tlamatini ahora puede manejar su propia página del chat con todas las casillas desactivadas, también cuando le hablas en el modo de voz. Ya no dice que necesita Multi-Turn para eso, y se corrige si dice que algo está hecho antes de que lo esté. [Notas de la versión](docs/changes/2026-12-27-v2.4.1.md)

## v2.4.0 — Tlamatini-Controller maneja la página del chat

Pídele a Tlamatini con tus palabras que marque una casilla, abra un menú, lea tu Uso o elija un modelo. El nuevo agente Tlamatini-Controller lo hace en la página y comprueba el resultado. Funciona con Multi-Turn activado o desactivado, en Compact mode y en tus flujos. [Notas de la versión](docs/changes/2026-12-27-v2.4.0.md)

## v2.3.2 — Espera hasta que el agente termina

Tlamatini ahora espera a cada agente hasta que termina. Si el agente no da señales de vida durante tres minutos, deja de esperar y te avisa; puedes cambiar ese límite en `config.json`. Una fila verde en Exec Report ahora significa que el trabajo se hizo, y un agente que no ha terminado dice RUNNING o STOPPED. [Notas de la versión](docs/changes/2026-12-27-v2.3.2.md)

## v2.3.1 — Compact mode usa los agentes que marcaste

En Compact mode, un modelo pequeño podía responder que no puede hacer algo aunque ya habías marcado el agente adecuado. Ahora Tlamatini le presenta al modelo cada agente marcado por su nombre y, si aun así se niega, le pide una vez más que use el adecuado. [Notas de la versión](docs/changes/2026-12-27-v2.3.1.md)

## v2.3.0 — Cada cuenta conserva su propia interfaz

Cierra Tlamatini y vuelve a abrirlo: el chat, el Agentic Control Panel y el Prompt Flow Panel aparecen como cada cuenta los dejó, desde los divisores y el avatar hasta las casillas de la barra y los ajustes de Live Editor & Terminater. Las opciones Restablecer del menú de vista de cada panel, o instalar Tlamatini de nuevo, los devuelven a sus valores predeterminados. [Notas de la versión](docs/changes/2026-12-22-v2.3.0.md)

## v2.2.2 — Tamaño de letra de la consola con Ctrl y la rueda del ratón

Ctrl + rueda del ratón, o Ctrl + dos dedos en el panel táctil, vuelve a cambiar el tamaño de letra de la consola de Tlamatini, también en Windows Terminal. Hacer clic o seleccionar texto allí no detiene el registro ni la aplicación. [Notas de la versión](docs/changes/2026-12-19-v2.2.2.md)

## v2.2.1 — Accesos directos que abren Tlamatini directamente

Los accesos directos del escritorio y de la carpeta de instalación ahora abren Tlamatini-Spanish.exe directamente, sin pasar por conhost.exe. También se crean en equipos restringidos donde PowerShell funciona en Constrained Language Mode. Para obtenerlos, vuelve a instalar con el nuevo instalador o vuelve a crear los accesos directos. [Notas de la versión](docs/changes/2026-12-17-v2.2.1.md)

## v2.2.0 — Selección de placa y verificación del firmware

Elige la placa y el entorno antes de compilar. Los cuatro agentes de hardware informan por separado de la compilación, la carga y la respuesta del dispositivo. ESPHomer guarda las credenciales en un archivo local de forma predeterminada. [Guía de hardware](docs/firmware-development.md) · [Notas de la versión](docs/changes/2026-12-14-v2.2.0.md)

## v2.1.1 — Guía actualizada de la asistente

La guía que consulta Tlamatini distingue los **93 agentes de flujo** de las **131 tarjetas** del catálogo. Corrige las rutas de los menús y archivos, los tiempos de espera y la explicación de los permisos de Ask Execs. [Notas de la versión](docs/changes/2026-12-13-v2.1.1.md)

## v2.1.0 — Cómo distingue Tlamatini la voz del texto

Al usar **Mic** o **Hablar**, Tlamatini recibe el mensaje como voz. Si escribes la misma pregunta, la recibe como texto. Cada corrección conserva su propio origen. La reproducción de la respuesta es independiente y la etiqueta de origen se excluye del historial y de las búsquedas. Consulta la [guía de voz](docs/voice-mode.md) y las [notas de la versión](docs/changes/2026-12-12-v2.1.0.md).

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
petición cortada se envía a medias. Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.105.1](docs/changes/2026-12-09-v1.105.1.md).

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
propio usuario. Consulta [Modo de voz](docs/voice-mode.md),
[Ventanas de instalación](docs/setup-wizards.md) y el
[registro de la versión v1.105.0](docs/changes/2026-12-07-v1.105.0.md).

## Incluido desde v1.103.0 — El botón Guiar: guiarla desde el cuadro de mensaje

Mientras corre una solicitud del chat, el cuadro de mensaje sigue abierto y un botón **Guiar**
(**Steer** en la edición en inglés) aparece junto a Cancelar. Solo se muestra mientras ella
trabaja, está atenuado mientras el cuadro está vacío (entonces un clic muestra un aviso y no
envía nada) y un clic hace exactamente lo mismo que Enter: `chat_steering.js`
(`syncSteerButton()`, `steerFromButton()`) envía las palabras por el mismo `sendFromInput()`,
así que una palabra de alto sigue cancelando y Cancelar conserva su lugar, su texto y su
confirmación. Una conexión perdida lo oculta (`applyDisconnectedSocketUi()` cierra el cuadro).
Consulta [Guiar a Tlamatini](docs/steering.md) y el
[registro de la versión v1.103.0](docs/changes/2026-12-06-v1.103.0.md).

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
(`voice_mode.js`: `yieldVoice()`, `portraitClick()`). Consulta [Modo de voz](docs/voice-mode.md)
y el [registro de la versión v1.102.0-beta.1](docs/changes/2026-12-05-v1.102.0-beta.1.md).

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
palabras habían esperado 170 s. Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.101.0](docs/changes/2026-12-03-v1.101.0.md).

## Incluido desde v1.100.0 — Steering y respuestas del modo de voz oración por oración

Mientras corre una solicitud del chat, el cuadro de mensaje sigue abierto: Enter pone un
mensaje en la cola de `agent/steering.py` y el ejecutor de Multi-Turn lo lee en su
siguiente paso (consulta [Steering](docs/steering.md)). En el modo de voz con Multi-Turn
desactivado, un turno hablado toma la vía de conversación (`agent/voice_brain.py`): la
respuesta pasa por `agent/voice_speakable.py` (divide en oraciones y quita lo que no debe
leerse) hacia el Mouth residente (`agents/talker/voice_mouth_worker.py`), que dice cada
oración con Kokoro en la tarjeta gráfica o, si no, con Supertonic en el procesador; si no,
la página usa la voz del navegador. Las tramas de voz llegan a la página por
`/ws/voice-mode/` y suenan con Web Audio. Las versiones instaladas hablan con la voz del
navegador mientras los archivos de voz no se empaqueten. Con Multi-Turn activado, un turno
hablado sigue pasando por la cadena completa. Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.100.0](docs/changes/2026-12-01-v1.100.0.md).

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
las cuotas lo evalúen. Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.99.0](docs/changes/2026-11-30-v1.99.0.md).

## Contrato actual del Canvas con varios documentos

- Mantener hasta 32 pestañas con identidad y revisión propias; conservar texto,
  deshacer/rehacer, selección, desplazamiento, codificación, destino de guardado
  y estado del visor. La identidad del documento no es la sesión del navegador.
- Abrir o activar no selecciona contexto. Solo las capturas elegidas y aceptadas
  entran al conjunto; editar o Actualizar deja una captura anterior hasta una
  actualización explícita. Guardar no cambia contexto y cerrar la pestaña conserva
  su captura hasta quitarla de la franja.
- Comprobar cambios sin guardar y guardados pendientes en todas las pestañas.
  El navegador decide la advertencia final; no prometer impedir el cierre ni
  recuperar trabajo sin guardar. Ctrl+Tab puede pertenecer al navegador;
  Alt+PageUp/PageDown es la alternativa limitada al Canvas.
- Interactor usa `read`, `documents` y `activate` con revisión de origen y destino
  exacto. Un cambio manual detiene la escritura. Conservar cancelación, rechazo
  de resultados tardíos y aislamiento de cuenta; no aplicar texto a otra pestaña.
- Incluir gestor, estilos, adaptadores y `canvas_documents_context.py` en recursos
  estáticos, importaciones y copia del código. No añadir agentes ni migraciones
  por este módulo. Versión actual publicada: **2.5.3**.

Contrato y comprobaciones: [pestañas del Canvas](docs/changes/2026-11-21-canvas-document-tabs.md)
y [guía de edición](docs/canvas-editing.md).

## Incluido desde v1.96.1 — Comandos de voz sale del Catálogo de prompts

- La sección **Comandos de voz** sale del Catálogo de prompts: el botón de micrófono junto a Enviar la sustituye. La migración 0228 oculta sus dos tarjetas (prompts 121 y 122) sin renumerar, y el catálogo empieza ahora por Primeros pasos.
- Incluye el trabajo de Tlamatini-RC publicado como v1.94.0, v1.95.0 y v1.96.0: control remoto alojado, sincronización de aprobaciones y endurecimiento. [Remote-Controller](docs/remote-controller.md).
- El modelo predeterminado de Talker es `legraphista/Orpheus:latest`. [Cambios completos](docs/changes/2026-11-21-v1.96.1.md).

## Incluido desde v1.93.5 — Selección del canvas, voz continua y ejecución correcta

- **Explicar selección** usa el texto sin guardar seleccionado al pulsar el botón, conserva el borrador del chat y funciona con cualquier combinación de casillas, incluso sin Live editor. Una selección pequeña no requiere enviar todo el archivo. [Canvas](docs/canvas-editing.md).
- La voz puede continuar al cubrir o minimizar la ventana. El navegador reintenta los fragmentos interrumpidos y puede entregar el texto restante a la voz del equipo Windows. Detener y silencio siguen bajo tu control. [Voz](docs/voice-playback.md).
- Executer devuelve el resultado cuando termina el comando principal aunque un programa lanzado por separado siga abierto. Los programas ejecutados directamente siguen esperando su finalización. [Corrección y evidencia](docs/changes/2026-11-12-executer-output-capture.md).
- Torrenter incorpora ordenación y progreso más claros; el asistente de cuentas y las [consultas de directorios permitidos](docs/available-directories.md) tienen rutas definidas. [Cambios completos y pruebas](docs/changes/2026-11-12-v1.93.5.md).

## Incluido desde v1.92.4 — Versiones coincidentes, identidad explícita y Markdown legible

El compilador combinado anticipa el número que informará cada edición antes de compilar, fija una versión común, ejecuta las parejas Privada/Pública en paralelo con `--self-modify` y archiva los ZIP verificados por edición, modalidad y minuto. El registro identifica la modalidad incorporada en el paquete. La preparación de dependencias usa cachés aisladas dentro de ubicaciones de la aplicación y se detiene si no existe un entorno válido. El Markdown legible con controles aislados se abre conservando sus bytes; el contenido binario sigue rechazándose. Consulta las [notas de 1.92.4](docs/changes/2026-11-08-v1.92.4.md).

## Regla obligatoria de versión — todos los proyectos y sesiones, 2026-11-04

Cuando Angela indique X.Y.Z, **asume que X.Y.Z ya está publicada** y úsala
de inmediato en todas partes como la **última versión publicada**. Ese número
es la única versión. No consultes GitHub, etiquetas, paquetes instalados ni el
estado de publicación para decidir cómo nombrarla. No crees versiones separadas
del código fuente, objetivo, pendientes o etiquetadas frente a publicadas.
Actualiza todas las referencias actuales, manifiestos, `Tlamatini.md`,
PDF/PPTX y generadores juntos. Conserva las entradas históricas, las versiones
de dependencias, el historial de Git y las pruebas reales. Las operaciones de Git
y compilaciones de ejecutables requieren autorización. Esta regla sustituye
cualquier consejo anterior que la contradiga.

## Conservado de v1.92.3 — Descargas, actualizaciones y aislamiento de compilaciones

Torrenter permite gestionar las descargas de cada cuenta desde el chat y el panel de control agéntico. El Editor en vivo y Terminater admiten hasta 250 WPM. El actualizador distribuye el desinstalador y conserva la bóveda. Cada compilación mantiene un bloqueo sobre el entorno de Python correspondiente a sus dependencias. Consulta el [registro de v1.92.3](docs/changes/2026-11-01-v1.92.3.md).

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

See the [v1.91.1 release record](docs/changes/2026-10-27-v1.91.1.md).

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
See the [release record](docs/changes/2026-10-23-v1.91.0.md) and
[settings guide](docs/interaction-settings.md).

## Carried from v1.90.0 — editable canvas and Interactor

The v1.90.0 source line had **86 workflow agents, 67 wrapped chat agents, 110 built-in tools (21 direct/module + 67 wrapped + 12 ACPX/Skills + 10 supervisors), and 219 migrations** after migration 0219. Interactor added a module/tool, not an Agent. The annotated tag resolves to `ebc5c3b4` and its GitHub release was published on 2026-10-22. Later commits in that line carried the account wizard’s local Notifier checkpoints. This section preserves v1.90.0 history; current configuration and counts are described above. Dated source and frozen runs remain separate.

- **Editor:** `agent_page_editing.js` owns the CodeMirror document, dirty baseline, encoding and save snapshot. `agent_page_canvas.js` owns load/refresh generation and cancellation. Markdown Preview and Source share the buffer; HTML/SVG remain inert source; PDF saving copies the original PDF. Never read a hidden compatibility element instead of the editor.
- **Native files:** `canvas_file_views.py` and `native_dialogs.py` provide local Save As/read/save. Authentication, CSRF, loopback-only host access, account/session-bound capabilities and full revision checks prevent a browser name from becoming an arbitrary host path. Existing Windows replacement preserves metadata; DB backup/restore mechanics are unchanged.
- **Interactor:** `agent/interactor/` connects the synchronous tool loop to the browser through session-authenticated `ws/interactor/`. Server-issued tab identity travels through ContextVar; bounded commands and receipts verify document/revision and full buffer. Browser messages acknowledge/access/stop; they cannot request arbitrary host-path commands.
- **Tutor:** read fresh unsaved text, type a small segment, guide the next field and end mutations for the turn. Continue begins a fresh chat/read. Prepared choices match locally, with no per-key model call. User input and Stop win; hidden tabs pause with bounded recovery rather than repeating edits.
- **Carriage:** migration 0218 seeds the Tool/catalog rows; `tool_gate_table()` supplies binding, Compact selection and cost labels. The offline editor bundle, Interactor browser files, frozen imports and source/static inventories must travel together.
- **Intent:** password input is not ownership of every command; a wizard email field or DONE reply is not notification consent. Preserve genuine user-runs tutorials. The catalog wizard uses createsuperuser and therefore creates an administrative account.

Contracts and evidence: [v1.90.0](docs/changes/2026-10-22-v1.90.0.md), [Canvas editing](docs/canvas-editing.md), [Interactor](docs/interactor.md), [Account wizard](docs/user-creation-wizard.md). Source/frozen rendering tests do not certify a rebuilt installed executable.



## v1.88.0 — Terminater and the private release's data

> **Released as v1.88.0** (tagged 2026-10-20). The v1.88.0 tag points to `83e0cbe6`;
> this work landed on `main` in `6e129563` right after it, so a build of `main`
> reports `1.88.0` and carries it. Records: [v1.88.0](docs/changes/2026-10-20-v1.88.0.md),
> [Terminater](docs/changes/2026-10-19-terminater.md) and
> [the private release's data](docs/changes/2026-10-19-private-release-data.md).

**Counts in v1.88.0:** **86 workflow agents, 67 wrapped chat agents, 109 built-in
tools** (20 + 67 + 12 + 10), 51 structured-output producers, **217 migrations**
(0215-0217), 60 JS modules, 27 stylesheets. The static suffix for that release was
`-agent-catalog-1-quality-cleanup-1-usage-status-2-terminater-1`.

**Terminater** (agent #86; full contract in [docs/terminater.md](docs/terminater.md))
raises REAL `cmd.exe` / PowerShell terminals in the **Terminals** area (**Views ▸
Terminals**, Ctrl+`) where the USER watches. Executer returns text from an invisible
shell; Terminater types the command into a terminal the user sees, waits, and reads it
back. Contracts that must not be weakened:

- **Tlamatini types, never pastes.** One key at a time at `typing_wpm` (default 50,
  20-160, never faster than 30 ms per key); there is no instant mode. Output is kept in
  full with an honest `truncated` flag; a command silent for `hang_seconds` (45) is
  `hung` and can be aborted; the user always wins (Esc takes over; `<<USER:hint>>` hands
  the keyboard over; `watch_user` and a deterministic advisor help while they type).
- **One hub, three doors.** A single `TerminalHub` lives in the Django process
  (`terminal_hub.py`; its engine `agents/terminater/terminater_engine.py` is loaded BY
  PATH from the agents tree so the web process, the pool agent and the tests share one
  definition; the three engine files are stdlib-only). Doors: `ws/terminals/`
  (session-authenticated), `POST /agent/terminater/api/` (loopback only +
  `X-Terminater-Token`, token scrubbed from the shells' environment, rendezvous file
  `<app>/Temp/.terminater_hub.json`) and the in-process Prompt Flow Panel runner.
  Closing a page never kills a shell. The reapers ask `terminal_hub.live_pids()` and the
  hub's shells die with Tlamatini.
- **Surfaces.** `chat_agent_terminater` (on the Ask Execs allowlist: visible is not
  harmless), an ordinary active canvas agent, and the 8th executable Prompt Flow Panel
  operation (the kickoff example deliberately has none; the build gate validates one
  separately). Result words: `completed`/`opened`/`typed`/`killed`/`focused`/`warned`
  green; `command_failed`, `hung`, `operator_required`, `aborted` red.
- **Carriage.** Migrations 0215 (Agent row), 0216 (`Chat-Agent-Terminater` Tool row) and
  0217 (catalog prompts 127-129, *Run & Execute*); the display name is pinned in
  `display_name_from_agent_type`; the **`agents_descriptions.md` row feeds the canvas
  tooltip**, so a missing row is a visible defect. `build.py` names the hub, consumer,
  views and `check_terminater` as frozen modules and runs `check_terminater` (real
  PowerShell, real `cmd.exe`, the pool agent under the carried Python, a WebSocket round
  trip) inside the frozen app, refusing to package on failure. xterm.js is vendored
  locally (5.5.0, no CDN).

**The private (keyed) release now carries the data of THIS machine**
(`build_complete_private_release.py`; details in
[the record](docs/changes/2026-10-19-private-release-data.md)): contacts (as before);
**every External MCP server of the running install** merged into the gitignored
`external_mcps.private.json` (the tracked dev catalog still wins for servers both have;
only empty or placeholder values are filled; the install's active selection, at most
5, is kept; the previous snapshot stands in when no install is found); and the whole
**`data.keys`** vault shipped as `<install>/data.keys` through
`TLAMATINI_BUNDLE_DATA_KEYS`. The public builder clears that variable, `build.py` aborts
if the vault is requested with the PUBLIC catalog, and the new file is gitignored and
excluded from the self-modify snapshot. La actualización conserva una bóveda `data.keys` existente. El paquete público y la copia para automodificación la excluyen. Two entries (`OPENROUTER_API_KEY`, `DASHSCOPE_API_KEY`) have no
consumer other than the vault itself.

## v1.87.0 — Leaner catalog, safer removal, smaller release (carried)

**v1.87.0** (tagged 2026-10-18; it also carries
v1.86.0, tagged 2026-10-17) came before v1.88.0. Its catalog was **85 workflow agents, 66 wrapped
chat agents and 108 built-in tools**: Gatewayer, Gateway-Relayer, Node-Manager
and Zavuerer were removed, and migration **0214** deletes their rows and the
Zavuerer prompts without renumbering. Removal moves application entries into a
same-drive recovery folder (schema 2 journal, **Retry cleanup**,
`.tlamatini-removal.json`) instead of copying the payload. `build.py` keeps the
carried-Python-only media and browser packages out of the frozen interpreter
(`test_release_payload_ownership.py`). About ▸ Usage waits for real data and
sends a bodyless `POST /api/me`. `npm run lint:python` runs
`scripts/check_python_quality.py`. From v1.86.0: Mover creates a missing
destination name as a folder (`_names_a_file()`), and `scripts/architecture_atlas/`
rebuilds `Tlamatini-Architecture.pdf` with LaTeXer. The static suffix for that release was
`-agent-catalog-1-quality-cleanup-1-usage-status-2`.

See [the v1.87.0 release record](docs/changes/2026-10-18-v1.87.0.md).

## v1.85.0 — Refresh, Views and centered avatar (carried)

**v1.85.0** (2026-10-16) added Refresh, Views and the centered avatar. `agent_page_canvas.js` owns Refresh
source access, complete-text comparison, cancellation and status. Retain browser
file handles during the drop event; snapshot-only access cannot refresh a path.
PDF replacement stages a ready viewer and keeps its iframe attached at commit.

`agent_page_layout.js` exposes `TlamatiniViews.setCanvasVisible`,
`isCanvasVisible` and `resetLayout`. Hiding toggles `tlm-canvas-hidden`, preserves
the canvas DOM and context, cancels divider gestures and moves focus only when
its current region disappears. The account/browser preference is
`tlamatini.chat.views.v1.<user id>`. `avatar_size.js::setDockedOnly` enforces the
hidden-canvas docking rule in pointer, keyboard and public API paths. Reset shows
both panes, resets their sizes and docks the portrait without clearing content.

The docked frame uses `--tlm-avatar-docked-right` measured from the full Mic/Send
row. Its square size and 120 px minimum stay independent of floating geometry.
v1.85.0's static suffix was `-avatar-center-1`; Views scripts retain `_views1`.
`build_runtime_assets.py` and `copy_source_assets.py` require the Views template,
scripts and snapshot harnesses. No migration or dependency was added.

See [the release implementation and evidence matrix](docs/changes/2026-10-16-v1.85.0.md),
[Refresh](docs/canvas-refresh.md) and [carriage](docs/self-management-carriage.md).



## HEADLESS IS FORBIDDEN. ALL EXECUTION MUST BE VISIBLE.

Angela reaffirmed this mandatory repository rule on 2026-09-23. Read
[TestsVisiblesAndVisibleExecutionFromClaude2Codex.md](TestsVisiblesAndVisibleExecutionFromClaude2Codex.md)
before executing anything. This applies to every automated test, command,
diagnostic, script, build, agent, prompt, CMD/PowerShell session and browser.

- Run in a **visible, forked foreground window on Angela's real desktop**.
  Keep consoles and browsers visible while the work runs, and leave the console
  open afterward so its output can be read. Use PowerShell `-NoExit` or CMD `/k`.
- Browser automation must explicitly use **`headless=False` / `headless: false`**.
  Never rely on a browser library's default. Headless mode is forbidden for CI,
  smoke checks, diagnostics, long runs and all other execution too.
- With Tlamatini's Executer/Pythonxer, use `execute_forked_window: true`;
  with `execute_file`, request `foreground=True`; with Playwrighter, use
  `headless: false` and sufficient `hold_open_seconds` for inspection.
- Never use hidden/minimized windows, `run_in_background`, detached jobs,
  `CREATE_NO_WINDOW`, `DETACHED_PROCESS`, or `-WindowStyle Hidden` to perform
  the requested work. A saved log or screenshot is not a substitute for visibility.
- Verify that the actual window is visible on the interactive desktop before
  running the workload. A PID, successful launch call, or activation request
  alone does not establish that. **If visibility cannot be confirmed, do not
  execute the workload; explain the limitation to Angela.**
- Monitor long runs live. Read the live transcript every 5–15 seconds, report
  meaningful progress or failures, and inspect the first error and application
  log. Record the exit code and final result; never report unseen work as watched.
- Every new skill, runbook, harness and execution example must preserve this rule.
  Legacy headless flags must be refused loudly and must never enable a hidden
  browser. Review launch sites and fallbacks, not only default settings.

The linked policy contains the concrete launch instructions. It governs development and verification, including tests of background product
implementation. It does not require additional end-user service windows.

## Product UX boundary — clarified by Angela on 2026-09-27

The visibility rule governs our development work and verification. It must not
be imposed on end users as extra application windows. Internal chat dictation
runs without a separate console or foreground activation; its status belongs in
the chat and its diagnostics in Tlamatini's main console/log. Verify this product
behavior from a visible development console. Do not reintroduce a persistent
Whisperer PowerShell/conhost window or require its visibility to enable recording.

## About → Usage — 2026-10-10, shipped in `v1.78.0`

The new **ABOUT USAGE** dialog stays available during an answer. It reads actual
Ollama credits, allowance, usage and refill weeks/date; presents rolling cloud
token/request charts; and separates per-user recorded chat/model statistics.
It uses the shared dialog theme, normal fonts, at most two decimal places and
less than 60% of the browser client area. Missing fields are explained, never
invented. Monthly, legacy-limit and purchased-only layouts follow the response.
The cloud API does not expose the website’s full per-model breakdown.

It ships in the published `v1.78.0` release, with its outage recovery: a brief
Ollama failure is retried after 15 s and Refresh rechecks a refused connection. See the
[Usage guide and evidence](docs/usage-dashboard.md).

## Existing repository contracts

**Catálogo de prompts**. La [guía del catálogo](docs/prompt-catalog.md) describe 136 tarjetas visibles en 14 secciones. La migración `0231_compact_prompt_catalog` usa la copia fija `Tlamatini/agent/prompt_catalog_v1.py`. Consérvala. Para modificar una tarjeta, crea otra migración que compruebe la coincidencia exacta del texto anterior. Conserva las ediciones locales, los identificadores, la visibilidad, la categoría y el orden. Revisa `Tlamatini/agent/test_compact_prompt_catalog.py` y ejecuta `python/python.exe -u scripts/prompt_catalog_visible.py` desde una consola en primer plano. Python y Playwright comprueban cada tarjeta en Chrome visible. Mantén Chrome al frente durante la prueba. La migración `0232_catalog_guard_corrections` aplica las correcciones de herramientas y modos solo cuando coincide el texto distribuido. Conserva `agent/prompt_catalog_v2.py` junto con la primera versión y las dos migraciones. Comprueba las rutas desde una consola en primer plano con `python/python.exe -u scripts/prompt_catalog_routes.py`.

Read [CLAUDE.md](CLAUDE.md) and relevant documents indexed by
[docs/claude/INDEX.md](docs/claude/INDEX.md). Preserve unrelated local edits.
Never rewrite Git history. Do not modify the protected database backup/restore
mechanics unless Angela explicitly requests it in the current turn.

## Compact mode is a real switch (2026-10-02)

Since 2026-10-02 (shipped in `v1.75.0`, tag at `f7eb53ff`) the chat
toolbar's **Compact mode** box (`#compact-mode-enabled`; `agent/compact_mode.py`,
model `CompactState`, migration 0211) rewrites the REAL Configure rows:

- Ticking it unticks every MCP, tool, agent and skill row (Config ▸ Configure
  MCPs, Configure Agents, ACPX-Skills) except **System-Metrics, Files-Search and
  Current-Time**, and pauses the External MCPs (the active list is saved, then
  restored). The user ticks back only what she needs; a Compact request binds
  exactly the ticked tools. Unticking it ticks EVERY row again.
- **STRICT = locked ON:** a model that cannot hold everything activated switches
  the box ON by itself and locks it (greyed, 🔒); the server refuses a forged
  untick. A big model unlocks it and keeps Compact ON until the user unticks it.
- Saved Configure dialogs apply at once (`compact_mode.after_toggles_saved`);
  there is no "restart the agent" any more. The old Compact badge and ACPX lock
  are gone: ACPX tools ride along only when their rows are ticked AND the
  toolbar's ACPX box is on.
- The gauge legend reads **CONTEXT-WINDOW** and may pass 100 % (`OVER`); a cut
  request shows `CUT · read X of ≈Y tokens`, and its answer carries a
  CONTEXT-WINDOW warning line. The Configure dialogs price every row
  (`compact_costs.js`, `GET /agent/compact_mode/costs/`).
- Register every new built-in tool in **`tools.tool_gate_table()`**, the one
  gate list that binding, Compact mode and the cost labels read.
- A model's VERDICT (`compact_mode.VERDICT_KINDS`: `capacity`,
  `self_modify_fit`) updates every tab's box and stops there; it must never
  re-send rows or re-measure, or two pages on two models ping-pong forever
  (2026-10-08, `v1.76.0`).

Contract: [CLAUDE.md](CLAUDE.md) → *Compact mode*,
`docs/claude/architecture.md` → *Compact mode*,
`docs/claude/recent-fixes.md` (2026-10-02).

## Self-modify is a switch, only where it exists (2026-10-03)

The chat toolbar's **Self-modify** box (`#self-modify-toggle`, after Compact
mode; `self_modify_switch.js`; `CompactState.self_modify`, migration 0212, ON by
default) decides per request whether her self-knowledge (`Tlamatini.md`,
size measured from the current document per request) is sent. It shipped in `v1.76.0`
(commit `70aeeb87`, on `main` right after the `v1.75.0` tag).

- **Who sees it:** `rag/config.self_modify_available()`. A source (dev) run of
  this checkout is ALWAYS self-able; a frozen build only when
  `build.py --self-modify` bundled `TlamatiniSourceCode/`. Otherwise the box and
  its script are not rendered at all (`{% if self_modify_available %}`).
- **ON** sends the identity bullets and the whole `<self_knowledge>` section as
  before; **OFF** replaces the bullets with `SELF_MODIFY_OFF_NOTICE` (she must
  not read, edit or rebuild her own code) and drops the section. No marker is
  ever left in a prompt.
- **Only when it fits:** a model that cannot hold it shows the box unticked,
  greyed and 🔒, and the server refuses a forged tick. Her choice is never
  rewritten; a big model unlocks it by itself. Compact mode's STRICT check is
  measured WITHOUT the self-knowledge.
- ⚠️ **`build.py` ERASES `Tlamatini/db.sqlite3` and wipes `dist/`** before it
  builds. Never run it just to "test the frozen mode"; `FrozenPageTests` render
  the real chat page as a frozen build. Ask Angela before any real build.

Contract: [CLAUDE.md](CLAUDE.md) → *Self-modify*,
`docs/claude/architecture.md` → *The Self-modify switch*,
`docs/claude/recent-fixes.md` (2026-10-03).

## v1.83.0 — a smart file-drop router, a docked avatar that follows both dividers (2026-10-14)

`v1.83.0` (annotated tag at `a2914019`, pushed 2026-10-14) — *"Release v1.83.0 A smart file-drop router
for every page: each dropped file is recognised by its bytes and sent to its own mechanism, so an MCP
.json imports everywhere and never errors, opens as text or navigates away."* It was published on GitHub
on 2026-10-14 ("Tlamatini Release v1.83.0 Win11x64", marked Latest), so self-update delivered `v1.83.0` then;
that historical runtime version was `1.83.0`. La versión actual es `v2.5.3`. `v1.83.0` carried everything in `v1.82.0` plus the three
changes below. `v1.83.0` added no migration after 0213 (0214 arrived in v1.87.0); the frontend has 60 JS modules and 26
stylesheets, and the live `STATIC_VERSION` cache suffix is now `-agent-catalog-1-quality-cleanup-1-usage-status-2`.

- **File-drop router (`a2914019`).** `static/agent/js/file_drop_router.js` is the ONE listener for files
  dropped on any page, in the `<head>` of the chat, the Agentic Control Panel, the Prompt Flow Panel,
  welcome, login (`data-auth="none"`), the Django admin and the PDF viewer iframe (which relays to its
  parent). It claims only `Files` drags, in the capture phase, classifies each file by its bytes
  (extension, MIME, magic numbers, a BOM-aware text/binary test, and a real JSON parse that recognises an
  MCP config in any shape, UTF-16 from PowerShell included) and sends each kind to its own mechanism: MCP
  `.json` → confirm, then the External MCP catalog; `.flw` → the ACP canvas or a new ACP tab; `.fpmt` →
  the Prompt Flow Panel or a new tab; image → attached to the message (saved in `Temp`); PDF / Markdown /
  code / plain JSON → the chat canvas; folder / archive / binary → a plain-words explanation. Pages
  register with `TlamatiniFileDrop.register(kinds, fn, {label})`; the label also drives the drag-time
  overlay. It replaced four per-page handlers (the chat zone listeners with `#chat-drop-overlay`, the
  canvas blind-open drop target, the External MCPs dialog's private drop import — that dialog now
  refreshes on the `tlm:external-mcps-imported` event — and the Prompt Flow Panel viewport drop).
  Contracts: capture phase and `Files` only; an MCP import is never silent; the flow tab is reserved
  synchronously in the drop task; a bare name→server map counts only if EVERY value is a server; login
  never imports or navigates. Proof: `scripts/file_drop_router_cases.mjs` (138 checks),
  `agent/test_file_drop_router.py` (22 tests), 319 Django tests in the touched suites, ESLint with 0
  errors, and a headed-Chrome run of 58/58 checks with 24 Shoter photos
  (`.claude/skills/tlamatini-daily-chat-test/harness/file_drop_visible.py`). Contract
  `docs/claude/frontend.md`; story `docs/claude/recent-fixes.md` (2026-10-14).
- **Docked avatar (`63a62cc1`, 2026-10-13).** The vertical composer divider now shrinks the DOCKED
  portrait as well as the message box. The dock side is `max(120, floor(min(25 % of the form width,
  available portrait height)))`; the initial quarter-width portrait is kept until the user first moves
  the bar, and the composer minimum reserves only 120 px plus its controls — never the avatar's current
  width, which is exactly what used to lock vertical shrinking. `agent_page_layout.js` sets
  `--tlm-avatar-docked-size`, `avatar.css` applies it only while docked, `avatar_size.js` keeps floating
  geometry and persistence. At 1440 CSS px the portrait went from 282 px to 120 px. Verified in headed
  Chrome (19 docked-avatar and 18 composer checkpoints) plus 7 focused source tests; credited to
  Tlamatini's-AutoBot. Record `docs/changes/2026-10-13-docked-avatar-divider.md`.
- **A wrongly worded request is not fatal (`91ff8453`, 2026-10-12).** When the wrapped-agent launcher
  refuses a call BEFORE the agent starts (a setting the agent does not have, or a mandatory one missing)
  it returns `error_kind: "request"`, and `tools._is_visual_start_failure` keeps that refusal from
  raising the red Fatal analysis errors dialog for Image-Interpreter / Video-Analyzer; a real start
  failure still raises it. Video-Analyzer has NO `transcription.engine` setting (`engine=` belongs to
  Whisperer). Pinned by `agent/test_visual_fatal_errors.py::RequestRefusalIsNotFatalTests` (5 tests);
  credited to Tlamatini's-AutoBot.

## v1.82.0 — setup windows that recover, Markdown as a page (2026-10-12); v1.80.0 and v1.79.0 (2026-10-11)

`v1.82.0` (annotated tag at `880a335e`, pushed 2026-10-12) names the new setup windows. It was
published on GitHub on 2026-10-12 and was marked Latest until `v1.83.0` replaced it on
2026-10-14; `v1.83.0` carries everything below. There is no `v1.81.0` tag. `v1.80.0` (`82099963`)
and `v1.79.0` (`5f549868`), both tagged and pushed on 2026-10-11, have no published release of
their own; they reach users through `v1.82.0` and `v1.83.0`.

- **Setup windows (v1.82.0).** `install.py` / `uninstall.py` drive one `setup_wizard.py` window.
  `setup_recovery.py` prepares and verifies a recovery copy before any file changes (journal
  `Temp/.setup-recovery`; an interrupted run is restored first; a failed restore is reported, never
  hidden); a locked file gets a five-second retry and is then named with its holder (read-only
  Restart Manager; it never closes that program). `setup_windows.py` snapshots only Tlamatini's own
  registry values and Desktop shortcut. PowerShell helpers are non-interactive and bounded to 120 s
  in a Windows job; a mutex refuses concurrent setup. Preservation is unchanged. Custom EXE recovery,
  NOT an MSI transaction. Guide `docs/setup-wizards.md`; visible harnesses `scripts/setup_*`.
- **Markdown canvas (v1.82.0).** `.md` / `.markdown` open in a sanitized Preview (vendored Marked
  18.1.0 + DOMPurify 3.4.16) with a Source view; Copy / Use as context / Save take the source bytes.
  `docs/markdown-canvas.md`. Cache suffix at that change: `-markdown-canvas-1`.
- **One look (v1.80.0).** `ui_tokens.css` / `ui_shell.css` / `ui_splitters.css` / `ui_splitters.js`,
  `entry_pages.css`, `admin_theme.css` + `templates/admin/base_site.html`; keep `dialog_theme.css`
  last. `docs/changes/2026-10-11-ui-sweep.md`.
- **Video-Analyzer web links (v1.79.0).** `video_fetch.py` downloads one item itself; never let the
  model install a downloader. `91ff8453` (shipped in `v1.83.0`, see above) stops a wrongly worded
  request from raising the fatal image/video dialog (`error_kind: "request"`) and says
  Video-Analyzer has no `transcription.engine`.

## v1.78.0 — About ▸ Usage, a message box that shrinks, Image-Interpreter lists (2026-10-10)

`v1.78.0` (annotated tag at `0e6fc72d`, pushed 2026-10-10) names the Usage dialog. The
Usage commit `7460a147` and `113eddc4` (message-box resize + Usage outage recovery) landed
right after the tag, so a build of `main` reported `1.78.0` (until the `v1.79.0` tag) and carried everything below.
It was published on GitHub on 2026-10-10 (marked Latest; its release title still reads
"v1.77.0"), so self-update delivered `v1.78.0` until `v1.82.0` was published on 2026-10-12; the published zip matches `113eddc4`.

- **About ▸ Usage** (migration 0213 `UsageDaily`): see *About → Usage* above and
  `docs/usage-dashboard.md`.
- **Message box.** With the avatar undocked the input form shrinks to its own action
  buttons (the 30% floor is gone); docking restores the portrait's room. Keyboard: arrows,
  Shift+arrows, Home/double-click (smallest), End (tallest); Escape ends a drag.
  `agent_page_layout.js`, `avatar_size.js`, `dialog_policy.js::fitDialog`; record
  `docs/changes/2026-10-10-composer-resize.md`.
- **Image-Interpreter** accepts a comma-separated list of images (each resolved, merged,
  de-duplicated; a single file with a comma in its name is never split). Commit `0e6fc72d`,
  credited to Tlamatini's-AutoBot; no dedicated test yet.

## v1.77.0 — first-person chat lines, the uninstaller keeps Templates (2026-10-09)

`v1.77.0` (annotated tag at `052bfe0f`, pushed 2026-10-09) carries the two
changes below; a build of `main` reported `1.77.0` until the `v1.78.0` tag. It was published on
GitHub on 2026-10-09; self-update delivered `v1.77.0` until `v1.78.0` was published on 2026-10-10.

- **First person, by name.** Every fixed chat line Tlamatini sends (`agent/constants.py`) speaks in the
  first person and names the user (`display_name()` + `say()`; with no name the placeholder and its comma
  vanish). Several lines are recognised BY THEIR WORDS: change one and update `agent_page_ui.js`,
  `agent_page_chat.js`, `avatar.js`, `agents/teletlamatini/teletlamatini.py` and the harness markers in
  the same pass; the old phrases stay matched on purpose.
- **Uninstaller.** `application`, `applications`, `content_generated`, `context_files`, `doc_generated`
  and `Templates` are kept whenever they hold a file; `Temp/` is erased; `agents/` is always kept
  (`uninstall.py::PRESERVED_WHEN_NOT_EMPTY`, commit `0520dc97`). An in-app update keeps the old
  `Uninstaller.exe`; v1.92.2 and later packages also deliver its replacement during update.

## v1.76.0 — the Model Brain, a coloured console, honest PDF refusals (2026-10-08)

`v1.76.0` (annotated tag, pushed) names the Model Brain. The tag points to
`953ad2d8`; the Model Brain commit `72799950` landed right after it, so a build
of `main` reported `1.76.0` (until the `v1.77.0` tag) and carried everything below. It was published on
GitHub on 2026-10-09; self-update delivered `v1.76.0` until `v1.77.0` was
published the same day.

- **Model Brain** (`agent/model_brain.py`, `model_profiles.json`): every model
  is tuned from formal sources — an explicit `model_brain_overrides` entry, the
  sourced knowledge base, a profile learned once from Hugging Face for an
  unknown model, then Ollama's `/api/show`. `num_ctx` is clamped to the real
  context length, and thinking models get their own reasoning back inside the
  current tool loop. Config ▸ Models ▸ Save opens the Auto-tuning dialog;
  `model_brain: off` restores the legacy fixed sampling. Never hard-wire a
  model name, and never re-add the stall timers the Model Brain replaced.
- **Console colours** (`manage.py::_ConsoleColorizer`, `console_colors`): the
  WINDOW is painted by level while `tlamatini.log` stays plain text; startup
  logs the console host (`--- [CONSOLE] host: …`). Windows Terminal is the
  default console on Windows 11, and Claude Code sets `NO_COLOR` for the
  programs it launches.
- **PDF refusals say why:** when a second account signs in from the same
  browser, the upload goes out as that account; the chat now names the cause
  and says to reload (F5), the header comes back, the running step shows
  **Failed**, and the server logs `[PDF-CONTEXT] refused for user N`.
- **Compact verdicts never re-measure** (`compact_mode.VERDICT_KINDS`): two
  chat pages on two models used to re-measure each other forever.
- **File-Creator `append`** adds to the end of a file instead of overwriting it.

Contract: [CLAUDE.md](CLAUDE.md) → *The Model Brain*, *The console is
coloured by level*, *A refused PDF says why*; `docs/claude/recent-fixes.md`
(2026-10-08).

## Prompt Flow comments are static; User Input runs (2026-10-03)

**Commentary/Input contract (2026-10-04, shipped in `v1.76.0`):** Executable operations (seven at that date, eight with Terminater on main) remain separate from static **User Commentary**. **User Input** (`user_input`) keeps the question/reply/cancellation mechanism and notched figure. **User Commentary** (`user_commentary`) is edited entirely on the canvas: double-click/Enter writes in the bubble; a floating mini toolbar formats selected text with different fonts, sizes, text colors, bold, italic and underline within the same note. With a caret, formatting applies to newly typed text; outside editing it applies to the whole note. Bubble color and alignment affect the note. There is no commentary configuration dialog or numeric dimension form. Drag any border or corner to resize, including while editing; Fit text removes spare height. Done/Ctrl+Enter saves; Cancel/Escape restores the whole edit. Ctrl+Z/Y works inside the editor; completed edits, moves, resizes and duplicates use flow Undo/Redo. Bubbles contain their full wrapped text without internal scrollbars. Version 2 files persist allowlisted `runs` plus matching literal `text`; older plain notes normalize to one run, and version 1 executable commentary still migrates to User Input with IDs/edges/settings intact. Comments have no ports/Start/runtime/context/history/step effects. The draft key remains `.draft.v1.<user id>`. Cache suffix at that change: `-flow-file-opening-2`. See `docs/prompting-flow-designer.md` and the 2026-10-04 verification record; the October 4 local release-validation campaign tracks subsequent isolated frozen builds and runtime acceptance.

Preserve this distinction when editing the designer, importing legacy diagrams,
writing documentation or verifying the shipped example. The user explicitly
rejected internal commentary scrollbars. Automatic containment must include
font/width changes, inline typing, file/draft recovery and canvas Fit.

## Prompt Flow Run output resizing (2026-10-04)

**Run output layout (2026-10-04, shipped in `v1.76.0`):** Drag the horizontal divider to give Run output 5–95% of the combined canvas/output pane height, excluding fixed headers, status and divider (initial share: 20%). Each pane scrolls independently; resizing preserves zoom, node geometry and text size. Up/Down changes one percentage point, Shift+Up/Down five, Home/End selects 5%/95%. Escape, blur or pointer cancellation ends a drag. Collapse/reopen and window resizing retain the ratio. The per-user `tlamatini.prompting-flow.layout.v1.<user id>` preference is separate from flow files, drafts, dirty state and Undo/Redo. Keep the native details log viewport explicitly sized so its scrollbar remains usable. See `docs/changes/2026-10-04-run-output-resize.md`.


## Windows flow-file lifecycle — 2026-10-04, shipped in `v1.76.0`

Both `.flw` agent flows and `.fpmt` prompting flows now have Windows registration, repair, removal, status and Default Apps handling. Explorer/source command-line opening validates a bounded snapshot, reuses a matching running server before database startup, and returns through login to the correct editor without execution. Main-chat Open/drop routes both formats into separate editor tabs while preserving the chat document. The historical `.flw` installer wrappers cover both types for old installer/uninstaller binaries; independent management uses `flow_file_associations.ps1 -Extensions`. Never erase UserChoice or another application’s Open With entries. Update Repair respects explicit unregistration and installation ownership. See [Windows flow files](docs/windows-flow-files.md). Cache suffix at that change: `-flow-file-opening-2`. Committed to `main` on 2026-10-04. The October 4 local release-validation campaign also rebuilds isolated frozen artifacts; its dated evidence distinguishes build completion from runtime acceptance.

## Complete release verification (2026-10-04)

For release acceptance and installer/panel regressions, use
[the release-validation skill](.codex/skills/tlamatini-release-validation/SKILL.md).
A clean-install test requires the authorized installation directory and owned
registrations to be removed first. Run the actual compiled Installer.exe with
its pkg.zip, then test the installed Admin, Prompt Flow and Agentic Control
Panels. Explicit-argument registry tests do not certify the installer’s
PowerShell -File invocation. Keep source/frozen and partial/full results distinct.
