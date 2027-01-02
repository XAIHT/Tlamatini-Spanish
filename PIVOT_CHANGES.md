<!--
═══════════════════════════════════════════════════════════════════
  ✦  T L A M A T I N I  ✦   —   "one who knows"
  Created by  Angela López Mendoza   ·   @angelahack1
  Developer · Architect · Creator of Tlamatini
  Tlamatini Author Banner — do not remove (Angela's name is kept in every build)
═══════════════════════════════════════════════════════════════════
-->
# Tlamatini — Change Pivot / Rollback Log

> Última versión publicada: **[v2.5.3](docs/changes/2027-01-02-v2.5.3.md)**.

## v2.5.3 — Tlamatini conoce Tlachihuani 1.15.1

Pregúntale a Tlamatini por Tlachihuani y responde con los pasos actuales: cómo borrar los archivos de una descarga después de revisarlos en XT, cómo conectar hasta ocho cuentas de xaiht.org en una computadora y cómo actualizar Tlachihuani. Las guías viajan dentro de Tlamatini, y la descarga 2.5.3 las incluye. [Notas de la versión](docs/changes/2027-01-02-v2.5.3.md)

## v2.5.2 — Un trabajo en marcha nunca se corta

Una copia, una compilación o una descarga puede durar horas o días. Tlamatini detiene un programa solo cuando pasó su límite y además lleva tres minutos sin trabajar. Un límite que tú dices en el chat es exacto. Mientras ella espera a un agente, una línea al final del chat dice quién está trabajando y cuánto lleva. Un programa sin fin, como `ping -t`, se detiene solo con Cancelar o Detener. [Notas de la versión](docs/changes/2027-01-01-v2.5.2.md)

## v2.5.1 — Cuando se acaba el tiempo, el programa se detiene

Cuando un agente ejecuta un programa y se cumple su tiempo límite, Tlamatini ahora detiene ese programa y todo lo que inició, también en su propia ventana. Tres límites generales en `config.json` sirven a todos los agentes: `command_timeout_seconds` (24 horas), `quick_task_timeout_seconds` (5 minutos) y `long_task_timeout_seconds` (30 minutos). Para usar otro límite una vez, dilo en el chat o escríbelo en el agente de tu flujo. [Notas de la versión](docs/changes/2026-12-31-v2.5.1.md)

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

## Conversaciones desde el teléfono · revisión del 23 de noviembre

El sitio **xaiht.org → Tlamatini-RC** envía instrucciones a una cuenta local
autorizada y lista mediante XT y Remote-Controller; conserva recibos y respuestas
al recargar. El sitio no inicia aplicaciones ni captura el micrófono del teléfono.
**Ask Execs es selectivo**: Monitor Netstat no pide autorización. HTTPS protege el
transporte, pero el sitio procesa el contenido; no hay cifrado de extremo a extremo
ni poscuántico en esta ruta. La instrucción/respuesta, recarga y aparición de permiso
se comprobaron en un teléfono con la cuenta inglesa; denegación y cancelación
siguen pendientes. Consulta [uso, límites y evidencia](docs/changes/2026-11-23-hosted-remote-prompts.md).

## 2026-12-09 — Documentación de la versión 1.105.1

Solicitud textual: "Tag as 1.105.1 and update every documentation, remember our golden rule to
assume that the release is already done at 1.105.1 version!!! go!." El modo de voz que espera a
que termines una petición larga y el modelo que lee el turno hablado completo se confirmaron, y la
etiqueta anotada v1.105.1 se creó el 2026-12-09 (inglés `b0e2499d`, español `302c3ff`). Esta
pasada agrega el [registro de la versión v1.105.1](docs/changes/2026-12-09-v1.105.1.md), lleva a
1.105.1 cada encabezado de versión actual, `package.json`, el marcador de autoconocimiento, el
README, el Book y VERSIONING, convierte las secciones de la compuerta de sonido "en main después
de v1.105.0" en secciones de la v1.105.1, y regenera el dossier PDF, la presentación de PowerPoint
y el atlas de arquitectura. Para revertir, regresa los encabezados y `package.json` a 1.105.0,
borra el nuevo registro y restaura desde Git el PDF, la presentación y el atlas. Los registros
históricos, la evidencia fechada, las versiones fijadas de dependencias y el historial de Git
conservan su identidad.

## 2026-12-07 — Documentación de la versión 1.105.0

Solicitud textual: "Then update everywhere the latest version is referenced to as 1.105.0 *.md,
*.pptx, *.pdf, exhaustively update that version ('cause I don't want Tlamatini in the
self-modify and self-update to fail!!!), go deeply!!!." El modo de voz y el avatar que se turnan
y los asistentes de instalación se confirmaron, y la etiqueta anotada v1.105.0 se creó y se
subió el 2026-12-07 (inglés `68af5992`, español `93c7945`). Esta pasada agrega el
[registro de la versión v1.105.0](docs/changes/2026-12-07-v1.105.0.md), lleva a 1.105.0 cada
encabezado de versión actual, `package.json`, el marcador de autoconocimiento, el README, el
Book y VERSIONING, agrega el nuevo comportamiento a las notas del modo de voz, de las ventanas
de instalación y del frontend, y regenera el dossier PDF, la presentación de PowerPoint y el
atlas de arquitectura. Para revertir, regresa los encabezados y `package.json` a 1.103.0, borra
el nuevo registro y restaura desde Git el PDF, la presentación y el atlas. Los registros
históricos, la evidencia fechada, las versiones fijadas de dependencias y el historial de Git
conservan su identidad.

## 2026-12-06 — Documentación de la versión 1.103.0

Solicitud textual: "Please tag it, commit, push, and then update all the documentation, the
version in the complete documentation, PDF, the PPTX, everywhere." El botón Guiar se confirmó,
y la etiqueta anotada v1.103.0 se creó y se subió el 2026-12-06 (inglés `c9cb334b`, español
`3f36aaa`). Esta pasada agrega el
[registro de la versión v1.103.0](docs/changes/2026-12-06-v1.103.0.md), lleva a 1.103.0 cada
encabezado de versión actual, `package.json`, el marcador de autoconocimiento, el README, el
Book y VERSIONING, agrega el botón Guiar a las notas de steering y regenera el dossier PDF, la
presentación de PowerPoint y el atlas de arquitectura. Para revertir, regresa los encabezados y
`package.json` a 1.102.0-beta.1, borra el nuevo registro y restaura desde Git el PDF, la
presentación y el atlas. Los registros históricos, la evidencia fechada, las versiones fijadas
de dependencias y el historial de Git conservan su identidad.

## 2026-12-06 — Documentación de la versión 1.102.0-beta.1

Solicitud textual: "Please update the documentation like Tlamatini.md and everywhere she takes
the information to Self-modify in order to reflect the correct Tlamatinis' version number,
please." La etiqueta anotada v1.102.0-beta.1 se creó el 2026-12-05 (inglés `1b2aa628`, español
`e98ccab`) y se subió. Esta pasada agrega el
[registro de la versión v1.102.0-beta.1](docs/changes/2026-12-05-v1.102.0-beta.1.md), lleva a
1.102.0-beta.1 cada encabezado de versión actual, `package.json`, el marcador de
autoconocimiento, el README, el Book y VERSIONING, y resume los comandos hablados, Multi-Turn y
Ask Execs por voz, Config → Modo de voz con los archivos de su voz y el Ear en la tarjeta
gráfica. Después se regeneraron el dossier PDF y la presentación de PowerPoint; el atlas no.
Para revertir, regresa los encabezados y `package.json` a 1.101.0, borra el nuevo registro y
restaura desde Git el PDF y la presentación. Los registros históricos, la evidencia
fechada, las versiones fijadas de dependencias y el historial de Git conservan su identidad.

