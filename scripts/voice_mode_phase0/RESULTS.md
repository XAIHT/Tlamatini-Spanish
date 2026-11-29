<!-- Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1 -->
# Modo de voz · Resultados de la Fase 0 (Tlamatini, edición en español)

Medido en la computadora de Angela el 2026-11-28, en el espacio de trabajo propio de
Tlamatini-Spanish: su propio `Temp`, su propio entorno de Python y sus propios modelos.
Es la misma Fase 0 que la edición en inglés y se comporta igual; solo cambian el idioma
(español de Latinoamérica, es-MX / `es-419`) y la identidad de la edición (estas rutas,
el puerto 8792 y la instalación `C:\Tlamatini-Spanish`). Los modelos son enlaces duros,
verificados con SHA-256, a los archivos que ya se habían descargado: no se descargó
nada nuevo ni se ocupó más disco. Los resultados de la edición en inglés están en
`C:\Development\XAIHT\Tlamatini\scripts\voice_mode_phase0\RESULTS.md`.
Nada de esto está en un commit. Números crudos: `Temp/voice_mode_phase0/results/*.json`.

## La computadora

- Procesador Intel para laptop con 22 hilos (16 núcleos físicos), 15.5 GB de RAM
  utilizable y disco NVMe.
- Tarjeta gráfica NVIDIA RTX 4070 para laptop con **8 GB** (el diseño suponía 12 GB).
- La memoria libre estuvo entre 1.1 y 3.2 GB durante estas mediciones, menos que en la
  corrida en inglés, así que aquí todo lo que corre en el CPU salió más lento. Cada
  prueba corrió sola.
- **V3** = esta computadora. **V2** = solo CPU, 8 hilos. **V1** = una computadora
  modesta simulada: 4 núcleos, 2 hilos, prioridad "Por debajo de lo normal" y la
  tarjeta gráfica oculta.

## Criterios de salida

| Criterio del diseño | Estado |
|---|---|
| Ruta de reproducción elegida, con las interrupciones falsas medidas | **Hecho** (sección 9): Angela eligió la ruta B (Web Audio); con un control válido, A, B y C dieron 0 interrupciones falsas |
| Voces en español y en inglés elegidas por Angela | **Hecho** (sección 8): Dora (español) y Bella (inglés), las dos de Kokoro; en la tarjeta gráfica hablan sin cortes, y sin ella queda Supertonic (sección 9) |
| Un presupuesto de latencia medido reemplaza al ilustrativo | **Hecho** (sección 5); con Kokoro en la tarjeta gráfica, unos 1.6 s (sección 9) |

## 1. Escucha: Silero VAD v5 y Smart Turn v3.2

| Medida | Python de desarrollo | Python que trae Tlamatini-Spanish | V1 |
|---|---|---|---|
| Silero por ventana de 32 ms (mediana / p95) | 0.16 / 0.24 ms | 0.17 / 0.24 ms | 0.15 / 0.23 ms |
| Decisión de Smart Turn (mediana / p95) | 29.3 / 42.6 ms (4 hilos) | 32.7 / 39.1 ms | 66.6 / 103.7 ms (1 hilo) |

- Silero en ventanas de 512 muestras da exactamente el mismo resultado que por lotes
  (diferencia máxima 0.0). Detección de voz en las grabaciones de prueba: de 0.975 a 1.0.
- Los dos modelos corren en el Python que Tlamatini-Spanish ya instala
  (`C:\Tlamatini-Spanish\python`); no hace falta ninguna dependencia nueva.
- Smart Turn con las voces de Windows: oraciones completas 10/12, cortadas a media
  palabra 10/12, completas con ruido (SNR 15 dB) 11/12 y **pausa a la mitad 0/12**. La
  voz sintética dice el pedazo de antes de la pausa con entonación de final
  (probabilidad media 0.97), así que esto necesita grabaciones reales (`/turns.html`),
  no otro modelo.
- Nuestra extracción de características coincide con la de referencia (diferencia
  máxima 7e-6) y da la misma decisión en 48 de 48 grabaciones.

## 2. Voz a texto: faster-whisper

Doce oraciones de prueba (ocho en inglés y cuatro en español de Latinoamérica), de unos
seis segundos cada una. El tiempo es por oración.

