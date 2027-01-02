# Tlachihuani-Controller

Tlachihuani-Controller conoce Tlachihuani y lo maneja por ti. Pídeselo a Tlamatini con tus palabras, por escrito o por voz:

> ¿Cómo uso Tlamatini desde mi teléfono?
>
> Haz un gesto que cierre la ventana cuando cierro el puño.
>
> Haz un flujo para Flow Pills que me pregunte un tema y escriba un resumen.

Ella responde con los nombres reales de los botones, una instrucción a la vez, y hace las partes que un programa puede hacer.

## Dónde puedes usarlo

| Lugar | Cómo |
| --- | --- |
| Chat | Tlamatini lo llama por sí misma (`chat_agent_tlachihuani_controller`), con el modo Paso a paso encendido o apagado. En Compact mode aparece cuando tu mensaje trata de Tlachihuani |
| Modo de voz | Dilo: «Conecta mi teléfono» o «Pausa el control por manos» |
| Panel de Control Agéntico | Arrastra **Tlachihuani-Controller** al canvas y escribe tus pasos en su ventana |
| Flow Pills | Un flujo `.flw` puede usarlo |

Fuera de Compact mode puedes apagarlo en **Config ▸ Configure Agents** o **Config ▸ Configure MCPs**. Para pedirlo por voz o por escrito, elige en **Config ▸ Modelos** un modelo que use herramientas.

## Pasos

Escribe un paso por línea. Las mayúsculas no importan. Los pasos en inglés también funcionan (`status`, `start handgi`, `guide phone`).

| Paso | Qué hace |
| --- | --- |
| `estado`, `estado del teléfono` | Lee qué está en marcha, o una parte: `teléfono`, `handgi`, `flujos`, `servicios` |
| `guía teléfono` | Lee una guía con los nombres reales de los botones: `inicio`, `teléfono`, `señas`, `gestos`, `ventanas`, `enseñar`, `cámara`, `flujos`, `descargas`, `servicios`, `novedades` |
| `busca pasar página` | Encuentra la guía o la capacidad para algo |
| `lista las capacidades` | Lista todo lo que puede hacer. También `lista las señas`, `los gestos`, `las acciones`, `los flujos`, `las ejecuciones` |
| `revisa el teléfono` | Revisa cada parte de la conexión del teléfono y no cambia nada |
| `conecta el teléfono` | Abre la ventana correcta para lo primero que falta y dice qué hacer |
| `inicia handgi`, `detén jobs`, `reinicia remote-controller` | Inicia, detiene o reinicia una parte |
| `pausa el control por manos` | Pausa lo que hacen tus manos. La cámara sigue encendida |
| `abre handgi señas`, `abre xt cuentas` | Abre una ventana en la página correcta |
| `pon la seña Open hand = Page Down`, `seña Open hand encendida` | Cambia lo que hace una seña |
| `practica Cierra`, `gesto Cierra encendido` | Abre Practice para un gesto, o lo enciende |
| `abre el flujo C:/Flujos/reporte.flw` | Abre un flujo en Flow Pills sin ejecutarlo |
| `ejecuta el flujo reporte`, `detén la ejecución 1` | Ejecuta o detiene un flujo. Con Ask Execs activado, Tlamatini pregunta antes de iniciarlo |
| `lee el registro 40` | Lee las últimas líneas del registro de Tlachihuani |
| `do CAPACIDAD {"ajuste": "valor"}` | Usa cualquier capacidad de la lista por su nombre |
| `espera 5` | Espera esos segundos |

También hay condiciones: `si phone.state == missing: conecta el teléfono`, y después `si no: guía flujos`.

### Un gesto nuevo

```text
nuevo gesto Cierra = cerrar ventana
etapa 1: derecha mano abierta
etapa 2: derecha puño cerrado, final
guarda el gesto
```

Un gesto nuevo siempre se guarda **apagado**. Pruébalo primero en **Practice**.

### Una píldora nueva

