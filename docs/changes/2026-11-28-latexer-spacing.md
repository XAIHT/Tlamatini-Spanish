<!-- Tlamatini — Created by Angela López Mendoza · @angelahack1 -->
# LaTeXer: espacios excesivos en PDF, contenido propio y verificación

> Última versión publicada: **[v1.102.0-beta.1](2026-12-05-v1.102.0-beta.1.md)**.

**28 de noviembre de 2026 — correcciones y verificación del código completadas en ambas ediciones.**
Las suites finales de LaTeXer aprobaron **587/587 pruebas por edición: 1,174 en
total**, sin fallos, errores ni omisiones. Una matriz final independiente produjo
**26 PDF nuevos**. Este registro no cambia la versión publicada ni acredita una
instalación.

## Lo que informó Angela y lo que se examinó

Angela pidió repetidamente que LaTeXer eliminara el espacio excesivo dentro de los
elementos de los PDF generados. La investigación siguió las solicitudes y los
argumentos reales de las herramientas en `C:\Tlamatini\tlamatini.log`, los proyectos
LaTeX conservados y las páginas de los PDF entregados. También revisó ambos árboles
de código, inglés y español: el agente de flujos, su herramienta de chat,
plantillas, generador de estilos, transporte del texto, reparaciones, configuración
y orientación del prompt.

El informe técnico examinado no estaba recibiendo simplemente demasiadas líneas
vacías. La primera versión entregada tenía 25 páginas; un intento posterior de
corrección tenía 21. El archivo fuente conservado no contenía la corrupción CRCRLF
descrita más adelante. Los defectos observados procedían de la estructura del
documento y de varias reglas de espaciado acumuladas. Pedir párrafos más compactos
no podía corregir por sí solo todos esos efectos.

## La cadena de errores demostrada

El cuerpo proporcionado ya incluía su resumen, contenido y organización por
capítulos. La plantilla añadía otra tabla de contenido y un capítulo de ejemplo
llamado Introduction. Ese capítulo podía ocupar una página casi vacía justo antes
del material inicial escrito por la autora. A continuación, `report.cls` trataba
un resumen breve como otra portada, centrada verticalmente y en página separada.
Eran saltos estructurales de página, no simples separaciones entre párrafos.

El estilo elegido tenía ajustes independientes para interlineado, párrafos,
listas, encabezados, filas de tablas, código, pies de figura y recuadros. Un
recuadro combinaba separación exterior con un entorno quote, espacios de párrafo
y separaciones pequeñas. Reducir una sola medida dejaba activas las demás. En las
clases que alinean el final de las páginas, los espacios elásticos podían volver
a crecer para llenar una página corta.

Parte del espacio era intencional: la portada ilustrada y el inicio normal de los
capítulos pertenecen al diseño seleccionado. La opción compacta no debe eliminar
capítulos, saltos de página deliberados, líneas vacías de código ni contenido.
Una disposición continua sin saltos forzados antes de cada capítulo es una
elección de presentación distinta, no un motivo para borrar o reescribir los
capítulos proporcionados.

## Cambios en la generación y en el contrato del chat

Un cuerpo proporcionado que no esté vacío conserva ahora el control de sus
encabezados. Las introducciones de ejemplo siguen siendo útiles en una plantilla
vacía, pero no se anteponen a un documento real. Las plantillas report/book añaden
su propia tabla de contenido solo cuando el cuerpo no contiene un comando real
`\tableofcontents`. El detector diferencia comandos de comentarios y formas
habituales de código literal, sin reescribir el cuerpo. Los resúmenes generados
para report fluyen dentro del documento y usan el nombre localizado
`\abstractname`, en lugar de abrir automáticamente otra portada.

La misma regla se aplica a CV y tareas, con o sin estilo. Un CV proporcionado ya
no recibe un título académico ficticio ni habilidades de ejemplo añadidas por la
plantilla. Una tarea proporcionada ya no recibe una solución de ejemplo ajena al
problema. Las plantillas iniciales vacías conservan sus ejemplos editables. Los
archivos completos y los proyectos existentes mantienen su propio preámbulo y
disposición: estos cambios no los rediseñan silenciosamente.