| Perfil | Modelo | Tiempo (mediana) | Factor de tiempo real | WER inglés | WER español | Carga |
|---|---|---|---|---|---|---|
| V2 (8 hilos) | base | 0.66 s | 0.12 | 0.00 | 0.05 | 0.6 s |
| V2 | small | 2.10 s | 0.37 | 0.00 | 0.04 | 1.6 s |
| V2 | large-v3-turbo | 7.12 s | 1.19 | 0.00 | 0.02 | 4.9 s |
| V1 (2 hilos) | base | 1.33 s | 0.23 | 0.00 | 0.05 | 0.6 s |
| V1 | small | 4.00 s | 0.69 | 0.00 | 0.04 | 1.6 s |
| V1 | large-v3-turbo | 17.66 s | 2.81 | 0.00 | no medido | 4.9 s |

- **La ruta con la tarjeta gráfica no funciona hoy.** Los dos perfiles de GPU se
  detienen con `cublas64_12.dll is not found`: ctranslate2 4.8.0 necesita el runtime de
  CUDA 12 (cuBLAS y cuDNN 9) y esta computadora tiene CUDA 13.4. El Whisperer de
  Tlamatini se pasa al CPU sin avisar. Instalar las bibliotecas del runtime de CUDA 12
  es una descarga y necesita la aprobación de Angela.
- large-v3-turbo es demasiado lento en el CPU (2.8 veces más lento que el habla en V1).
  `base` es el modelo indicado para V1; `small` para V2.
- En V1, large-v3-turbo solo corrió las tres primeras oraciones (en inglés) para ahorrar
  tiempo, así que no tiene WER en español.
- Los errores en español son acentos que faltan ("guarde" en lugar de "guardé", "leeme"
  en lugar de "léeme") y el verbo "inicié", que salió mal reconocido.

## 3. Voces (solo femeninas)

"Primera oración" es el tiempo para crear completa la primera oración de prueba.
Orpheus trabaja en streaming, así que su primer sonido puede empezar antes (última
columna).

| Motor | V3 primera oración | V3 factor de tiempo real | V1 primera oración | V1 factor de tiempo real | Primer sonido en streaming |
|---|---|---|---|---|---|
| Supertonic 3 (F1–F5) | 1.53 s | 0.42 | 2.09 s | 0.57 | — |
| Kokoro-82M int8 | 4.44 s | 1.59 | 5.73 s | 1.87 | — |
| Orpheus 3.8B Q4 (Ollama, GPU) | 6.10 s | 1.66 | no se corrió | — | 0.68 s |
| Voces de Windows (Zira, Sabina) | 0.05 s | 0.005 | — | — | — |

- Con la memoria tan baja, lo que corre en el CPU salió entre 1.7 y 1.9 veces más lento
  que en la corrida en inglés (Supertonic 0.42 contra 0.22; Kokoro 1.59 contra 0.96).
  Orpheus, que corre en la tarjeta gráfica, casi no cambió (1.66 contra 1.45). En V1
  (2 hilos) los tiempos salieron casi iguales a los de la corrida en inglés
  (Supertonic 0.57 en las dos), así que la diferencia en V3 viene de lo ocupada que
  estaba la computadora.
- **Supertonic 3 sigue siendo la única voz neuronal lo bastante rápida para todos**:
  aun con la computadora cargada crea la voz más del doble de rápido de lo que dura el
  habla.
- Kokoro aquí ya no alcanza el tiempo real (1.59), y en una computadora modesta es más
  lento todavía.
- Orpheus empieza rápido (0.68 s), pero genera unos 61 tokens de audio por segundo
  cuando el tiempo real necesita unos 84, así que se atrasa en las oraciones largas aun
  en esta tarjeta gráfica. Además **solo habla inglés**, así que no puede ser la voz en
  español de esta edición. (La voz que Tlamatini-Spanish tiene configurada para Talker,
  `leah`, es una voz de Orpheus en inglés.)
- **Español de Latinoamérica:** Kokoro usa espeak `es-419`, no el `es` de España (que
  pronuncia la c y la z con sonido de "th"); su voz en español es Dora. La voz Sabina
  de Windows es español de México. El acento en español de Supertonic todavía necesita
  los oídos de Angela.
- Kokoro llega a espeak-ng (licencia GPL) a través de phonemizer: hay que revisar la
  licencia antes de incluirlo.

## 4. Chat: tiempo hasta la primera oración que puede decir