```text
nueva píldora Resumen de un tema
pregunta a la persona: ¿Qué tema?
prompt: Escribe un resumen corto sobre {{last_output}}
guarda la píldora
```

## Qué pregunta y qué nunca hace

- **Con Ask Execs activado**, Tlamatini ofrece **Permitir** y **Denegar** antes de ejecutar un flujo, detener un servicio, cerrar Flow Pills o quitar una conexión. Al desactivarlo se omite esa pregunta en el chat. Las autorizaciones de XT siguen siendo necesarias.
- **Desde tu teléfono**, con Ask Execs encendido, también pregunta antes de encender la cámara. Nunca corta la conexión que estás usando.
- **Lo que no se puede deshacer** (borrar un gesto, borrar cuentas viejas) se aprueba en la ventana de XT, en la computadora.
- **Nunca lee, escribe ni guarda** contraseñas ni llaves de computadora (`xrc_…`). Las pegas tú.
- **El agente no puede concederse acceso a sí mismo.** Tú autorizas las cuentas y apruebas los dispositivos.
- Para manejar la página del chat, usa [Tlamatini-Controller](tlamatini-controller.md).

## Descargas de Torrenter

Usa [Torrenter](torrenter.md) para gestionar las descargas. Tlachihuani-Controller puede mostrarte las instrucciones (`guía descargas`), consultar los servicios (`estado servicios`) y abrir la ventana de revisión del borrado.

