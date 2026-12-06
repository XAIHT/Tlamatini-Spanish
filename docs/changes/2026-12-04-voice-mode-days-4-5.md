# Modo de voz, días 4 y 5 · 4 de diciembre de 2026

Publicado en la [v1.102.0-beta.1](2026-12-05-v1.102.0-beta.1.md): este trabajo sigue a la v1.101.0
([registro de la versión](2026-12-03-v1.101.0.md)) y se hizo commit el 4 de diciembre de 2026 (inglés `005d0bab`, español `cbdbe95`).

El 4 de diciembre Angela pidió cubrir al menos dos días del plan del modo de voz, en las dos
ediciones: el día 4 (comandos hablados, Multi-Turn y Ask Execs por voz, Config → Modo de voz,
la opción de Orpheus y la decisión para computadoras sin tarjeta gráfica) y el día 5 (los
archivos de su voz al primer uso, la compuerta de la compilación congelada, los dos barridos
de inclusión, una prueba de resistencia de 30 minutos y la documentación). Cómo se usa:
[Modo de voz](../voice-mode.md).

## Decisiones

* **Una computadora sin tarjeta gráfica NVIDIA habla con la voz del navegador.** En el perfil
  de computadora modesta, Supertonic era más lenta que el habla (silencios entre oraciones) y
  hacía más lenta la escucha, así que su voz del procesador solo habla cuando se elige.
* **Los archivos de su voz se piden y luego se descargan.** Un Tlamatini instalado no los trae
  (la versión publicada debe pesar menos de 2 GB). El primer Hablar en una computadora con una
  tarjeta NVIDIA adecuada pregunta una vez; su voz del procesador solo se pregunta cuando se
  elige. Smart Turn (8 MB) va dentro del instalador.
* **CUDA, no DirectML.** Primero se midió DirectML (230 MB, cualquier tarjeta DirectX 12): las
  capas ConvTranspose de Kokoro no corren en él, así que su propia voz usa las bibliotecas
  CUDA 13 de NVIDIA (unos 1.5 GB).

## Qué cambió

* `agent/voice_mode_settings.py`: comandos de frase completa (*detente*, *cállate*,
  *repítelo*) y respuestas cortas de sí o no, en los dos idiomas; la elección de voz (`auto`,
  `processor`, `orpheus`, `browser`) y el motor que pide cada una; una prueba de "sin
  palabras" más estricta para los turnos cortos decodificados con silencio alrededor.
* `agent/voice_mode_consumer.py`: marca un comando para que nunca llegue al chat; lee un sí o
  un no hablado; deja que su propia voz diga un texto que tiene la página (una respuesta de
  Multi-Turn, una repetición, su pregunta); sigue escuchando mientras corre una solicitud
  hablada; pasa la voz elegida al trabajador que habla; ofrece los archivos de su voz cuando su
  voz no pudo iniciar.
* `agent/voice_mode_runtime.py`: inicia el trabajador que habla con el motor elegido y con los
  archivos de voz descargados al frente de su ruta, y lo reinicia cuando cambian; solo el
  entorno de la fase 0 de un checkout de código fuente cuenta como que ya tiene su voz.
* `agents/whisperer/voice_ear_worker.py`: una vigilancia mientras ella trabaja (un alto, o
  palabras para guiarla, nunca toman el turno), un turno de respuesta donde una sola palabra
  corta cuenta, y turnos cortos decodificados con silencio alrededor.
* `agents/talker/voice_mouth_worker.py`: el motor que pide Config → Modo de voz; Orpheus a
  través de Ollama (decodificado con SNAC, solo en inglés); los archivos de voz descargados al
  frente de su propia ruta.
* `agent/voice_packs.py` y `agent/voice_packs_views.py` (nuevos), `agent/urls.py`: los
  archivos de su voz. Fijaciones (el SHA-256 de PyPI para los wheels, las copias de la fase 0
  para los archivos de modelo de Kokoro, el de Hugging Face para los de Supertonic), la
  revisión de NVIDIA (un controlador para CUDA 13, una tarjeta Turing o más nueva), la
  revisión de espacio libre, la descarga que se reanuda, la instalación atómica y la
  cancelación; `GET /agent/voice_packs/`, `POST /agent/voice_packs/start/` y `cancel/`.
* Página: `voice_mode_config.js` (nuevo: Config → Modo de voz y sus filas de archivos de su
  voz); `voice_mode.js` (comandos, repetir, escuchar mientras trabaja, Ask Execs por voz, la
  oferta del primer Hablar y su avance); `agent_page_dialogs.js` (el diálogo
  Permitir/Denegar avisa al modo de voz cuando se abre y se cierra, y acepta una respuesta
  hablada); `voice_mode.css`; `agent_page.html` (la opción del menú y el diálogo).
* `tlamatini/settings.py`: el logger `agent.voice_packs` y la versión estática.
* `agent/management/commands/check_voice_mode.py` (nuevo): la compuerta de publicación.
  `build.py` nombra los módulos nuevos (módulos requeridos e importaciones ocultas), incluye
  Smart Turn (con su SHA-256 revisado) y corre la compuerta dentro de la app congelada;
  `build_runtime_assets.py` y `copy_source_assets.py` llevan los archivos nuevos.
