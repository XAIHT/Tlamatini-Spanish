# Tlamatini-Controller

Tlamatini-Controller maneja la página de chat de Tlamatini por ti. Marca casillas, abre menús, llena diálogos, presiona botones y lee lo que aparece. Pídeselo con tus palabras:

> Tlamatini, activa tu casilla Multi-Turn y luego revisa tus créditos en Acerca de > Uso. Si hay más de 100 créditos, pon el modelo Kimi-k3.1:cloud como modelo de Razonamiento encadenado en Config > Modelos.

Esa petición se convierte en tres pasos de una sola llamada:

```text
pon la casilla Multi-Turn = on
lee el uso
pon el modelo Razonamiento encadenado = Kimi-k3.1:cloud si créditos > 100
```

## Dónde puedes usarlo

Para pedir cambios por voz o por escrito, elige en Config → Modelos un modelo compatible con herramientas.

| Lugar | Cómo |
|---|---|
| Chat | Tlamatini lo llama por sí misma (`chat_agent_tlamatini_controller`). Funciona con todas las casillas desactivadas, con Multi-Turn activado o desactivado, y también en Compact mode |
| Modo de voz | Dilo: "Activa Multi-Turn" u "Oculta tu canvas". También maneja su página por voz, con Multi-Turn activado o desactivado |
| Agentic Control Panel | Arrastra **Tlamatini-Controller** al canvas y escribe tus pasos en su diálogo |
| Flow Pills (Tlachihuani) | No está disponible. El agente solo funciona mientras Tlamatini está en ejecución |

En el chat siempre está disponible. Si desmarcas sus filas en Config > Configure Agents o Configure MCPs, vuelven a aparecer marcadas.

## Pasos

Escribe un paso por línea. Los nombres son las palabras que ves en la página; no importan las mayúsculas ni las minúsculas. Puedes escribir los pasos en español o en inglés.

| Paso | Qué hace |
|---|---|
| `pon la casilla Multi-Turn = on` | Activa o desactiva una casilla (`on`, `off`, `toggle`). También puedes escribir `activa Multi-Turn` o `desactiva ACPX` |
| `lee la casilla ACPX` | Dice si está activada |
| `abre el menú Config > Modelos` | Abre cualquier opción de menú |
| `pon el modelo Razonamiento encadenado = nombre` | Cambia un modelo en Config > Modelos y lo guarda |
| `lee el modelo Razonamiento encadenado` | Lee el modelo actual |
| `lee el uso` | Lee los créditos en Acerca de > Uso |
| `pon el campo Volumen = 80` | Llena un campo del diálogo abierto |
| `presiona Guardar` | Presiona un botón |
| `lee el diálogo` | Lee el diálogo abierto |
| `cierra el diálogo` | Cierra el diálogo |
| `pon el contexto directorio = C:/ruta` | Carga una carpeta o un archivo como contexto |
| `envía el mensaje = hola` | Envía un mensaje al chat |
| `lee el estado` | Lista las casillas, el contexto y el diálogo abierto |
| `lista los controles` | Lista lo que se puede manejar en ese momento |
| `espera a que termine` | Espera a que termine la respuesta |
| `espera 5` | Espera 5 segundos |

### Condiciones

Si la condición es falsa, el paso se omite sin error. Al enviar mensajes o escribir en un campo, pon la condición al principio, por ejemplo `si créditos > 100 entonces envía el mensaje Hola`. Si escribes la condición al final, formará parte del texto.

```text
pon el modelo Razonamiento encadenado = nombre si créditos > 100
desactiva ACPX si la casilla Multi-Turn está desactivada
```

Si la condición necesita los créditos, una casilla o un modelo que ningún paso ha leído, el agente lo lee primero.

## Ajustes

| Ajuste | Valor inicial | Uso |
|---|---|---|
| `steps` | vacío | Los pasos, uno por línea |
| `action` | `run` | Acción que se ejecuta si `steps` está vacío |
| `name`, `value` | Vacíos | Nombre y valor para esa acción |
| `stop_on_error` | `true` | Se detiene en el primer paso que falla |
| `step_timeout_seconds` | `60` | Tiempo máximo de cada paso |
| `page_wait_seconds` | `30` | Tiempo de espera hasta que haya una página de chat |
| `open_page` | `true` | Abre la página de chat si no hay ninguna |
| `target_user` | vacío | Qué cuenta manejar. Hace falta en un flujo cuando hay varias cuentas conectadas |

