# Guiar a Tlamatini mientras trabaja (steering)

> Última versión publicada: **[v1.102.0-beta.1](changes/2026-12-05-v1.102.0-beta.1.md)**.

> **Agregado el 1 de diciembre de 2026 y publicado en la v1.100.0.** Las pruebas unitarias
> pasan y la prueba visible pasó 22 de 22 en las dos ediciones. Consulta el
> [registro del cambio](changes/2026-12-01-steering.md).

## Cómo se usa

Mientras Tlamatini trabaja en una solicitud, el cuadro de mensaje sigue abierto. Su texto de
ayuda dice *"Tlamatini está trabajando. Escribe aquí y pulsa Enter o el botón Guiar para
guiarla; escribe alto para detenerla."* Junto a **Cancelar** aparece el botón **✍ Guiar**
mientras ella trabaja: se ve atenuado mientras el cuadro está vacío y se enciende en cuanto
escribes. Hace exactamente lo mismo que Enter. El botón **Cancelar** se queda donde está y
funciona igual que antes.

1. Escribe una corrección, algo que quieras agregar o un detalle nuevo, y pulsa **Enter** o haz
   clic en **Guiar**.
2. Una pequeña ficha encima del cuadro de mensaje muestra tu mensaje mientras espera.
3. Lo que pasa después depende de **Multi-Turn**:

| Barra | La ficha dice | Qué hace ella |
|---|---|---|
| **Multi-Turn activado** | *En espera: lo leerá en su siguiente paso.* | Lo lee en su siguiente paso y ajusta su trabajo. Después tu mensaje aparece en el chat con la insignia **✍ leído mientras trabajaba (paso N)**, y su respuesta dice qué cambió. Un mensaje que llega mientras escribe su respuesta final recibe un paso más, así que nunca se pierde. |
| **Multi-Turn desactivado** | *En espera: lo responderá en cuanto termine esta respuesta.* | Una respuesta de una sola vez no tiene pasos. Cuando sale la respuesta actual, tu mensaje se envía como la siguiente solicitud. Si hay varios mensajes en espera, se envían juntos, como una sola solicitud. |

| Escribes | Qué pasa |
|---|---|
| Solo **alto** (o *para*, *detente*, *basta*, *cancela*, *cancelar*, *aborta*, *abortar*; también en inglés: *stop*, *cancel*, *abort*, *halt*) y Enter o **Guiar** | Cancela la solicitud de inmediato, como el botón **Cancelar**, pero sin el diálogo de confirmación. |
| Una frase más larga que contiene "alto" | Un mensaje normal: *"alto con la parte del correo"* se lee como una instrucción. |
| Enter con el cuadro vacío | Nada. |
| **Guiar** con el cuadro vacío | No se envía nada; una nota breve te pide escribir primero tu mensaje. |

**Cancelar te devuelve tus palabras.** Los mensajes que seguían en espera no se envían:
regresan al cuadro de mensaje, antes de lo que estuvieras escribiendo, con la nota *"No se
envió: la solicitud se canceló. Tus palabras volvieron al cuadro de mensaje."*

**Pueden esperar hasta 32 mensajes** por solicitud. Después de eso ella responde *"Ya tengo
muchos mensajes tuyos en espera..."* y las palabras regresan al cuadro de mensaje.

**Un mensaje que ella leyó se queda en el historial del chat,** como cualquier mensaje que
envías, así que las respuestas siguientes pueden seguir obedeciéndolo. Si solo era para esa
solicitud, quítalo con su botón **Descartar**.

## Dónde funciona

* En la página de chat de escritorio, mientras corre una solicitud, con o sin Multi-Turn.
* Durante **Explicar la selección** la explicación no tiene pasos: lo que escribas espera y se
  envía justo después.
* No mientras se carga un contexto: el cuadro de mensaje sigue bloqueado, como antes.
* No desde el teléfono (xaiht.org → Tlamatini-RC): una solicitud desde el teléfono conserva su
  única pregunta y su única respuesta.

## Cómo funciona (mantenimiento)

```text
navegador: chat_steering.js — el cuadro abierto, las fichas, las notas, las palabras devueltas
   │  {type: "steer", message, steer_id, opciones de la barra} por el socket /ws/agent/ de siempre
   ▼
agent/consumers.py  AgentConsumer._route_steer() → steering.SteerBox, uno por cuenta,
   │                abierto en queue_llm_retrieval() mientras corre la solicitud de la cuenta
   ├── Multi-Turn: mcp_agent.MultiTurnToolAgentExecutor._read_steers()
   │      al inicio de cada paso, y una vez más antes de la respuesta final
   │      → el modelo lee "[A MESSAGE FROM THE USER, typed while you were working ...]"
   │      → el mensaje se guarda en el historial; la página recibe steer-update "read"
   └── una sola vez: AgentConsumer._run_steer_followups()
          cuando sale la respuesta → los mensajes en espera van como UNA siguiente solicitud
```

