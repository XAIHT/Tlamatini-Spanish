# Modo de voz — habla con Tlamatini sin usar las manos

> Última versión publicada: **[v2.5.0](changes/2026-12-29-v2.5.0.md)**.

> **El Ear en la tarjeta gráfica (2026-12-05), en la v1.102.0-beta.1.**
> Con una tarjeta NVIDIA y los archivos de su voz, el Ear escribe tus palabras en la tarjeta:
> 78 ms en vez de 782 ms para una oración de 3 segundos, 172 ms en vez de 891 ms para una de
> 10 (el modelo de Whisperer "base" en una RTX 4070). Los archivos de su voz crecen a unos
> 2.1 GB; una computadora sin la tarjeta o sin los archivos escucha en el procesador
> exactamente como antes.
> [Registro del cambio](changes/2026-12-05-voice-mode-ear-on-the-graphics-card.md).

> **Días 4 y 5 (2026-12-04), en la v1.102.0-beta.1.** Comandos
> hablados, Multi-Turn y Ask Execs por voz, **Config → Modo de voz** y los archivos de su voz,
> que se descargan la primera vez que los pides. Pruebas visibles en cada edición: 32 de 32
> (comandos hablados y sus voces) y 17 de 17 (los archivos de su voz).
> [Registro del cambio](changes/2026-12-04-voice-mode-days-4-5.md).

> **Fase 1 (Hablar y escuchar), 2026-11-29.** La prueba visible (puntos de control 1–4 y 9
> del diseño) pasó 28 de 28 en las dos ediciones, y 35 de 35 en una computadora modesta
> simulada (V1). La corrección del fin de turno que mostró la prueba V1 pasó su
> prueba visible: 37 de 37 en las dos ediciones.

## Cómo se usa

1. Haz clic en **Hablar** — el botón perlado entre **Mic** y **Enviar** — o presiona
   **Ctrl+Alt+V**. Permite el micrófono cuando el navegador lo pida.
2. Ella te saluda. Cuando el escenario diga **Te escucho…**, simplemente habla y haz una
   pausa cuando termines.
3. Tus palabras se envían como un mensaje normal del chat: se guardan en el historial y
   usan las opciones de la barra que ya tienes (Multi-Turn, ACPX, Ask Execs,
   Step-by-Step...). Mientras la página siga abierta, tu burbuja muestra una pequeña
   insignia **🎙 hablado**.
4. Ella lee su respuesta en voz alta, oración por oración con Multi-Turn desactivado
   (ver abajo). El código y las tablas se quedan en la pantalla y no se leen. Después te
   vuelve a escuchar.

**Peticiones largas (la compuerta de sonido, 2026-12-08).** Habla todo lo que necesites, hasta
**tres minutos**. Una pregunta rápida sigue terminando tras una pausa corta. Cuando ya llevas
unos 5 segundos hablando, una pausa para pensar ya no termina tu turno: ella espera a que lleves
**3.5 segundos** en silencio (2.5 s con Rápido, 5 s con Paciente), la misma compuerta de sonido
de Whisperer. Lo que dices mientras ella trabaja también se conserva hasta tres minutos (antes
se descartaba a los 30 s).

| Tecla / palabras | Qué pasa |
|---|---|
| **Esc** | Termina el modo de voz al instante |
| **M** | Silencia / reactiva el micrófono |
| **Barra espaciadora** | Salta el resto de lo que ella está diciendo |
| *Hablarle encima* | Hace una pausa; si sigues hablando se detiene, y un "ajá" corto la deja continuar |
| *"Detente"* / *"Cancela"* | Deja de hablar, y una solicitud que sigue en curso se cancela, como con **Cancelar** |
| *"Cállate"* / *"Espera"* | Deja de hablar y te escucha; una solicitud en curso sigue |
| *"Repítelo"* | Vuelve a decir su última respuesta |
| **Ctrl+Alt+V** | Inicia o termina el modo de voz |
| *"Adiós, Tlamatini"* / *"Goodbye, Tlamatini"* | Termina el modo de voz con una despedida |

También termina solo después de **cinco minutos de silencio** o de **una hora**.

## Cómo sabe Tlamatini que le hablaste

