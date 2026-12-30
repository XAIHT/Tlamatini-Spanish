<!-- Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1 -->
# Catálogo de prompts

El título de cada tarjeta indica la tarea. Una instalación nueva muestra **136 tarjetas en 14 secciones**. El catálogo empieza con **Primeros pasos**.

## Prueba una tarjeta

1. Guarda cualquier borrador que quieras conservar. En el chat, abre **Catálogo de prompts** y busca una tarea o un agente, como `Terminater`.
2. Revisa las insignias de modo. Elige **#127 · Abrir una terminal con Terminater**. La tarjeta sustituye tu borrador y ajusta los controles de la barra. El mensaje queda en el editor hasta que lo envíes.
3. Lee la acción y el resultado esperado. Comprueba las rutas, las herramientas y los permisos. Cambia solo los datos necesarios. Una petición sencilla puede ocupar una sola frase.
4. Pulsa **Enviar** cuando estés listo. En una tarea guiada, mantén activo **Paso a paso** y espera cada indicación. Por ejemplo, al [crear una cuenta](user-creation-wizard.md), escribe la contraseña en la consola de Django. Evita poner contraseñas o claves privadas en el chat.

## ¿Qué campos debo editar?

| Marca | Quién la llena | Qué hacer |
| --- | --- | --- |
| `[[ … ]]` | Tú | Escribe los datos obligatorios. Si dejas intacto un campo opcional, se usará el valor predeterminado que indica la tarjeta. |
| `{{ … }}` | Tlamatini | Conserva la marca para que Tlamatini la complete al ejecutar la tarea. |
| `< … >` en un formato de informe | La respuesta | Deja este espacio para el resultado. |

Si la tarjeta pide `[[ carpeta ]]` y necesitas un informe de tus facturas, sustituye todo ese campo por la ruta de tu carpeta de facturas. Revisa el alcance de la acción antes de enviarla. Para [archivos con criptografía poscuántica](post-quantum-agents.md), usa la ruta de la clave pública o la referencia `private_key_ref` que solicite la tarjeta. Nunca pegues la clave privada en el chat.

## Mantenimiento del catálogo

- Una base nueva contiene 138 registros iniciales, con 136 tarjetas visibles. Los identificadores 121 y 122 siguen ocultos. Los números 90 a 93 se retiraron. Agrega las tarjetas en `max(idPrompt) + 1`. Usa `sort_rank` para ubicarlas, con 10 para el asistente inicial y 0 al final.
- Redacta las peticiones directas en pocas palabras. Para una tarea larga, usa un título claro, coloca los datos al principio, indica qué hacer si falta alguno y concreta la acción y la respuesta esperada. Conserva los nombres exactos de las herramientas, los límites de ejecución, las confirmaciones y las condiciones de parada.
- La [migración 0231](../Tlamatini/agent/migrations/0231_compact_prompt_catalog.py) actualiza el texto que coincide con el original distribuido. Conserva las ediciones locales, los identificadores, las categorías, el orden y la visibilidad. La [prueba del catálogo](../Tlamatini/agent/test_compact_prompt_catalog.py) evalúa los ejemplos por separado de la ejecución de herramientas.
- Desde una consola en primer plano, ejecuta `python/python.exe -u scripts/prompt_catalog_visible.py` en la raíz del repositorio. El [lanzador de Python](../scripts/prompt_catalog_visible.py) usa una base aislada de Django y abre Chrome visible con Playwright de forma predeterminada. El alias opcional `--browser` ejecuta la misma prueba.
- La [prueba en Chrome](../Tlamatini/tests_e2e/test_prompts_catalog_visual.py) comprueba las secciones, la búsqueda, las insignias, los borradores y los controles. Cada mensaje queda sin enviar. Verifica aparte la ejecución de las herramientas.

Mantén Chrome en primer plano. Comprueba el inicio de sesión local en `browser-waiting.png` y crea `browser.confirmed` en el directorio de evidencias que indica la consola. La cuenta de prueba no requiere tu contraseña personal. Abre `comparison.html` para comparar el texto anterior con el nuevo. Consulta `results.tsv` para ver cada tarjeta y `summary.json` para el resumen de la prueba.

## Comprobar cómo se procesa cada tarjeta

La [migración 0232](../Tlamatini/agent/migrations/0232_catalog_guard_corrections.py) ajusta el texto de tres tarjetas que conservan la redacción original. Si cambiaste una tarjeta, tu versión se conserva.

Ejecuta `python/python.exe -u scripts/prompt_catalog_routes.py` en una consola en primer plano. El [lanzador](../scripts/prompt_catalog_routes.py) crea una base aislada y guarda una fila por tarjeta en `Temp/prompt-catalog-routes/<ejecución>/routes.json`. La prueba utiliza los controles de la página, el consumidor de chat, las validaciones de Python, el planificador y la selección de herramientas. Simula la respuesta del modelo y aísla los servicios externos.

- **#1** se detiene al pedir el nombre de usuario. No crea una cuenta.
- **#8** devuelve las carpetas permitidas por la configuración activa incluso mientras se carga el modelo. No recorre el disco.
- **#2** enumera los archivos del contexto cargado. Las búsquedas **#9 y #10** usan las ubicaciones permitidas. La petición de documentación **#18** no debe convertirse en una lista de archivos.

Verifica por separado los resultados de cada agente. Una ruta correcta no demuestra que un proveedor, una cuenta o un dispositivo esté disponible.