`style_spacing: compact` es un control explícito para páginas de documentos nuevos
generados con estilo. Coordina espacios de párrafos, listas, encabezados, tablas,
código, figuras, pies, matemáticas y recuadros sin reducir las fuentes ni borrar
contenido. El modo normal permanece disponible. Las páginas con estilo conservan
sus separaciones naturales, sin estirarlas para alcanzar el pie. Se rechaza la
opción compacta para Beamer, cuya disposición de diapositivas es independiente.
También se rechaza cuando no existe un estilo explícito aplicable, en vez de
ignorarla. El encabezado con estilo reserva 24 pt. Los anclajes de página se
desactivan únicamente durante la portada con estilo y se restauran después,
eliminando las advertencias generadas por altura insuficiente del encabezado y
anclajes duplicados de portada.

La configuración, descripción de la herramienta, prompt principal, controles de
flujo y catálogo generado deben ofrecer el mismo campo con el mismo significado.
La orientación del chat diferencia ajustes de espaciado y saltos estructurales,
pide examinar el PDF guardado y reconoce que compilar no equivale a verificar toda
su calidad visual. El agente de flujos y el agente envuelto para chat comparten
el mismo motor LaTeXer. No se registra otro agente ni se cambia la mecánica de la
base de datos.

## Defecto adicional de finales de línea en Windows

La revisión encontró otro defecto, aunque no fue la causa de los PDF muestreados.
La escritura de texto predeterminada de Python en Windows puede transformar una
secuencia CRLF completa en CRCRLF. Una lectura posterior con conversión universal
interpreta el resultado como dos saltos lógicos, introduciendo párrafos o líneas
vacías, incluso dentro del código literal. El transporte mediante base64 no evita
este error posterior de escritura en disco.

Los seis puntos que escriben fuentes LaTeX desactivan ahora esa expansión:
preparación de entrada, creación desde parámetros o plantillas, edición, copias
de trabajo, copias auxiliares de reparación y pruebas de aislamiento de bloques.
Se conservan las líneas vacías intencionales y los saltos de fila LaTeX. El lector
tolerante existente todavía normaliza la representación de los finales de línea;
por ello no se promete que cada edición conserve los bytes originales de esos
finales. La garantía nueva evita añadir líneas vacías lógicas durante la escritura.

Ocho pruebas específicas detectaron 15 subcasos fallidos antes de la corrección
y pasaron después. Cubren LF, CRLF, CR aislado, base64, fragmentos, creación,
edición, código literal, filas de tablas y varios ciclos de lectura y reparación.

## La convergencia de referencias era otro defecto real

La revisión final encontró un defecto del ciclo de compilación: `.aux`/`.toc`
podían cambiar sin que TeX emitiera una advertencia de recompilación. Detenerse
solo por la ausencia de esa advertencia podía declarar éxito con números de
página desactualizados en la tabla de contenido. El ciclo incorporado compara
ahora el estado de los archivos de referencia, con límites de lectura, además de
las solicitudes de recompilación. Si el resultado no se estabiliza o no puede
verificarse, conserva el PDF y devuelve `created_with_findings`; no declara
referencias terminadas ni activa el aislamiento destructivo de bloques solo
porque hacen falta más pasadas.

Ocho pruebas específicas de convergencia pasaron en cada edición y forman parte
de los totales completos. La variante continua final del incidente necesitó
**tres pasadas**. Los folios de su tabla de contenido se compararon de forma
independiente con las páginas reales de los capítulos: ni el código de salida
ni la ausencia de advertencias fueron suficientes para aceptarla.

## Verificación final

Las comprobaciones se ejecutaron en una consola visible y verificada del escritorio.
El material temporal quedó en
`C:\Development\XAIHT\scratch\latex-spacing-20261128`, fuera de los perfiles de
usuario. Se conservaron los proyectos instalados y los PDF entregados originales.

| Evidencia | Resultado final registrado |
|---|---|
| Informe original / intento anterior de corrección | 25 / 21 páginas; evidencia de entrada sin modificar |
| Caso del incidente compacto con capítulos | 18 páginas en cada edición |
| Caso del incidente continuo independiente | 13 páginas en cada edición; tres pasadas de compilación |
| Suite completa de LaTeXer | Inglés 587/587; español 587/587; sin fallos, errores ni omisiones |
| Matriz de documentos reales nuevos | 13 PDF por edición; 26 en total, compilados y convergentes sin hallazgos de disposición registrados |
| Distribución del catálogo | Cobertura verificada de 87 tipos de agente en ambas ediciones |
| Auditoría final del código | `git diff --check` acotado con `cr-at-eol` y comprobación de sintaxis JavaScript terminaron con salida 0 en ambas ediciones; motor, pruebas y verificador reflejados coincidieron |