**Mic** y **Hablar** identifican el mensaje como una entrada de voz. Si corriges
una transcripción de Mic antes de enviarla, conserva ese origen. Si borras o
reemplazas todo el borrador, recuperas un mensaje del historial o escribes otro
mensaje, se envía como texto. El dictado de Windows (**Win+H**) llega al
navegador como texto normal.

Tlamatini recibe el origen de cada mensaje, incluidas las correcciones que le
envías mientras trabaja. Puedes elegir por separado si quieres oír la respuesta.
El origen se excluye del historial guardado y de las búsquedas en documentos
y en internet.

El chat envía `voice_input` para el origen y `voice_mode` para la reproducción. `agent/input_origin.py` genera la indicación que recibe el modelo.

## Pídele por voz que maneje su propia página (v2.4.1)

Con Multi-Turn desactivado, Tlamatini puede manejar su propia página del chat mientras le hablas. Di "Activa
Multi-Turn", "Abre Modelos en el menú Config" u "Oculta tu canvas". Usa Tlamatini-Controller, espera a que la página
confirme el cambio y luego te dice el resultado. La [guía de Tlamatini-Controller](tlamatini-controller.md) muestra lo que
puede hacer ahí.

- Desde la v2.5.0 también puedes preguntarle así por [Tlachihuani](tlachihuani-controller.md), por ejemplo "Conecta mi
  teléfono" o "Enciende HandGI".
- Para trabajo fuera de su página, como archivos, comandos u otros agentes, ofrece activar Multi-Turn. Después repite tu
  petición.
- El modelo que elegiste debe poder usar herramientas. Si no puede, te dice que elijas otro en **Config → Modelos**.
- El Ear conoce los nombres de la página, así que oye mejor palabras como "Multi-Turn", "canvas" y "ACPX". Aun así puede
  oír mal un nombre; si oyó otro, dilo de nuevo.

## Respuestas habladas oración por oración (v1.100.0)