* `scripts/voice_mode_phase0/spike_kokoro_phrases.py`: `--dml`, la medición de DirectML.
* Pruebas: `agent/test_voice_mode_phase3.py` y `agent/test_voice_packs.py` (nuevas);
  `test_voice_mode.py`, `test_voice_mode_barge.py` y `test_voice_brain.py` actualizadas.
  Pruebas visibles `voice_mode_phase3_visible.py` y `voice_packs_visible.py` (nuevas).

No hay migración. No hay dependencias nuevas en `requirements.txt`: los archivos de su voz se
descargan al primer uso.

## Evidencia

Todo el 4 de diciembre de 2026, en consolas visibles y en Chrome con ventana, con fotos de
Shoter:

* Pruebas unitarias: 234 OK en cada edición (`agent.test_voice_mode`, `test_voice_brain`,
  `test_voice_speakable`, `test_voice_mode_barge`, `test_voice_mode_phase3`,
  `test_voice_packs`, `test_dialog_dismissal_policy`); ruff y ESLint limpios (13:21, después
  del arreglo de *"as"*; 233 OK a las 12:03, antes de él).
* Comandos hablados y sus voces (`voice_mode_phase3_visible.py`): 32 de 32 en español
  (11:03) y en inglés (11:14).
* Los archivos de su voz (`voice_packs_visible.py`): 17 de 17 en inglés (11:59) y en español
  (12:01). La voz del procesador se copió desde esta computadora a una carpeta de prueba: no
  se descargó nada.
* Una descarga real de prueba de su propia voz a una carpeta de prueba, con permiso de Angela
  (11:07–11:10): 1,501 MB en total, tomando de esta computadora los archivos que la fase 0 ya
  tenía. Se instaló, y luego su voz corrió en la tarjeta gráfica solo con los archivos
  descargados (11:11).
* Compuerta de publicación desde el código fuente
  (`python Tlamatini/manage.py check_voice_mode`): pasó en cada edición.
* Los dos barridos de inclusión (self-update y self-modify): limpios en cada edición.
* Resistencia (`voice_mode_soak_visible.py --minutes 30 --interruptions 30`): inglés 9 de 9
  (12:07–12:40): 30 minutos, 37 respuestas a 37 preguntas, ninguna pausa falsa, y luego 15 de
  15 sonidos cortos y 15 de 15 interrupciones (pausa mediana de 270 ms). Español, primera
  corrida 8 de 9 (12:41–13:16): 30 minutos, 48 respuestas a 48 preguntas, ninguna pausa
  falsa, 15 de 15 interrupciones (mediana de 274 ms), pero 14 de 15 sonidos cortos: un
  *"Ajá"* se escribió como *"Ás"*, que no estaba en la lista de sonidos cortos, así que ella
  se detuvo en lugar de seguir. Español, segunda corrida 9 de 9 (15:51–16:25), con el arreglo
  y el historial del chat borrado: 30 minutos, 46 respuestas a 46 preguntas, ninguna pausa
  falsa, y luego 15 de 15 sonidos cortos (tres de ellos *"Ajá"*) y 15 de 15 interrupciones
  (pausa mediana de 278 ms). Dos intentos en español entre ambas no terminaron: el de las
  13:21 se cortó cuando se fue el Internet, y el de las 15:33 se detuvo porque el Ollama local
  no estaba corriendo. El registro de la app no tuvo errores en ninguna de las tres corridas
  completas.

Visto en el camino:

* Las líneas `[VOICE-PACK]` nunca llegaban a `tlamatini.log`: `agent.voice_packs` no tenía
  entrada de logger, y el nivel raíz es WARNING. Corregido, con una prueba.
* Un Python indicado por `TLAMATINI_VOICE_PYTHON` contaba como el entorno de voz de
  desarrollo, así que ahí nunca se ofrecían los archivos de su voz. Ahora solo cuenta el
  entorno de la fase 0.
* La oferta del primer Hablar y su línea de "lista" siempre decían "su propia voz", incluso
  para su voz del procesador. Ahora cada voz tiene su propio título y sus propias líneas.
* En la primera corrida de resistencia en español un *"Ajá"* rápido encima de su respuesta se
  escribió como *"Ás"*, y ella se detuvo. Ahora *"as"* es uno de los sonidos cortos en
  español, con una prueba.
* La prueba de resistencia conservaba el historial del chat de la corrida anterior. El modelo
  leía los cuentos cortados de esa corrida y respondía con dos oraciones cortas, así que su voz
  llenaba menos de la mitad del tiempo (el intento de las 13:21). Ahora la prueba borra el
  historial del chat antes de empezar.

## Lo que no se cubrió

* No se hizo una compilación congelada; la compuerta corrió desde el código fuente.
* Orpheus no se escuchó en una prueba visible; su elección y su motor los cubren las pruebas
  unitarias.
* Las pruebas con ruido y con audífonos, y la prueba en vivo de hablarle encima frente a las
  bocinas, necesitan a una persona en la computadora (día 6).