Diez peticiones cortas a `deepseek-v4.1-flash:cloud` (una de calentamiento y nueve
medidas) con un prompt de voz breve en español de Latinoamérica (de 230 a 260 tokens
con la pregunta). Dos preguntas fueron en español y una en inglés; contestó cada una en
el idioma en que se le preguntó, y en español usó palabras de México ("platicamos",
"qué tanto ocupen"). No hay ningún modelo de chat local en Ollama en esta computadora
(solo modelos en la nube, Orpheus y el de embeddings).

| Pensamiento | Primer token (mediana) | Primera oración (mediana) | Caracteres de pensamiento |
|---|---|---|---|
| el del modelo | 0.47 s | 0.55 s | 249 |
| apagado (`think: false`) | 0.31 s | 0.37 s | 0 |
| bajo (`think: "low"`) | 0.58 s | 0.61 s | 375 |

El prompt de sistema real de Tlamatini es mucho más grande, así que estos números son
el límite inferior. Con el pensamiento apagado, la primera oración llega en 0.37 s,
igual que en la edición en inglés. Con solo tres preguntas por modo, la diferencia
entre "el del modelo" y "bajo" es ruido.

## 5. Presupuesto de latencia medido

Desde que Angela deja de hablar hasta el primer sonido de la respuesta:

| Paso | V3 hoy (voz a texto en el CPU) | V1 computadora modesta |
|---|---|---|
| Silencio antes de que el Oído decida | 0.25 s | 0.25 s |
| Smart Turn | 0.03 s | 0.07 s |
| Voz a texto (`base`, oración de seis segundos) | 0.66 s | 1.33 s |
| Primera oración del chat (pensamiento apagado) | 0.37 s | 0.37 s |
| Primera oración de Supertonic | 1.53 s | 2.09 s |
| **Total** | **unos 2.8 s** | **unos 4.1 s** |

Con el pensamiento encendido hay que sumar unos 0.2 s. Estos números salieron con la
computadora más ocupada; en la corrida en inglés el total fue de unos 2.1 s (V3) y
3.8 s (V1). Decir la primera frase en lugar de toda la primera oración, y mandar
transcripciones parciales mientras ella habla, son los dos recortes más grandes que
quedan. Con la voz a texto funcionando en la tarjeta gráfica se ahorraría todavía más
en V3.

## 6. Qué cambia en el diseño

1. La tarjeta gráfica tiene 8 GB, no 12 GB.
2. La voz a texto en la tarjeta gráfica necesita el runtime de CUDA 12; mientras tanto,
   el plan debe suponer reconocimiento en el CPU y decírselo al usuario en lugar de
   pasarse al CPU en silencio.
3. Motor de voz predeterminado: Supertonic 3. Kokoro y Orpheus quedan como opcionales.
   Actualizado (sección 9): las voces que elegiste son de Kokoro, que corre en tarjetas
   NVIDIA; Supertonic queda para las computadoras sin una.
4. El habla y las voces en español son de Latinoamérica (`es-419`, es-MX), nunca de
   España.
5. Orpheus solo habla inglés: en la edición en español no puede ser la voz de
   Tlamatini.
6. El comportamiento de Smart Turn ante las pausas debe validarse con grabaciones
   reales.
7. Cargar cada modelo una sola vez: la memoria libre puede bajar a 1 GB (en esta
   corrida bajó a 1.1 GB).

## 7. Pendiente (con Angela)

Abre las páginas locales y haz las tres pruebas: edición en español
`http://127.0.0.1:8792/` (`phase0_server.py` de Tlamatini-Spanish) y edición en inglés
`http://127.0.0.1:8791/` (su propia copia en Tlamatini).

1. Prueba de eco: cuarto en silencio, control con la cancelación de eco apagada, rutas
   A/B/C y hablar encima de ella.
2. Elegir las voces (escucha a ciegas y luego guardar).
3. Grabar las ocho oraciones (cuatro con una pausa a la mitad).

Las cuatro páginas ya se revisaron en un Chrome visible el 2026-11-28: cargan en
`es-MX`, la página de voces muestra las 7 voces femeninas en español (Dora, Supertonic
F1–F5 y Sabina) y el audio de la prueba de eco (35 s) se sirve bien. Captura:
`Temp/voice_mode_phase0/shots/es_smoke_desktop.png`.

## 8. Pruebas con Angela (2026-11-28)

Angela hizo las tres pruebas en estas páginas (`http://127.0.0.1:8792/`) con Chrome 158,
sus bocinas y el arreglo de micrófonos de la laptop (Intel Smart Sound Technology).
Grabaciones y resultados: `Temp/voice_mode_phase0/echo/`, `turns/` y `results/`.