## 2026-12-03 — Documentación de la versión publicada 1.101.0

Solicitud textual: "Considering I can see Tlamatini working interestingly well, please commit,
then stablish the following version number, then tag, then push, and push, remember to make it
in both Tlamatinis, and take care about the private keys (regen_secrets), go!!!!!!!!!!". El
trabajo del modo de voz de los días 2 y 3 se confirmó primero en las dos ediciones; el
siguiente número de versión es **1.101.0** (una versión menor: funciones nuevas, nada roto).
Esta pasada agrega el [registro de la versión v1.101.0](docs/changes/2026-12-03-v1.101.0.md),
lleva a 1.101.0 cada encabezado de versión actual, `package.json`, el marcador de
autoconocimiento, el README, el Book, VERSIONING y las fuentes del PDF, PPTX y atlas, y
documenta cómo hablarle encima en el modo de voz y el modelo de voz cargado desde el disco.
Para revertir, regresa los encabezados y `package.json` a 1.100.0 y borra el nuevo registro.
Los registros históricos, la evidencia fechada, las versiones fijadas de dependencias y el
historial de Git conservan su identidad.

## 2026-12-01 — Documentación de la versión publicada 1.100.0

Solicitudes textuales: "Bump docs now" y, mientras corría: "better bump both versions to
1.100.0" y "update all the … documentation everywhere". Esa misma tarde los mismos cambios
se habían etiquetado **v1.99.1** en las dos ediciones con un mismo texto; después Angela
eligió **1.100.0** como su número de versión. Esta pasada agrega el
[registro de la versión v1.100.0](docs/changes/2026-12-01-v1.100.0.md), lleva a 1.100.0 cada
encabezado de versión actual, `package.json`, el marcador de autoconocimiento, el README, el
Book, VERSIONING y las fuentes del PDF, PPTX y atlas, y documenta el steering y las respuestas
del modo de voz oración por oración. Para revertir, regresa los encabezados y `package.json` a
1.99.0 y borra el nuevo registro. Los registros históricos, la evidencia fechada, las
versiones fijadas de dependencias, el historial de Git y la etiqueta v1.99.1 existente
conservan su identidad.

## 2026-11-30 — Documentación de la versión publicada 1.99.0 (Tlachihuani 1.2.0)

Instrucción literal: "update the complete documentation now, remember, assume there is already present the released zip files for everything with the very latest versions!!!!!!!!!!!!!!!!!!!!, remember our golden rules."

Ese mismo día Angela eligió los números: "v1.99.0 and v1.2.0". **1.99.0 es la última
versión publicada** de ambas ediciones, y la versión complementaria de Tlachihuani es
1.2.0. Esta pasada agrega el [registro de la versión v1.99.0](docs/changes/2026-11-30-v1.99.0.md),
lleva a 1.99.0 cada encabezado de versión actual, `package.json`, el marcador de
autoconocimiento, el README, el libro, VERSIONING y las entradas del PDF, del PPTX y del
atlas, y documenta el modo de voz y la configuración guiada de xaiht.org. Para
revertirla, devuelve los encabezados y `package.json` a 1.97.0 y elimina el registro
nuevo. Los registros históricos, la evidencia fechada, las versiones fijadas de
dependencias y el historial de Git conservan su identidad.

## 2026-11-21 — Autorización de commit y etiqueta local 1.97.0

Petición literal de Angela:

> Finally tag both Tlamatini's as 1.97.0 version, and commit, by now, pleasse.

Esta instrucción autoriza los commits y las etiquetas locales `v1.97.0` en ambas
ediciones. La verificación sigue en curso al registrar esta autorización; no se
presenta como una operación ya realizada. Los archivos de configuración privados
y sus cambios ajenos a esta tarea quedan excluidos. No se solicitó ningún push.

## 2026-11-21 — Documentación del Canvas con varios documentos

Petición literal de Angela:

> Now update every document, .pdf, .md, .pptx, .\* everywhere where it must be talked about the multi-document posibility!!!!!!!!!!!!!!, go!

Esta entrada corresponde al pase documental posterior a la implementación.
La versión publicada es **1.97.0**, conforme a la petición posterior de Angela.
La petición documental original no autorizaba commits; la autorización posterior
se registra arriba. El código de
ejecución, los cambios previos de la sesión y los archivos de configuración
privados quedan fuera de este registro documental.

- **Antes:** las guías vigentes combinaban un Canvas de un solo documento con
  las primeras notas de pestañas. Actualizar desde disco se describía como una
  sustitución automática del contexto, y abrir otro Markdown como liberación de
  sus recursos. Faltaban reglas conjuntas de identidad, guardado y desconexión.
- **Después:** README, BookOfTlamatini, `Tlamatini/agent/Tlamatini.md`, la referencia
  TXT y las guías de edición, actualización, Markdown, PDF, Interactor y ajustes
  explican las 32 pestañas, el estado independiente y el contexto explícito.
  El cierre conserva las capturas seleccionadas; guardar o refrescar no las
  actualiza. Se documentan los límites reales del navegador y de la tutoría.
- **Mantenimiento:** AGENTS, CLAUDE, GEMINI, KIMI y las guías `docs/claude/`
  incluyen identidad, cancelación, respuestas tardías, atajos y pruebas. Las
  guías de distribución identifican los recursos que deben viajar juntos.
  Los registros históricos conservan su fecha, versión y resultados.
- **Registro completo:** [contrato y evidencia del Canvas](docs/changes/2026-11-21-canvas-document-tabs.md).
  Distingue pruebas de protocolo, contexto, guardado nativo y recorridos visibles;
  no declara una nueva compilación instalada.

Para revisar o revertir solo este pase, las copias byte a byte anteriores a cada
edición están en `Temp/canvas-docs-20261121/before/`, dentro de esta aplicación.
`Temp/canvas-docs-20261121/write-doc-patch.py` genera
`spanish-documentation.patch` y `spanish-documentation-manifest.json` con el
antes/después exacto, rutas y SHA-256 de cada documento. Este inventario se toma
contra esas copias, no contra Git HEAD, para no mezclar cambios previos del usuario.
El manifiesto marca la nota nueva como archivo sin versión anterior.

### Ampliación solicitada: versión publicada 1.97.0

Peticiones literales:

> And please bump everywhere as the latest version 1.97.0 in both Tlamatinis!!, please.

