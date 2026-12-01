# Modo de voz — habla con Tlamatini sin usar las manos

> Última versión publicada: **[v1.100.0](changes/2026-12-01-v1.100.0.md)**.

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

| Tecla / palabras | Qué pasa |
|---|---|
| **Esc** | Termina el modo de voz al instante |
| **M** | Silencia / reactiva el micrófono |
| **Barra espaciadora** | Salta el resto de lo que ella está diciendo |
| **Ctrl+Alt+V** | Inicia o termina el modo de voz |
| *"Adiós, Tlamatini"* / *"Goodbye, Tlamatini"* | Termina el modo de voz con una despedida |

También termina solo después de **cinco minutos de silencio** o de **una hora**.

## Respuestas habladas oración por oración (v1.100.0)

Con **Multi-Turn desactivado**, una pregunta hablada toma una vía de conversación corta:
ella empieza a hablar en cuanto escribe su primera oración y sigue oración por oración.
Su propia voz neuronal (Bella en inglés, Dora en español; Kokoro en la tarjeta gráfica o
Supertonic en el procesador) habla donde está instalada. Si no, la voz del navegador lee
cada oración, y la página cambia a ella sola si su voz deja de responder. Un checkout de
código fuente toma su voz del entorno de voz de la fase 0; las versiones instaladas usan la
voz del navegador mientras los archivos de voz no se empaqueten. Con **Multi-Turn
activado**, la pregunta pasa por la cadena completa y sus herramientas, y ella lee toda la
respuesta cuando termina. Prueba visible, 2026-12-01: 36 de 36 en cada edición; su voz
empezó unos 3.6 s después de terminar la pregunta.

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
   → faster-whisper (el modelo de Whisperer en Config ▸ Modelos; la tarjeta gráfica cuando funciona,
     si no el procesador) → palabras "final"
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

**Fin de turno.** Tras una pausa corta, el Ear escribe lo que se dijo y revisa las últimas
palabras. Una frase que termina en *"y"*, *"que"*, *"la"*, *"se llama"*, *"and"*, *"the"*
espera una pausa más larga, así que una respiración a media frase no te interrumpe. En una
computadora lenta, esa versión escrita puede seguir en proceso cuando termina la pausa más
larga: entonces el Ear la espera en lugar de escribir las mismas palabras por segunda vez
(en la máquina de prueba V1, una segunda decodificación sumaba 3–4 s a cada turno).

| Ajuste | Revisa las palabras tras | Contesta de todos modos tras |
|---|---|---|
| snappy | 0.6 s | 1.6 s |
| **balanced** (predeterminado) | 0.9 s | 2.6 s |
| patient | 1.4 s | 4.0 s |

El ajuste y el idioma (`auto`, `en`, `es`; en esta edición el predeterminado es `es`) se
leen del almacenamiento del navegador `tlm_voice_mode_v1`
(`{"preset": ..., "language": ...}`); todavía no hay pantalla de ajustes.

**Códigos de cierre:** 4401 sin sesión iniciada · 4403 otro sitio · 4409 otra pestaña
tomó el modo de voz · 4413 trama demasiado grande · 4429 demasiadas tramas.

## Contratos — no debilitarlos

1. El proceso web nunca importa una biblioteca de voz. El Ear no tiene ventana ni shell;
   su salida va al registro principal de Tlamatini como `[VoiceEar]`.
2. El audio se queda en memoria y nunca se escribe en disco. El registro guarda
   longitudes y tiempos, nunca tus palabras (el historial del chat las guarda, como los
   mensajes escritos).
3. Las tramas solo van al servidor en tu turno. Mientras ella habla, el micrófono sigue
   abierto pero sus tramas se descartan (semidúplex: ningún eco llega al Ear).
4. Tus palabras se envían **solo** por el formulario normal del chat. No hay una segunda
   vía de envío.
5. Las invenciones de Whisper a partir del silencio (*"Gracias por ver el video"*) se
   descartan; un *"Gracias"* real se conserva.
6. Computadoras pequeñas: el Ear usa como máximo cuatro hilos, deja un núcleo libre y ahí
   corre con prioridad por debajo de lo normal.
7. Nada nuevo que descargar: la detección de voz usa los archivos de Silero que
   faster-whisper ya trae, y el reconocimiento usa el mismo modelo de Whisper que el Mic.

## Límites de la fase 1

* No puedes interrumpirla hablando (todavía no hay barge-in): usa la **barra espaciadora**
  o **Esc**.
* No hay pantalla de ajustes ni subtítulos en vivo mientras hablas; ella empieza a leer
  solo cuando la respuesta está completa.
* La insignia **🎙 hablado** no se guarda: después de recargar, el mensaje se ve como uno
  escrito.

## Verificaciones

* Pruebas unitarias (consola visible): `python Tlamatini/manage.py test agent.test_voice_mode`
* Prueba visible (Chrome con interfaz, fotos de Shoter), puntos de control 1–4 y 9:
  `python .claude/skills/tlamatini-daily-chat-test/harness/voice_mode_visible.py` —
  pasaron 28 de 28 el 29 de noviembre de 2026.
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
  corrección del fin de turno; la prueba con la corrección está **pendiente**.