### Voces

Eligió a ciegas: **Dora** para español y **Bella** para inglés. Las dos son de Kokoro,
el motor lento: en esta corrida tardó 4.4 s en la primera oración (Supertonic: 1.5 s) y
en una computadora modesta va casi el doble de lento que el habla. Con Kokoro en el CPU,
el presupuesto de la sección 5 sube de unos 2.8 s a unos 5.8 s en V3. Hay que decidir:
Kokoro en la tarjeta gráfica (necesita una descarga que antes hay que medir), o Kokoro
donde alcance y Supertonic en las computadoras modestas.

### Prueba de eco

| Prueba | Resultado |
|---|---|
| Cuarto en silencio | 0 interrupciones falsas (el primer intento contó 1 en su primer segundo) |
| Control, cancelación de eco apagada | "Válida", pero apenas: un solo pedazo de 0.35 s en 35 s de voz (en realidad no la escuchó: sección 9) |
| Ruta A (elemento de audio) | 0 interrupciones falsas |
| Ruta B (Web Audio) | 0 interrupciones falsas |
| Ruta C (WebRTC en bucle) | 0 interrupciones falsas |
| Interrúmpela (ruta C), 2 intentos | Te escuchó las dos veces, pero contó otros 7 y 2 pedazos como interrupciones falsas |

- Con la cancelación de eco apagada, el micrófono casi no escuchó las bocinas (nivel p95
  de −47.5 dB contra −55.9 dB del cuarto en silencio). O las bocinas estaban bajas, o el
  micrófono o Windows ya cancelan el eco por su cuenta; así, el 0 de las rutas A, B y C
  todavía no las distingue. Hay que repetir el control con las bocinas más fuertes.
- En "Interrúmpela", la prueba solo cuenta como tuyo lo que se oye en los 8 s después
  del aviso AHORA; todo lo demás lo cuenta como su voz. Un pedazo llegó antes del aviso
  (a los 4.2 s). Transcribirlos lo resolvió (sección 9): todos eran tú.
- Ruta de reproducción: **todavía sin decidir.**

### Pausas (Smart Turn con grabaciones reales)

| Oraciones | Intentos juzgados | Correctos |
|---|---|---|
| Completas (4) | 4 | 4 (seguridad de 0.94 a 0.99) |
| Con una pausa a la mitad (4) | 15 | 3 |

- "Abre el archivo que se llama … reporte final" salió "terminado" en los 9 intentos.
- La decisión se toma 0.25 s después de que dejas de hablar, con un umbral de 0.5:
  demasiado pronto.
- La página rechazó 4 intentos ("No escuché una pausa a la mitad") porque no encontró un
  silencio de 0.6 s o más. Esa es solo una regla de la prueba, no del Oído.
- Con estas grabaciones, contestar de inmediato solo cuando Smart Turn está muy seguro
  (0.93 o más) y, si no, seguir escuchando, mantiene rápidas las 4 oraciones completas y
  acierta en 12 de las 15 pausas. Son pocas grabaciones: el umbral hay que confirmarlo
  con más oraciones completas.

## 9. Lo que dicen las grabaciones (análisis, 2026-11-28)

`analyze_handson.py` compara cada grabación con el sonido exacto que se reprodujo
(retraso, coherencia y nivel del eco) y transcribe con faster-whisper cada pedazo que la
página contó como voz. Las cuentas del eco están en `echo_math.py`, que ahora usa también
la página. Resultados: `Temp/voice_mode_phase0/results/handson_analysis.json`.

### Eco: el micrófono no escuchó su voz en ninguna prueba

| Prueba | Cancelación de eco | Coherencia con su voz | Parte del sonido que es su voz |
|---|---|---|---|
| Cuarto en silencio (referencia) | encendida | 0.001 a 0.002 | 0.0 a 0.2 % |
| Control | **apagada** | **0.002** | 0.2 % |
| Ruta A | encendida | 0.003 | 1.1 % |
| Ruta B | encendida | 0.001 | 0.1 % |
| Ruta C | encendida | 0.002 | 0.2 % |
| Interrúmpela (2 intentos) | encendida | 0.001 | 0.0 a 0.1 % |