Con **Multi-Turn desactivado**, una pregunta hablada toma una vía de conversación corta:
ella empieza a hablar en cuanto escribe su primera oración y sigue oración por oración.
Su propia voz neuronal (Bella en inglés, Dora en español; Kokoro en la tarjeta gráfica o
Supertonic en el procesador) habla donde está instalada. Si no, la voz del navegador lee
cada oración, y la página cambia a ella sola si su voz deja de responder. Un checkout de
código fuente toma su voz del entorno de voz de la fase 0; un Tlamatini instalado usa la voz
del navegador mientras los archivos de su voz no estén en la computadora (ver
[Los archivos de su voz](#los-archivos-de-su-voz-primer-uso)). Con **Multi-Turn
activado**, la pregunta pasa por la cadena completa y sus herramientas, y ella lee toda la
respuesta cuando termina, con su propia voz donde está instalada. Prueba visible,
2026-12-01: 36 de 36 en cada edición; su voz
empezó unos 3.6 s después de terminar la pregunta.

## Hablarle encima (v1.101.0)

Mientras ella responde con su propia voz, el micrófono sigue abierto (el cancelador de eco del
navegador quita su voz) y el Ear sigue escuchando:

* Empieza a hablar y ella hace una pausa en aproximadamente un cuarto de segundo.
* Sigue hablando y ella se detiene y te escucha. El chat conserva sólo lo que escuchaste de su
  respuesta, seguido de *[interrumpida por la persona]*; el modelo nunca lee esa marca.
* Un "ajá", "sí" o "claro" corto la deja continuar donde se detuvo. Su propio eco y los
  sonidos sueltos se ignoran.

Con la voz del navegador los turnos no se enciman, y la **barra espaciadora** sigue saltando.
Smart Turn v3.2 puede terminar tu turno antes cuando está seguro de que terminaste, y sus
labios siguen su voz real. El modelo de voz se carga desde esta computadora, así que las
primeras palabras ya no esperan una consulta a internet (con una ruta IPv6 rota habían
esperado 170 s). Pruebas visibles, 2026-12-02: hablarle encima pasó 16 de 16 en cada edición
(ella hizo la pausa unos 230 ms después de la primera palabra); 15 sonidos cortos y 15
interrupciones pasaron en cada edición, y una prueba de eco de 10 minutos no tuvo pausas falsas.

## Comandos hablados, Multi-Turn y Ask Execs por voz (fase 3)

Una frase que es **solo** un comando nunca se envía al chat. Palabras como "por favor" o
"Tlamatini" alrededor no cambian nada, y una frase que solo contiene la palabra (*"Cancela
la reunión de mañana"*) es un mensaje normal. Los dos idiomas funcionan en las dos
ediciones.

| Di | Qué pasa |
|---|---|
| *"Detente"*, *"Cancela"*, *"Olvídalo"* | Deja de hablar, y una solicitud que sigue en curso se cancela, como con **Cancelar** |
| *"Cállate"*, *"Espera"*, *"Un momento"* | Deja de hablar y te escucha; una solicitud en curso sigue |
| *"Repítelo"*, *"Otra vez"*, *"¿Qué dijiste?"* | Vuelve a decir su última respuesta |

* **Multi-Turn por voz.** Mientras corre una solicitud Multi-Turn hablada, ella sigue
  escuchando: *"Detente"* la cancela, y cualquier otra cosa que digas la guía, como si la
  escribieras mientras trabaja (ver [Steering](steering.md)). Cuando termina, lee la
  respuesta con su propia voz.
* **Ask Execs por voz.** Cuando una herramienta necesita tu permiso, ella pregunta en voz
  alta: *"¿Puedo ejecutar …? Por favor di sí o no."* Un *"Sí"* o *"Adelante"* corto la
  ejecuta; un *"No"* o *"No lo hagas"* la rechaza, y el diálogo Permitir/Denegar sigue tu
  respuesta. Si después de dos intentos no te entiende, el diálogo se queda en la pantalla
  para el mouse.

## El modo de voz y el avatar se turnan (v1.105.0)

El modo de voz y el avatar comparten las mismas bocinas, y el modo de voz va primero:

- Haz clic en **Hablar** mientras el avatar habla y el avatar se calla al instante, para que
  escuches que empieza el modo de voz.
- Mientras el modo de voz está activo, ninguna otra página de Tlamatini habla; las otras páginas
  pueden volver a hablar cuando el modo de voz termina o se cierra su página.
- Cuando marcas una casilla de la barra de herramientas, el avatar (con el modo de voz apagado) y
  el modo de voz dicen las mismas palabras sobre ella, cada uno con su propia voz. Desmarcar una
  casilla no dice nada en ninguno de los dos.
- Para **Compact mode** y **Self-modify**, la línea "está activado" o "está desactivado" del
  propio servidor se queda en el chat y no se lee en voz alta.

Cómo funciona: `voice_runtime.js` le da un dueño a las bocinas. `TLM_VOICE.claim('voice-mode')`
calla al avatar y avisa a sus otras páginas por el BroadcastChannel `tlm-voice`, que se renueva
mientras corre el modo de voz; `release()` o cerrar la página las libera. `voice_mode.js` guarda
en un solo lugar las palabras de cada casilla, `boxText()`: el modo de voz las dice y, con el
modo de voz apagado, `avatarSays()` le pasa las mismas palabras a `avatar.js`
(`TlmAvatar.say()`). Compact mode y Self-modify hablan solo después de que responde el servidor
(`SERVER_BOXES`). Verificaciones: `agent/test_voice_mode_phase3.py` y las suites visibles
`voice_mode_same_words_visible.py` y `voice_mode_avatar_yields_visible.py`.

## Config → Modo de voz

**Config → Modo de voz** guarda tres opciones en este navegador:

| Ajuste | Opciones |
|---|---|
| Cuando dejas de hablar | **Rápido**, **Equilibrado** (recomendado) o **Paciente** (los ajustes de abajo) |
| El idioma en que hablas | **Español**, **Inglés** o **Detectarlo** por tus primeras palabras |
| Su voz | **Su propia voz** (recomendada): Kokoro en una tarjeta gráfica NVIDIA; sin ella, la voz del navegador · **Su voz del procesador**: Supertonic, sin tarjeta gráfica; puede ser lenta en una computadora modesta · **Orpheus**: a través de Ollama, solo en inglés, el modelo de voz de Config → Modelos → Voz · **Voz del navegador**: la más ligera, no carga ningún modelo de voz |

En una computadora sin tarjeta gráfica NVIDIA, *Su propia voz* es la voz del navegador: ahí
Supertonic era más lenta que el habla (silencios entre oraciones) y hacía más lenta la
escucha, así que solo habla cuando tú la eliges (decisión de Angela, 2026-12-04).

## Los archivos de su voz (primer uso)

Un Tlamatini instalado no trae los archivos de su voz (la versión publicada debe pesar menos
de 2 GB) y habla con la voz del navegador hasta que los pidas. Smart Turn (8 MB) sí viene en
el instalador.

| Archivos | Tamaño | Para |
|---|---|---|
| Su propia voz | unos 2.1 GB | una tarjeta NVIDIA de la generación Turing (GeForce 16 y 20) o más nueva, con un controlador para CUDA 13 |
| Su voz del procesador | unos 400 MB | cualquier computadora |

* **Se pregunta una vez.** En una computadora con esa tarjeta, el primer **Hablar** pregunta
  una sola vez si quieres descargar su propia voz; su voz del procesador solo se pregunta
  cuando la eliges en Config → Modo de voz y guardas. **Descargar** la empieza; **Ahora no**
  deja la voz del navegador. **Archivos de su voz**, en Config → Modo de voz, descarga
  cualquiera de las dos cuando quieras, muestra el avance y puede **Cancelar**.
* **Se verifica.** Cada archivo está fijado a su SHA-256; un archivo que no coincide se borra
  y la voz no se instala. Si la conexión se corta, la descarga sigue donde se quedó. Hace
  falta unas 3.5 veces su tamaño libres en el disco. El antivirus de Windows lee cada
  biblioteca nueva por un momento; la instalación lo espera (como máximo 60 s) en vez de fallar.
* **Escucha más rápida.** Su propia voz también trae cuBLAS 12 de NVIDIA (553 MB de la
  descarga), así que el Ear escribe tus palabras en la tarjeta gráfica: unas 10 veces más
  rápido para una oración corta (78 ms en vez de 782 ms en una RTX 4070, modelo "base"). Una
  descarga anterior de su voz (versión 1) baja solo este archivo. Sin tarjeta NVIDIA o sin los
  archivos de su voz, el Ear escucha en el procesador, exactamente como antes: no hay nada que
  activar ni desactivar.
* **Se comparte.** Los archivos van a `%LOCALAPPDATA%\Tlamatini\voice_models` y
  `%LOCALAPPDATA%\Tlamatini\voice_packages`; las dos ediciones y todos los Tlamatini de la
  computadora los comparten, así que cada voz se descarga una sola vez.
* **Lista.** Termina el modo de voz y presiona **Hablar** otra vez para oír su nueva voz.
* El registro de Tlamatini sigue cada descarga en líneas `[VOICE-PACK]`.
* Un checkout de código fuente ya habla desde su entorno de voz de la fase 0, así que ahí no
  se ofrece nada.

DirectML (230 MB, cualquier tarjeta gráfica) se midió primero y se descartó: las capas de
Kokoro no corren en él.

## Dónde funciona

* En la página abierta **en la computadora de Tlamatini** (`http://localhost:...`) o con
  **HTTPS**. Los navegadores niegan el micrófono a páginas `http://` abiertas desde otra
  computadora.
* Usa el micrófono **del dispositivo que muestra la página**. El botón **Mic** es
  distinto: graba el micrófono de la computadora de Tlamatini.
* Una sola sesión activa por Tlamatini. Si inicias el modo de voz en una segunda pestaña,
  se pasa a ella y la primera pestaña te lo avisa.

## Cómo funciona (mantenimiento)

```text
navegador: voice_mode.js + voice_mode_capture_worklet.js (AudioWorklet, 16 kHz mono)
   │  tramas de 20 ms, encabezado "TV" de 16 bytes (firma · versión · tipo · secuencia · ms · turno)
   ▼
/ws/voice-mode/  →  agent/voice_mode_consumer.py (una sesión activa por proceso web)
   │
   ▼
agent/voice_mode_runtime.py  →  trabajador residente en el Python incluido, loopback + token de un uso
   │
   ▼
agents/whisperer/voice_ear_worker.py
   Silero VAD (los archivos ONNX de faster-whisper) → Endpointer (pausa → revisión de palabras → tope)
   → faster-whisper (el modelo de Whisperer en Config ▸ Modelos; en la tarjeta gráfica con el
     cuBLAS 12 de los archivos de su voz (TLAMATINI_EAR_DLL_DIRS), si no el procesador) → palabras "final"
   │
   ▼
navegador → el formulario normal del chat → la respuesta normal → TLM_VOICE.speak → escuchar otra vez
```

| Archivo | Función |
|---|---|
| `agent/voice_mode_settings.py` | Tramas, formato interno, ajustes, reglas de palabras (solo biblioteca estándar; también se copia a la raíz de la instalación) |
| `agent/voice_mode_runtime.py` | Inicia/detiene el trabajador Ear y entrega sus eventos a la sesión dueña |
| `agent/voice_mode_consumer.py` | El WebSocket: hello, listen, pause, end y las tramas de audio |
| `agents/whisperer/voice_ear_worker.py` | Detección de voz, fin de turno y reconocimiento |
| `static/agent/js/voice_mode.js` | Botón, escenario, turnos, envío y voz |
| `static/agent/js/voice_mode_capture_worklet.js` | Micrófono → tramas de 16 kHz y 16 bits |
| `static/agent/css/voice_mode.css` | Aspecto del botón y del escenario |
| `agent/test_voice_mode.py` | Ajustes, tramas, fin de turno, socket, runtime y empaquetado |
| `agent/test_voice_mode_barge.py` | Hablarle encima, sonidos cortos, eco, recorte, Smart Turn y ritmo |
| `agent/test_speech_model_offline.py` | El modelo de voz cargado primero desde el disco |
| `agent/voice_packs.py` | Los archivos de su voz: fijaciones, la revisión de NVIDIA, la oferta, la descarga, la verificación y la instalación, y el cuBLAS 12 del Ear junto a ellos (solo biblioteca estándar) |
| `agent/voice_packs_views.py` | `/agent/voice_packs/` (estado), `start/` y `cancel/` |
| `static/agent/js/voice_mode_config.js` | Config → Modo de voz y sus filas de **Archivos de su voz** |
| `agent/management/commands/check_voice_mode.py` | Compuerta de publicación: inicia los trabajadores que escuchan y hablan, y el socket |
| `agent/test_voice_mode_phase3.py` | Comandos hablados, escuchar mientras trabaja, Ask Execs por voz, la voz elegida |
| `agent/test_voice_packs.py` | Los archivos de su voz: fijaciones, la oferta, descarga e instalación, las direcciones, el registro |

**Fin de turno.** Tras una pausa corta, el Ear escribe lo que se dijo y revisa las últimas
palabras. Una frase que termina en *"y"*, *"que"*, *"la"*, *"se llama"*, *"and"*, *"the"*
espera una pausa más larga, así que una respiración a media frase no te interrumpe. En una
computadora lenta, esa versión escrita puede seguir en proceso cuando termina la pausa más
larga: entonces el Ear la espera en lugar de escribir las mismas palabras por segunda vez
(en la máquina de prueba V1, una segunda decodificación sumaba 3–4 s a cada turno).

**La compuerta de sonido (2026-12-08).** Tras 5 s de habla (`GATE_AFTER_S`) el turno es una
petición larga: ni Smart Turn ni unas palabras que parecen terminadas lo cierran, y no se revisan
las palabras en sus pausas. Solo el silencio de la compuerta de su ajuste lo termina, y sus
palabras se escriben una sola vez. Un turno dura como máximo tres minutos (`MAX_TURN_S`); entonces
se escribe lo dicho hasta ahí. Un turno más largo que una ventana de Whisper (30 s) se escribe con
marcas de tiempo, para que no se pierda ninguna palabra donde Whisper lo corta. La petición de
Angela, de 34 segundos, se había enviado tras una pausa de 0.9 s porque sus últimas palabras
parecían terminadas. El Ear, la página y la vía de conversación conservan hasta 12,000
caracteres de un turno (`MAX_TURN_TEXT`, y `QUESTION_CHARS` en `voice_brain.py`); antes se
cortaban en 4,000, y en 400 mientras ella trabaja: una petición larga llegaba cortada al
modelo.

| Ajuste | Revisa las palabras tras | Contesta de todos modos tras | Una petición larga termina tras |
|---|---|---|---|
| snappy | 0.6 s | 1.6 s | 2.5 s |
| **balanced** (predeterminado) | 0.9 s | 2.6 s | 3.5 s |
| patient | 1.4 s | 4.0 s | 5.0 s |

**Config → Modo de voz** guarda el ajuste, el idioma (`auto`, `en`, `es`; en esta edición el
predeterminado es `es`) y su voz (`auto`, `processor`, `orpheus`, `browser`) en el
almacenamiento del navegador `tlm_voice_mode_v1`
(`{"preset": ..., "language": ..., "voice": ...}`); el servidor los vuelve a revisar
(`voice_mode_settings.validate_settings`).

**Códigos de cierre:** 4401 sin sesión iniciada · 4403 otro sitio · 4409 otra pestaña
tomó el modo de voz · 4413 trama demasiado grande · 4429 demasiadas tramas.

## Contratos — no debilitarlos

1. El proceso web nunca importa una biblioteca de voz. El Ear no tiene ventana ni shell;
   su salida va al registro principal de Tlamatini como `[VoiceEar]`.
2. El audio se queda en memoria y nunca se escribe en disco. El registro guarda
   longitudes y tiempos, nunca tus palabras (el historial del chat las guarda, como los
   mensajes escritos).
3. Con la voz del navegador, las tramas solo van al servidor en tu turno; mientras ella
   habla, el micrófono sigue abierto pero sus tramas se descartan (semidúplex). Mientras
   habla con su propia voz, las tramas también llegan al Ear para que puedas interrumpirla;
   el cancelador de eco del navegador quita su voz y el Ear descarta lo que queda de su eco.
4. Tus palabras se envían **solo** por el formulario normal del chat. No hay una segunda
   vía de envío.
5. Las invenciones de Whisper a partir del silencio (*"Gracias por ver el video"*) se
   descartan; un *"Gracias"* real se conserva.
6. Computadoras pequeñas: el Ear usa como máximo cuatro hilos, deja un núcleo libre y ahí
   corre con prioridad por debajo de lo normal.
7. Escuchar no descarga nada: la detección de voz usa los archivos de Silero que
   faster-whisper ya trae, y el reconocimiento usa el mismo modelo de Whisper que el Mic.
8. Los archivos de su voz se descargan solo cuando una persona lo pide (**Descargar**), se
   verifican contra su SHA-256 fijado y se instalan completos o no se instalan, y solo el
   trabajador que habla los carga: el proceso web nunca los importa. Su cuBLAS 12 solo lo
   carga el trabajador que escucha, por ruta completa; una biblioteca que no se puede cargar se
   informa como error, nunca como una ventana de Windows que el trabajador tendría que esperar.
9. Una petición larga termina solo con la compuerta de sonido de su ajuste, y un turno, igual que
   lo que dices mientras ella trabaja (`HOLD_MAX_S`), puede durar `MAX_TURN_S` (tres minutos).
   Nunca acortes ninguno: una petición cortada se envía a medias, y las palabras descartadas
   mientras ella trabaja se pierden.

## Límites

* Con la voz del navegador no puedes interrumpirla hablando: usa la **barra espaciadora**
  o **Esc**.
* No hay subtítulos en vivo mientras hablas. Con Multi-Turn activado, ella empieza a leer
  solo cuando la respuesta está completa.
* La insignia **🎙 hablado** no se guarda: después de recargar, el mensaje se ve como uno
  escrito.

## Verificaciones

* Pruebas unitarias (consola visible): `python Tlamatini/manage.py test agent.test_voice_mode agent.test_voice_mode_barge agent.test_speech_model_offline agent.test_voice_mode_phase3 agent.test_voice_packs agent.test_input_origin agent.test_steering`
* Prueba visible (Chrome con interfaz, fotos de Shoter), puntos de control 1–4 y 9:
  `python .claude/skills/tlamatini-daily-chat-test/harness/voice_mode_visible.py` —
  pasaron 28 de 28 el 29 de noviembre de 2026.
* Hablarle encima (Chrome con interfaz, fotos de Shoter):
  `python .claude/skills/tlamatini-daily-chat-test/harness/voice_mode_barge_visible.py` —
  pasaron 16 de 16 el 2 de diciembre de 2026; `voice_mode_soak_visible.py` corre la prueba de
  eco de 10 minutos y las 30 veces que se le habla encima.
* Comandos hablados y sus voces (Chrome con interfaz, fotos de Shoter):
  `python .claude/skills/tlamatini-daily-chat-test/harness/voice_mode_phase3_visible.py` —
  pasaron 32 de 32 en cada edición el 4 de diciembre de 2026.
* Los archivos de su voz (Chrome con interfaz, fotos de Shoter):
  `python .claude/skills/tlamatini-daily-chat-test/harness/voice_packs_visible.py` copia su
  voz del procesador desde una copia local a una carpeta de prueba, así que no descarga nada;
  pasaron 17 de 17 en cada edición el 4 de diciembre de 2026.
* El Ear en la tarjeta gráfica (consola visible, 5 de diciembre de 2026): después de que la
  actualización descargó cuBLAS 12 en los archivos de su voz (553 MB, de la versión 1 a la 2 en
  37 s), el propio Recognizer del trabajador tardó 78 ms (tarjeta gráfica) contra 782 ms
  (procesador) en una oración de 3.1 segundos, y 172 ms contra 891 ms en una de 9.8, con las
  mismas palabras en los dos casos. Un archivo de cuBLAS roto a propósito se rechazó en
  0.00 s sin ninguna ventana de Windows, en las dos ediciones.
* Compuerta de publicación: `python Tlamatini/manage.py check_voice_mode` inicia los
  trabajadores que escuchan y hablan, y el socket; `build.py` la corre dentro de la app
  congelada y se niega a empaquetar si falla. Desde el código fuente pasó en cada edición el
  4 de diciembre de 2026; no se hizo una compilación congelada.
* Resistencia (Chrome con interfaz, fotos de Shoter): `voice_mode_soak_visible.py --minutes 30
  --interruptions 30` borra el historial del chat de la cuenta con la que entra, reproduce 30
  minutos de sus respuestas por las bocinas y luego le habla encima 30 veces. 4 de diciembre
  de 2026: inglés 9 de 9 (37 respuestas a 37 preguntas, ninguna pausa falsa, 15 de 15 sonidos
  cortos y 15 de 15 interrupciones); español 9 de 9 en la segunda corrida (46 respuestas a 46
  preguntas, ninguna pausa falsa, 15 de 15 sonidos cortos y 15 de 15 interrupciones). En la
  primera corrida en español un *"Ajá"* se escribió como *"Ás"* y ella se detuvo; ahora *"as"*
  es un sonido corto en español.
* Una computadora modesta (V1): agrega `--profile V1`. Al Ear se le dice que tiene 4
  núcleos, 8 GB y ninguna tarjeta gráfica mediante `TLAMATINI_VOICE_PROFILE` (un objeto
  JSON como `{"cores": 4, "ram_gb": 8, "gpu": false}`, solo para pruebas; si no se puede
  leer, se ignora y el registro lo dice), CUDA queda oculta y cada proceso de la prueba se
  limita a cuatro procesadores lógicos. La línea del Ear en el registro dice entonces
  `(INJECTED for a test)`. La prueba agrega verificaciones del perfil del Ear, de los
  procesadores, de la fluidez (tiempo de cuadro p95 ≤ 50 ms) y de una sola decodificación
  por turno (cada decodificación queda en el registro como `VOICE-EAR decode trial` o
  `final`), e informa cuándo se escribieron tus palabras y cuándo empezó su voz, medido desde
  el final de las palabras grabadas. Pasaron 35 de 35 el 29 de noviembre de 2026, antes de la
  corrección del fin de turno, y 37 de 37 con ella, en las dos ediciones.
