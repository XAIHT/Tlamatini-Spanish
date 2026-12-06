# 2026-11-29 · Modo de voz, fase 1 — Hablar y escuchar

> Última versión publicada: **[v1.102.0-beta.1](2026-12-05-v1.102.0-beta.1.md)**.

**Qué cambia para quien lo usa:** un nuevo botón **Hablar** entre **Mic** y **Enviar** inicia
una conversación sin usar las manos. Ella te saluda, te escucha hasta que terminas tu frase,
envía tus palabras como un mensaje normal del chat, lee en voz alta toda su respuesta y te
vuelve a escuchar. Esc lo termina, M silencia, la barra espaciadora salta, *"Adiós,
Tlamatini"* se despide. Guía: [Modo de voz](../voice-mode.md).

## Archivos nuevos

* `Tlamatini/agent/voice_mode_settings.py` — tramas, formato interno, ajustes, reglas de palabras.
* `Tlamatini/agent/voice_mode_runtime.py` — el lanzador del trabajador residente Ear.
* `Tlamatini/agent/voice_mode_consumer.py` — `/ws/voice-mode/`.
* `Tlamatini/agent/agents/whisperer/voice_ear_worker.py` — Silero VAD, fin de turno, faster-whisper.
* `Tlamatini/agent/static/agent/js/voice_mode.js`, `voice_mode_capture_worklet.js`,
  `static/agent/css/voice_mode.css`.
* `Tlamatini/agent/test_voice_mode.py`, `docs/voice-mode.md`.

## Archivos modificados

* `agent_page.html` — el botón Hablar, el escenario del modo de voz, la hoja de estilos
  (antes de `dialog_theme.css`) y el script (después de `chat_dictation.js`).
* `agent_page_layout.js` — el escenario cuenta en la altura del compositor.
* `chat_dictation.js` — el Mic espera mientras el modo de voz está encendido.
* `avatar.js` — el avatar guarda silencio mientras el modo de voz habla por sí mismo.
* `constants.py` — `VOICE_MODE_GREETING`, `VOICE_MODE_FAREWELL` (en primera persona y por nombre).
* `routing.py` — el nuevo socket. `settings.py` — sus registros; sufijo estático `-voice-mode-1`.
* `build.py` — los tres módulos son obligatorios en el archivo congelado; `onnxruntime` se
  verifica en el Python incluido. `build_runtime_assets.py` — los archivos estáticos, la
  copia de ajustes en la raíz de la instalación y el trabajador Ear son obligatorios.
* `test_build_scripts.py` — `voice_mode_settings` es un ayudante local, no un paquete de pip.

Sin migraciones y sin dependencias nuevas. Los archivos del modelo de Silero ya vienen con
faster-whisper; el modelo de Whisper es el mismo que ya usa el Mic (se descarga una sola vez,
la primera vez que se usa cualquiera de los dos).

## Evidencia

Revisión de Angela (29 de noviembre): `test_voice_mode` y `npm run lint` pasan en las dos
ediciones. Prueba visible (Chrome con interfaz, fotos de Shoter, servidor de código fuente en
:8001):

* Inglés 14:53–14:57 y español 14:59–15:02: 28 de 28 cada una.
* Computadora modesta V1 (`--profile V1`: 4 núcleos, 8 GB, sin tarjeta gráfica, CUDA oculta,
  cada proceso limitado a cuatro procesadores lógicos), inglés 16:56–17:01 y español
  17:01–17:05: 35 de 35 cada una. Tiempo de cuadro p95 de 4.3 a 12.4 ms; arranque en frío del
  Ear de 28 a 37 s, en caliente unos 5 s; decodificaciones de 3.2 a 4.0 s en el procesador.

**Corregido después de la prueba V1.** En V1 la revisión de palabras tardaba más que su
ventana (de 0.9 s a 2.6 s), así que cada turno decodificaba dos veces las mismas palabras —tres
con una pausa— y las palabras quedaban escritas unos 8 s después de que la persona dejaba de
hablar. Ahora el Ear espera esa revisión (`Endpointer`, dos pruebas unitarias nuevas), registra
cada decodificación como `VOICE-EAR decode trial|final`, y la prueba V1 verifica que haya una
sola decodificación y mide desde el final real de las palabras grabadas. Quedan pendientes la
revisión de Angela de esta corrección y su prueba visible V1.

Hallazgos para después: el Python del sistema no tiene `cublas64_12.dll`, así que el
reconocimiento pasa al procesador y el evento `ready` sigue diciendo `cuda`; ella lee en voz
alta las marcas de Markdown y los emojis (el limpiador de la fase 2).