- Aun con la cancelación de eco apagada, el micrófono tuvo con su voz la misma coherencia
  que el silencio. O las bocinas estaban casi en silencio, o el micrófono de la laptop
  (Intel Smart Sound Technology) o Windows ya quitan el sonido de las bocinas por su
  cuenta. Por eso las rutas A, B y C dieron 0: no había eco que cancelar, y todavía no se
  pueden comparar.
- La página decía "válida" porque contaba cualquier sonido. Ahora, en las dos ediciones,
  solo dice "válida" si la coherencia llega a 0.02 (diez veces la del silencio). Lo
  comprobé con estas mismas grabaciones: el control ahora sale "inválida".

**Segundo intento, bocinas fuertes (20:56 a 21:03, veredictos nuevos).** Escuchaste a
Tlamatini con claridad por las bocinas de la laptop, y aun así los cinco controles salieron
"inválida": a lo más −52 dB y coherencia de 0.001 a 0.003 (cuarto en silencio −71 dB; tu
propia voz −23 dB). Las rutas A, B y C volvieron a dar 0 interrupciones falsas, e
"Interrúmpela" escuchó tu "detente" ("bien"). **O sea, el micrófono de esta laptop (Intel
Smart Sound Technology) quita por su cuenta el sonido de las bocinas, antes de que lo
reciba el navegador.** Aquí funciona cualquier ruta; las rutas solo se pueden distinguir
con un micrófono que no cancele el eco por su cuenta.

**Tercer intento, mejoras de audio del micrófono apagadas (21:11 a 21:15).** Con la
opción de Windows "Audio enhancements" (mejoras de audio) apagada, la laptop deja de
cancelar, y por fin la prueba mide a Chrome:

| Prueba | Cancelación de eco de Chrome | Coherencia con su voz | Lo que escuchó el Oído |
|---|---|---|---|
| Control | apagada | **0.62** | 25.1 s de su voz ("válida") |
| Ruta A (elemento de audio) | encendida | 0.001 | nada: 0 interrupciones falsas |
| Ruta B (Web Audio) | encendida | 0.001 | nada: 0 interrupciones falsas |
| Ruta C (WebRTC en bucle) | encendida | 0.001 | nada: 0 interrupciones falsas |
| Interrúmpela (ruta C) | encendida | 0.003 | 3.5 s, nada de su voz ("bien") |

- **La cancelación de eco de Chrome quita su voz por completo en las tres rutas**, y aun
  así deja pasar tu voz. Así que la ruta se puede elegir por otras razones.
- Medido una vez, en esta laptop, con Chrome 158. Firefox y Safari no se probaron.
- **Decisión (Angela, 2026-11-28): ruta B, Web Audio.** Reproduce las frases una tras otra
  sin huecos, como lo necesita hablar por frases, y se detiene al instante cuando le hablas
  encima.

### Interrúmpela: todas las "interrupciones falsas" eras tú

Los 9 pedazos que la página contó como "interrupciones falsas por su propia voz" se
transcribieron como "Detente, por favor", "Stop, please" y "Tlamatini": eras tú
repitiendo la frase (una vez, incluso antes del aviso AHORA). Su coherencia con la voz de
Tlamatini fue de 0.007 a 0.04. **Ninguno fue su propia voz.** Ahora la página solo
cuenta un pedazo como su voz si es coherente con lo que ella decía en ese momento (0.1 o
más) y reporta los demás aparte; con estas grabaciones, las dos pruebas salen "bien".

### Pausas: esperar más no ayuda, porque Smart Turn se convence más

Probabilidad mediana de "ya terminó" según cuánto silencio lleva (con más silencio
quedan menos pausas para medir: de 17 a 7):

| Silencio | 0.25 s | 0.5 s | 0.75 s | 1.0 s | 1.25 s | 1.5 s |
|---|---|---|---|---|---|---|
| Pausa a la mitad | 0.84 | 0.91 | 0.92 | 0.92 | 0.93 | 0.97 |
| Final de la oración | 0.94 | 0.96 | 0.98 | 0.98 | 0.98 | 0.96 |

- Mientras más dura el silencio, más segura está de que terminaste, aunque sea una pausa;
  volver a preguntarle durante la espera empeora las cosas.
- La regla de hoy (0.5 a los 0.25 s) habría interrumpido 14 de tus 17 pausas.
- La mejor regla medida: contestar de inmediato solo si Smart Turn da 0.93 o más a los
  0.25 s; si no, esperar a que el silencio llegue a 2 s, sin volver a preguntarle. Con tus
  grabaciones interrumpe 5 de 17 pausas, y 14 de las 23 oraciones terminadas se contestan
  de inmediato (las otras 9 esperan los 2 s). Con 3 s de espera: 4 de 17.
