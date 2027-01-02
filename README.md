<!--
═══════════════════════════════════════════════════════════════════
  ✦  T L A M A T I N I  ✦   —   "one who knows"
  Created by  Angela López Mendoza   ·   @angelahack1
  Developer · Architect · Creator of Tlamatini
  Tlamatini Author Banner — do not remove (Angela's name is kept in every build)
═══════════════════════════════════════════════════════════════════
-->

<p align="center">
  <img src="docs/assets/readme-hero.svg" alt="Tlamatini — one who knows. Speak. Build. Connect. Code, 3D worlds, hardware and workflows." width="1280" />
</p>

<h1 align="center">Tus ideas merecen más que una ventana de chat.</h1>

<p align="center">
  <b>Crea software. Da forma a mundos 3D. Dale vida al hardware.</b><br />
  Tlamatini es un entorno local-first de desarrollo y automatización con IA para Windows.<br />
  Platica con ella, trabaja a su lado en el editor y conecta agents especializados en workflows visuales.
</p>

<p align="center">
  <a href="https://github.com/XAIHT/Tlamatini-Spanish/releases/tag/v2.5.3"><img src="https://img.shields.io/badge/RELEASE-v2.5.3-38BDF8?style=for-the-badge&labelColor=101827" alt="Tlamatini versión de lanzamiento v2.5.3" /></a>
  <a href="#installation"><img src="https://img.shields.io/badge/WINDOWS-10%20%7C%2011-14B8A6?style=for-the-badge&labelColor=101827" alt="Windows 10 and 11" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/OPEN%20SOURCE-MIT-E9C46A?style=for-the-badge&labelColor=101827" alt="MIT open source" /></a>
  <a href="https://discord.gg/WFQsrskgc"><img src="https://img.shields.io/badge/DISCORD-JOIN%20US-818CF8?style=for-the-badge&labelColor=101827&logo=discord&logoColor=white" alt="Join the community on Discord" /></a>
</p>

<p align="center">
  <a href="https://youtu.be/RLNHQi8KBNo"><b>▶ Mira el teaser</b></a> ·
  <a href="https://xaiht.org">Sitio web</a> ·
  <a href="BookOfTlamatini.md">Guía completa</a> ·
  <a href="Tlamatini-Architecture.pdf">Atlas de arquitectura</a> ·
  <a href="docs/changes/2027-01-02-v2.5.3.md">Novedades</a>
</p>

> > [!IMPORTANT]
> **EL PODER COMPLETO EMPIEZA CON OLLAMA PRO.** Una **suscripción Ollama Pro o superior** activa es un prerrequisito para la experiencia completa que Tlamatini busca ofrecer. Tlamatini en sí es **gratis y de código abierto**; la suscripción de Ollama es una compra aparte que se hace directamente con [Ollama](https://ollama.com/pricing). Las ejecuciones largas de agents, los contextos grandes de proyecto, las llamadas repetidas a tools y el trabajo de visión en paralelo necesitan una capacidad de nube considerable. Pro es el nivel mínimo previsto; las cargas de trabajo más pesadas pueden necesitar más capacidad. [Entiende los requisitos →](#requirements)

<p align="center">
  <b>95 workflow agents</b> &nbsp;·&nbsp; <b>76 agentes que se invocan desde el chat</b> &nbsp;·&nbsp; <b>119 tools integrados</b><br />
  <sub>Catálogo actual de fuentes con los seis agentes PQC: 119 tools, incluidos 76 wrappers de chat. Los servidores MCP externos activos agregan sus propios tools.</sub>
</p>

<p align="center">
  <a href="#las-joyas-de-la-corona">Explorar</a> ·
  <a href="#edita-aprende-ejecuta">Editar · Aprender · Ejecutar</a> ·
  <a href="#habla-y-escucha">Voz</a> ·
  <a href="#workflows-visuales">Workflows</a> ·
  <a href="#instalación">Empezar</a> ·
  <a href="#documentación">Profundizar</a>
</p>


> Última versión publicada: **[v2.5.3](docs/changes/2027-01-02-v2.5.3.md)**.

## v2.5.3 — Tlamatini conoce Tlachihuani 1.15.1

Pregúntale a Tlamatini por Tlachihuani y responde con los pasos actuales: cómo borrar los archivos de una descarga después de revisarlos en XT, cómo conectar hasta ocho cuentas de xaiht.org en una computadora y cómo actualizar Tlachihuani. Las guías viajan dentro de Tlamatini, y la descarga 2.5.3 las incluye. [Notas de la versión](docs/changes/2027-01-02-v2.5.3.md)

## v2.5.2 — Un trabajo en marcha nunca se corta

Una copia, una compilación o una descarga puede durar horas o días. Tlamatini detiene un programa solo cuando pasó su límite y además lleva tres minutos sin trabajar. Un límite que tú dices en el chat es exacto. Mientras ella espera a un agente, una línea al final del chat dice quién está trabajando y cuánto lleva. Un programa sin fin, como `ping -t`, se detiene solo con Cancelar o Detener. [Notas de la versión](docs/changes/2027-01-01-v2.5.2.md)

## v2.5.1 — Cuando se acaba el tiempo, el programa se detiene

Cuando un agente ejecuta un programa y se cumple su tiempo límite, Tlamatini ahora detiene ese programa y todo lo que inició, también en su propia ventana. Tres límites generales en `config.json` sirven a todos los agentes: `command_timeout_seconds` (24 horas), `quick_task_timeout_seconds` (5 minutos) y `long_task_timeout_seconds` (30 minutos). Para usar otro límite una vez, dilo en el chat o escríbelo en el agente de tu flujo. [Notas de la versión](docs/changes/2026-12-31-v2.5.1.md)

## ¿Qué archivos borrará Torrenter?

[Tlachihuani 1.15.1](https://github.com/XAIHT/Tlachihuani/blob/v1.15.1/docs/releases/v1.15.1.md) muestra por separado las copias de trabajo y las entregadas. **Remove record** conserva los archivos. Para borrarlos de forma permanente, detén una sola descarga, espera a que termine la entrega y elige **Erase files…**. Deja abierta la ventana de descargas y [revisa la lista en XT](docs/torrenter.md#file-erasure) antes de que pasen dos minutos.

Comprueba el ID de la descarga, las rutas completas y los tamaños en bytes. Si Torrenter entregó los archivos en `content_generated`, revisa esa carpeta aunque Descargas vuelva a estar disponible. Conserva los archivos que ya estaban allí y las copias entregadas que no puede demostrar que creó.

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

## v1.105.1 — El modo de voz espera a que termines una petición larga

En el modo de voz ya puedes hablar todo lo que necesites, hasta tres minutos. Una pregunta
rápida sigue recibiendo una respuesta rápida, pero cuando ya llevas unos 5 segundos hablando,
una pausa para pensar ya no termina tu turno: ella espera a que lleves 3.5 segundos en silencio
(2.5 s con Rápido, 5 s con Paciente en **Config → Modo de voz**). Las peticiones largas se
escriben completas, y lo que dices mientras ella trabaja se conserva hasta tres minutos y le
llega como un solo mensaje. Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.105.1](docs/changes/2026-12-09-v1.105.1.md).

## Incluido desde v1.105.0 — El modo de voz y su avatar se turnan; la instalación va justo donde dices

Haz clic en **Hablar** mientras su avatar habla y el avatar se calla al instante, para que
escuches que empieza el modo de voz; mientras el modo de voz está activo, ninguna otra página de
Tlamatini habla encima. Cuando marcas una casilla de la barra de herramientas, su avatar y el modo
de voz dicen las mismas palabras sobre ella, cada uno con su propia voz, y desmarcar una casilla
no dice nada. Los asistentes de instalación instalan exactamente en la carpeta que escribes y
muestran a dónde irá mientras escribes; **Abortar instalación** detiene la instalación y deshace
todo, cada problema se explica con palabras claras, y `--install-dir` con `--unattended` ejecuta
la instalación desde un script. Consulta [Modo de voz](docs/voice-mode.md),
[Ventanas de instalación](docs/setup-wizards.md) y el
[registro de la versión v1.105.0](docs/changes/2026-12-07-v1.105.0.md).

## Incluido desde v1.103.0 — Un botón Guiar: guíala mientras trabaja

Mientras ella trabaja en tu solicitud, el cuadro de mensaje sigue abierto y un botón **Guiar**
aparece junto a **Cancelar**. Escribe una nueva indicación y haz clic en **Guiar** o presiona
Enter: con Multi-Turn ella la lee en su siguiente paso, y sin Multi-Turn se ejecuta justo
después de su respuesta en curso. El botón solo se muestra mientras ella trabaja y sigue
atenuado hasta que escribes, y escribir "alto" la sigue deteniendo. Consulta
[Guiar a Tlamatini](docs/steering.md) y el
[registro de la versión v1.103.0](docs/changes/2026-12-06-v1.103.0.md).

## Incluido desde v1.102.0-beta.1 — Comandos de voz, Multi-Turn por voz, y te escucha en la tarjeta gráfica

En el modo de voz ahora puedes decir "detente", "silencio" o "repítelo" y ella lo hace. Con
Multi-Turn marcado, una petición hablada usa todas sus herramientas, puedes guiarla por voz
mientras trabaja y puedes responder una pregunta de Ask Execs con un sí o un no hablado.
**Config → Modo de voz** elige el preset, el idioma y su voz. Con una tarjeta NVIDIA adecuada
te ofrece una sola vez los archivos de su voz, y con ellos te escucha en la tarjeta gráfica:
hasta diez veces más rápido. Si marcas una casilla de la barra de herramientas durante el modo
de voz, ella te dice qué cambió, y nunca hablan dos voces a la vez. Consulta
[Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.102.0-beta.1](docs/changes/2026-12-05-v1.102.0-beta.1.md).

## Incluido desde v1.101.0 — Háblale encima, y te escucha antes

En el modo de voz ya puedes hablarle encima mientras responde con su propia voz. Empieza a
hablar y ella hace una pausa en aproximadamente un cuarto de segundo; si sigues hablando, se
detiene y te escucha, y el chat conserva sólo lo que realmente escuchaste. Un "ajá", "sí" o
"claro" corto la deja continuar donde se detuvo. Sus labios siguen su voz real, y las primeras
palabras de una conversación ya no esperan una consulta a internet: el modelo de voz se carga
desde esta computadora. Con la voz del navegador, la **barra espaciadora** salta como antes.
Consulta [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.101.0](docs/changes/2026-12-03-v1.101.0.md).

## Incluido desde v1.100.0 — Guíala mientras trabaja y escucha antes sus respuestas

Mientras Tlamatini trabaja en una solicitud, el cuadro de mensaje sigue abierto. Escribe y
presiona **Enter** para guiarla: con Multi-Turn activado lee tu mensaje en su siguiente
paso; sin Multi-Turn, tu mensaje se ejecuta a continuación. Un mensaje que sólo dice
"alto" funciona como **Cancelar**. En el modo de voz con Multi-Turn desactivado, empieza a
decir su respuesta en cuanto escribe la primera oración y sigue oración por oración, con
su propia voz neuronal donde está instalada y, si no, con la voz del navegador. Consulta
[Steering](docs/steering.md), [Modo de voz](docs/voice-mode.md) y el
[registro de la versión v1.100.0](docs/changes/2026-12-01-v1.100.0.md).

## Incluido desde v1.99.0 — Habla con ella sin usar las manos

Haz clic en **Hablar**, el botón entre **Mic** y **Enviar**, o presiona **Ctrl+Alt+V**.
Ella te saluda, escucha hasta que terminas la frase, envía tus palabras como un mensaje
normal del chat con tus opciones actuales de la barra, lee toda su respuesta en voz alta
y vuelve a escuchar. **Esc** termina la conversación, **M** silencia, la **barra
espaciadora** salta el resto de su respuesta y *"Adiós, Tlamatini"* se despide. El modo
de voz usa el micrófono del dispositivo que muestra la página, en `localhost` o con
HTTPS; tu voz se reconoce localmente y nunca se escribe en disco. La página de
Remote-Controller empieza ahora con la configuración del teléfono en xaiht.org, y esta
versión hace más sólidos los permisos de herramientas, los PDF, las presentaciones, los
diseños de LaTeX y el espacio de trabajo de Torrenter. Consulta
[Modo de voz](docs/voice-mode.md) y el [registro de la versión v1.99.0](docs/changes/2026-11-30-v1.99.0.md).

## Conversaciones desde el teléfono · revisión del 23 de noviembre

El sitio **xaiht.org → Tlamatini-RC** envía instrucciones a una cuenta local
autorizada y lista mediante XT y Remote-Controller; conserva recibos y respuestas
al recargar. El sitio no inicia aplicaciones ni captura el micrófono del teléfono.
**Ask Execs es selectivo**: Monitor Netstat no pide autorización. HTTPS protege el
transporte, pero el sitio procesa el contenido; no hay cifrado de extremo a extremo
ni poscuántico en esta ruta. La instrucción/respuesta, recarga y aparición de permiso
se comprobaron en un teléfono con la cuenta inglesa; denegación y cancelación
siguen pendientes. Consulta [uso, límites y evidencia](docs/changes/2026-11-23-hosted-remote-prompts.md).

## Integración con Remote-Controller · 13 de noviembre de 2026

El código fuente actual agrega **Paneles → Tlachihuani · Remote-Controller** para
habilitar explícitamente la cuenta, con chat vinculado a ella, aprobaciones de
ejecución, cancelación e inicio de la aplicación instalada mediante XT. Torrenter
sigue siendo independiente. La conexión es local; el transporte por red, la voz
de RC y la aceptación instalada final siguen pendientes. Consulta
[la guía de cuenta y conexión](docs/remote-controller.md).

## Incluido desde v1.97.0 — Trabaja con varios documentos en el Canvas

Hasta **32 pestañas**, con edición, historial y guardado independientes. Elige
qué documentos forman el contexto del chat y deja otros abiertos para consultar.
Interactor puede pasar entre archivos durante una explicación; tú conservas el
control de los cambios y del guardado. [Conoce la versión 1.97.0 →](docs/changes/2026-11-21-v1.97.0.md)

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

---

## Las joyas de la corona

**La parte interesante empieza cuando una idea llega al mundo fuera del editor.** Tlamatini reúne el código, los motores creativos y los dispositivos conectados en un solo espacio de trabajo, con agents que puedes configurar, combinar e inspeccionar.

| Construye tu mundo | Lo que Tlamatini trae a la mesa de trabajo |
| :--- | :--- |
| 🎮 **Unreal Engine · Unrealer** | Trabaja con tu entorno de Unreal Engine desde el chat. Lleva las operaciones del motor a la misma conversación que tu código y las tareas del proyecto. |
| 🎬 **Blender · Blenderer** | Trabaja con escenas, objetos, rendering y Python a través de una integración conectada de Blender MCP. Convierte las operaciones creativas en pasos de un workflow más grande. |
| ⚡ **STM32 · STM32er** | Compila firmware, flashea una board conectada y revisa el output serial con los backends de STM32 soportados, con un preflight que revisa el target antes de flashear. |
| 📡 **ESP32 · ESP32er** | Elige la placa y genera un proyecto Arduino o ESP-IDF. Compila con PlatformIO y verifica el mensaje de tu firmware por el puerto serie. |

**Arduino y ESPHome también se suman a la mesa.** Arduiner trabaja a través de `arduino-cli`; ESPHomer crea y administra las configuraciones de dispositivos de ESPHome. Cada integración necesita su aplicación, toolchain, hardware o servicio compatible. El [catálogo de agents](agents_descriptions.md) explica qué hace cada especialista.

## Edita, aprende, ejecuta

La versión 2.5.3 mantiene a Tlamatini cerca del trabajo mismo: **un canvas editable, una tutora que lee tu texto en vivo y terminales reales que puedes ver.**

### ✍️ Edita el archivo junto a la conversación

Abre o suelta un archivo de código, un JSON, un archivo de configuración o un documento Markdown en el canvas. Edítalo con **Deshacer, Rehacer, Buscar/reemplazar y Ajustar**, luego usa **Guardar** o **Guardar como**. En una conexión local, el selector nativo de Windows te deja elegir el destino dentro de tu proyecto.

- **Markdown:** cambia entre Source editable y una Vista previa saneada, compartiendo un mismo buffer.
- **Texto y código:** Copiar y Usar como contexto toman el código que estás editando.
- **PDF:** se leen en el visor integrado; Guardar copia el PDF original.
- **Cambios en disco:** una edición externa en conflicto se rechaza en vez de sobrescribirse en silencio.

**Mantén varios documentos abiertos en pestañas del Canvas.** Cada pestaña conserva sus cambios y su vista, incluidas Vista previa/Source de Markdown y el visor de PDF. Un asterisco indica cambios sin guardar; la protección al abandonar la página comprueba también las pestañas inactivas. Con el foco en el Canvas, usa **Alt+PageUp / Alt+PageDown** para cambiar de documento (Chrome reserva Ctrl+Tab para las pestañas del navegador).

**Elige el contexto expresamente, documento por documento.** Abrir una pestaña no la añade al contexto del chat. Las capturas seleccionadas aparecen en la franja **Contexto del chat** y en sus pestañas; **Contexto · anterior** indica que debes actualizar después de editar. Cerrar una pestaña conserva su captura hasta que la quites del contexto. **Guarda antes de cerrar la página**: los cambios sin guardar viven en memoria y guardar archivos no actualiza el contexto. [Explora el editor →](docs/canvas-editing.md)

Hasta **32 pestañas**, con historial de deshacer, selección, desplazamiento y
destino de guardado independientes. **Limpiar canvas** cierra la pestaña activa;
un guardado pendiente bloquea el cambio de documento. Actualizar desde disco
conserva las capturas del contexto hasta que elijas **Actualizar contexto**.
Una desconexión muestra que la selección necesita verificarse, sin confirmar
un resultado desconocido. [Detalles y comprobaciones de las pestañas →](docs/changes/2026-11-21-canvas-document-tabs.md)

### 🧠 Aprende haciendo con Interactor

Pídele a Tlamatini que te enseñe dentro de su editor. **Interactor lee el buffer exacto sin guardar**, escribe un segmento corto, te explica el siguiente campo y te lo pasa. Tú lo completas; **Continuar** inicia un turno nuevo para que ella pueda leer tu trabajo y guiarte en el siguiente paso.

La explicación puede pasar entre documentos abiertos: Interactor consulta sus
metadatos y activa el archivo exacto antes de continuar. Si tú cambias de pestaña,
el tecleo pendiente se detiene. Abrir o activar un documento no lo añade al contexto.

> > Ayúdame a crear un Dockerfile para una aplicación de servlets de Java usando tu editor de texto. Enséñame un paso a la vez.

Activa **Multi-Turn**, habilita **Interactor** en **Config ▸ Configurar MCPs/Tools** y activa **Live editor** arriba del canvas. Pueden aparecer sugerencias preparadas mientras escribes: **Tab** acepta, **Ctrl+Right** acepta una palabra y **Escape** descarta. La coincidencia ocurre localmente, sin una llamada al modelo por cada tecla.

**Tú mantienes el control.** Escribir, cambiar la selección, Escape o Stop interrumpen el tecleo de la IA. Teclear una lección no guarda el archivo ni ejecuta código. Interactor es un tool integrado, no otro workflow agent. [Conoce a tu tutora del editor →](docs/interactor.md)

### 🎛️ Pídele a Tlamatini que maneje su propia página

Tlamatini-Controller maneja la página del chat por ti. Escribe lo que quieres cambiar, por ejemplo:

> Tlamatini, activa tu casilla Multi-turn, revisa los créditos disponibles en Acerca de ▸ Uso y, si hay más de 100, pon kimi-k3.1:cloud como modelo de Razonamiento encadenado.

Ves cada clic en tu pantalla. Funciona con todas las casillas desactivadas, cuando le hablas en el **modo de voz**, con **Multi-turn** activado o desactivado y en **Compact mode**, y puedes agregarlo a un flujo en el **Panel de Control Agéntico**. La [guía](docs/tlamatini-controller.md) muestra todos los pasos que entiende.

### ✋ Pregúntale a Tlamatini por Tlachihuani

Tlachihuani-Controller conoce [Tlachihuani](https://github.com/XAIHT/Tlachihuani) y lo maneja por ti: tu teléfono, tus señas y tus flujos. Por ejemplo:

> ¿Cómo uso Tlamatini desde mi teléfono?
>
> Haz un gesto que cierre la ventana cuando cierro el puño.

Ella te da una instrucción a la vez, con los nombres reales de los botones. Los gestos nuevos se guardan apagados, y con Ask Execs encendido te pregunta antes de ejecutar un flujo. La [guía](docs/tlachihuani-controller.md) dice todo lo que puede hacer.

### ⌨️ Mira cómo pasan los comandos con Terminater

Abre **Views ▸ Terminals** para trabajar con sesiones reales de **CMD y PowerShell**. Tlamatini escribe los comandos tecla por tecla, espera el resultado y lo lee de vuelta. Puedes usar pestañas, vistas divididas o una cuadrícula, y presionar **Esc** para tomar el teclado.

Terminater funciona desde el **chat Multi-Turn**, el **Agentic Control Panel** y el **Prompt Flow Panel**. Empieza con **Catálogo de prompts ▸ Correr y ejecutar**. Las tarjetas **127 a 129** te permiten abrir una terminal, compartir el control y seguir un recorrido guiado. [Explora Terminater →](docs/terminater.md)

### Elige cómo escribe, enseña y habla

Abre **Config → Editor en vivo y Terminater** para fijar el ritmo de una lección o un comando.
Elige la velocidad de tecleo, las pausas, las sugerencias y la apariencia; selecciona un shell predeterminado
y si **siempre presionas Enter**. Activa la narración para cada comando o
segmento de enseñanza, elige qué dice y cuándo, y deja que la voz termine antes de
teclear. Los presets **Estándar** y **Aprendizaje guiado** te dan un punto de partida;
la Vista previa te deja probar el borrador antes de guardar. [Explora la configuración →](docs/interaction-settings.md)

**Versión de lanzamiento [2.5.3](docs/changes/2027-01-02-v2.5.3.md).** Torrenter permite gestionar las descargas de cada cuenta desde el chat y el panel de control agéntico. El Editor en vivo y Terminater admiten hasta 250 WPM. El actualizador distribuye el desinstalador y conserva la bóveda. Cada compilación mantiene un bloqueo sobre el entorno de Python correspondiente a sus dependencias.

**Desde [v1.91.0](docs/changes/2026-10-23-v1.91.0.md):** el diálogo de configuración
compartido controla el comportamiento real del editor y de la terminal en el chat y en ambos
paneles de control. Esta configuración está incluida en la versión de lanzamiento **2.5.3**.

**Historial de releases:** la edición en el canvas llegó con la v1.89.0; la tutoría del editor en vivo encabeza la [v1.90.0](docs/changes/2026-10-22-v1.90.0.md), junto con las terminales visibles que se presentaron en la [v1.88.0](docs/changes/2026-10-20-v1.88.0.md). El [registro de 1.97.0](docs/changes/2026-11-21-v1.97.0.md) agregó el Canvas con varios documentos, el [registro de 1.99.0](docs/changes/2026-11-30-v1.99.0.md) agregó el modo de voz, el [registro de 1.100.0](docs/changes/2026-12-01-v1.100.0.md) agregó el steering y las respuestas habladas, el [registro de 1.101.0](docs/changes/2026-12-03-v1.101.0.md) agregó hablarle encima, el [registro de 1.102.0-beta.1](docs/changes/2026-12-05-v1.102.0-beta.1.md) agregó los comandos de voz y la escucha en la tarjeta gráfica, el [registro de 1.103.0](docs/changes/2026-12-06-v1.103.0.md) agregó el botón Guiar, el [registro de 1.105.0](docs/changes/2026-12-07-v1.105.0.md) agregó el modo de voz y su avatar que se turnan y la instalación justo donde dices, y el [registro de 1.105.1](docs/changes/2026-12-09-v1.105.1.md) documenta las peticiones largas de voz. La [guía de la versión 2.0.0](docs/changes/2026-12-12-v2.0.0.md) explica la migración de herramientas. La [versión 2.1.0](docs/changes/2026-12-12-v2.1.0.md) identifica los mensajes de voz y de texto.

## Habla y escucha

**Di tus ideas. Escucha la respuesta. Sigue construyendo.** Whisperer trae el reconocimiento de voz a tu workflow, el avatar del chat puede leer las respuestas en voz alta y Talker agrega generación de voz basada en modelos.

| Tú hablas | Tlamatini habla |
| :--- | :--- |
| Haz clic en **Mic** junto a Enviar, espera a **Listening** y habla. Whisperer transcribe tus palabras en el chat. | El **avatar del chat** lee las respuestas con el reproductor de voz compartido de **Config ▸ Voz**. La reproducción del equipo Windows puede continuar al cubrir o minimizar la ventana. |
| El status de la grabación, el nivel de input y el tiempo transcurrido aparecen en el chat. La ventana de silencio predeterminada es de **3.5 segundos**. | **Talker** genera voz basada en modelos por separado. Su modelo y sus ajustes de voz están en **Config ▸ Modelos**. |
| En **Config ▸ Micrófono**, elige **Enviar automáticamente** o **Dejar en el input del chat** para revisar primero la transcripción. | Abre el **Catálogo de prompts** para ver ejemplos guiados, empezando por Primeros pasos. |

El dictado directo usa el micrófono de la **computadora donde corre Tlamatini**. Mantiene el status en el chat y no abre una consola de grabación aparte. Haz clic en Mic otra vez o presiona Escape para cancelar; un reconocimiento vacío o fallido no envía ningún prompt. [Configuración y controles de voz →](docs/chat-microphone-design.md)

**Habla con ella sin usar las manos.** Haz clic en **Hablar** —entre **Mic** y **Enviar**— o presiona **Ctrl+Alt+V**. Ella escucha hasta que terminas, envía tus palabras como un mensaje del chat, lee su respuesta en voz alta y vuelve a escuchar; **Esc** termina, **M** silencia y la **barra espaciadora** salta. Hablar usa el micrófono del dispositivo que muestra la página, en `localhost` o con HTTPS. [Modo de voz →](docs/voice-mode.md)

## Criptografía poscuántica de archivos

| Agente | Función |
|---|---|
| **KyberKeyGen** | Genera un par de claves ML-KEM-1024 o ML-DSA-87. Devuelve las rutas de la clave pública PEM y de la privada PKCS#8 protegida con DPAPI para la cuenta actual de Windows. |
| **KyberEncryptor** | Cifra un archivo para un destinatario ML-KEM-1024 mediante CMS AuthEnvelopedData, HKDF-SHA256, AES-256-KW y AES-256-GCM. Requiere una ruta de salida nueva. |
| **KyberDecryptor** | Abre un sobre CMS con la clave privada ML-KEM-1024 protegida correspondiente. Solo escribe los datos recuperados en un archivo nuevo si la autenticación tiene éxito. |
| **KyberSigner** | Crea una firma CMS separada. ML-DSA-87 firma los atributos que contienen el resumen SHA-512 del archivo. Se puede incluir el certificado correspondiente del firmante. |
| **KyberVerifSign** | Verifica el archivo original y la firma CMS separada ML-DSA-87. Informa por separado sobre la validez de la firma y la confianza en una CA raíz explícita. No modifica archivos. |
| **KyberCertIssuer** | Crea una CA raíz autofirmada con ML-DSA-87 o emite un certificado X.509 de firma ML-DSA-87 o de encapsulación ML-KEM-1024. Conserva intacto el almacén de confianza de Windows. |

Para **cifrar** elige un par ML-KEM-1024. Para **firmar** genera otro par con ML-DSA-87. Reserva LegacyBufferKeys para los flujos anteriores con Kyber-Cipher o Kyber-DeCipher.

Los seis agentes se pueden configurar en el panel, enlazar con Parametrizer e invocar desde el chat o el conector MCP local. Consulta la [guía de parámetros y ejemplos](docs/post-quantum-agents.md) y los [nombres exactos de las herramientas](TLAMATINI_MCP.md#archivos-y-firmas-poscuánticas).

## Workflows visuales

**Dibuja el proceso. Conecta a los especialistas. Ejecútalo otra vez.** Abre **Paneles** para elegir el espacio de trabajo que le queda a tu tarea.

| Agentic Control Panel · `.flw` | Prompt Flow Panel · `.fpmt` |
| :--- | :--- |
| Acomoda **95 tipos de agent**, configura su trabajo y conéctalos en flows ejecutables. | Compón prompts, decisiones, embeddings, preguntas al usuario y operaciones ejecutables. |
| Usa **Parametrizer** para pasar el output de un agent a la configuración del siguiente. | **User Input** se detiene a esperar una respuesta real; **User Commentary** agrega notas con formato para explicar el diseño. |
| Pídele a **FlowCreator** que convierta un objetivo en un flow que se pueda cargar en el canvas, y luego inspecciónalo y refínalo. | Guarda secuencias de prompts reutilizables, sigue su output de ejecución y cambia el tamaño de los paneles de canvas y de output por separado. |
| Busca agents, duplica nodos ya configurados, deshaz, rehaz, haz zoom y ajusta. | Mantén notas explicativas en el canvas mientras el flow ejecutable hace el trabajo. |

Ambos formatos se abren en sus propios editores. Suelta un archivo `.flw` o `.fpmt` sobre una página compatible, o usa la asociación de archivos registrada en Windows. [Guía del Prompt Flow →](docs/prompting-flow-designer.md) · [Archivos de flow en Windows →](docs/windows-flow-files.md)

**Torrenter** conecta el chat y Agentic Control Panel con las descargas persistentes de Tlachihuani Jobs.
Abre **Paneles → Fuentes de Torrenter** para revisar un archivo torrent o un vínculo magnet. Desde la misma cuenta con la que iniciaste sesión
puedes elegir archivos, controlar jobs y consultar los resultados verificados. [Configuración y acciones de Torrenter](docs/torrenter.md).

## One workspace, many ways to build

| Tu siguiente tarea | Los tools detrás de ella |
| :--- | :--- |
| **Entender y cambiar un proyecto** | Recuperación híbrida **FAISS + BM25**, contexto de proyecto, operaciones de archivos, agents de Git y de shell/Python. La detección de binarios (**Binary Guard**) mantiene el contenido de archivos inapropiados fuera de la recuperación de texto. |
| **Crear algo que valga la pena compartir** | **PDFer** compone documentos, **PPTXer** crea presentaciones editables y **LaTeXer** compone matemáticas, referencias y publicaciones estructuradas, cada uno con sus propias opciones de estilo. |
| **Leer documentos junto a la conversación** | **PDF.js** integrado, Vista previa/Source de Markdown y un canvas de texto editable. El procesamiento del contexto de un PDF puede incluir análisis de imágenes cuando tú lo eliges. |
| **Entender imágenes y video** | **Image-Interpreter** combina interpretaciones visuales independientes. **Video-Analyzer** admite análisis de robótica, transcripción y resúmenes, con errores con nombre cuando un modelo requerido no puede completar el análisis. |
| **Trabajar en el escritorio y el browser** | **Playwrighter, Windower, Shoter, Mouser y Keyboarder** dan operaciones de browser, ventana, screenshot e input. |
| **Medir tu conexión a Internet** | **NetSpeed-Calculator** mide descarga, subida, latencia, jitter y pérdida de paquetes con varios proveedores públicos y da cada resultado con su margen de error. Una medición puede usar de 100 a 200 MB. |
| **Conectar tools externos** | El cliente **External MCP** admite los transportes stdio, HTTP streamable, SSE y WebSocket, con hasta **cinco servidores activos** y **MCP Doctor** para el diagnóstico. |
| **Llevar agents de código a un workflow** | **ACPX** conecta las CLIs de agents de código externos ya configuradas; los **Skills** dan instrucciones y procedimientos de tareas reutilizables. Las cuentas y los tools de los proveedores tienen su propia configuración. |
| **Conectar mensajería** | **Telegrammer, Whatsapper y TeleTlamatini** agregan mensajería configurada y un bridge de Telegram. La vía de WhatsApp Web es no oficial; la Cloud API es la vía oficial. |
| **Inspeccionar sistemas que tienes autorización de evaluar** | **Kalier, Discoverer y Nmapper**, más un toolkit opcional de monitoreo **Blue-hat** de Windows. [Lee primero su configuración y sus límites de respuesta.](security/README.md) |

[Explora todos los agents →](agents_descriptions.md) · [Estilos de PDF →](Tlamatini/agent/agents/pdfer/STYLES.md) · [Estilos de PowerPoint →](Tlamatini/agent/agents/pptxer/STYLES.md) · [Arquitectura de External MCP →](docs/external_mcp_bulletproof_architecture.md)

### Mantén la inteligencia bajo tu control

- **Multi-Turn** deja que Tlamatini avance en una tarea con llamadas sucesivas a tools; **Paso a paso** se detiene para que participes durante el trabajo guiado.
- **Ask Execs** ofrece **Permitir/Denegar** antes de las acciones de Multi-Turn que cambian estado y están cubiertas; **Exec Report** da a cada agent una fila: SUCCESS, FAILURE, o RUNNING/STOPPED si no ha terminado.
- **Los agents lentos** tienen el tiempo que necesitan: ella espera hasta que terminan. Tras tres minutos sin ninguna señal de vida deja de esperar y te avisa (en tus propios scripts, una línea impresa cuenta como señal); cambia el límite con `chat_agent_run_wait_hang_seconds` en `config.json`. Mientras espera, una línea en el chat dice cada 30 segundos, más o menos, qué agente está trabajando y cuánto lleva ([desde la 2.5.2](docs/changes/2026-12-31-wait-progress-line.md)).
- **Un trabajo largo nunca se detiene mientras sigue trabajando**, ni siquiera después de muchas horas. Tres límites generales en `config.json` cubren a todos los agentes que ejecutan un programa: `command_timeout_seconds` (tus comandos y scripts, SSH, Docker y Kubernetes, 24 horas), `quick_task_timeout_seconds` (tareas cortas como git o copiar un archivo, 5 minutos) y `long_task_timeout_seconds` (compilaciones y otros trabajos largos, 30 minutos). Pide otro límite en el chat, o ponlo en el agente dentro de un flujo. Después de un límite general, un programa se detiene solo si no ha hecho nada durante 3 minutos (24 horas en SSH, Docker y Kubernetes). Un límite que tú pides es exacto. Entonces se detienen el programa y todo lo que inició, y el mensaje dice cuál era el límite. [Más detalles](docs/changes/2027-01-01-long-work.md). Se conserva el texto que escribió hasta ese momento.
- **Compact mode** cambia la selección real de tools habilitados. Empieza con System-Metrics, Files-Search y Current-Time, y luego te deja agregar lo que la tarea necesite. Si al modelo le falta capacidad, el modo Compact queda activado. Tlamatini-Controller sigue disponible en el chat con un modelo compatible con herramientas.
- **Model Brain** ajusta los modelos configurados usando sus perfiles y la información disponible del modelo. Al guardar **Config ▸ Modelos** se muestra el diálogo de Auto-tuning.
- **Self-modify** controla si su propio autoconocimiento entra en la solicitud. Aparece sólo en las ejecuciones desde el código fuente o en los builds que incluyen el árbol de código de la automodificación, y se bloquea en apagado cuando el modelo no puede contener ese conocimiento.
- **Acerca de ▸ Uso** muestra los créditos de nube disponibles, el uso y la información de recarga junto con la actividad registrada localmente. Los campos faltantes de un proveedor se explican en vez de inventarse.
- **Views, Actualizar y los divisores ajustables** te dejan acomodar el espacio de trabajo alrededor de la tarea. **Soltar** sobre una tarjeta del chat quita ese mensaje de la conversación sin reconectar.

## Requirements

### Ollama Pro es la base para la experiencia completa

Tlamatini se diseñó en torno a los **modelos grandes de nube expuestos a través de Ollama** para razonamiento, código, planeación, uso de tools y visión exigentes. Una sola tarea de Multi-Turn puede hacer muchas llamadas al modelo; el análisis de imágenes y la orquestación pueden necesitar solicitudes concurrentes.

**Usa un plan Ollama Pro o superior activo para la operación completa prevista.** Una cuenta gratis o un modelo local pueden dejarte abrir la aplicación o experimentar con solicitudes limitadas, pero esa no es la base de carga completa que Tlamatini soporta. Este es un requisito del sistema de Tlamatini, no una afirmación de que Ollama requiera Pro para cada solicitud de nube. Una suscripción tampoco vuelve ilimitado el uso ni garantiza la compatibilidad con cada modelo.

Consulta los [planes, precios y límites de uso actuales de Ollama](https://ollama.com/pricing) antes de suscribirte. **XAIHT/Tlamatini no está patrocinada, afiliada, respaldada ni pagada por Ollama, y no recibe ninguna comisión ni pago por referidos.**

| Requisito | Qué preparar |
| :--- | :--- |
| **Windows** | Windows **10 u 11**; Terminater requiere Windows 10 versión **1809 o más reciente**. |
| **Ollama** | Instala Ollama, inicia sesión y usa **Pro o superior** para la experiencia completa. Se necesita acceso a internet para la inferencia en la nube y las integraciones basadas en servicios. |
| **Modelos** | El modelo de embedding local `nomic-embed-text` y los modelos de chat/visión configurados y compatibles. La voz tiene requisitos de modelo y de motor aparte. |
| **Python** | El release de Windows incluye **Python 3.12.10**. Las instalaciones desde el código fuente necesitan Python 3.12.10 y Git. |
| **Las integraciones que elijas** | Sus aplicaciones, toolchains, boards, permisos y credenciales. Algunos servicios de terceros cobran por separado. |

### Control local, razonamiento en la nube

La aplicación, la base de datos, los programas de los agents, los archivos de flow, las credenciales y los embeddings locales viven en tu máquina. **Los modelos de nube procesan los prompts y el contexto que les envías.** Las APIs directas de modelos, las CLIs de agents de código externos, los servidores MCP remotos y las integraciones de mensajería también tienen sus propios caminos de datos y términos del proveedor.

Tú eliges los proyectos, los tools y los servicios involucrados. «Local-first» describe dónde viven la aplicación y el control; no promete que cada operación configurada se quede offline. [Cómo funciona la nube de Ollama →](https://docs.ollama.com/cloud)

## Instalación

### 1 · Instala Tlamatini

Descarga **`Tlamatini-Spanish_Release_v2.5.3_Win11x64.zip`** y **`Tlamatini-Spanish_Release_v2.5.3_Win11x64.zip.sha256`** desde [Tlamatini en español v2.5.3 para Windows 11 x64](https://github.com/XAIHT/Tlamatini-Spanish/releases/tag/v2.5.3). Abre PowerShell en la carpeta de descargas y verifica el nombre del archivo y su huella.

```powershell
$zip = 'Tlamatini-Spanish_Release_v2.5.3_Win11x64.zip'
$sha = [Security.Cryptography.SHA256]::Create()
$stream = [IO.File]::OpenRead((Resolve-Path -LiteralPath $zip -ErrorAction Stop).Path)
try {
    $hash = [BitConverter]::ToString($sha.ComputeHash($stream)).Replace('-', '').ToLowerInvariant()
} finally {
    $stream.Dispose()
    $sha.Dispose()
}
$record = Get-Content -LiteralPath "$zip.sha256" -Raw -ErrorAction Stop
if ($record.TrimEnd() -cne "$hash  $zip") { throw 'El nombre o la huella no coincide. Detén la instalación.' } else { 'ZIP verificado.' }
```

Tras la verificación, selecciona **Extraer todo** en el ZIP de Windows. Conserva **pkg.zip** junto a **Installer.exe**. Ejecuta **Installer.exe**, sigue las indicaciones y abre Tlamatini desde el acceso directo. Python viene incluido.

Abre **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** si tu browser no se abre automáticamente. El login predeterminado documentado del instalador es **`user` / `changeme`**; cambia la contraseña predeterminada antes de usar la cuenta para tu propio trabajo. [Guía de instalación y recuperación →](docs/setup-wizards.md)

<details>
<summary><b>Para desarrolladores: ejecutar desde el código fuente</b></summary>

Instala Python **3.12.10** y Git. Ejecuta estos comandos desde una **ventana de PowerShell visible en primer plano**, y mantenla abierta para leer el output:

```powershell
git clone https://github.com/XAIHT/Tlamatini-Spanish.git
cd Tlamatini-Spanish
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe Tlamatini/manage.py migrate
.\venv\Scripts\python.exe Tlamatini/manage.py createsuperuser
.\venv\Scripts\python.exe Tlamatini/manage.py runserver --noreload
```

Abre `http://127.0.0.1:8000/` e inicia sesión con la cuenta que acabas de crear. El intérprete explícito del entorno virtual evita necesitar un script de activación de la shell. `--noreload` es opcional; omítelo cuando quieras los reloads de desarrollo. Para la ejecución de contribuidores y las verificaciones en el browser, sigue la [política de ejecución visible](TestsVisiblesAndVisibleExecutionFromClaude2Codex.md).

</details>

### 2 · Instala Ollama y activa Pro o superior

Instala **[Ollama para Windows](https://ollama.com/download)** y activa **[Ollama Pro o un plan superior](https://ollama.com/pricing)** en tu cuenta. Conecta la instalación local a esa cuenta. En una terminal visible en primer plano:

```powershell
ollama signin
```

### 3 · Prepara los modelos

Descarga el modelo de embedding local y registra los tags de nube que usan los valores predeterminados actuales de la aplicación. Ejecuta esto en la misma terminal visible:

```powershell
ollama pull nomic-embed-text
ollama pull deepseek-v4.1-flash:cloud
ollama pull mistral-large-4:cloud
ollama pull gemma4:cloud
```

El modelo de embedding corre localmente; **los pesos de los modelos de nube corren en la nube de Ollama**. La disponibilidad y el acceso pueden cambiar. Elige modelos compatibles con cada rol: la orquestación necesita soporte de tools, los observadores visuales necesitan soporte de imágenes y Talker necesita su salida de audio soportada. Estos comandos no configuran cada agent opcional. [Roles de modelo, valores predeterminados y overrides →](docs/model_configuration.md)

### 4 · Configura tu espacio de trabajo

Abre **Config ▸ Modelos** para definir los roles de modelo de chat, visión, voz y otros, luego usa **Guardar** y revisa **Auto-tuning**. Guardar la configuración no descarga modelos. Reconecta el chat después y reinicia los agents que ya estén corriendo cuando haga falta.

Usa **Config ▸ URLs** para los endpoints de servicios y **Config ▸ Access Keys Wizard** para las integraciones que requieren credenciales. Un endpoint local normal de Ollama no necesita un bearer token aparte de Tlamatini; su acceso a la nube sigue usando tu cuenta de Ollama con sesión iniciada. Los endpoints remotos pueden requerir autenticación.

<details>
<summary><b>Mira el menú de configuración y el wizard de credenciales</b></summary>

<p align="center">
  <img src="Tlamatini/agent/images/MenuConfig.jpg" alt="Tlamatini configuration menu" width="420" />
</p>
<p align="center">
  <img src="Tlamatini/agent/images/ACPXKeysConfigureWizard.jpg" alt="Access Keys Wizard for configuring integration credentials" width="720" />
</p>

</details>

### 5 · Dale algo que construir

Abre el **[Catálogo de prompts](docs/prompt-catalog.md)** en el chat. Hay 136 tarjetas y la primera sección es **Primeros pasos**. Una tarjeta sustituye tu borrador y activa los modos que indican sus insignias. Revisa la acción, completa los campos obligatorios `[[ … ]]` y habilita las herramientas necesarias antes de pulsar **Enviar**.

Prueba una primera tarea con un alcance claro:

> > Explica la estructura del proyecto que cargué e identifica sus puntos de entrada principales.

> > Usando tu editor de texto, enséñame a crear un Dockerfile paso a pequeño paso. Espera mi input entre pasos.

> > Ayúdame a configurar un proyecto de blink-and-print para ESP32. Confirma conmigo mi board y mi puerto antes de flashear.

Usa **Paso a paso** cuando quieras un ritmo guiado. Abre **Acerca de ▸ Uso** para no perder de vista la actividad de tus modelos.

<details>
<summary><b>Conflictos de puerto, actualizaciones y manejo diario de archivos</b></summary>

- **¿El puerto 8000 no está disponible?** Define `django_port` con un puerto disponible en `config.json`, luego reinicia. El archivo está junto a `Tlamatini.exe` en una instalación, o en `Tlamatini/agent/config.json` en un checkout del código fuente. Un puerto en la línea de comandos del código fuente tiene prioridad sobre el ajuste.
- **¿Vas a actualizar?** Usa **Acerca de ▸ Buscar actualizaciones**. Consulta la [guía de carriage](docs/self-management-carriage.md) para ver el estado conservado y el comportamiento de los releases. La actualización conserva la bóveda `data.keys` existente.
- **¿Vas a soltar archivos?** El texto, el código, el Markdown y los PDF se abren en el canvas del chat; las imágenes se adjuntan al chat; los `.flw` y `.fpmt` se abren en sus diseñadores. Una configuración JSON de MCP pide confirmación antes de importarla.
- **¿Necesitas más espacio?** Usa **Views**, arrastra los divisores o restablece la distribución. Actualizar vuelve a leer un código fuente accesible y pregunta antes de descartar cambios sin guardar; no fusiona ediciones.

</details>

## Documentación

Elige una puerta de entrada y profundiza tanto como lo necesite tu proyecto.

| Empieza aquí | Lo que vas a encontrar |
| :--- | :--- |
| [Book of Tlamatini](BookOfTlamatini.md) | La guía completa, la arquitectura, los workflows y la historia del desarrollo. |
| [Todos los agents](agents_descriptions.md) | El catálogo de especialistas y el rol de cada agent. |
| [Versión 2.3.2](docs/changes/2026-12-27-v2.3.2.md) | Espera hasta que el agente termina, y una fila verde significa que el trabajo se hizo. |
| [Versión 2.3.1](docs/changes/2026-12-27-v2.3.1.md) | Compact mode usa los agentes que marcaste en vez de rechazarlos. |
| [Versión 2.3.0](docs/changes/2026-12-22-v2.3.0.md) | Cada cuenta conserva su propia interfaz entre sesiones, hasta Restablecer o una reinstalación. |
| [Versión 2.2.2](docs/changes/2026-12-19-v2.2.2.md) | Tamaño de letra de la consola con Ctrl y la rueda del ratón, sin detener el registro. |
| [Versión 2.2.1](docs/changes/2026-12-17-v2.2.1.md) | Accesos directos que abren Tlamatini directamente, también en Constrained Language Mode. |
| [Versión 2.2.0](docs/changes/2026-12-14-v2.2.0.md) | Perfiles de placa, verificación de la carga y configuraciones cifradas de ESPHome. |
| [Versión 2.1.1](docs/changes/2026-12-13-v2.1.1.md) | Guía de agentes, permisos, rutas y tiempos de espera. |
| [Versión 2.1.0](docs/changes/2026-12-12-v2.1.0.md) | Origen de cada mensaje de voz o texto, incluidas las correcciones. |
| [Versión 2.0.0](docs/changes/2026-12-12-v2.0.0.md) | Seis agentes Kyber, migración de herramientas, 131 prompts y protección de borradores en Canvas. |
| [Registro de la versión v1.105.0](docs/changes/2026-12-07-v1.105.0.md) | El modo de voz y su avatar se turnan, las dos voces dicen cada casilla con las mismas palabras, y la instalación va justo donde dices, con un Abortar que deshace todo. |
| [Registro de la versión v1.103.0](docs/changes/2026-12-06-v1.103.0.md) | Un botón Guiar junto a Cancelar para guiarla desde el cuadro de mensaje mientras trabaja. |
| [Registro de la versión v1.102.0-beta.1](docs/changes/2026-12-05-v1.102.0-beta.1.md) | Comandos hablados, Multi-Turn y Ask Execs por voz, los archivos de su voz y la escucha en la tarjeta gráfica. |
| [Registro de la versión v1.101.0](docs/changes/2026-12-03-v1.101.0.md) | Hablarle encima en el modo de voz y el modelo de voz desde el disco. |
| [Registro de la versión v1.100.0](docs/changes/2026-12-01-v1.100.0.md) | Steering y respuestas del modo de voz oración por oración. |
| [Registro de la versión v1.99.0](docs/changes/2026-11-30-v1.99.0.md) | Modo de voz, configuración guiada de xaiht.org y correcciones incluidas. |
| [Registro de la versión v1.97.0](docs/changes/2026-11-21-v1.97.0.md) | Canvas con varios documentos, contexto explícito y funciones conservadas. |
| [Registro del release v1.91.0](docs/changes/2026-10-23-v1.91.0.md) | Desarrollos recientes, inventario del código fuente y evidencia de verificación fechada. |
| [Edición en el canvas](docs/canvas-editing.md) · [Interactor](docs/interactor.md) · [Terminater](docs/terminater.md) · [Tlamatini-Controller](docs/tlamatini-controller.md) · [Tlachihuani-Controller](docs/tlachihuani-controller.md) | Edita, aprende y ejecuta con control directo. |
| [Configuración de Editor en vivo y Terminater](docs/interaction-settings.md) | Tecleo, enseñanza, narración, comportamiento de la terminal, presets y apariencia. |
| [Configuración de modelos](docs/model_configuration.md) · [Voz](docs/chat-microphone-design.md) · [Modo de voz](docs/voice-mode.md) · [Uso](docs/usage-dashboard.md) | Modelos, voz, uso de nube y configuración. |
| [Prompt Flow Panel](docs/prompting-flow-designer.md) · [Contratos de escritorio y de flow](docs/desktop-input-and-flow-contracts.md) | Los procesos visuales y las reglas detrás de su ejecución. |
| [Canvas de PDF](docs/pdf-canvas.md) · [Canvas Refresh](docs/canvas-refresh.md) | El contexto de documentos y mantener al día los archivos abiertos. |
| [External MCPs](docs/external_mcp_bulletproof_architecture.md) · [ACPX](ACPX.md) | Tools externos y orquestación de agents de código. |
| [Instalación y recuperación](docs/setup-wizards.md) · [Toolkit Blue-hat](security/README.md) | Instalación, recuperación y tooling de seguridad opcional de Windows. |
| [Atlas de arquitectura · PDF](Tlamatini-Architecture.pdf) | Un mapa visual del sistema y el inventario registrado de su repositorio. |
| [Dossier del proyecto · PDF](tlamatini_app_summary.pdf) · [Deck técnico · PowerPoint](Tlamatini_eXtended_Artificial_Intelligence_Humanly_Tempered.pptx) | Resúmenes del proyecto que puedes descargar. |
| [Documentación para contribuidores](docs/claude/INDEX.md) · [Versioning](VERSIONING.md) | Contratos de ingeniería e historia de releases. |
| [Compilación conjunta](docs/combined-release-builder.md) | Versiones privadas/públicas en paralelo, etiquetas coincidentes y registros de inicio. |

<details>
<summary><b>Por dentro</b></summary>

Python 3.12 · Django · Django Channels / Daphne · LangChain / LangGraph · FAISS + BM25 · SQLite · Ollama y los proveedores de modelos configurados · CodeMirror · PDF.js · PyMuPDF · PyInstaller.

La [documentación de arquitectura](docs/claude/architecture.md) explica el contexto del modelo, el binding de tools, el Compact mode y la automodificación opcional. El [inventario generado de cobertura de agents](docs/agent-coverage.md) mapea las capacidades a sus contratos. El [recorrido del avatar](BookOfTlamatini.md#avatar-animation-repair-and-reproducible-visible-tests) conserva el registro de la reparación de la animación y de la verificación visible reproducible.

Todos los comandos de desarrollo, los diagnósticos y las pruebas deben correr en **ventanas visibles en primer plano** verificadas. La automatización del browser debe usar explícitamente `headless: false` o `headless=False`. Mantén el output disponible después y sigue la [política de ejecución del repositorio](TestsVisiblesAndVisibleExecutionFromClaude2Codex.md). Estos requisitos de desarrollo no agregan ventanas de servicios internos a la experiencia del usuario final.

</details>

<details>
<summary><b>Control del usuario, responsabilidad del agent y uso autorizado</b></summary>

Cada agent de `Tlamatini/agent/agents/` se ofrece a propósito como un **programa de Python plano** para que el usuario pueda leer, auditar, editar, restringir o desactivar su código de operación. Esta transparencia es un mecanismo de control del usuario, **no una garantía de que un agent sea seguro o adecuado para un entorno en particular**. Los agents no tienen autoridad ni jurisdicción independientes: sólo el usuario decide si se ejecutan, dónde, cómo y con qué permisos.

Cuando habilitas, configuras, modificas, encadenas o ejecutas un agent, **ese agent y su ejecución están bajo tu control y tu jurisdicción**. Eres el único responsable de revisar su código y su configuración; de proteger y limitar sus secretos, credenciales y permisos; de seleccionar y autorizar cada archivo, carpeta, target de red, browser, shell, API, servidor External MCP, máquina, dispositivo de hardware y sistema posterior al que pueda acceder; de supervisar su output; y de cumplir con cada ley, política, licencia, contrato y autorización que aplique a tu uso.

**BY RUNNING AN AGENT, YOU ACCEPT RESPONSIBILITY FOR ITS ACTIONS AND CONSEQUENCES. TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW, ANY SECURITY BREACH, DATA EXPOSURE OR LOSS, UNAUTHORIZED ACTION, CREDENTIAL LEAK, UNSAFE AUTOMATION, POLICY OR LEGAL VIOLATION, SYSTEM COMPROMISE, DEVICE DAMAGE, FINANCIAL LOSS, OR OTHER HARM ARISING FROM YOUR USE, CONFIGURATION, MODIFICATION, OR EXECUTION OF AN AGENT OR AGENT WORKFLOW IS THE RESPONSIBILITY OF THE USER WHO RUNS IT.** Tlamatini's orchestration, documentation, examples, and guardrails do not authorize access to third-party systems and cannot replace the user's own security review, permission controls, monitoring, or legal compliance.

El toolkit opcional Blue-hat puede cambiar la política persistente de Windows y, en modos explícitamente armados, bloquear IPs o terminar procesos. Lee [su guía completa](security/README.md), empieza con la observación en modo sólo reporte y usa el tooling de seguridad únicamente en sistemas que te pertenecen o que tienes autorización explícita de evaluar.

</details>

### Activa Tlamatini como agent Blue-hat

Usa la [guía del toolkit Blue-hat](security/README.md) para configurar la defensa opcional de
Windows y la observación en modo sólo reporte. Durante una actualización dentro de la app, el código
de seguridad se reemplaza mientras la evidencia local existente se conserva mediante `_security_logs_carryover`
y se restaura en la nueva instalación. Conservar la evidencia no certifica el estado de
seguridad de una máquina; la guía explica los scripts y su alcance.

## Construye con nosotros

¿Construiste algo con Tlamatini? **[Ven a mostrarlo en Discord.](https://discord.gg/WFQsrskgc)** Trae tu board, tu escena, tu workflow, tu pregunta o tu idea ambiciosa. Los proyectos reales y el feedback útil ayudan a dar forma a lo que viene.

¿Encontraste un problema? **[Abre un issue](https://github.com/XAIHT/Tlamatini-Spanish/issues)** con la versión, los pasos para reproducirlo y el output relevante ya redactado. Las contribuciones son bienvenidas; empieza con [las instrucciones del repositorio](AGENTS.md) y conserva el workflow de verificación visible.

---

<p align="center">
  <img src="Tlamatini.jpg" alt="emblema de XAIHT" width="72" height="72" /><br />
  <b>Tlamatini — “la que sabe.”</b><br />
  Creada por <b>Angela López Mendoza · @angelahack1</b><br />
  <a href="https://xaiht.org">XAIHT</a> · <a href="LICENSE">Licencia MIT</a> · <a href="https://github.com/XAIHT/Tlamatini-Spanish/releases/latest">Empieza a crear</a>
</p>