Elige **Remove record** para conservar todos los archivos. Para borrarlos, conserva el registro y elige [**Erase files…**](torrenter.md#file-erasure) en **Descargas de Torrenter**.

[Tlachihuani 1.15.1](https://github.com/XAIHT/Tlachihuani/blob/v1.15.1/docs/releases/v1.15.1.md), publicado el 1 de enero de 2027, muestra por separado en XT cada copia de trabajo y cada copia entregada. La vista previa vence dos minutos después de solicitarla. Comprueba el identificador de la descarga, la ruta completa de cada copia y su tamaño en bytes. Elige **Authorize erasure** en la computadora solo si quieres borrar todas las copias de la lista. Ni el chat ni el teléfono pueden dar ese permiso.

Para abrir la revisión, usa `abre XT borrar archivos`. Después de autorizar el borrado, guarda el identificador de **Deletion receipt**. Pide a Torrenter que [consulte el resultado](torrenter.md#file-erasure) antes de volver a intentarlo.

## Qué depende de tu Tlachihuani

El agente lee la lista de capacidades del Tlachihuani de esta computadora. Con uno que no tiene esa lista ya funcionan: las guías, `estado`, `revisa el teléfono`, los servicios, `inicia handgi`, el control por manos, abrir ventanas, abrir flujos y escribir archivos de gestos y píldoras. Para lo demás te dice dónde está el botón (`needs_newer`).

La versión instalada determina qué acciones puede ejecutar el agente. Tlamatini también incluye sus propias copias de las guías y de la lista de capacidades. Actualízalas cuando cambien los controles de Tlachihuani.

## Resultados

| `status` | Significado |
| --- | --- |
| `completed` | Se hicieron todos los pasos, o su condición los omitió |
| `partial` | Se hicieron algunos pasos y por lo menos uno no |
| `person_needed` | Lo que sigue te toca a ti. `next_step` dice qué |
| `not_installed` | Tlachihuani no está en esta computadora |
| `not_running` | La parte que necesita está cerrada |
| `needs_newer` | Este Tlachihuani no puede hacerlo desde aquí. `next_step` dice dónde está el botón |
| `denied` | Presionaste Denegar, o nadie respondió |
| `refused` | Nunca hace eso, o el paso no está bien escrito |
| `timeout`, `failed` | Tardó demasiado, o no funcionó. El mensaje dice por qué |

En un flujo, un Forker puede usar `status`, y un Parametrizer puede usar `state`, `next_step`, `flow_path`, `gesture_name`, `run_id` y los demás campos de `INI_SECTION_TLACHIHUANI_CONTROLLER`.

### Con Parametrizer

**De Tlachihuani-Controller a otro agente.** Conecta Tlachihuani-Controller → Parametrizer → el otro agente y asigna cualquier campo del resultado, por ejemplo `status` o `flow_path`. La respuesta completa es `response_body`.

Por ejemplo, para guardar en un archivo lo que responde, dale a File-Creator este `content` y asígnale dos campos:

```text
Estado: {estado}
{respuesta}
```

| Campo de Tlachihuani-Controller | Ajuste de File-Creator | Marcador |
| --- | --- | --- |
| `status` | `content` | `{estado}` |
| `response_body` | `content` | `{respuesta}` |

**De otro agente a Tlachihuani-Controller.** Escribe un marcador como `{texto}` en `steps` y asígnale un campo:

```text
nueva píldora Reporte
prompt: Resume esto: {texto}
guarda la píldora
```

- El valor sigue siendo texto. Un salto de línea o un `;` dentro del valor nunca se convierte en otro paso.
- Un marcador solo en su línea recibe pasos completos. Úsalo solo si confías en el agente que los escribe.
- También puedes dejar `steps` vacío, elegir una `action` y asignar campos a `area`, `name` y `value`. Siempre es un solo paso.
- Una llave de computadora se rechaza, también cuando la manda otro agente.

## Ajustes

| Ajuste | Valor inicial | Significado |
| --- | --- | --- |
| `steps` | vacío | Tus pasos, uno por línea |
| `action`, `area`, `name`, `value` | `run`, vacíos | Un solo paso cuando `steps` está vacío |
| `language` | vacío | `es` o `en` para las guías. Vacío usa el idioma de este Tlamatini |
| `stop_on_error` | `true` | Detenerse en el primer paso que falle |
| `step_timeout_seconds` | `60` | Espera máxima para un paso |
| `wait_for_person_seconds` | `300` | Espera máxima para algo que solo tú puedes hacer. `0` no espera |
| `ticket` | vacío | Lo llena Tlamatini desde el chat. Déjalo vacío |

Los archivos nuevos van a `Templates\Tlachihuani`, y nunca se reemplaza un archivo que ya existe.

## Cómo funciona

| Pieza | Archivo |
| --- | --- |
| Agente | `agent/agents/tlachihuani_controller/tlachihuani_controller.py` |
| Lenguaje de pasos, compartido con el chat | `tlachihuani_steps.py` |
| Todo lo que toca Tlachihuani | `tlachihuani_client.py` |
| Gestos y píldoras escritos como archivos | `tlachihuani_gestures.py`, `tlachihuani_pills.py` |
| Lista de capacidades y guías en inglés y español | `knowledge/catalog.json`, `knowledge/en`, `knowledge/es` |
| Herramienta de chat, palabras del tema, permiso y boleto | `agent/tlachihuani_controller_tool.py` |
| Revisión de la compilación | `agent/management/commands/check_tlachihuani_controller.py` |

Reglas que hay que conservar al cambiarlo:

1. `tlachihuani_controller_tool.py` es la única definición de un mensaje sobre Tlachihuani. La usan el chat, la voz y Compact mode.
2. La herramienta misma pide permiso. Quien llama nunca puede declarar que algo se aprobó.
3. El boleto sirve para los pasos exactos que se aprobaron, en este Tlamatini en marcha.
4. Cada capacidad de la lista tiene una protección (`R` leer, `C` cambiar, `A` preguntar antes, `X` la ventana de XT, `U` solo la persona) y una guía. Una capacidad sin protección se trata como `A`.
5. El nombre de una capacidad nunca recibe otro significado.
6. El agente lee otra vez el estado después de cada cambio e informa lo que vio.
7. Una guía nombra solo botones que existen. Cámbiala cuando Tlachihuani cambie.
8. Los pasos en español se convierten a los de inglés (`in_english` en `tlachihuani_steps.py`). Un paso nuevo necesita las dos formas.

9. La revisión de la compilación nunca usa el Tlachihuani instalado en la computadora. Trabaja en su propia carpeta y falla si encuentra otro.