| Archivo | Función |
|---|---|
| `agent/steering.py` | La caja de cada cuenta: cola, lecturas atómicas, palabras de alto, el texto que lee el modelo (solo biblioteca estándar) |
| `agent/consumers.py` | Abre y cierra la caja alrededor de una solicitud, dirige los mensajes escritos, envía la solicitud siguiente, devuelve las palabras al cancelar |
| `agent/mcp_agent.py` | `_read_steers()`: lee la caja en cada paso y antes de la respuesta final |
| `agent/remote_controller_runtime.py` | `STEERING = False` para las solicitudes del teléfono |
| `agent/constants.py` | `MSG_STEER_QUEUE_FULL` |
| `static/agent/js/chat_steering.js` | El cuadro abierto, Enter, el botón Guiar, las fichas, las notas, las palabras devueltas, la insignia de leído |
| `static/agent/css/chat_steering.css` | Las fichas, las notas, el contorno del cuadro abierto, el botón Guiar y la fila de botones más ancha, la insignia |
| `templates/agent/agent_page.html` | `#chat-steer-button`, junto a `#chat-message-submit`, oculto hasta que corre una solicitud |
| `static/agent/js/agent_page_state.js` | Una conexión perdida cierra el cuadro abierto y oculta el botón Guiar |
| `static/agent/js/agent_page_init.js` | `cancelCurrentRequest()`, compartida por el botón Cancelar y un alto escrito; `TlamatiniChat.cancelRun()` |
| `static/agent/js/agent_page_chat.js` | Enter, los marcos `steer-update`, la tarjeta de un mensaje leído |
| `agent/test_steering.py` | La caja, las palabras de alto (también las de español), el ejecutor, el consumidor, los contratos de la página |
| `.claude/skills/tlamatini-daily-chat-test/harness/steering_visible.py` | La prueba visible |

El servidor responde con marcos `steer-update`:

| state | Significado |
|---|---|
| `queued` | En espera; `when` es `step` (Multi-Turn) o `next` (una sola vez) |
| `read` | Leído en un paso; trae `step` y el `message_id` de la tarjeta guardada |
| `next` | Enviado como la siguiente solicitud (`steer_ids`) |
| `dropped` | Cancelar: no se envía, las palabras regresan (`steers`) |
| `returned` | La solicitud terminó con mensajes que nadie leyó: las palabras regresan |
| `refused` | La cola estaba llena: las palabras regresan, `reason` dice por qué |

## Contratos — no los debilites

1. Una caja por cuenta, abierta solo mientras corre la solicitud de chat de esa cuenta
   (`AgentConsumer.queue_llm_retrieval`). Las solicitudes del teléfono nunca abren una
   (`RemoteConsumer.STEERING = False`).
2. Cada mensaje se usa exactamente una vez: leído en un paso, enviado como la siguiente
   solicitud o devuelto. Cada vaciado es atómico, y `close_if_empty()` revisa y cierra en un
   solo paso, así que ningún mensaje se cuela en medio.
3. Ningún mensaje se pierde: la lectura antes de la respuesta final le da un paso más a un
   mensaje tardío; los mensajes que quedan cuando termina una respuesta de una sola vez se
   envían después; un mensaje que llega a una caja recién cerrada se envía como una solicitud
   normal.
4. La página ocupada no cambia: la tarjeta de un mensaje leído solo se dibuja, así que el
   botón nunca pasa de Cancelar a Enviar antes de tiempo; el cuadro se abre solo para
   solicitudes, nunca al cargar un contexto; `#steer-queue` cuenta en la altura del cuadro
   (`computeFormMinHeight()` y su ResizeObserver). El botón **Guiar** se muestra solo mientras
   el cuadro está abierto y solo agrega una segunda forma de enviar lo que envía Enter:
   Cancelar conserva su lugar, su texto y su confirmación. Su estado atenuado es
   `aria-disabled`, así que sigue recibiendo el foco y un clic explica qué hacer.
5. Una palabra de alto cancela solo cuando es todo el mensaje (sin importar mayúsculas ni la
   puntuación final).
6. `agent/steering.py` usa solo la biblioteca estándar y nunca lanza errores hacia quien la
   llama; si falla un aviso de lectura, se registra y la solicitud sigue.
7. El texto que lee el modelo se queda en inglés en las dos ediciones, como las demás notas del
   ejecutor.
8. Compilaciones congeladas: `agent.steering` está en `_FROZEN_REQUIRED_AGENT_MODULES` y como
   importación oculta; `chat_steering.js` y `chat_steering.css` están en `REQUIRED_STATIC`.

## Límites

* Un mensaje en espera no se puede editar ni retirar por separado; Cancelar los devuelve todos.
* No se puede guiar desde el teléfono, ni mientras se carga un contexto.
* Un mensaje que ella leyó se queda en el historial (consulta *Cómo se usa*).

## Verificación

* Pruebas unitarias (consola visible): `python Tlamatini/manage.py test agent.test_steering`
* Prueba visible (Chrome con ventana, fotos de Shoter), cuatro corridas y 26 revisiones:
  `python .claude/skills/tlamatini-daily-chat-test/harness/steering_visible.py` — 26 de 26 el
  6 de diciembre de 2026 en las dos ediciones, con el botón Guiar (22 de 22 el 1 de diciembre
  de 2026, antes de él). Las corridas 1 y 4 envían con Enter; las corridas 2 y 3, con el botón
  Guiar. Inicia un servidor de código fuente nuevo en :8001 y necesita Ollama: si Ollama no
  responde, se detiene antes de abrir Chrome, con el código de salida 4 y la razón.
* Después de cambiar `chat_steering.js` u otros scripts del chat, ejecuta
  `python Tlamatini/manage.py collectstatic --noinput`: `test_terminater_reliability` compara
  la copia recolectada de `agent_page_chat.js` con la del código fuente.