La matriz de cada edición cubrió article/report/book en modo normal y compacto,
cinco casos adicionales de familias de estilo y los dos casos del incidente.
En las comparaciones por clase, el marcador final pasó de **y = 698.3889 pt** a
**527.1398 pt**: **171.249 pt menos de extensión vertical**, con el mismo contenido
y tamaño de fuentes. Así se midió el espaciado independientemente del número de
páginas.

Los dos casos del incidente conservaron el cuerpo original completo como una
subcadena sin modificar. Se encontraron los **12 capítulos originales** en cada
PDF guardado, con una sola tabla de contenido, sin Introduction artificial y con
folios verificados independientemente. Son casos de regresión; el archivo de
entrega pulido descrito abajo tiene un conteo y una verificación independientes.
Las ejecuciones anteriores de
575 pruebas quedaron sustituidas por las ejecuciones finales de 587 después de
las correcciones de convergencia y contenido propio.

## Rutas modificadas y evidencia

Los mismos grupos de rutas se aplican bajo la raíz de cada repositorio:

- `Tlamatini/agent/agents/latexer/latexer.py` y `latexer_design.py`: escritura de
  fuentes, estructura de plantillas, espaciado y convergencia de referencias.
- Los archivos hermanos `config.yaml` y
  [STYLES.md](../../Tlamatini/agent/agents/latexer/STYLES.md),
  `Tlamatini/agent/chat_agent_registry.py`, `prompt.pmt`, `Tlamatini.md` y
  `agents_descriptions.md`: configuración y orientación consistente para el modelo.
- `Tlamatini/agent/agents/flowcreator/flow_catalog.json`, `docs/agent-coverage.md`
  y la distribución existente de versiones de recursos del frontend: transporte
  del contrato.
- `Tlamatini/agent/test_latexer_{scaffold_structure,spacing,newlines,convergence}.py`
  y `scripts/verify_latexer_spacing.py`: comprobaciones permanentes y PDF reales.

Raíz de evidencia: `C:\Development\XAIHT\scratch\latex-spacing-20261128`.
`complete-final-Tlamatini.json` y `complete-final-Tlamatini-Spanish.json` registran
los resultados finales de las suites. `real-final-english/report.json`,
`real-final-spanish/report.json` y `review-final-summary.json` registran las
compilaciones, paginación, conservación del contenido y medidas.
`final-source-audit.json` y `055-final-source-audit.log` registran las comprobaciones
finales de diff, JavaScript y paridad. Los archivos de esta tarea se ajustaron a
las convenciones de finales de línea registradas en Git sin cambiar el contenido
lógico del código. Las transcripciones del defecto de finales de línea, antes y
después de corregirlo, están junto a ellos.

Los cambios corresponden únicamente al código fuente. No se compiló ningún
ejecutable ni paquete de distribución, no se instaló ni reinició la aplicación,
y no se hicieron commits, pushes, etiquetas ni cambios de versión. Las fuentes
instaladas y los PDF originales permanecen intactos. Verificar el código fuente
no acredita un ejecutable recompilado o instalado.

## Entrega final pulida

El informe corregido, cuyo contenido está en inglés, se entrega como
[PDF de 14 páginas](../../../Tlamatini/output/pdf/latexer-execution-blueprint-spacing-fixed.pdf)
y [fuente LaTeX editable](../../../Tlamatini/output/pdf/latexer-execution-blueprint-spacing-fixed.tex).
Ambos archivos están en la carpeta de salida del repositorio inglés. Se derivan
del caso de regresión continuo, con ajustes únicamente de presentación: los pies
permanecen junto a sus diagramas; las etiquetas y los conectores de los diagramas
6, 7, 8 y 10 tienen posiciones y rutas más claras; los encabezados quedan alineados
a la izquierda. Se conservan todas las palabras originales, pero la fuente pulida
**no es idéntica byte por byte
al cuerpo original**.

La primera compilación desde cero convergió en **tres pasadas**. Una compilación
incremental posterior, limitada a cambios de diagramas, convergió en **una pasada**,
con una tabla de contenido estable y verificada de forma independiente. Estas
compilaciones terminaron **sin errores ni advertencias**.
La verificación encontró **12 capítulos y 12 diagramas**, entradas de la tabla
de contenido coincidentes con los folios reales y texto dentro de los límites de
página. Sus **14 páginas** corresponden a la entrega final pulida. El **caso continuo
de 13 páginas** descrito antes es otro archivo de prueba, que conservó literalmente
el cuerpo original. Los dos conteos identifican archivos distintos, comprobados
de forma independiente.