> Remember our golden rule assume the release has been already published completelly as 1.97.0!!!!!!!!

Se actualizaron las referencias vigentes de versión, los enlaces de publicación,
las instrucciones de autoconocimiento, los ejemplos actuales de distribución y
las cabeceras de documentación, habilidades y memorias. El
[registro de 1.97.0](docs/changes/2026-11-21-v1.97.0.md) es el registro vigente;
1.96.1 y los demás registros anteriores conservan sus hechos históricos. Las
copias anteriores incluyen también estos archivos y el manifiesto registra las
dos notas nuevas. No se consultó la publicación para decidir el nombre de versión;
no se crearon etiquetas, commits ni compilaciones por esta petición documental.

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

[Versión 1.92.4 y correcciones posteriores](docs/changes/2026-11-08-v1.92.4.md) · 30 de octubre–2 de noviembre. Velocidad de hasta 250 WPM, admisión y entrega verificada en Torrenter, distribución del desinstalador, aislamiento de compilaciones, cola de metadatos y lectura de comandos de Executer.



A dated, append-only log of surgical changes with the verbatim request and the
exact before/after, so any single change can be rolled back precisely without
relying on git diffs.

(Fresh start 2026-05-29: the previous follow-up #1–#7 "external-exec hardening"
series was discarded by the user — "nothing you did worked" — and this file was
removed with it. It now begins clean with only the change that survived a real,
evidence-backed diagnosis.)

---

## 2026-10-22 — Pin the version across release build stages

Request: "once finished: fix!:" followed by the public release's restoration output
and `build_installer.py failed.` The package was 1.89.0; the tag changed while it
built, so later setup stages selected 1.90.0. Both wrappers now resolve once and
forward a real `--version` flag to every build stage. The mismatch refusal names
both versions. Public restoration remains intact. Regression baseline reproduced
14 failing subcases; the corrected code passed 90 focused tests and Ruff.

Full diagnosis, file behavior and verification limits:
[release version pinning](docs/changes/2026-10-22-release-version-pinning.md).
Rollback is limited to the version forwarding in the two wrappers, the mismatch
message in `build_runtime_assets.py`, their regression tests and versioning guidance;
it must not relabel or alter the existing package. No real build was run.

## 2026-10-22 — v1.90.0 documentation refresh

The maintained PDF/PPTX sources and active guides now cover editable canvas files, native saving, Interactor and account-wizard intent guards. Full scope and final visual evidence: [documentation refresh](docs/changes/2026-10-22-documentation-refresh.md). Historical source/frozen evidence remains dated.

## 2026-05-29 — Pythonxer ALWAYS triggers its downstream/output agents (no dead-end), ALWAYS reports errors

### Verbatim user request
- "Change Pythonxer to always trigger the downstrean agent wether fail by ruff or runtime! ... the
  agents in the output of Pythonxer must check if Pythonxer run ok (it depends on the user if put
  something to validate...) but the important Pythonxer **MUST ALWAYS ALWAYS REPPORT THE ERRORS,
  AND ALWYAS ALWAYS ALWAYS NO MATTER WHAT: IT MUST STARTUP THE AGENTS CONNECTED TO ITS OUTPUT!**"
  (preceded by a narrower "log + trigger on ruff failure" request, then widened to ALL outcomes.)

### Change (`agent/agents/pythonxer/pythonxer.py` + `config.yaml`)
- `main()` now triggers `target_agents` UNCONDITIONALLY — on success, Ruff/syntax gate refusal,
  AND runtime failure. Removed the old `if script_result:` gate around the downstream-trigger loop
  (the documented "exit code != 0 → skip downstream" behaviour is intentionally dropped for
  Pythonxer per the user: downstream agents do any result-checking the user wires).
- Errors are ALWAYS logged (the syntax/Ruff gate banners + [Ruff] findings + stderr already log;
  the FALSE result line now says "(errors are logged above)").
- Exit code is unchanged (`0 success / 1 any failure`) — it still drives the LED and the Multi-Turn
  chat fix→re-ruff→retry loop, but NO LONGER gates whether downstream agents start.
- An interim `_GATE_BLOCKED` flag (added to trigger downstream only on gate failures) was removed
  again once the requirement widened to "always" — no leftover cruft.
- `config.yaml` BEHAVIOR header rewritten: steps 4-5 now say "ALWAYS trigger downstream NO MATTER
  WHAT; exit code drives LED/retry only, never gates downstream."

### Verification (hermetic — real pythonxer.py as a subprocess, target_agents=['dummy_1'], no windows)
ruff clean. All four outcomes → `downstream_triggered=True` + error/result reported:
- a) syntax-broken → exit 1, downstream triggered.
- b) Ruff-fail     → exit 1, downstream triggered.
- c) clean         → exit 0, downstream triggered.
- d) runtime-fail  → exit 1, downstream triggered.