## Resultados

`DONE` indica que el controlador comprobó el resultado en la página. `SCHEDULED` indica que la acción quedó programada para después de la respuesta. Consulta `steps_scheduled` antes de confirmar un cambio, incluso si el estado general es `completed`.

| `status` | Significado |
|---|---|
| `completed` | Cada paso se completó, se programó o se omitió por su condición |
| `partial` | Se hicieron algunos pasos y otro falló |
| `refused` | Consulta el motivo. Puede faltar la página del chat, la cuenta puede ser desconocida o ambigua, el permiso de sesión puede ser inválido o el paso puede estar bloqueado. |
| `operator_required` | Solo tú puedes hacer ese paso, por ejemplo elegir un archivo en una ventana de Windows |
| `timeout` | La página no terminó el paso a tiempo |
| `failed` | El primer paso falló |

En un flujo, Forker puede usar `status`, y Parametrizer puede usar `credits_available`, `model`, `checkbox`, `value` y los demás campos de `INI_SECTION_TLAMATINI_CONTROLLER`.

### Con Parametrizer

**De Tlamatini-Controller a otro agente.** Conecta Tlamatini-Controller → Parametrizer → el otro agente y asigna cualquier campo del resultado, por ejemplo `credits_available` o `model`. `model` y `checkbox` contienen solo el último valor que se leyó o se cambió.

**De otro agente a Tlamatini-Controller.** Escribe un marcador como `{model}` en `steps` y asígnale un campo:

```text
set model Chained reasoning = {model}
send message {text}
```

- El valor sigue siendo texto. Un salto de línea o un `;` dentro del valor nunca se convierte en otro paso.
- Un marcador solo en su línea recibe pasos completos. Úsalo solo si confías en el agente que los escribe.
- También puedes dejar `steps` vacío, elegir una `action` y asignar campos a `name` y `value`.
- `{{credits}}`, con dos llaves, es una variable del propio agente. Parametrizer la deja como está. Un modelo que un paso leyó o eligió es `{{model.chained_reasoning}}`, y una casilla es `{{checkbox.multi_turn}}`.

## Lo que no hace

- Nunca escribe ni lee contraseñas o claves.
- Nunca responde a una solicitud de permiso de Ask Execs.
- En el chat solo trabaja en la página de la cuenta que lo pidió.
- Reconectar y Cerrar sesión se hacen después de la respuesta, porque la interrumpirían.

## Cómo funciona

El agente no abre un segundo navegador ni adivina posiciones en la pantalla. Un pequeño programa dentro de la página de chat hace clic en los controles reales, los vuelve a leer y confirma cada paso.

| Parte | Archivo |
|---|---|
| Agente y lector de pasos | `agent/agents/tlamatini_controller/` |
| Herramienta del chat | `agent/tlamatini_controller_tool.py` |
| Programa de la página | `agent/static/agent/js/tlamatini_controller.js` |
| Conexión entre los dos | `agent/controller_hub.py`, `controller_consumer.py`, `controller_views.py` |
| Comprobación de la compilación | `python manage.py check_tlamatini_controller` |

Reglas para quien lo mantenga:

1. El token de acceso existe solo en el entorno del Tlamatini que está en ejecución. Sin él, el agente responde `refused`. No lo guardes en un archivo ni en un registro.
2. La API responde solo a esta computadora, y la página se conecta solo con su sesión iniciada.
3. Cada llamada del chat lleva un boleto de la cuenta que la pidió. Un flujo usa `target_user`.
4. `ALWAYS_ON_TOOLS` y `ALWAYS_ON_AGENTS` en `compact_mode.py` lo mantienen disponible.
5. Los pasos corren uno tras otro en un solo hilo. No agregues hilos.
6. Un paso cuenta como hecho solo cuando la página lo confirma.
