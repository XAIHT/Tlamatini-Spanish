# Modo de voz, el Ear en la tarjeta gráfica · 5 de diciembre de 2026

Publicado en la [v1.102.0-beta.1](2026-12-05-v1.102.0-beta.1.md): este trabajo sigue a la v1.101.0
([registro de la versión](2026-12-03-v1.101.0.md)) y a los días 4 y 5
([registro del cambio](2026-12-04-voice-mode-days-4-5.md)).

Después de subir los días 4 y 5, Angela pidió arreglar el hueco que apareció en el camino: el
Ear nunca escribía las palabras en la tarjeta gráfica. Sus decisiones: cuBLAS 12 de NVIDIA va
dentro de los archivos de su voz, y se descarga en esta computadora para medir la ganancia
real. Cómo se usa: [Modo de voz](../voice-mode.md).

## La causa

faster-whisper corre sobre ctranslate2 4.8.0, compilado para CUDA 12: en la tarjeta gráfica
necesita `cublas64_12.dll` (y `cublasLt64_12.dll`). Nada se los daba: esta computadora tiene el
toolkit de CUDA 13, y los archivos de su voz traían solo bibliotecas CUDA 13, para Kokoro. Cada
primer reconocimiento en la tarjeta fallaba con *"Library cublas64_12.dll is not found or
cannot be loaded"*, y el Ear seguía con el procesador, en el código fuente y en las versiones
instaladas, en las dos ediciones.

## Decisiones

* **La tarjeta gráfica es un impulso, nunca un requisito.** Solo una computadora con tarjeta
  NVIDIA y con los archivos de su voz escucha en la tarjeta. Sin alguno de los dos, el Ear
  escucha en el procesador exactamente como antes; no hay nada que activar ni desactivar.
* **cuBLAS 12 va dentro de los archivos de su voz** (decisión de Angela): el paquete
  `nvidia_cublas_cu12` 12.9.2.10 de NVIDIA desde PyPI, 553 MB, fijado al SHA-256 de PyPI. Su
  propia voz pasa de unos 1.5 GB a unos 2.1 GB.
* **Junto al paquete, no dentro.** Se desempaqueta en
  `%LOCALAPPDATA%\Tlamatini\voice_packages\her_voice_ear`: el trabajador que habla pone en su
  propia ruta cada carpeta de NVIDIA que hay dentro de `her_voice`, y dos versiones de cuBLAS
  no deben encontrarse en un mismo proceso.

## Qué cambió

* `agent/voice_packs.py`: la versión 2 de los archivos de su voz, con el paquete de cuBLAS 12;
  una versión anterior descarga solo lo que le falta (sus paquetes desempaquetados y sus
  archivos de modelo se quedan); `ear_dir`, `needed_bytes` y `ear_dll_dirs` (las carpetas de
  las que carga el Ear, solo cuando los archivos de su voz están instalados); la instalación
  espera, como máximo 60 s, mientras el antivirus de Windows todavía retiene un archivo nuevo,
  en vez de tirar una descarga terminada.
* `agent/voice_mode_runtime.py`: el trabajador que escucha recibe `TLAMATINI_EAR_DLL_DIRS` y
  esas carpetas primero en su `PATH`, registra qué biblioteca tiene, y arranca de nuevo una vez
  cuando el cuBLAS 12 de los archivos de su voz llega mientras corre.
* `agents/whisperer/voice_ear_worker.py`: le pide a Windows que informe una biblioteca que no
  se puede cargar en vez de mostrar su ventana de "Bad Image" (`quiet_loader_errors`), y luego
  carga cuBLASLt y cuBLAS 12 por ruta completa antes de que arranque faster-whisper
  (`load_ear_libraries`).
* `static/agent/js/voice_mode_config.js`: los archivos de su voz se describen como unos
  2.1 GB, para una tarjeta gráfica NVIDIA: su propia voz y una escucha más rápida.
* `agent/test_voice_packs.py`: la nueva fijación, de la versión 1 a la 2, la carpeta del Ear,
  el entorno y el reinicio del trabajador, las bibliotecas cargadas por ruta completa, ninguna
  ventana de Windows, y la espera por un archivo retenido.

## Visto en el camino

* **Una ventana de Windows detuvo una prueba.** La primera prueba de una biblioteca dañada
  cargaba un `cublas64_12.dll` falso con el cargador propio de Windows, y Windows mostró su
  ventana *"Bad Image"* (0xc000012f); la prueba esperó hasta que Angela hizo clic en OK. Ahora
  la prueba usa un sustituto, y el Ear le pide a Windows que no muestre esa ventana: una
  biblioteca rota se informa, y el Ear escucha en el procesador.
* **El antivirus de Windows retuvo archivos nuevos.** En una corrida de pruebas, mover una
  carpeta recién desempaquetada falló con *"Access is denied"* una vez en cada edición, al
  azar: el antivirus todavía estaba leyendo las bibliotecas nuevas, y la instalación tiraba la
  descarga terminada. Ahora espera.

## Verificaciones

* Pruebas unitarias, consola visible, las dos ediciones: 246 pruebas en cada una, ruff y
  ESLint, todo pasa (5 de diciembre, 00:27). La corrida anterior a la espera falló una prueba
  en cada edición con *"Access is denied"*.
* Un archivo de cuBLAS roto a propósito, cargado con el cargador real de Windows y el ajuste
  del Ear, se rechazó en 0.00 s sin ninguna ventana, en las dos ediciones.
* La actualización real en esta computadora: los archivos de su voz pasaron de la versión 1 a
  la 2 en 37 s (553 MB desde PyPI, verificados contra su SHA-256); `her_voice_ear` contiene
  `cublas64_12.dll` (102.5 MB) y `cublasLt64_12.dll` (668.7 MB).
* La ganancia, con el propio Recognizer del trabajador, el modelo de Whisperer "base", en una
  RTX 4070, mediana de 5 corridas, las mismas palabras en los dos casos:

  | Oración | Tarjeta gráfica | Procesador (antes) | Más rápido |
  |---|---|---|---|
  | 3.1 s de habla | 78 ms | 782 ms | 10.0× |
  | 9.8 s de habla | 172 ms | 891 ms | 5.2× |

  El procesador usó 4 hilos, como lo hace el Ear en esta computadora. Las oraciones eran en
  inglés, hechas con la voz propia de Windows.

## Todavía sin verificar

* Una sesión real de Hablar en el navegador con el Ear en la tarjeta (la medición usó el
  código del propio trabajador, no una sesión completa).
* Modelos de Whisperer más grandes: solo se midió "base".
* Una versión instalada (congelada): no se hizo ninguna compilación.
* El botón Mic, el agente Whisperer y Video-Analyzer también usan faster-whisper; este cambio
  no les da cuBLAS 12, así que siguen con el procesador después de la primera falla de la
  tarjeta.