- Lo que queda son pausas en las que Smart Turn ya estaba muy segura a los 0.25 s, o
  pausas de más de 2 s. Eso no se arregla solo con el sonido. Para la Fase 1: revisar
  también el texto antes de contestar (una frase que termina en "que se llama" no está
  completa).

### Kokoro por frases (Dora y Bella)

Decir primero la primera frase (hasta la primera coma) mientras se crea el resto
(`spike_kokoro_phrases.py`):

| | Primera oración completa | Primera frase | Silencios entre frases (3 oraciones) |
|---|---|---|---|
| Dora, V3 | 2.62 s | **1.01 s** | 1.95 s |
| Bella, V3 | 2.90 s | **1.51 s** | 1.63 s |
| Dora, V1 | 3.73 s | 1.15 s | 4.40 s |
| Bella, V1 | 4.53 s | 1.91 s | 4.79 s |

- La primera frase llega rápido: con Dora, el presupuesto de la sección 5 baja a unos
  2.3 s en V3. Pero Kokoro en el CPU apenas va al ritmo del habla, así que deja silencios
  de hasta 1.7 s entre frases en esta computadora, y de hasta 3.1 s en una modesta. Así
  se oiría entrecortada.
- Para que Dora y Bella hablen sin cortes hace falta la tarjeta gráfica (por ejemplo
  onnxruntime con CUDA 12 o con DirectML: es una descarga que antes hay que medir y
  necesita tu aprobación). En las computadoras modestas, Supertonic tiene que ser la voz
  de respaldo.
- Las frases unidas se pueden escuchar en `Temp/voice_mode_phase0/phrases/`.

### Kokoro en la tarjeta gráfica (CUDA 13, RTX 4070)

Elegiste probar con CUDA. Se descargó una sola vez (unos 742 MB: onnxruntime-gpu 1.32.0,
cuDNN 9 para CUDA 13 y el modelo fp16 para tarjeta gráfica), se revisó contra las sumas de
verificación de PyPI y se instaló solo en un `venv_gpu` aparte en cada edición
(`setup_gpu.ps1`); el CUDA 13.4 que ya tenía esta computadora pone lo demás. Las mismas
oraciones, después de una vuelta de calentamiento:

| | Primera oración completa | Primera frase | Silencios entre frases | Velocidad |
|---|---|---|---|---|
| Dora, tarjeta gráfica | **0.28 s** | 0.16 s | 0 s | 12 veces más rápido que el habla |
| Bella, tarjeta gráfica | **0.29 s** | 0.18 s | 0 s | 11 veces más rápido que el habla |
| Dora, CPU (V3) | 2.62 s | 1.01 s | 1.95 s | casi al ritmo del habla |
| Bella, CPU (V3) | 2.90 s | 1.51 s | 1.63 s | casi al ritmo del habla |

- **En la tarjeta gráfica Dora y Bella son unas 10 veces más rápidas y nunca dejan
  silencios.** Ya no les hace falta hablar por frases.
- El presupuesto de la sección 5 baja a unos **1.6 s** (1.5 s con la primera frase), contra
  2.8 s con Supertonic.
- La edición en inglés midió lo mismo (Dora 0.25 s, Bella 0.30 s).
- Cargar el modelo toma unos 3 s una sola vez, al arrancar; los números de arriba son
  después de una vuelta de calentamiento (6 s), como haría un servidor al arrancar.
- Solo con tarjetas NVIDIA. Las computadoras sin una se quedan con Supertonic (sección 3),
  que no necesita nada más.
- Las frases hechas en la tarjeta gráfica se pueden escuchar en
  `Temp/voice_mode_phase0/phrases_gpu/`.
- Las escuchaste (2026-11-28): Dora y Bella suenan igual que en el procesador (CPU).

### Lo que falta para terminar la Fase 0

1. Hecho: elegiste la ruta B (Web Audio). Con las mejoras de audio del micrófono apagadas
   el control salió "válida", y A, B y C dieron 0 interrupciones falsas.
2. Hecho: en la tarjeta gráfica Dora y Bella hablan sin silencios (arriba); las
   computadoras sin tarjeta NVIDIA se quedan con Supertonic.

Con esto, la Fase 0 está terminada.