### Caveat / follow-up (FLAGGED, not done)
This changes a DOCUMENTED Pythonxer primitive ("exit-code gates downstream"). `agentic_skill.md`
(FlowCreator's reference) and `README.md` still describe the old gating → FlowCreator may design
flows assuming downstream is skipped on failure. Recommend updating those docs + the agents
catalog to "Pythonxer always triggers downstream; validate via a downstream agent." Awaiting OK.

### Rollback
Restore the `if script_result:` guard around the downstream-trigger loop in `main()` and the old
config.yaml BEHAVIOR steps 4-5.

---

## 2026-05-29 — Force Ruff to ALWAYS be present (build.py verification + requirements.txt)

### Verbatim user requests
- "Now, make a verification in build.py and in requirements.txt in order to make DAMN SURE RUFF
  WILL ALWAYS BE PRESENT IN FROZEN AND NOT FROZEN MODES! PLEASE!."
- "And continue checking the alwways forcefully prescence of Ruff in every mode of operation in
  every SO, in every every!"

### Findings
`ruff==0.14.5` was already in requirements.txt; build.py already installs requirements.txt into
BOTH the build Python and the PYTHON_HOME (frozen-agent) Python and has a post-install import
verify — but Ruff was NOT in that verify, so a broken/missing Ruff install could ship silently and
the strict gate would fail open. Frozen Pythonxer runs Ruff via the PYTHON_HOME python
(`get_python_command`), so Ruff must live there.

### Changes
- `requirements.txt`: added a REQUIRED comment above `ruff==0.14.5` (do-not-remove; the gate needs it).
- `build.py`: after the agent-libs import verify, added a dedicated check that runs the EXACT
  invocation the agent uses — `[target_python, "-m", "ruff", "--version"]` — and `sys.exit(1)`
  (aborts the build) if it fails. The enclosing loop runs for BOTH the build Python AND the
  PYTHON_HOME Python, so a green build guarantees Ruff in frozen AND non-frozen modes. The command
  form is OS-agnostic (works on every OS the build runs on). Runtime fallback unchanged: if Ruff is
  ever absent at runtime, `validate_with_ruff` fails OPEN and the compile() syntax floor still runs.

### Verification
`build.py` compiles (py_compile OK); `python -m ruff --version` → `ruff 0.14.5` (exit 0) — the exact
command the new check runs.

### Rollback
`build.py`: remove the `-m ruff --version` verification block. `requirements.txt`: remove the comment
(keep the `ruff==0.14.5` pin).

---

## 2026-05-29 — STRICT Pythonxer correctness gate + LLM fix→re-ruff→retry loop

### Verbatim user requests
- "Claude check that ruff implementation along the code really help to detect if the code is
  right before starting the Pythonxer agent at all, and the LLM must recodify the program and
  then re-ruff and then if agin wrong then make the program again and then re-ruff up to having a
  python script correct!"
- "Strict"

### Check finding (the gap)
At HEAD (after the #1–#7 discard) Pythonxer ran Ruff but IGNORED it — `# Validate with Ruff
(non-blocking)` / `validate_with_ruff(script_path)` with the return value discarded — so a
wrong script ran anyway; there was no compile() floor; and a failed wrapped run told the LLM
`retryable=False, "inspect the log"` (give up). Empirically confirmed Ruff itself works
(detects invalid-syntax + F401/F821, exit 1) and is installed.

### Files changed (production) — re-adds ONLY the ruff-gate + retry-loop subset of the discarded
work; deliberately NOT the discarded containment / watcher / executer mirror.

**1. `agent/agents/pythonxer/pythonxer.py`**
- New module global `_RUFF_BLOCKING = True`.
- `execute_python_script` now runs a STRICT gate BEFORE any execution:
  - (1) `compile(script_content, script_path, "exec")` syntax floor — `SyntaxError` → log the
    error (line/col/snippet) + `return False`, never executes. Works even if Ruff is absent.
  - (2) `ruff_ok = validate_with_ruff(...)`; `if _RUFF_BLOCKING and not ruff_ok:` → log
    `⛔ RUFF FAILED - refusing to execute` + `return False`. (Ruff absent/timeout fails open.)
  - BEFORE was just `validate_with_ruff(script_path)` (return ignored, "non-blocking").
- `main()` reads `_RUFF_BLOCKING = bool(config.get('ruff_blocking', True))` + logs it.
- `validate_with_ruff` line wording: "proceeding anyway" → "see [Ruff] findings above".

**2. `agent/agents/pythonxer/config.yaml`** — added `ruff_blocking: true` (with comment) +
rewrote the BEHAVIOR header to describe the strict parse→ruff→run gate.

**3. `agent/tools.py` `_launch_wrapped_chat_agent`** — failed-state (generic to ALL wrapped
agents) BEFORE: `"finished with a failure state. Inspect the log excerpt."` + `retryable=False`.
AFTER: instructs the LLM to read `log_excerpt` (SyntaxError / "RUFF FAILED" + [Ruff] findings /
traceback), REWRITE the script (in full if truncated), call the SAME tool again, and repeat
fix→re-run→re-check until it passes (syntax OK + Ruff clean + exit 0); never re-send identical;
don't report failure until a corrected retry was attempted. `retryable=True`.

### Why this closes the loop end-to-end
Pythonxer exits non-zero on a bad script → `chat_agent_runtime.reconcile_chat_agent_run`
(pre-existing, line 383) maps non-zero → `status="failed"` and forwards `log_excerpt` (tail of
the agent log, which now carries the SYNTAX/RUFF banner + [Ruff] findings) → tools.py failed-state
tells the LLM to fix & retry. The Multi-Turn repetition breaker blocks IDENTICAL re-sends, so only
a CORRECTED script proceeds — naturally enforcing "remake the program", not "re-send the same".

### Verification (HARD hermetic test — real pythonxer.py as a subprocess, no windows)
ruff clean (pythonxer.py + tools.py). Drove the real agent in an isolated `pythonxer/` dir
(log = `pythonxer.log`), config built via `yaml.safe_dump`:
- a) syntax-broken (strict)    → exit 1, syntax gate fired, NOT executed.
- b) valid + Ruff-fail (strict) → exit 1, RUFF gate fired, NOT executed (compile passed, ruff blocked).
- c) clean (strict)            → exit 0, executed.
- d) valid + Ruff-fail, ruff_blocking=false → exit 1, ruff did NOT block, executed (advisory escape works).

### NOT done / notes
- prompt.pmt was deliberately NOT edited — the tools.py failed-state message (returned to the LLM
  on every failed call) + the repetition breaker drive the loop. Can add a prompt rule if a
  stronger nudge is wanted.
- Canvas Pythonxer is now strict-by-default too (a lint-failing node refuses to run); set
  `ruff_blocking: false` in the node config for the old advisory behaviour.
- Decisive proof is a live Multi-Turn run; frozen `c:\Tlamatini` needs `python build.py`.

### Rollback
`pythonxer.py`: remove `_RUFF_BLOCKING`, the compile()+ruff gate block (restore the single
`validate_with_ruff(script_path)`), the `main()` flag read, and the wording change.
`config.yaml`: remove `ruff_blocking` + restore the old BEHAVIOR header.
`tools.py`: restore the failed-state message + `retryable=False`.

---

## 2026-05-29 — REAL root cause of "the window never opened": Multi-Turn force-headlessed `execute_file`. Fix = user-driven foreground + parse-gate

### Background
The earlier #1–#7 hardening (syntax gate / watcher daemon / Job-Object containment)
was discarded as not-working. We re-diagnosed the actual incident ("create cat-art.py
then execute it in a foreground window" → window never opened, Tlamatini reported OK)
from the live `tlamatini.log`, not from theory.

### Verbatim user requests
- "ok implement 1 and 2"
- "But remember the desicion of being foregorund or background depends only in the
  user!, and if the user says nothing about foreground or nothing about forked window
  the wwindow must stay in background"

### REAL root cause (evidence-backed, from the last run in tlamatini.log)
1. **No window** — `mcp_agent.py:1096` wraps every Multi-Turn request in
   `scoped_request_state(..., suppress_visible_consoles=multi_turn_enabled)`. With
   Multi-Turn ON, `_suppress_visible_console_launches()` returns True, so
   `launch_in_new_terminal` (tools.py:100) took the `_launch_python_in_background`
   branch (`CREATE_NO_WINDOW | DETACHED_PROCESS`, stdio→DEVNULL). The
   `start "Tlamatini Console" cmd /k` foreground path was NEVER reached. The user's
   "foreground window" was silently run HEADLESS.
2. **False "OK"** — `execute_file` returned `"executed successfully in a new terminal
   window"` unconditionally (no exit-code check; background launch is fire-and-forget
   into DEVNULL).
3. **Broken file** — content passed to file_creator had escaping bugs; on-disk
   `cat-art.py` does not parse (`SyntaxError: unexpected character after line
   continuation` at line 32, `COLORS[\"cyan\"]`; an earlier attempt wrote the whole
   file as one 5337-char line with literal `\n`).
   None of this was what #1–#7 fixed — wrong layer.

### Files changed (production): `Tlamatini/agent/tools.py` ONLY (two functions)

**1. `launch_in_new_terminal(...)`** — added `force_foreground=False`:
- BEFORE: `def launch_in_new_terminal(script_pathfilename, arguments=None):`
  … `if _suppress_visible_console_launches(): return _launch_python_in_background(...)`
- AFTER:  `def launch_in_new_terminal(script_pathfilename, arguments=None, force_foreground=False):`
  … `if _suppress_visible_console_launches() and not force_foreground: return _launch_python_in_background(...)`
  (the foreground `start … cmd /k` path is otherwise unchanged.)

**2. `execute_file(command)` → `execute_file(command, foreground=False)`**:
- **User-driven window (fix #1, per the correction):** the foreground/background
  choice is the USER'S. New `foreground: bool = False`; docstring instructs the LLM to
  set it True ONLY when the user explicitly asks for a visible/foreground/forked
  window, else leave False. Passes `force_foreground=foreground`. **Default =
  background (no window)** when the user is silent (under Multi-Turn suppression). A
  window opens iff `foreground=True` OR suppression is off (legacy non-Multi-Turn).
  Honest result string for BOTH cases.
- **Parse-gate (fix #2):** before launching, if the resolved file ends `.py`/`.pyw`,
  `compile()`-check it; on `SyntaxError` return an actionable `Error:` (line+col+
  snippet, "rewrite IN FULL with file_creator") and do NOT launch. Fail-open on
  NUL/unreadable (`ValueError`/`OSError`).
- **No more false "OK":** return text says "Launched … (confirms the launch, not that
  the script ran to completion)", never "executed successfully".

Minimal, right-layer version of the one idea worth keeping from the discarded work
(a compile() check) — NO watcher daemon, NO containment, NO executer.py mirror, NO
config toggles, NO prompt.pmt edit (guidance lives in the tool docstring the LLM sees).

### Verification (window-safe — `launch_in_new_terminal` mocked; no real console opened)
- `python -m ruff check agent/tools.py` → All checks passed.
- `manage.py test agent.tests.MultiTurnBackgroundLaunchTests` → the 6 launch/console
  tests PASS. The 2 failures in that class (`…allows_context_only_global_plan_with_no_tools`,
  `…ignores_global_plan_when_multi_turn_disabled`) are PRE-EXISTING planner/selector
  tests that never touch `launch_in_new_terminal`/`execute_file` — unrelated.
- Hermetic shell proof (real broken `cat-art.py` + a temp valid file):
  - SILENT + Multi-Turn suppression ON → `force_foreground=False`, "background (no window)".
  - EXPLICIT `foreground=True` + suppression ON → `force_foreground=True`, window message.
  - BROKEN file (`foreground=True`) → parse-gate fires, `launch` NOT called, returns SyntaxError.

### NOT done (decisive proof is a live before/after on the running instance)
- Redo the cat-art scenario in Multi-Turn on the console-attached daphne: with
  "foreground window" a real window now opens; the broken file now returns a
  SyntaxError to fix, not "success". The sandbox can't reproduce the console-stdin path.
- `execute_command`'s analogous `start …` false-OK was NOT touched (out of scope).
  Frozen `c:\Tlamatini` needs `python build.py` to pick this up.

### Rollback
Revert `tools.py`: drop `force_foreground` from `launch_in_new_terminal` (restore the
plain `if _suppress_visible_console_launches():`), and restore `execute_file(command)`
(remove the `foreground` param + parse-gate + honest messages; restore the unconditional
`launch_in_new_terminal(script_path, arguments)` + the old success strings).

---

## 2026-06-12 — `copy_source_assets.py`: generated self-modify source snapshot (build.py --self-modify)

### Verbatim user request
- "make a deep analysis of all of the assets to be neccessary to be included into the source code
  directory of Tlamatini 'C:<installed-dir usually 'Tlamatini'>\TlamatiniSourceCode' when it is
  build throgh build.py script option --self-modify, once finished then create an auxiliary script
  named 'copy_source_assets.py' to be run from build.py, the main goal is to provide the runtime
  with **all the source code assets neccesary** including from the bulding script, all of the
  .pss1 files, etc. to the last .py, .css, .js, (all of the source Tlamaitni may need to modify),
  and omiting the .pdf, .pptx, and all of the images, video files from images directory (ommit the
  files that may be repeated and allready in the Tlamatini's installed directory tree), this
  source is aimed to be the codebase to be taken->modified->integrate->regenerate-the-building-
  Tlamatini.exe: to be executed completely by Tlamatini if the prompt of the user may instruct
  Tlamatini to be modified in any funcionality and regenerate itself."

### Change
- NEW `copy_source_assets.py` (repo root): walks the repo and builds a complete, rebuildable
  source snapshot. Denylist approach (unknown future text types are included by default):
  EXCLUDES media (.pdf/.pptx/.png/.jpg/.gif/.mp4/...), jd-cli.jar, archives/exes, secrets
  (data.keys, db.sqlite3, settings.local.json, key/cookie/crumb), generated state (_version.py,
  *.version.txt, .build.lock, *.log/.pos/.session), derived trees (.git, __pycache__,
  node_modules, venv, build/, dist/, staticfiles/, agents/pools/, Temp/, Templates/,
  TlamatiniSourceCode itself). KEEPS build-required small binaries: *.ico, *.wav, *.svg.
  Secret REDACTION (regen_secrets "<KEY goes here>" style) for agent/config.json (JSON deep-walk)
  + agents/*/config.yaml (line regex; never touches max_tokens/sample_rate-style keys).
  Writes `_SOURCE_SNAPSHOT_MANIFEST.json` + `_REBUILD_INSTRUCTIONS.md` (restore jd-cli.jar +
  XAIHT-Tlamatini.mp4 + live config.json from the install root, collectstatic, then
  `python build.py --self-modify`).
- `build.py` (self_modify branch, ~line 1022): BEFORE = copytree of the static placeholder tree
  `Tlamatini/agent/TlamatiniSourceCode` (README-only) into dist/manage. AFTER = imports
  copy_source_assets and GENERATES the snapshot fresh into `dist/manage/TlamatiniSourceCode`;
  on any exception falls back to the legacy static-tree copy verbatim.

### Rollback
- Delete `copy_source_assets.py`; in build.py restore the old 11-line `if self_modify:` block
  (the fallback branch inside the new block IS that old code, verbatim).

### Verification
- Live run to Temp scratch: 685 files / 9.84 MB / 0 errors; build assets present (build.py,
  all 5 .ps1, .ico, .wav, prompt.pmt, jd-cli.bat, pyinstaller_hooks); zero
  .png/.jpg/.mp4/.pdf/.pptx/.jar/db.sqlite3/data.keys in output; config.json placeholders intact.
- Unit checks: JSON+YAML redactors scrub live-style keys, leave max_tokens/sample_rate alone.
- `ruff check` + `py_compile` clean on both files.

---

## 2026-06-12 — Documentation sweep for copy_source_assets.py (incl. prompt.pmt + Tlamatini.md)

### Verbatim user request
- "please update all of the markdown documentation to include the last improvement about a new
  script to include all of the source code into the location TlamatiniSourceCode, make sure all of
  your skills and assets (Claude) in general contains the description or indications to include
  the new feature, go!"

### Files updated (besides the four already updated in the prior entry: CLAUDE.md,
### docs/claude/architecture.md, docs/claude/gotchas.md, PIVOT_CHANGES.md)
- `README.md` — 4 spots: features table (L56), §1 "Self-aware" bullet (L270), §7.2 self-modify
  build paragraph (full rewrite describing generation + contents + omissions + rebuild runbook),
  §9.6 self-modification paragraph (generation + take→modify→integrate→regenerate runbook).
- `BookOfTlamatini.md` — new top "Recent Updates" entry: "The Self-Modify Snapshot Grows Teeth —
  copy_source_assets.py Generates a Complete, Rebuildable Source Tree — 2026-06-12".
- `KIMI.md` §30.2 + §30.3 table — generation via copy_source_assets.py + new table row.
- `docs/claude/INDEX.md` — architecture.md line now mentions the generated snapshot.
- `docs/claude/recent-fixes.md` — NEW top entry "2026-06-12 — build.py --self-modify now GENERATES
  the TlamatiniSourceCode snapshot via copy_source_assets.py — do NOT revert to the static
  copytree" (denylist contract, kept binaries, RESTORE_FROM_INSTALL, redaction suffix-match,
  recursion guard).
- `.claude/skills/tlamatini-agent-creation/SKILL.md` — new Phase-21 step **382b** (when a new
  agent must touch EXCLUDED_EXTENSIONS / RESTORE_FROM_INSTALL / _SECRET_KEY_RE).
- `Tlamatini/agent/Tlamatini.md` — §2 second-capability-axis bullet AND §9 first bullet extended
  (snapshot contents); NEW §9 bullet "You can REBUILD yourself from that snapshot" (follow
  _REBUILD_INSTRUCTIONS.md: restore jd-cli.jar + demo video + live keys from install root,
  pip install, collectstatic, `python build.py --self-modify`; ~18 min; .build.lock guard).

### prompt.pmt change (identity rules, the TlamatiniSourceCode bullet)
- BEFORE (single sentence in the middle of the bullet): "If it exists, you are a
  **self-able-modify** version — you may read it to inspect your own implementation and to plan
  or apply changes to yourself." ... and the closing clause read "...before claiming you can read
  or edit your own code".
- AFTER: same bullet, with the middle expanded to: "If it exists, you are a **self-able-modify**
  version — it is a COMPLETE, rebuildable source snapshot (generated by `copy_source_assets.py`
  at build time: all source + build scripts; heavy media and secrets omitted, config keys shown
  as `<KEY goes here>` placeholders). You may read it to inspect your own implementation, apply
  changes to yourself, and — when the user asks you to modify your own functionality and
  regenerate yourself — **rebuild your own `Tlamatini.exe`** by following
  `TlamatiniSourceCode/_REBUILD_INSTRUCTIONS.md` exactly (restore the omitted binaries and live
  keys from your install root per `_SOURCE_SNAPSHOT_MANIFEST.json`, then run
  `python build.py --self-modify`)." — and the closing clause now reads "...before claiming you
  can read, edit, or rebuild your own code". Everything else in the bullet is byte-identical.

### Rollback
- prompt.pmt: restore the BEFORE sentence + closing clause above (single bullet, line ~12).
- All other files: remove the quoted additions; they are additive (no existing text deleted
  except the sentences quoted as BEFORE in this and the prior entry).

---

## 2026-06-12 — Wrapped chat-agent parser truncated multi-line `content` at `';` (SecurityHeadersFilter.java bug)

### Verbatim user request
- "check why Tlamatini generated truncated files like SecurityHeadersFilter.java, in the project
  located at: C:\Development\SuperDemoPage, is it a problem of FileCreator or the core of
  Tlamatini?, 'cause I've seen that the file aparently is complete in the execution report! (…)
  and it is exactly where the **';** begins (…) so please deeply check the way the entire flow of
  creating/writing the file and special charaters are taken to write the files by Tlamatini
  (FileCreator, core, etc...), GO!."

### Diagnosis (proven by byte-faithful repro against the real parser)
- FileCreator (`agents/file_creator/file_creator.py`) is INNOCENT — it writes `config['content']`
  verbatim.
- Root cause is the CORE wrapped chat-agent request parser in `agent/tools.py`:
  `_is_multiline_quote_open()` flags a quoted value as multi-line ONLY when a newline immediately
  follows the opening quote. The LLM wrote `content='package com…` (payload starts on the same
  line), so the value stayed in SINGLE-LINE mode, where `_closes_outer_quote()` treats any internal
  quote followed by `,`/`;` as the closer. Java CSP literals contain exactly `'self';` → the quote
  "closed" there and the file was cut at `"default-src 'self` (line 39).
- The Exec Report looked complete because `_extract_exec_report_command()` renders the RAW
  pre-parse request string, not the parsed value.

### Change 1 (`agent/tools.py` — `_split_assignment_segments` + `_split_assignment_segment`)
- BEFORE (both functions, inside the `if quote_char:` branch):
  `if escape_next: … elif char == '\': … elif (char == quote_char and _closes_outer_quote(…)):`
- AFTER: inserted one branch between the backslash and closer checks:
  `elif char == '\n': quote_multiline = True`  (with explanatory comment)
- Effect: the moment a newline is consumed INSIDE a quoted value, the value upgrades to multi-line
  mode (closer = EOF or `and|with KEY=` conjunction only). Values without interior newlines behave
  byte-identically to before.

### Change 2 (`agent/chat_agent_registry.py` line 441 — pre-existing, unrelated test failure)
- BEFORE: `"display_index=1 and fullscreen=true, OR window_width=1280 and window_height=720"`
- AFTER:  `"display_index=1 and fullscreen=true, OR with window_width=1280 and window_height=720"`
- The bare `, OR window_width=` made the parser read key `OR window_width`;
  `test_every_registry_example_resolves_against_its_template` was failing BEFORE this session
  (verified via git stash).

### Change 3 (`agent/tests.py` — AssignmentParserRobustnessTests)
- Added `test_same_line_multiline_content_with_quote_semicolon_not_truncated`: reproduces the
  SecurityHeadersFilter.java incident (same-line opening quote + `'self';` CSP content) and
  asserts the full payload round-trips to the closing `}`.

### Verification
- Repro script (real `_parse_requested_assignments`): BEFORE = 842/1017 chars, cut at
  `"default-src 'self` (byte-identical to the broken file on disk); AFTER = 1017/1017 COMPLETE.
- `python manage.py test agent.tests.AssignmentParserRobustnessTests` → 15/15 OK (includes the
  all-registry-examples parse audits). `ruff check` clean on all three files.
- NOTE: the live frozen install (C:\Tlamatini) still has the bug until `python build.py` is run —
  `tools.py` lives in the PYZ inside Tlamatini.exe and cannot be hot-patched.

### Rollback
- tools.py: delete the two inserted `elif char == '\n': quote_multiline = True` branches (+ comments).
- chat_agent_registry.py: revert `OR with window_width` → `OR window_width`.
- tests.py: delete the new test method.

## 2026-09-15 — LaTeXer Markdown documentation synchronization

**Verbatim user request:** "Now update all related documentation!!! \*.md all!!!!!, but be careful to don't crash with other of your sessions making changes on the documentation!!!"

Updated current LaTeXer references for 30 styles, six families, eight independent templates, engine-free discovery, design controls, portable helpers, structured results and the dated verification evidence. Corrected compiler-only prerequisite wording and linked the canonical [style guide](Tlamatini/agent/agents/latexer/STYLES.md). Historical release records remain dated; this documentation pass assigns no tag.

Edits were coordinated with the active desktop/flow task and applied to freshly read files under brief Windows handles denying concurrent writes. Each edit preserves unaffected lines and their original newline bytes. Exact before/after bytes and SHA-256 hashes for each touched Markdown file are retained locally in `Temp/latexer-docs-2026-09-15/` (one JSON record per file; `files.json` inventories them). That ignored local record includes the other session's work as the baseline. For a later rollback, reverse only the recorded LaTeXer hunks against the then-current document; never restore an entire old file over newer edits. The dated implementation details and verification are also recorded in `docs/claude/recent-fixes.md`.

## 2026-09-15 — PPTXer Markdown documentation synchronization

Updated PPTXer documentation for complete-text measurement and pagination, 12 added visual styles (36 named treatments overall), 17 font pairings, native audit interpretation, safe Office-worker cleanup, and atomic saves. Style selection uses the existing `nuance` field; the original automatic classifier and caller overrides retain their behavior. The [canonical guide](Tlamatini/agent/agents/pptxer/STYLES.md) records the completed 126-test run, 36 long-card style/format cases, 151-slide native new-style corpus, and earlier 424-slide visibility run with their exact scope. Generated evidence was removed from the working tree; implementation, tests, scripts, and dated summaries remain. This pass assigns no release tag.

Edits are limited to PPTXer sections, rows, and links. Each file is read and updated under a brief Windows handle denying concurrent writes, preserving other tasks' current content and existing newline bytes. Local before/after receipts and SHA-256 hashes are stored in ignored `Temp/pptxer-docs-2026-09-15/receipts/`. If reversing this documentation change later, reverse only its PPTXer hunks against the then-current file; never restore an entire old document over other sessions' work. The generated agent catalogue is refreshed from current documentation/contracts; its coverage inventory changes only if the underlying schema changes.

## 2026-09-30 — Drop button on every chat card (code: `597451d2`) + Markdown documentation sweep

**Verbatim user requests:** "Create a new button with the label 'Drop' with a dialog of confirmation (telling the user how the LLM will behave after erasing that message, and of course asking her/him if sure of doing such action) [...] with this new button in the cards of messages the user must be able to delete messages from the history chat, and erase them from the history chain processed by the llm too [...] avoid the need of reconnection [...] the LLM most process the history of messages as if the deleted messages have never been existed and previous messages and posterior messages to the deleted one must stay there untouched, **AND FOR BOTH TYPE OF MESSAGES (USER'S MESSAGES AND Tlamatini's MESSAGES, IF POSSIBLE!)**" — then: "Claude, now sweep all the markdown documents, all all all all, and update them all with the new funcionality you've implemented, go!"

**Code (commit `597451d2`, on `main`, not pushed):** `consumers.py` (`drop-message` route, `_handle_drop_message`, `delete_message_for_user`, `message_dropped`; the saved row id rides every broadcast), `services/response_parser.py` + `views.py` (the id on answers and on first render), `agent_page_chat.js` (the Drop button, dialog text, removal of every dropped card), `dialog_policy.js` (`tlmConfirm` options: labels, red danger button, Cancel focus), `agent_page.css` + `dialog_theme.css`, `STATIC_VERSION` suffix `-chat-drop-message-1`, `agent/test_drop_message.py`, and the visible `drop_message_visible.py` (30/30).

**Docs (this sweep):** `README.md`, `BookOfTlamatini.md`, `Tlamatini/agent/Tlamatini.md` (§4.2, her own self-knowledge), `CLAUDE.md`, `GEMINI.md`, `KIMI.md`, `docs/claude/{architecture,multi-turn,exec-report,gotchas,frontend,INDEX,recent-fixes}.md`, and the daily-chat-test `SKILL.md` in `.claude` and its `.gemini` mirror. `architecture.md` also had a stale `ChatHistory` model and a "13 models" count; both were corrected to `AgentMessage` and 17.

**Rollback:** revert commit `597451d2` for the code (it adds a button and a route; no migration, no schema change). For the docs, remove only the Drop hunks from each file above; never restore an entire old file over later edits. The memory-graph clean-up done during testing has its own backup at `Temp/drop_message/memory.json.before_cleanup_backup`.

## 2026-10-03 — Prompt Flow Markdown synchronization and owned-process cleanup

**Verbatim user request:** "Ok, now update all all all all all all all, all the related hundreds of documents, all the mardown documents that apply!, go!, **AND PLEASE STOP ALL YOUR BACKGROUND PROCESSES, GO"

Audited all 204 repository Markdown documents, including hidden assistant contracts/skills/memories and excluding generated/build/dependency trees. Updated all applicable current Prompt Flow descriptions: seven executable operations plus static User Commentary, User Input shape and unchanged runtime replies, full-text containment without internal scrollbars, inline editing/formatting/persistence, version 2 saves and version 1 migration, compatible draft key, limits, cache suffix, source/update carriage and visible verification. Dated release/test history remains historical. The accepted source refactor is recorded separately in [the implementation pivot](docs/changes/2026-10-03-prompt-commentary-input.md).

The test harness closed its Chrome and isolated test server via `close.confirmed`; only task-owned worker/consoles were stopped. No background worker is retained, and unrelated user applications are preserved. [Documentation scope, checks and precise follow-up rollback](docs/changes/2026-10-03-prompt-flow-documentation.md). Its adjacent patch captures only this documentation follow-up, preserving prior source changes and unrelated local edits. No Git history, database backup/restore mechanics, release version or executable was changed.

## 2026-10-04 — Graphical rich-text User Commentary

**Verbatim user requirements:**

```text
Sorry, but still horrible your fucking User Commentary:
-It cannot be resized, directly in the borders of the figure.
-The user does not now the ratio of the text and the size of the bubble, so the most stupid thing: let the user write the width and height by value of pixels!! (You really are an idiot!!).

REFACTOR COMPLETELLY THE DESIGN OF THAT STUPID MEDIOCRE "User Commentary" MAKE IT 100% AGAIN FROM SCRATCH YOU MAKE AN STUPID ENGINEER NOT LIKE A GRAPHICAL DESIGNER, GO AGAIN!

The text controls, FONT, COLOR, ITALIC, ETC... must be like Microsoft Word like Floating tool tip controls!!, not in the fucking configuration engineer dialog STUPID DUMB!!!

This User Commentary MUST NOT HAV A Configuration dialog it must be 100% modified graphically as a Microsoft Word Commentary or an Adobe professional commantary.

dont make me get mad, make a beyond perfection implementation

REMEMBER AN ELITE-LEVEL DESIGNER WOULD MAKE A CONTROL IN WHICH THE TEXT INSIDE THE SAME ASSEST CAN HAVE MULTIPLE TYPES OF STYLES!, SO WITHIN THE SAME USER COMMENTARY SOME PARTS OF THE TEXT COULD BE ITALICS OF ARIA FONT, OTHER WITH BIGGER SIZZER WITH VERDANA, ETC...

YOU STUPID MADE ME MAD, NOW FOR THAT REASON YOU MUST CREATE A BEYOND EXTRATERRESTRIAL LEVEL GOD-LEVEL DESIGNER JOB!!!!!!!!!!!!!!!

AND REMEMBER TO MAKE TESTS OF LOADING/WRITING .fmpt FILES THAT ALWAYS RENDER IDENTICALLY WHILE SAVING/LOADING, ETC.

OF COURSE WITH SEVERAL COMMENTARIES EXAMPLES

remember: don't commit!!!!!!!!!!
```

Replaced commentary configuration with direct inline rich editing, a floating selection/caret toolbar and all-border resizing. Mixed styles persist in version 2 allowlisted runs and matching plain text. Repeated saves, loads and draft recovery compare several rendered notes. User Input behavior and legacy migration remain intact. [Exact changes, visible checks and rollback patch](docs/changes/2026-10-04-commentary-graphical-redesign.md). No commit or push.


---

## 2026-10-04 — Run output resizes vertically from 5% to 95%

**Verbatim request:** “Now, make the Run output area to be vertically resizable from 5% to 95% of total height, without resizing the internal content of it and the canvas content (the scrollbars must do their job), just like the vertical bar between the Operations bar and the canvas works, make visual tests for me to see how the resize mecchanisms work, go!” Follow-up: “Remember: don't comit anything.”

Replaced the fixed output height with a horizontal divider and two independent scrolling viewports. Canvas zoom, diagram geometry and text sizes remain unchanged. Includes 5–95% clamping, keyboard controls, collapse/reopen and per-user layout storage separate from flow data. Preserves all earlier commentary edits. See [implementation, visible evidence and precise rollback](docs/changes/2026-10-04-run-output-resize.md) and its scoped patch. No commit or release build.

## 2026-10-04 — Complete documentation, PDF and PowerPoint refresh

**Verbatim request:** “Now update completely all the related documentation considering all of the implementations/changes/modifications, including .pptx and .pdf files, go!.” The standing instruction remains: do not commit.

Synchronized the active Prompt Flow guides, maintenance contracts, memories and mirrored skills; extended the shared dossier content for graphical mixed-style commentary, version 2 file fidelity and the 5–95% Run output divider. Existing dated implementation evidence remains historical. Rebuilt the two project dossiers and retained source-derived inventory, line counts and the full tracked tree. [Scope, artifact verification and rollback](docs/changes/2026-10-04-prompt-flow-documentation.md). Before-copies and a scoped patch are under `Temp/documentation-refresh-2026-10-04/`; never reset whole files over the earlier implementation or unrelated configuration edits.

## 2026-10-10 — About Usage and documentation synchronization

User directives: “MUST BE "ABOUT USAGE"”, “ADD THE REFILL NUMBER OF WEEKS INFO, TOO”,
and “THE INFORMATION MUST BE TRUE, NOT ASUMMED, NOT FAKEN”. The later request was
“Now, update all the documentation *.md, *.pmt (if needed), *.pdf, *.pptx, etc.”

The About menu gained a read-only Usage view. Its final source design uses less
than 60% client area, normal fonts, maximum two decimals and provider-derived
credits/refill/legacy limits. The provisional manual allowance estimate was
removed. Rolling cloud totals and recorded local main-chat/model activity remain
separate. The API’s unavailable website-wide model breakdown is explicitly stated.
Backend modules, UsageDaily migration 0213, shared-style frontend assets and
release/source carriers travel together. Existing DB backup/restore is untouched.

The dated source results are 220 unit/regression tests and 24 headed-browser
checks passed, plus static parity and clean inclusion sweeps. Documentation now
links the user, maintainer and prompt contracts through `docs/usage-dashboard.md`;
the PDF/PPTX share their generator content. No release tag, commit, executable
build, install or live self-update is implied.

## 2026-10-16 — v1.85.0 documentation and dossier refresh

Request: sweep the repository, update every Markdown file and the PDF/PPTX, and treat v1.85.0 as released.

Changed all tracked Markdown release references; reconciled Refresh, Views/Reset, centered avatar and required carriers; updated package/API examples and the shared dossier content. Historical evidence keeps its dates. The original bytes are backed up under the task-local `tlamatini-docs-185/before` directory; a final documentation patch records this refresh only. No Git history or protected database mechanism is changed. See the release record for the implementation matrix and verification.

## 2026-10-23 — v1.91.0 documentation and configuration release

Updated the current-version Markdown surfaces, package manifest, user/manual and
self-knowledge guidance for Live Editor & Terminater settings. Regenerated the full
PDF, editable PPTX, architecture atlas and supporting PDFs from shared/current source.
Existing tag `v1.91.0` at `a771d27c` is preserved. Source counts are 86 agents, 67
wrapped agents, 110 tools, 29 skills, 220 migrations, 64 JS modules and 29 stylesheets.
Historical implementation tests retain their original dates and limits; documentation
verification is separate. [Release and sweep record](docs/changes/2026-10-23-v1.91.0.md).

## 2026-10-27 — v1.91.1 version bump

Request: bump every current-version reference to 1.91.1. Updated the README badge and
links, `package.json`, the `/agent/version/` sample, the self-knowledge version
marker, the manual, the dossier/atlas source text and every Markdown release banner,
and added the [v1.91.1 release record](docs/changes/2026-10-27-v1.91.1.md). The
existing tag `v1.91.1` at `9915938a` is preserved; no code behavior changed. Regenerated the PDF dossier (157 pages), editable PPTX (192 slides) and architecture atlas (31 pages); their verifications passed with 1608/1608 files.

## 2026-11-04 — Una sola última versión publicada: 1.92.4

Solicitud: "NOW GET BACK TO UPDATE EVERYTHING TO SAY SO IN TLAMATINI".

Se actualizaron los encabezados actuales de Markdown, enlaces e insignia de
README, Tlamatini.md, notas de lanzamiento, instrucciones y memoria para usar
**1.92.4 como última versión publicada**. Los generadores de PDF/PPTX y del atlas
ya no separan la versión del código fuente de la publicación. La versión
explícita tiene prioridad sobre el manifiesto sin exigir etiqueta ni consulta
de publicación. Se conservan el historial, las pruebas fechadas y los datos privados.

El parche de antes/después y los hashes se guardan en
`C:/Development/XAIHT/Tlamatini/Temp/release-docs-20261104/`.
