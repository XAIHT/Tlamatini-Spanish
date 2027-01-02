# Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1
"""Canvas, Interactor and configuration chapters shared by the PDF and deck."""


def editor_sections(section):
    return [
        *canvas_document_sections(section),
        section("torrent_workspace", "TORRENTER", "Del magnet a los archivos verificados",
                "El chat, el panel agéntico y XT comparten la cola de Jobs de cada cuenta.",
                body=["Inspecciona los metadatos y selecciona los archivos por ID. El recibo permite volver al trabajo. En un flujo, activa la espera de descarga si los nodos siguientes necesitan los archivos.",
                      "Un quinto magnet puede esperar un espacio de metadatos. Conserva el ID de inspección. El manifiesto verificado identifica la copia en Descargas o en la carpeta alternativa de la edición."], deck_points=[
                    ('Inspeccionar', 'Conserva el ID de inspección mientras espera.'),
                    ('Elegir', 'Selecciona los archivos por sus IDs.'),
                    ('Consultar', 'Reconecta con el ID del trabajo de Jobs.'),
                    ('Verificar', 'Lee la ruta de entrega y el SHA-256 del manifiesto.'),
                ]),
        section("torrent_erasure", "TORRENTER", "Revisa los archivos antes de borrarlos",
                "Tlachihuani 1.15.1 muestra por separado en XT las copias de trabajo y las entregadas.",
                body=[
                    "Remove record conserva todos los archivos. Para borrarlos, detén una descarga y espera a que termine la entrega. Elige Erase files… y deja abierta la ventana de descargas.",
                    "Antes de que pasen dos minutos, abre Review erasure en XT. Revisa el ID de la descarga, las rutas completas y los tamaños en bytes. Elige Authorize erasure solo si quieres borrar toda la lista.",
                    "Torrenter comprueba la carpeta registrada, incluso si usó content_generated. Conserva los archivos previos y las copias entregadas que no puede demostrar que creó. Si cambió el destino o un archivo, se detiene antes de borrar.",
                    "Si se interrumpe el borrado, algunos archivos podrían haberse eliminado. Comprueba el resultado y actualiza la lista antes de volver a intentarlo.",
                ], deck_points=[
                    ('Conservar', 'Remove record quita la descarga de la lista y conserva los archivos.'),
                    ('Solicitar', 'Detén una descarga, espera a que termine la entrega y elige Erase files…'),
                    ('Revisar en XT', 'En dos minutos, comprueba el ID, las rutas completas y los tamaños en bytes.'),
                    ('Autorizar', 'Authorize erasure abarca toda la lista. Comprueba el resultado.'),
                ]),
        section("interaction_settings", "CONFIGURACIÓN · v1.91.0", "Elige cómo escribe y cómo enseña",
                "Config → Live Editor & Terminater abre un diálogo compartido en el chat y en los paneles de control.",
                body=[
                    "Live Editor controla de 40 a 250 WPM, una pausa de 0 a 3 segundos después de cada segmento, el detalle de la enseñanza, "
                    "las sugerencias de campos, texto fantasma contra opciones, y seguir el cursor que escribe. Desplazarte a "
                    "mano suspende el seguimiento en ese segmento. La fuente, los números de línea y el ajuste de líneas afectan "
                    "al editor real. El detalle de la enseñanza le da instrucciones al modelo; la redacción exacta todavía varía.",
                    "Los presets Estándar y Aprendizaje guiado llenan un borrador. Vista previa escribe y dice una muestra inofensiva "
                    "sin editar archivos ni ejecutar comandos. Guardar aplica el comportamiento a la siguiente acción. "
                    "Cancelar, Escape y Cerrar descartan el borrador. Detener, silenciar y el acceso al editor de la pestaña actual son inmediatos.",
                ], points=[
                    ("Ritmo", "Velocidades separadas o un ajuste ligado de 40 a 250 WPM; sin escribir de golpe."),
                    ("Enseñanza", "Guía breve, equilibrada o detallada, con sugerencias locales opcionales."),
                    ("Apariencia", "La presentación del editor y de la terminal se guarda por cuenta/browser."),
                    ("Cuenta", "El comportamiento persiste en el servidor; los guardados simultáneos detectan conflictos de revisión."),
                ]),
        section("terminal_settings", "CONFIGURACIÓN DE TERMINATER", "Un comando sigue los controles de quien aprende",
                "Un solo TerminalHub resuelve las preferencias de la cuenta en el chat, el ACP, el Prompt Flow y las acciones del browser.",
                body=[
                    "Elige de 20 a 250 WPM, un shell predeterminado disponible, el asesor para terminales nuevas, una ventana de espera "
                    "del comando, un umbral sin output y una espera para entregar el teclado al usuario. Los valores predeterminados de shell y asesor afectan "
                    "a las terminales nuevas. Agotar una espera no mata el proceso. Los cambios de distribución, fuente y cursor "
                    "se aplican a las vistas existentes; los prompts redimensionados conservan una lectura honesta basada en la pantalla.",
                    "Yo siempre presiono Enter impide el envío automático, incluidos alias, texto codificado y "
                    "caracteres de control; el teclado del usuario sigue funcionando. Los flows nuevos pueden usar los valores predeterminados de la cuenta. "
                    "Los archivos de flow más viejos conservan sus valores explícitos. El Enter manual y la narración siguen siendo elecciones de la cuenta, "
                    "y el chat tecleado respeta un shell que la tarea pidió explícitamente.",
                ], points=[
                    ("Escribir", "Una tecla a la vez, de 20 a 250 WPM; sin pegar ni escribir de golpe."),
                    ("Enviar", "Ejecución controlada por la tarea o Enter sólo del usuario, que el hub hace cumplir."),
                    ("Esperar", "Las ventanas de comando, sin output y de entrega del teclado tienen significados distintos."),
                    ("Heredar", "use_my_defaults aplica las preferencias de la cuenta sin reescribir flows más viejos."),
                ]),
        section("interaction_voice", "VOZ PARA COMANDOS Y LECCIONES", "Escucha el paso antes de la primera tecla",
                "La narración usa la voz existente del browser y una cola de voz compartida y cancelable.",
                body=[
                    "Activa la narración por separado para los comandos de Terminater y para los segmentos de Live Editor. Elige "
                    "una explicación, el comando/código literal o ambos, dichos antes, durante o después de escribir. Cuando "
                    "está activado esperar antes de escribir, se necesita un recibo real de que la voz terminó o un salto "
                    "explícito. Una voz no disponible ofrece Continuar sin voz o Detener.",
                    "Una sola pestaña enfocada de la cuenta dice cada evento de la terminal. Los recibos pertenecen a esa "
                    "conexión exacta; desconectar, Detener y el plazo acotado pueden cancelar antes de cualquier tecla. Una reconexión "
                    "nunca repite un comando. El texto marcado como secreto y los valores que entrega el usuario se excluyen. Los avisos "
                    "de resultado describen el status de la acción del comando sin leer en voz alta el output de la terminal.",
                ], points=[
                    ("Voz compartida", "Reutiliza la elección de voz, la velocidad, el volumen y el tono de Config → Voz."),
                    ("Prioridad", "El silencio global y la escucha del micrófono tienen prioridad sobre la narración."),
                    ("Momento", "Antes/durante/después; opcionalmente, terminar antes de escribir."),
                    ("Control", "Escape detiene la voz; Ctrl+Shift+M activa o desactiva el silencio global."),
                ]),
        section("canvas_edit", "EDITOR DEL CANVAS · v1.97.0", "Edita el documento del que estás hablando",
                "Un editor CodeMirror 6 local mantiene editables el texto, el código, el JSON y el Source de Markdown en el canvas del chat.",
                body=[
                    "Abre o suelta un archivo, haz un cambio y usa la barra del nombre del archivo: Guardar, Guardar como, Deshacer, Rehacer, "
                    "Buscar/reemplazar y Ajustar líneas. Copiar y Usar como contexto toman el source editado. Ctrl/Cmd+S guarda; "
                    "Ctrl/Cmd+Shift+S elige un destino. Tab normalmente navega; Ctrl+[ y Ctrl+] cambian la sangría.",
                    "La Vista previa de Markdown se sanitiza con el renderizador existente de Marked/DOMPurify. Source y Vista previa "
                    "comparten un buffer y un historial de deshacer. HTML y SVG se quedan como texto, nunca como una página web activa. Los PDFs "
                    "siguen siendo visores de sólo lectura y exportan sus bytes originales; los flows y las imágenes conservan sus propios caminos.",
                    "Abrir y soltar archivos agrega documentos sin reemplazar los demás. La marca de cambios sin guardar "
                    "sobrevive a errores y cancelaciones; cerrar o actualizar documentos editados pide confirmación. "
                    "El texto sin guardar vive en memoria, así que guarda antes de cerrar. El tamaño automático "
                    "reserva 320 píxeles de CSS para el canvas y acomoda los controles; las divisiones manuales siguen siendo elección del usuario.",
                ], points=[
                    ("Documentos independientes", "Cada pestaña conserva su texto, historial, revisión y destino de guardado."),
                    ("Markdown", "El source editable y la vista previa sanitizada conservan el historial de deshacer."),
                    ("Controles", "Guardar, Guardar como, Deshacer/Rehacer, Buscar/reemplazar y Ajustar líneas."),
                    ("Distribución", "Un ancho reservado para el canvas y un editor que llena su altura disponible."),
                ]),
        section("canvas_save", "GUARDADO NATIVO", "Guarda en la carpeta del proyecto que elijas",
                "El selector nativo local de Windows hace que Descargas sea opcional.",
                body=[
                    "Guardar usa un handle de escritura que concede el browser o un destino nativo ya autorizado. "
                    "Sin uno, pregunta. Guardar como y el Guardar de la barra de navegación abren un diálogo nativo Guardar como de Windows en "
                    "una conexión local; los Guardar siguientes de la barra de herramientas escriben ahí y Actualizar lo lee. Las exportaciones de PDF "
                    "siguen siendo copias. Los browsers remotos necesitan su propio selector soportado de File System Access.",
                    "Una revisión completa de la revisión rechaza los cambios externos. Las escrituras se preparan en el volumen de destino, "
                    "se vacían y se vuelven a revisar antes de reemplazar. ReplaceFileW conserva la seguridad existente de Windows, los streams "
                    "con nombre y la hora de creación; una falla parcial conserva un original recuperable. El camino protegido "
                    "de backup/restauración de la base de datos no cambia.",
                    "Los archivos sin editar conservan los bytes exactos. Los archivos editados conservan la codificación/BOM y los saltos de línea existentes; "
                    "las líneas nuevas usan el primer terminador original. UTF-8 y UTF-16 marcado con BOM se decodifican estrictamente. "
                    "Los datos mal formados/binarios se rechazan. La edición de texto y el guardado nativo se limitan a 64 MiB.",
                ], points=[
                    ("Elegir", "Guardar como nativo en cualquier carpeta local con permiso de escritura."),
                    ("Autorizar", "Capacidad ligada a la cuenta/sesión; 12 horas de inactividad, se pierde al reiniciar."),
                    ("Comparar", "Los cambios externos en el disco rechazan la sobrescritura; Guardar como conserva una copia aparte."),
                    ("Conservar", "Codificación, BOM, saltos de línea y metadatos existentes de Windows."),
                ]),
        section("interactor_tutor", "INTERACTOR · v1.90.0", "Enseña dentro del documento vivo sin guardar",
                "Interactor es un módulo y un tool integrado, no un agent de workflow ni una terminal.",
                body=[
                    "Activa Multi-Turn, Interactor en Configurar MCPs/Tools y el Live editor sobre el canvas. "
                    "Pide: Ayúdame a crear un Dockerfile para una aplicación de servlets de Java usando tu editor de texto; "
                    "enséñame un paso a la vez. Los alias del editor en inglés/español se enseñan en prompt.pmt.",
                    "Primero lee el buffer actual exacto, la selección, el ID del documento y la revisión. Si no se pide un "
                    "path, new crea un archivo vacío en Temp/interactor/<account>/<random>/ con el nombre de archivo "
                    "pedido. Los archivos existentes nunca se sobrescriben. Tlamatini escribe un segmento corto conocido, y luego "
                    "guide le entrega el siguiente campo a quien aprende e impide más cambios en ese turno.",
                    "Continuar y Otra pista envían solicitudes normales de tutoría al chat. Explicar selección usa "
                    "una solicitud separada de sólo lectura: captura los intervalos sin guardar sin depender de "
                    "las casillas ni del Editor en vivo, y conserva el borrador. Escribir no guarda ni ejecuta "
                    "código. Usar como contexto conserva su instantánea separada de las lecturas de Interactor.",
                ], points=[
                    ("Leer", "Texto y selección exactos sin guardar, nunca un sustituto viejo del disco."),
                    ("Escribir", "Un pequeño segmento visible de enseñanza; una edición que se puede deshacer."),
                    ("Entregar", "Explica el siguiente campo de quien aprende, y luego detiene los cambios del tool."),
                    ("Revisar", "Continuar empieza una lectura fresca en un nuevo turno del chat."),
                ]),
        section("interactor_latency", "COMPLETADO DEL TUTOR", "Ayuda inmediata mientras quien aprende escribe",
                "El modelo planea el siguiente campo una vez; la coincidencia local evita una solicitud al modelo en cada tecla.",
                body=[
                    "El texto fantasma aparece sólo con un prefijo que coincide entre opciones acotadas preparadas para el campo "
                    "actual. Tab acepta, Ctrl+Derecha acepta una palabra y Escape descarta. Las sugerencias son opcionales; "
                    "quien aprende puede escribir un valor alternativo. Es apoyo de enseñanza con contexto, no una afirmación "
                    "de autocompletado predictivo sin límites ni de la latencia de benchmarks de proveedores.",
                    "El input del usuario, la selección, Detener, Escape, la cancelación del chat y la desconexión interrumpen la escritura de la IA. "
                    "El prefijo escrito sigue siendo editable. Una pestaña del navegador oculta o tapada temporalmente pausa la misma acción "
                    "hasta dos minutos extra y continúa exactamente en el siguiente carácter cuando es visible. Agotar el tiempo "
                    "nunca repite una edición parcial. Cambiar Markdown a Vista previa u ocultar el canvas regresa el control.",
                    "La enseñanza en vivo acepta a lo más 262,144 unidades UTF-16 y revisa el documento/la revisión antes de "
                    "los cambios. Un presupuesto configurado más pequeño de resultado del tool/contexto puede rechazar el recibo. El contenido "
                    "demasiado grande se rechaza explícitamente, nunca se recorta para dar un contexto engañoso.",
                ], points=[
                    ("Coincidencia local", "Opciones de campo preparadas; sin llamada al modelo por tecla."),
                    ("Opcional", "Acepta una sugerencia, toma una palabra, descártala o escribe tu propio valor."),
                    ("Prioridad del usuario", "Las interrupciones conservan el prefijo escrito e invalidan el trabajo viejo."),
                    ("Latencia honesta", "Las preguntas nuevas todavía esperan el procesamiento del chat/modelo."),
                ]),
    ]


def canvas_document_sections(section):
    return [
        section("canvas_documents", "CANVAS MULTIDOCUMENTO · v1.97.0", "Mantén toda la tarea junto a la conversación",
                "Abre hasta 32 documentos en un Canvas; cambiar de pestaña no cambia el contexto del chat.",
                body=[
                    "Abrir, soltar archivos y cargar texto generado agrega pestañas. Cada documento conserva "
                    "su texto, historial de deshacer/rehacer, selección, desplazamiento, codificación, revisión "
                    "y destino autorizado. Dos archivos con el mismo nombre siguen siendo documentos distintos. "
                    "Guardar afecta al archivo activo; las demás pestañas modificadas conservan su asterisco.",
                    "Markdown conserva su vista de código fuente o vista previa. Cada PDF mantiene su visor, "
                    "página, zoom, rotación y desplazamiento. Los PDF son de sólo lectura y Guardar como exporta "
                    "los bytes originales. Abrir un documento no lo guarda ni lo incluye en la conversación.",
                    "Una respuesta de guardado tardía no puede borrar la marca de ediciones posteriores. Un "
                    "guardado pendiente bloquea el cambio de documento; un error o cancelación conserva los "
                    "cambios. El texto generado empieza sin guardar. Las pestañas viven en memoria: no son "
                    "recuperación ante fallos ni restauración de sesiones del navegador.",
                ], points=[
                    ("32 pestañas", "Texto, código y PDF juntos, sin reemplazar los documentos abiertos."),
                    ("Por documento", "Historial, selección, vista y destino de guardado independientes."),
                    ("Guardar", "Escribe el archivo activo; conserva las marcas de los demás."),
                    ("PDF", "Retiene la vista y exporta los bytes originales sin cambios."),
                ]),
        section("canvas_context_set", "CONTEXTO EXPLÍCITO", "Elige las fuentes que guían la respuesta",
                "Usar como contexto selecciona una instantánea confirmada, independiente del documento activo.",
                body=[
                    "Abre A, B y C. Selecciona Usar como contexto en A y después en B: el conjunto contiene "
                    "A y B; abrir o activar C no lo agrega. Las insignias de las pestañas y la franja de "
                    "contexto identifican las fuentes seleccionadas. Cerrar una pestaña del editor conserva "
                    "su instantánea seleccionada hasta que la retires explícitamente.",
                    "Editar una fuente, renombrar texto mediante Guardar como o actualizar un PDF marca la instantánea "
                    "como anterior. Actualizar contexto la reemplaza explícitamente. Puedes retirar una fuente "
                    "sin descartar las demás. La preparación de PDF pregunta por las imágenes, desactivadas "
                    "de forma predeterminada, y usa un token ligado a la cuenta; leer un PDF no prepara contexto.",
                    "El servidor acepta hasta 32 instantáneas de forma atómica, con un presupuesto compartido "
                    "de 32 MiB en UTF-8 que incluye las etiquetas. Un rechazo conserva el último conjunto "
                    "confirmado. Una desconexión elimina "
                    "las marcas de confirmación e indica incertidumbre, pero conserva los documentos; una "
                    "respuesta tardía no confirma otra selección. Revisa el contexto restaurado antes de usarlo.",
                ], points=[
                    ("Elegir", "Sólo las selecciones explícitas entran al paquete de contexto."),
                    ("Reconocer", "Las insignias y la franja muestran las fuentes confirmadas."),
                    ("Actualizar", "La instantánea anterior permanece hasta confirmar su actualización."),
                    ("Retirar", "Quitar una fuente y cerrar su editor son acciones diferentes."),
                ]),
        section("canvas_context_example", "TRES DOCUMENTOS, DOS FUENTES", "Abrir no equivale a seleccionar contexto",
                "Mantén notes.md, main.py y manual.pdf abiertos; sólo notes.md y manual.pdf guían este chat.",
                body=[
                    "Pulsa Usar como contexto en notes.md; después prepara manual.pdf sin procesar imágenes "
                    "y confirma. Espera la respuesta del servidor para considerar activo el nuevo conjunto. "
                    "Cambiar a main.py permite editarlo sin agregarlo al contexto seleccionado.",
                    "Editar notes.md marca su instantánea como anterior. La versión confirmada sigue vigente "
                    "hasta que Actualizar contexto termina correctamente; retirar manual.pdf sólo quita esa fuente.",
                ], visual="steps", visual_data={"steps": [
                    ("Abre tres", "notes.md + main.py + manual.pdf conservan pestañas y vistas independientes."),
                    ("Elige dos", "notes.md + manual.pdf entran al conjunto de contexto después de la confirmación."),
                    ("Edita", "main.py sigue abierto sin seleccionar. Editar notes.md marca su contexto como anterior."),
                    ("Actualiza", "Actualiza notes.md para reemplazar su instantánea, o retira manual.pdf sin quitar notes.md."),
                ]}, deck="visual"),
        section("canvas_navigation", "NAVEGACIÓN Y CAMBIOS SIN GUARDAR", "Cambia de documento sin perder el aviso de salida",
                "Los atajos del Canvas actúan dentro de él; el navegador mantiene el control de sus propios atajos.",
                body=[
                    "Pulsa una pestaña, o usa Alt+RePág y Alt+AvPág con el foco dentro del Canvas, incluido "
                    "su visor PDF activo. Ctrl+Tab y Ctrl+Mayús+Tab funcionan sólo si el navegador entrega "
                    "esas teclas a la página. Chrome en Windows reserva Ctrl+Tab físico para sus pestañas: "
                    "en ese caso usa el atajo con Alt.",
                    "Un asterisco identifica cada documento sin guardar, incluso los inactivos. Cerrar una "
                    "pestaña modificada pide confirmación. Salir o recargar solicita el aviso estándar del "
                    "navegador si cualquier pestaña tiene cambios o hay un guardado pendiente. El navegador "
                    "decide si muestra el aviso y el usuario todavía puede salir o forzar el cierre.",
                    "Guarda cada archivo editado en almacenamiento persistente antes de salir. Una página "
                    "no puede garantizar recuperación tras un fallo, un cierre forzado o un aviso descartado. "
                    "Las teclas fuera del Canvas y los mensajes de visores PDF ocultos no cambian sus documentos.",
                ], points=[
                    ("Navegar", "Pulsa pestañas o usa Alt+RePág / Alt+AvPág dentro del Canvas."),
                    ("Límite del navegador", "No es posible quitarle a Chrome su Ctrl+Tab de navegación."),
                    ("Asterisco", "Cada pestaña sin guardar lo muestra, aunque esté en segundo plano."),
                    ("Salir con cuidado", "Guarda los archivos; el navegador controla el aviso final de salida."),
                ]),
        section("interactor_documents", "EDITOR EN VIVO ENTRE DOCUMENTOS", "Enseña en un archivo y continúa en otro",
                "Interactor separa la conexión de la cuenta de la identidad de cada documento del Canvas.",
                body=[
                    "documents enumera identificadores, nombres, revisiones, tipo y estado activo/modificado/"
                    "contexto; no expone contenido, rutas del equipo ni permisos de escritura. read obtiene "
                    "el documento activo y su revisión. activate recibe un target_document_id exacto y "
                    "devuelve una instantánea verificada del destino antes de que type pueda editarlo.",
                    "Cambiar conserva los cambios del origen. Interactor puede abrir o crear texto mientras "
                    "un PDF está activo; el PDF y las demás pestañas permanecen abiertos. La activación "
                    "solicitada por la herramienta continúa la lección. Un cambio manual devuelve el control "
                    "al usuario e interrumpe la escritura; una orden antigua no cruza documentos ni revisiones.",
                    "Explicar selección lee los intervalos exactos sin guardar del documento activo, "
                    "independientemente de las instantáneas elegidas para el chat. El permiso del Editor en "
                    "vivo, Detener, cancelar, Ask Execs y la autorización nativa conservan sus responsabilidades.",
                ], points=[
                    ("Descubrir", "documents enumera metadatos; read captura la revisión activa."),
                    ("Activar", "Elige el ID exacto y verifica el documento de destino."),
                    ("Continuar", "Escribe en ese destino y conserva los demás documentos."),
                    ("Tomar el control", "Un cambio manual interrumpe la escritura y conserva lo escrito."),
                ]),
    ]


def bridge_section(section):
    return section("interactor_architecture", "PUENTE DEL EDITOR EN VIVO", "Una conexión, identidades de documento distintas",
                   "La conexión autenticada del navegador transporta el ID y la revisión exactos de cada acción.",
                   points=[
                       ("Navegador", "Las pestañas retienen editores y visores PDF independientes; el documento activo produce el recibo."),
                       ("Transporte", "ws/interactor/ autentica la sesión y el Origin/Host exactos; el servidor asigna la identidad de la pestaña."),
                       ("Herramienta", "ContextVar lleva conexión/cuenta/sesión; documents/read/activate eligen documentos exactos."),
                       ("Hub", "Colas acotadas, IDs de comandos, plazos, revisiones de la revisión y verificación del buffer completo."),
                       ("Persistencia", "Ask Execs controla new/save; el acceso al host por loopback usa las protecciones existentes de paths y de capacidades de archivo."),
                       ("Transporte al release", "Migración 0218, tool_gate_table, reglas del prompt, módulos congelados e inventarios sin conexión de source/estáticos."),
                   ], deck="list")


def wizard_section(section):
    return section("wizard_intent", "ASISTENTE DE CUENTAS", "Crear la cuenta en esta instancia",
                   "La tarjeta conocida usa un controlador nativo de consola, sin generar comandos con un modelo.",
                   body=[
                       "El controlador lanza createuserconsole, una subclase acotada de createsuperuser de Django, "
                       "con el entorno y la base de datos actuales y shell=False. Conserva la validación normal "
                       "de cuentas, nombres duplicados y contraseñas. Las tarjetas personalizadas se conservan.",
                       "El chat cede el turno mientras se introducen usuario, correo opcional y contraseña en "
                       "la consola propia. Las contraseñas no pasan por el chat ni por argumentos de comandos. "
                       "Se mantienen autenticación, Preguntar ejecuciones, cancelación e identidad del proceso.",
                       "HECHO/DONE verifica una nueva cuenta administrativa persistida antes de informar éxito. "
                       "Las consultas de usuario y estado pertenecen sólo a esa conversación; la finalización "
                       "retira su estado. El campo de correo o la respuesta de finalización no autorizan notificaciones.",
                       "El 9 de noviembre, las cohortes visibles finales crearon y autenticaron diez cuentas "
                       "en inglés y diez en español, con las 260 comprobaciones correctas. Son pruebas del "
                       "código fuente, separadas de la aceptación de paquetes instalados.",
                   ], points=[
                       ("Lanzar", "Tarjeta conocida, entorno y base de datos actuales; sin comandos del modelo."),
                       ("Introducir", "Usuario, correo opcional y contraseña en la consola propia."),
                       ("Confirmar", "Verificar la cuenta administrativa nueva después de HECHO/DONE."),
                       ("Autorizar", "Conservar confirmación y cancelación; notificar requiere otra petición."),
                   ])


def release_sections(section, facts):
    return [
        section("release253", f"PUBLICADO · v{facts['version']}", "Tlamatini conoce Tlachihuani 1.15.1",
                "Las guías de XT, HandGI y Flow Pills viajan dentro de Tlamatini.",
                body=[
                    "Pregunta cómo borrar una descarga, conectar tus cuentas de xaiht.org o actualizar Tlachihuani. "
                    "Tlachihuani-Controller responde con los pasos actuales y los nombres reales de los botones, en "
                    "el chat, en Compact mode y en tus flujos.",
                    "Tlachihuani se instala aparte. Actualízalo a la 1.15.1 para revisar los archivos en XT antes "
                    "de borrarlos. Al actualizar Tlamatini desde la 2.5.2 no cambian los agentes, las herramientas, "
                    "los ajustes ni las migraciones.",
                ], deck_points=[
                    ("Borrar una descarga", "Revisa antes cada ruta y tamaño en XT."),
                    ("Cuentas", "XT mantiene hasta ocho conectadas."),
                    ("Actualizar", "Comprueba el ZIP, quita la versión anterior e instala la nueva."),
                    ("Cámara", "Pausa el control con la mano o apaga la cámara."),
                ]),
        section("release252", f"PUBLICADO · v{facts['version']}", "Un trabajo en marcha nunca se corta",
                "Una copia, una compilación o una descarga puede durar horas o días.",
                body=[
                    "Tlamatini detiene un programa solo cuando se cumplen dos cosas: pasó su límite, y durante tres "
                    "minutos el programa y todo lo que inició no escribieron nada, no usaron el procesador ni movieron "
                    "datos. El trabajo en otra máquina, como SSH, Docker o kubectl, tiene 24 horas de silencio.",
                    "Un límite que dices en el chat o pones en el agente es exacto. Un programa sin fin, como ping -t, "
                    "se detiene solo con Cancelar o Detener. Cuando se detiene un programa, también se detiene todo "
                    "lo que inició, y se conserva el texto escrito antes.",
                ], deck_points=[
                    ("Sigue trabajando", "Continúa, incluso durante días."),
                    ("Bloqueado de verdad", "Se detiene tras 3 minutos en silencio."),
                    ("Tu propio límite", "Exacto cuando lo dices."),
                    ("Sin fin", "Usa Cancelar o Detener."),
                ]),
        section("waitline", f"PUBLICADO · v{facts['version']}", "Muestra a quién está esperando",
                "Una espera larga ya no parece un bloqueo.",
                body=[
                    "Un agente puede necesitar muchos minutos. Mientras Tlamatini lo espera, una línea al final del "
                    "chat dice cada 30 segundos, más o menos, qué agente está trabajando y cuánto lleva. Cuando el "
                    "registro del agente dice por dónde va, la línea también lo muestra, por ejemplo imagen 1 de 2. "
                    "Tras un minuto en silencio, la línea lo dice.",
                    "La línea no es un mensaje. Nunca se guarda, el modelo no la lee y desaparece cuando termina la "
                    "espera. El mismo texto está en tlamatini.log, donde cada línea sobre el tamaño de una petición "
                    "lleva ahora la etiqueta de su propio mensaje.",
                ], deck_points=[
                    ("Quién trabaja", "El nombre del agente y el tiempo que lleva."),
                    ("Por dónde va", "Por ejemplo, imagen 1 de 2."),
                    ("Si está en silencio", "La línea lo dice tras un minuto."),
                    ("Solo una línea", "No se guarda y se va al terminar."),
                ]),
        section("release251", f"PUBLICADO · v{facts['version']}", "Cuando se acaba el tiempo, el programa se detiene",
                "Un límite para cada tipo de trabajo, y de verdad termina el programa.",
                body=[
                    "Cuando el programa de un agente llega a su límite y ya no trabaja, Tlamatini detiene ese programa "
                    "y todo lo que inició, también en su propia ventana. Lo hace en unos dos segundos, conserva el "
                    "texto escrito hasta entonces y dice cuál era el límite. Tres entradas generales en config.json "
                    "sirven a todos los agentes.",
                    "El trabajo largo está a salvo. Un script que imprime una línea de vez en cuando cuenta como "
                    "activo, y un paso silencioso dentro de él no se cierra. Una pregunta en el chat no cierra un "
                    "flujo en marcha ni el script de otro chat. En un flujo, Deshacer justo después de Eliminar "
                    "devuelve el agente con sus ajustes.",
                ], deck_points=[
                    ("De verdad se detiene", "El programa y todo lo que inició."),
                    ("Tres límites", "24 horas, 5 minutos o 30 minutos."),
                    ("Una ejecución", "Di otro límite en el chat."),
                    ("Scripts largos", "Una línea impresa muestra que trabaja."),
                ]),
        section("release250", f"PUBLICADO · v{facts['version']}", "Tlachihuani-Controller conoce y maneja Tlachihuani",
                "Pregúntale a Tlamatini por tu teléfono, tus señas o tus píldoras de flujo.",
                body=[
                    "Responde con las guías de Tlachihuani y con los nombres reales de los botones, una instrucción a "
                    "la vez. También hace los pasos que un programa puede hacer: revisa la conexión del teléfono, "
                    "guarda un gesto, escribe una píldora de flujo o abre la ventana correcta.",
                    "Un gesto nuevo se guarda apagado. Nunca lee ni escribe una llave de computadora, y lo que no se "
                    "puede deshacer se aprueba en la ventana de Tlachihuani. Con Ask Execs apagado no pide permiso en "
                    "el chat.",
                ], deck_points=[
                    ("Tu teléfono", "Dice qué falta y qué presionar."),
                    ("Tus manos", "Crea y prueba señas y gestos."),
                    ("Tus flujos", "Escribe y corre píldoras de flujo."),
                    ("Con Parametrizer", "Recibe y entrega resultados."),
                ]),
        section("release241", f"PUBLICADO · v{facts['version']}", "Maneja su propia página en todos los modos",
                "Habla o escribe, con todas las casillas desactivadas: Tlamatini puede manejar su propia página.",
                body=[
                    "En el modo de voz con Multi-Turn desactivado, ahora tiene Tlamatini-Controller. Di lo que "
                    "quieres en la página, y ella lo hace y te dice el resultado. En el chat escrito también "
                    "entiende órdenes cortas como \"Marca otra vez ESPHomer\".",
                    "Si dice que no puede, o que algo está hecho antes de que lo esté, Tlamatini lo nota y la hace "
                    "usar el controlador. Para archivos, comandos y otros agentes ofrece activar Multi-Turn.",
                ], deck_points=[
                    ("Por voz", "Maneja su página mientras le hablas."),
                    ("Sin casillas", "Funciona con todas desactivadas."),
                    ("Veraz", "Corrige lo que todavía no es cierto."),
                    ("Oye mejor", "El Ear conoce los nombres de la página."),
                ]),
        section("release240", f"PUBLICADO · v{facts['version']}", "Tlamatini-Controller maneja la página del chat",
                "Pídeselo a Tlamatini con tus palabras, y ella maneja su propia página por ti.",
                body=[
                    "Pídele que marque una casilla, abra un menú, lea tu Uso o elija un modelo. Tlamatini-Controller "
                    "hace clic en el control real y luego lee la página. Un paso cuenta como hecho solo cuando la "
                    "página lo muestra.",
                    "Funciona con Multi-Turn activado o desactivado, en Compact mode y en tus flujos de agentes. Solo "
                    "corre dentro de Tlamatini, un paso a la vez. Nunca responde a un permiso de Ask Execs y nunca "
                    "lee ni escribe una contraseña.",
                ], deck_points=[
                    ("Con tus palabras", "Casillas, menús, modelos y Uso."),
                    ("Comprobado", "Un paso cuenta cuando la página lo muestra."),
                    ("Siempre ahí", "Con o sin Multi-Turn, y en Compact mode."),
                    ("En tus flujos", "Agrégalo como cualquier otro agente."),
                ]),
        section("release232", f"PUBLICADO · v{facts['version']}", "Espera hasta que el agente termina",
                "Un agente que usa un modelo en tu propio equipo puede necesitar muchos minutos. Ahora ella le da ese tiempo.",
                body=[
                    "La espera de un agente ya no tiene un límite fijo. Termina cuando el agente termina. También termina "
                    "tras tres minutos sin ninguna señal de vida, y entonces Tlamatini te avisa de que el agente parece "
                    "atascado. Lento no es atascado: mientras Ollama trabaja para él, cuenta como vivo.",
                    "Una fila verde en Exec Report ahora significa que el trabajo se hizo. Un agente que no hizo nada, o "
                    "que solo registró un error, recibe una fila roja. Si no ha terminado, dice RUNNING o STOPPED.",
                ], deck_points=[
                    ("Agentes lentos", "Espera hasta que terminan."),
                    ("Agentes atascados", "Tres minutos de silencio terminan la espera."),
                    ("Tu límite", "Cámbialo en config.json; 0 lo desactiva."),
                    ("Exec Report", "Verde solo cuando el trabajo se hizo."),
                ]),
        section("release210", f"PUBLICADO · v{facts['version']}", "¿Voz o texto?",
                "Haz la misma pregunta dos veces, primero con Mic y después por escrito.",
                body=[
                    "Pregunta «¿Cómo te envié este mensaje?» con Mic. Puedes corregir la transcripción "
                    "antes de enviarla. Tlamatini la recibe como voz. Borra el borrador y escribe la misma "
                    "pregunta para enviarla como texto.",
                    "Hablar (Ctrl+Alt+V) también pide una respuesta hablada. Cada corrección indica su origen. "
                    "El origen se excluye del historial y las búsquedas. El dictado de Windows (Win+H) llega como texto.",
                ], deck_points=[
                    ("Mic", "Corrige el dictado y envíalo como voz."),
                    ("Hablar", "Usa Ctrl+Alt+V para conversar por voz."),
                    ("Texto", "Borra el borrador y escribe otro mensaje."),
                    ("Historial", "Se guardan y buscan solo tus palabras."),
                ]),
        section("release200", f"PUBLICADO · v{facts['version']}", "Protege archivos y borradores",
                "Elige una de las tarjetas 132 a 137 para trabajar con archivos y firmas.",
                body=[
                    "KyberKeyGen genera pares distintos para cifrado y firma. KyberEncryptor y KyberDecryptor "
                    "trabajan con archivos. KyberSigner y KyberVerifSign permiten firmar y verificar. "
                    "KyberCertIssuer emite certificados privados.",
                    "Los flujos anteriores se abren con LegacyBufferKeys. Para búferes antiguos cambia las llamadas "
                    "directas a legacybufferkeys en MCP y a chat_agent_legacybufferkeys en el chat. "
                    "En Canvas, usa Guardar como para conservar un borrador si otra aplicación modificó el archivo.",
                ], deck_points=[
                    ("Cifrado", "Genera un par ML-KEM-1024 para proteger archivos."),
                    ("Firmas", "Usa otro par ML-DSA-87 para firmar y verificar."),
                    ("Migración", "Usa LegacyBufferKeys con búferes anteriores."),
                    ("Canvas", "Guarda una copia si el archivo cambió en disco."),
                ]),
        section("release11050_soundgate", f"PUBLICADO · v{facts['version']}", "El modo de voz espera a que termines",
                "Pasados 5 segundos de habla, solo el silencio de la compuerta de sonido termina el turno.",
                body=[
                    "Un turno hablado terminaba tras una pausa corta en cuanto sus últimas palabras parecían "
                    "terminadas: una petición de 34 segundos se envió tras una pausa de 0.9 s. Ahora, cuando ya "
                    "hablaste 5 segundos, el turno es una petición larga: una pausa para pensar, o unas palabras "
                    "que suenan terminadas, ya no lo terminan; solo el silencio de la compuerta de sonido de tu "
                    "ajuste (Rápido 2.5 s, Equilibrado 3.5 s, Paciente 5 s). Una pregunta corta sigue terminando "
                    "como antes.",
                    "Un turno puede durar tres minutos (antes 60 s); entonces se escribe lo dicho hasta ahí. Lo que "
                    "dices mientras ella trabaja se conserva hasta tres minutos (antes 30 s) y le llega como un solo "
                    "mensaje. El Ear, la página y el modelo conservan hasta 12,000 caracteres de un turno (antes se cortaban en "
                    "4,000, y en 400 mientras ella trabaja), y un turno de más de 30 s se transcribe con marcas de "
                    "tiempo, para que no se pierda ninguna palabra donde Whisper lo corta.",
                ], deck_points=[
                    ("Turnos largos", "Tras 5 s de habla, solo el silencio de la compuerta."),
                    ("Compuerta", "Rápido 2.5 s, Equilibrado 3.5 s, Paciente 5 s."),
                    ("Tres minutos", "Un turno y lo que dices mientras trabaja (antes 60 y 30 s)."),
                    ("Cada palabra", "12,000 caracteres; marcas de tiempo pasados 30 s."),
                ]),
        section("release11050_voiceturns", f"PUBLICADO · v{facts['version']}", "El modo de voz y su avatar se turnan",
                "Hablar calla al avatar al instante, y las dos voces dicen cada casilla con las mismas palabras.",
                body=[
                    "El modo de voz es dueño de las bocinas desde Hablar hasta que termina. Haz clic en Hablar "
                    "mientras el avatar habla y el avatar se calla al instante, para que escuches que empieza el "
                    "modo de voz; mientras está activo, ninguna otra página de Tlamatini habla, y pueden volver a "
                    "hablar cuando termina o se cierra su página.",
                    "Cuando marcas una casilla de la barra, el avatar (con el modo de voz apagado) y el modo de "
                    "voz dicen las mismas palabras sobre ella, cada uno con su propia voz, y desmarcar no dice "
                    "nada en ninguno de los dos. Verificado el 7 de diciembre de 2026 en cada edición: mismas "
                    "palabras 97/97, el avatar cede 53/53, avisos 55/55 y una voz 29/29 comprobaciones visibles.",
                ], deck_points=[
                    ("Hablar", "El avatar se calla al instante."),
                    ("Una voz", "Ninguna otra página habla encima."),
                    ("Mismas palabras", "Las dos voces dicen cada casilla igual."),
                    ("Evidencia", "97/97 y 53/53 visibles por edición."),
                ]),
        section("release11050_setupwindows", f"PUBLICADO · v{facts['version']}", "La instalación va justo donde dices",
                "La carpeta que escribes es la carpeta de instalación, y Abortar deshace todo.",
                body=[
                    "La carpeta que escribes o eliges es exactamente donde se instala Tlamatini: no se agrega ni "
                    "se adivina nada, una unidad sola o una ruta relativa se rechazan, y una vista previa en vivo "
                    "muestra a dónde irá y el espacio que necesita. El espacio libre y el límite de rutas largas "
                    "de Windows se revisan antes.",
                    "Mientras instala, Abortar instalación la detiene y el diario de recuperación deshace cada "
                    "cambio. Cada problema se explica con palabras claras, y --install-dir con --unattended "
                    "ejecuta Installer.exe y Uninstaller.exe desde un script con códigos de salida claros; el "
                    "desinstalador ejecuta su copia desde tu propia carpeta Temp.",
                ], deck_points=[
                    ("Carpeta exacta", "Nada se agrega ni se adivina."),
                    ("Abortar", "Detiene y deshace cada cambio."),
                    ("Palabras claras", "Cada problema se explica para personas."),
                    ("Scripts", "--install-dir y --unattended."),
                ]),
        section("release11030_steerbutton", f"PUBLICADO · v{facts['version']}", "Guíala desde el cuadro de mensaje",
                "Un botón Guiar junto a Cancelar envía lo que escribiste a su solicitud en curso, como Enter.",
                body=[
                    "Mientras corre una solicitud del chat, el cuadro de mensaje sigue abierto y un botón Guiar "
                    "(Steer en la edición en inglés) aparece junto a Cancelar. Solo se muestra mientras ella "
                    "trabaja y desaparece cuando termina o cuando se pierde la conexión. Está atenuado mientras "
                    "el cuadro está vacío, y entonces un clic solo muestra un aviso corto y no envía nada; se "
                    "ilumina en cuanto escribes.",
                    "Un clic hace exactamente lo mismo que Enter: con Multi-Turn activado ella lee tus palabras "
                    "en su siguiente paso, y sin Multi-Turn se ejecutan justo después de la respuesta en curso. "
                    "Un mensaje que es solo una palabra de alto la sigue deteniendo, y Cancelar conserva su "
                    "lugar, su texto y su confirmación. Verificado el 6 de diciembre de 2026: la suite visible "
                    "de steering pasó 26 de 26 comprobaciones en cada edición con el botón Guiar.",
                ], deck_points=[
                    ("Botón", "Guiar está junto a Cancelar mientras trabaja."),
                    ("Como Enter", "Multi-Turn lo lee en su siguiente paso."),
                    ("Vacío", "Atenuado; un clic solo muestra un aviso."),
                    ("Evidencia", "26/26 comprobaciones visibles por edición."),
                ]),
        section("release11020_voicecommands", f"PUBLICADO · v{facts['version']}", "Comandos de voz y escucha más rápida",
                "Detente, silencio y repítelo por voz, Multi-Turn y Ask Execs por voz, y la escucha en la GPU.",
                body=[
                    'En el modo de voz, un "detente", "silencio" o "repítelo" dicho como oración completa, en '
                    "español o en inglés, es un comando que nunca llega al chat. Con Multi-Turn activado, una "
                    "petición hablada recorre la cadena completa con sus herramientas, el usuario puede guiarla "
                    "por voz mientras trabaja y una pregunta de Ask Execs acepta un sí o un no hablado; después "
                    "de dos intentos poco claros, el diálogo espera al mouse. Config → Modo de voz elige el "
                    "preset, el idioma y la voz: automática, la voz del procesador, Orpheus o la voz del navegador.",
                    "En el primer Hablar con una tarjeta NVIDIA adecuada, ella ofrece una sola vez los archivos de "
                    "su propia voz (unos 2.1 GB, verificados con SHA-256, con reanudación); una computadora sin "
                    "ella habla con la voz del navegador. La versión 2 de esos archivos agrega cuBLAS 12, así que "
                    "el Ear escribe las palabras en la tarjeta gráfica: 78 ms en vez de 782 ms para una oración de "
                    "3 segundos en una RTX 4070. Marcar una casilla de la barra de herramientas en el modo de voz "
                    "hace que diga un aviso corto, y su propia voz y la voz del navegador nunca suenan juntas. "
                    "Verificado el 4 y el 5 de diciembre de 2026: 32 de 32 puntos de comandos hablados, 17 de 17 "
                    "de los archivos de su voz, 55 de 55 de los avisos y 29 de 29 de una sola voz en cada edición.",
                ], deck_points=[
                    ("Comandos", "Detente, silencio y repítelo nunca llegan al chat."),
                    ("Por voz", "Multi-Turn, steering y el sí o no de Ask Execs."),
                    ("Más rápido", "El Ear en la GPU: 78 ms en vez de 782 ms."),
                    ("Evidencia", "32/32, 17/17, 55/55 y 29/29 por edición."),
                ]),
        section("release11010_bargein", f"PUBLICADO · v{facts['version']}", "Hablarle encima en el modo de voz",
                "Mientras ella habla con su propia voz, hablarle encima la pausa y seguir hablando la detiene.",
                body=[
                    "Mientras ella responde con su propia voz, el Ear sigue escuchando. Una voz más fuerte que lo "
                    "que queda de su eco la pausa en aproximadamente un cuarto de segundo, y si las palabras "
                    'siguen, la interrumpen; un "ajá", "sí" o "claro" corto la deja continuar donde se '
                    "detuvo. Su propio eco, sus palabras recientes y los sonidos fantasma se descartan. Una "
                    "respuesta cortada se guarda como lo que se escuchó, más la marca de interrupción que "
                    "muestra el chat, que el modelo nunca lee. Smart Turn v3.2 puede terminar un turno antes, y "
                    "sus labios siguen el volumen de su voz real.",
                    "El Ear, el botón Mic, el agente Whisperer y Video-Analyzer ahora cargan primero el modelo de "
                    "voz desde esta computadora: con una ruta IPv6 rota las primeras palabras habían esperado "
                    "170 s. Verificado el 2 de diciembre de 2026: la prueba visible para interrumpirla pasó 16 de "
                    "16 puntos en cada edición, y 15 sonidos cortos y 15 interrupciones pasaron en cada edición.",
                ], deck_points=[
                    ("Pausa", "Hablarle encima la pausa en un cuarto de segundo."),
                    ("Alto", "Si sigues hablando se detiene; el chat guarda lo que escuchaste."),
                    ("Sigue", 'Un "ajá" corto la deja continuar.'),
                    ("Evidencia", "16/16 por edición; las primeras palabras ya no esperan 170 s."),
                ]),
        section("release11000_steering", f"PUBLICADO · v{facts['version']}", "Guíala mientras trabaja",
                "El cuadro de mensaje sigue abierto durante una solicitud, y Multi-Turn lee cada mensaje "
                "en su siguiente paso.",
                body=[
                    "Mientras corre una solicitud del chat, Enter pone un mensaje en la cola de steering de la "
                    "cuenta. Con Multi-Turn activado, el ejecutor entrega los mensajes pendientes al modelo en su "
                    "siguiente paso y una vez más antes de la respuesta final, así que un mensaje tardío nunca se "
                    "pierde; sin Multi-Turn el mensaje se ejecuta como la siguiente solicitud. Un mensaje que sólo "
                    "dice \"alto\" funciona como Cancelar, y Cancelar devuelve los mensajes pendientes. Las "
                    "solicitudes desde el teléfono mantienen el steering desactivado.",
                    "Verificado el 1 de diciembre de 2026: la prueba visible de steering pasó 22 de 22 puntos en "
                    "cada edición.",
                ], deck_points=[
                    ("Escribe", "El cuadro de mensaje sigue abierto mientras ella trabaja."),
                    ("Lee", "Multi-Turn lee cada mensaje en su siguiente paso."),
                    ("Alto", "Un mensaje que sólo dice \"alto\" funciona como Cancelar."),
                    ("Evidencia", "22/22 puntos visibles por edición."),
                ]),
        section("release11000_voice", f"PUBLICADO · v{facts['version']}", "Respuestas habladas oración por oración",
                "Con Multi-Turn desactivado, el modo de voz dice cada oración en cuanto se escribe.",
                body=[
                    "Un turno hablado con Multi-Turn desactivado toma una vía de conversación: la respuesta del "
                    "modelo pasa por un divisor de oraciones y un sanitizador de texto hablable hacia un Mouth "
                    "residente, que dice cada oración con Kokoro en la tarjeta gráfica o, si no, con Supertonic en "
                    "el procesador, sólo con voces femeninas. La página reproduce las tramas de voz con Web Audio y "
                    "cambia a la voz del navegador cuando una oración no trae sonido en 10 s o se pierde el Mouth.",
                    "Un checkout de código fuente usa el entorno de voz de la fase 0; las versiones instaladas "
                    "hablan con la voz del navegador mientras los archivos de voz no se empaqueten. Verificado el 1 "
                    "de diciembre de 2026: la prueba visible del modo de voz pasó 36 de 36 puntos en cada edición, y "
                    "su voz empezó unos 3.6 s después de terminar la pregunta.",
                ], deck_points=[
                    ("Vía", "Multi-Turn desactivado: la respuesta llega oración por oración."),
                    ("Voz", "Kokoro en la GPU, Supertonic en la CPU o la voz del navegador."),
                    ("Instalada", "Voz del navegador hasta empaquetar los archivos de voz."),
                    ("Evidencia", "36/36 por edición; su voz en unos 3.6 s."),
                ]),
        section("release1990_voice", f"PUBLICADO · v{facts['version']}", "Habla con ella sin usar las manos",
                "El modo de voz convierte el chat en una conversación hablada que sigue la vía normal del chat.",
                body=[
                    "Hablar, el botón entre Mic y Enviar, o Ctrl+Alt+V inicia la conversación. Ella saluda, "
                    "escucha hasta que termina la frase, envía las palabras como un mensaje normal del chat con "
                    "las opciones actuales de la barra, lee toda la respuesta en voz alta y vuelve a escuchar. "
                    "Esc termina, M silencia, la barra espaciadora salta el resto y \"Adiós, Tlamatini\" se despide.",
                    "El navegador envía tramas de 16 kHz por /ws/voice-mode/ sólo durante el turno del usuario. "
                    "Un Ear residente con el Python incluido usa la detección de voz de Silero y el modelo Whisper "
                    "que ya usa Mic para decidir el fin del turno y escribir las palabras. El proceso web no "
                    "importa bibliotecas de voz, el audio nunca se escribe en disco y no se agregaron "
                    "migraciones ni dependencias.",
                    "Verificado el 29 de noviembre de 2026: la prueba visible pasó 28 de 28 controles en cada "
                    "edición y 35 de 35 en una computadora modesta simulada (4 núcleos, 8 GB, sin tarjeta "
                    "gráfica). La corrección del fin de turno que mostró esa prueba ya está escrita; su nueva "
                    "prueba visible está pendiente.",
                ], deck_points=[
                    ("Iniciar", "Hablar entre Mic y Enviar, o Ctrl+Alt+V."),
                    ("Turno", "Escucha, envía como mensaje, lee la respuesta y vuelve a escuchar."),
                    ("Privacidad", "Reconocimiento local; el audio se queda en memoria."),
                    ("Evidencia", "28/28 por edición; 35/35 en una computadora modesta antes de la corrección."),
                ]),
        section("release1990_remote", f"PUBLICADO · v{facts['version']}", "Prompts del teléfono para una cuenta autorizada",
                "La página local de Remote-Controller empieza con la configuración del teléfono en xaiht.org.",
                body=[
                    "Una cuenta de Tlamatini autorizada explícitamente y lista puede recibir prompts de "
                    "xaiht.org mediante XT y Remote-Controller, con solicitudes y respuestas conservadas, "
                    "aprobaciones y respuestas largas vinculadas a la cuenta. Paneles → Tlachihuani · "
                    "Remote-Controller muestra primero la configuración del teléfono; los pasos del cliente "
                    "directo quedan en una sección plegada.",
                    "HTTPS protege el transporte, pero el sitio procesa el contenido: la ruta no tiene cifrado "
                    "de extremo a extremo ni poscuántico, y envía texto, no el audio del teléfono. Tlachihuani "
                    "v1.2.0 conserva la clave y las aprobaciones de una computadora mientras su solicitud de "
                    "acceso está pendiente, y revoca los permisos locales sólo cuando xaiht.org retira el acceso.",
                ], deck_points=[
                    ("Ruta", "Teléfono, xaiht.org, XT, Remote-Controller y la cuenta elegida."),
                    ("Configuración", "La página local empieza con los pasos de xaiht.org."),
                    ("Privacidad", "Transporte HTTPS; sin cifrado de extremo a extremo."),
                    ("Complemento", "Tlachihuani v1.2.0 maneja el acceso pendiente y retirado."),
                ]),
        section("release1990_safety", f"PUBLICADO · v{facts['version']}", "Se evalúa la herramienta que realmente se ejecuta",
                "Los nombres cortos, los glifos que faltan y los medios demasiado grandes ya no se escapan.",
                body=[
                    "Cuando un modelo llama a un agente envuelto con un nombre corto o con otras mayúsculas, el "
                    "ejecutor lo resuelve a la herramienta vinculada antes de que Ask Execs, el bloqueo del "
                    "tutorial en vivo, la deduplicación y las cuotas lo evalúen, así que un nombre corto no puede "
                    "evitar una aprobación.",
                    "PDFer dibuja un carácter que la fuente elegida no tiene con una fuente instalada que sí lo "
                    "tiene; un carácter que ninguna fuente puede dibujar se imprime como U+FFFD y hace fallar la "
                    "auditoría de diseño. En PPTXer, las imágenes y los videos en modo contain caben en su cuadro. "
                    "El espacio de trabajo de Torrenter actualiza una solicitud a la vez y espera más tras un "
                    "fallo. LaTeXer deja que el cuerpo recibido defina sus encabezados, agrega espaciado compacto "
                    "a los documentos con estilo, evita la duplicación de saltos de línea de Windows y recompila "
                    "hasta que las referencias se estabilizan; sus pruebas pasaron 587 de 587 por edición el 28 "
                    "de noviembre.",
                ], deck_points=[
                    ("Aprobaciones", "Ask Execs ve el nombre canónico."),
                    ("PDFer", "Los glifos que faltan usan otra fuente o fallan la auditoría."),
                    ("PPTXer", "Los medios en modo contain caben en su cuadro."),
                    ("LaTeXer", "Estructura del cuerpo, espaciado compacto y referencias estables."),
                ]),
        section("release1970_canvas", f"PUBLICADO · v{facts['version']}", "Varios documentos, contexto explícito y cambios seguros",
                "Los Canvas en inglés y español comparten el modelo de documentos y ofrecen controles localizados.",
                body=[
                    "Hasta 32 pestañas conservan el estado independiente de textos y PDF. La selección "
                    "explícita de varias fuentes tiene insignias, avisos de instantáneas anteriores, "
                    "actualización y eliminación. Interactor puede enumerar y activar documentos sin perder ediciones.",
                    "Verificado el 21 de noviembre de 2026: la ejecución completa en inglés pasó 28 controles "
                    "más una prueba específica de Interactor al abrir texto desde un PDF; la ejecución completa "
                    "en español pasó 29 controles. Cada edición pasó 46 pruebas de transacciones de contexto, "
                    "40 de protocolo/pertenencia de Interactor y lint dirigido de Python/JavaScript. Se "
                    "comprobó texto realmente renderizado y visible en los visores PDF de ambas ediciones.",
                    "Las confirmaciones del contexto se inyectaron explícitamente en el navegador; pertenencia "
                    "y persistencia atómica se probaron por separado sustituyendo las fronteras de modelo/red. "
                    "Las escrituras nativas, la preparación de texto PDF y las acciones autenticadas de Interactor "
                    "usaron sus implementaciones locales reales. Es evidencia del código fuente, no de ingestión "
                    "con un modelo real ni de aceptación de un ejecutable instalado.",
                ], deck_points=[
                    ("Documentos", "32 pestañas con texto, historial y vistas PDF independientes."),
                    ("Contexto", "A+B seleccionados, C sólo abierto; actualizar y retirar explícitamente."),
                    ("Enseñanza", "Interactor descubre y activa identificadores exactos."),
                    ("Evidencia", "Resultados fechados del navegador, servidor y lint, con sus límites."),
                ]),
        section("release1961_catalog", f"PUBLICADA · v{facts['version']}", "La voz pasa al micrófono",
                "El Catálogo de prompts ya no tiene la sección Comandos de voz.",
                body=[
                    "El botón de micrófono junto a Enviar graba, transcribe y envía un prompt directamente, así que "
                    "las dos tarjetas de Comandos de voz (prompts 121 y 122) salieron del Catálogo de prompts. "
                    "La migración 0228 las oculta sin renumerar y el catálogo empieza ahora por Primeros pasos.",
                    "Esta versión también incluye el trabajo de Tlamatini-RC publicado como v1.94.0, v1.95.0 y "
                    "v1.96.0: control remoto alojado, sincronización de aprobaciones y endurecimiento. El modelo "
                    "predeterminado de Talker es legraphista/Orpheus:latest.",
                ], deck_points=[
                    ("Hablar", "Usa el botón de micrófono junto a Enviar."),
                    ("Catálogo", "Sin Comandos de voz; el catálogo empieza por Primeros pasos."),
                    ("Datos", "La migración 0228 oculta los prompts 121 y 122 sin renumerar."),
                    ("Remoto", "Incluye las versiones de Tlamatini-RC v1.94.0 a v1.96.0."),
                ]),
        section("release1935_selection", f"PUBLICADA · v{facts['version']}", "Explica exactamente la selección",
                "El botón del lienzo funciona independientemente de las casillas del chat y del Editor en vivo.",
                body=[
                    "Explicar selección captura todos los intervalos seleccionados del editor sin guardar "
                    "al hacer clic. Sin selección, explica el archivo completo actual. Conserva el borrador "
                    "del chat, las selecciones, el documento y las casillas.",
                    "La solicitud autenticada va directamente al modelo configurado sin herramientas, historial, "
                    "contexto cargado, internet, compactación ni instrucciones de automodificación. Sigue disponible "
                    "mientras se reconstruyen las herramientas del chat normal. La cancelación, la entrega "
                    "de mensajes y el registro de uso conservan los servicios normales de la aplicación.",
                    "Admite hasta 64 intervalos y 262.144 unidades UTF-16, sujetos a la capacidad real del modelo. "
                    "El resto del archivo no consume el límite de la selección y ningún fragmento se trunca "
                    "silenciosamente. La tutoría de Interactor conserva su contrato separado de documento completo.",
                    "El 12 de noviembre pasaron 58 regresiones y las 256 combinaciones de casillas en cada "
                    "edición. El modelo configurado explicó el valor seleccionado sin guardar en ambos idiomas "
                    "sin herramientas. Estas pruebas de código no certifican un nuevo ejecutable instalado.",
                ], deck_points=[
                    ("Seleccionar", "Capturar los intervalos sin guardar; sin selección, el archivo completo."),
                    ("Explicar", "Sin dependencia de casillas, herramientas, historial ni contexto cargado."),
                    ("Conservar", "Mantener borrador, documento, selección y preferencias."),
                    ("Límites", "64 intervalos; 262.144 unidades UTF-16; capacidad real del modelo."),
                ]),
        section("release1935_execution", f"PUBLICADA · v{facts['version']}", "Responder al terminar el script lanzador",
                "Executer deja de esperar tuberías de salida heredadas por un proceso hijo separado.",
                body=[
                    "Un comando start de Windows lanzó el cubo original de Rust durante 90 segundos, pero la "
                    "salida llegó después de cerrarse: la captura esperaba el fin de una tubería que seguía "
                    "abierta en el hijo separado aunque el script exterior ya había terminado.",
                    "La ruta de scripts bloqueantes dirige stdout y stderr a archivos únicos conservados en "
                    "el directorio aislado, espera al script directo y lee una instantánea acotada con "
                    "manejadores de lectura separados. Los comandos directos siguen bloqueando; los hijos "
                    "separados explícitamente pueden continuar. No se añadió un límite de ciclos ni una "
                    "decisión de progreso basada en modelos.",
                    "La reproducción del 12 de noviembre usó el mismo ejecutable y sus shaders incorporados "
                    "mediante llamadas MCP reales a Executer, Windower y Shoter. El tiempo observado pasó de "
                    "100,50 segundos a 5,05 en inglés y 5,06 en español, con el cubo aún vivo. Pasaron las "
                    "65 regresiones seleccionadas en cada edición.",
                    "El bloqueo posterior de entrega de la respuesta final del registro original sigue sin "
                    "diagnóstico concluyente. Esta corrección no determina su causa ni promete resolver toda "
                    "tarea repetida. El registro de cambios de Executer del 12 de noviembre conserva pruebas y límites.",
                ], deck_points=[
                    ("Causa", "Los manejadores heredados retrasaban la salida tras terminar el script."),
                    ("Corrección", "Captura en archivos; esperar al script directo y leer la instantánea."),
                    ("Prueba", "Mismos recursos: 100,50 segundos antes; 5,05/5,06 después."),
                    ("Alcance", "65 pruebas por edición; la entrega final conserva un incidente sin resolver."),
                ]),
        section("release1935_voice", f"PUBLICADA · v{facts['version']}", "Seguir hablando al cambiar de ventana",
                "Una página cubierta, oculta o minimizada ya no pausa la voz ni limita el mensaje a 100 segundos.",
                body=[
                    "La cola compartida reintenta un fragmento fallido y puede transferir el texto restante "
                    "a la voz de Windows cuando el navegador no puede continuar. Cerrar o recargar la página "
                    "transfiere la voz pendiente del chat normal; la narración interactiva no usa esa transferencia.",
                    "La voz del equipo usa ajustes y controles de la cuenta, conserva la política de voces "
                    "femeninas y el idioma español de esta edición, y no abre otra consola. Modo silencioso, "
                    "Escape, clic en el avatar y cancelación siguen deteniendo la voz explícitamente.",
                    "Tlamatini debe seguir ejecutándose y disponer de una voz adecuada. Un reintento puede "
                    "repetir parte de un fragmento; la solicitud al equipo conserva el límite de 20.000 "
                    "caracteres. La guía de reproducción de voz detalla la recuperación y sus límites.",
                ], deck_points=[
                    ("Continuar", "Hablar con la página cubierta, oculta o minimizada."),
                    ("Recuperar", "Reintentar fragmentos; transferir el resto a la voz de Windows."),
                    ("Controlar", "Silencio, Escape, clic en el avatar y cancelación siguen disponibles."),
                    ("Límites", "La aplicación y el audio deben estar disponibles; el texto está acotado."),
                ]),
        section("release1935_downloads", f"PUBLICADA · v{facts['version']}", "Seguir descargas con estados fieles",
                "Vistas ordenables por cuenta, orientación de recuperación y esperas acotadas muestran el progreso.",
                body=[
                    "El espacio de trabajo ofrece ordenación por varias columnas, filtros, paginación y vistas "
                    "guardadas por cuenta. Una descarga verificada sigue completada aunque se detenga su sesión "
                    "de pares. Se separan los errores históricos de los actuales; las acciones afectan sólo "
                    "selecciones aptas e informan de los trabajos omitidos.",
                    "La espera de finalización termina al pausar, detener o cancelar. Tolera hasta 600 segundos "
                    "sin API, concede 180 segundos de recuperación a un fallo de entrega, renueva credenciales "
                    "caducadas y deja de esperar tras dos horas sin progreso. Terminar la espera no cancela "
                    "la transferencia subyacente de Jobs.",
                    "Las lecturas JSON vacías o truncadas tienen reintentos acotados; las modificaciones de "
                    "torrents nunca se repiten automáticamente. Antes de recuperar, lee la revisión actual y "
                    "verifica la ruta y el SHA-256 de entrega. Las correcciones de planificación y escritura "
                    "del motor requieren actualizar por separado el servicio Tlachihuani Jobs.",
                ], deck_points=[
                    ("Inspeccionar", "Ordenar, filtrar y paginar la cola; conservar vistas por cuenta."),
                    ("Confiar", "Mantener completado; distinguir errores antiguos de fallos actuales."),
                    ("Esperar", "Pausa, parada o cancelación terminan la espera, sin cancelar la transferencia."),
                    ("Verificar", "Revisiones y hashes actuales; la actualización del servicio es aparte."),
                ]),
        section("release1935_requests", f"PUBLICADA · v{facts['version']}", "Resolver solicitudes concretas directamente",
                "La creación de cuentas y las preguntas puras sobre directorios usan contratos explícitos.",
                body=[
                    "La tarjeta conocida del catálogo lanza createuserconsole con el entorno y la base de datos "
                    "de esta instancia. El chat cede el turno para introducir datos privados en la consola; "
                    "conserva Preguntar ejecuciones y cancelación. HECHO/DONE verifica una cuenta administrativa "
                    "nueva persistida antes de informar éxito. Las tarjetas personalizadas se conservan.",
                    "Una pregunta pura sobre directorios permitidos lee la instantánea actual de path_guard, "
                    "sin clasificador ni exploración del disco y sin conceder permisos. Una petición mixta "
                    "continúa por el procesamiento normal, sin convertirse en una lista de directorios.",
                    "Los valores centrales usan deepseek-v4.1-flash:cloud para texto y mistral-large-4:cloud "
                    "junto con gemma4:cloud para visión; las elecciones configuradas siguen siendo la autoridad. "
                    "legraphista/Orpheus:latest es el modelo de voz predeterminado. Las cohortes visibles "
                    "del 9 de noviembre "
                    "crearon y autenticaron 20 cuentas con 260 comprobaciones entre ambas ediciones.",
                ], deck_points=[
                    ("Crear", "La tarjeta conocida usa el entorno actual y entrada privada en consola."),
                    ("Confirmar", "Verificar la cuenta nueva persistida antes de anunciar el resultado."),
                    ("Listar", "Consultar las raíces permitidas, sin explorar ni conceder permisos."),
                    ("Configurar", "Los valores centrales respetan los ajustes explícitos de modelos."),
                ]),
        section("release1924", f"PUBLICADA · v{facts['version']}", "Versiones coincidentes antes de compilar",
                "Un mismo número previsto para ambas ediciones y una modalidad explícita en cada paquete.",
                body=[
                    "BuildTlamatinis.cmd consulta el resolvedor de cada repositorio y anticipa en memoria su "
                    "generador de versión. Compara el número que informará el ejecutable, sin exigir una etiqueta "
                    "en HEAD. Fija el valor común mediante --version antes de iniciar los generadores completos.",
                    "La modalidad Privada o Pública ejecuta ambas ediciones en paralelo con --self-modify. Los "
                    "ZIP nuevos se verifican por CRC y SHA-256 y se trasladan a carpetas por edición, modalidad "
                    "y minuto de inicio. Cada edición correcta conserva su archivo aunque falle la otra; en ese "
                    "caso el comando conjunto devuelve error.",
                    "Los generadores incorporan release_type en el módulo de versión. El registro empieza con "
                    "la versión y la modalidad Privada/Pública. Los modos de desarrollo y sin especificar se "
                    "indican expresamente; no se deduce la modalidad de carpetas, variables ni credenciales.",
                ], deck_points=[
                    ("Anticipar", "Consultar los resolvedores reales antes del trabajo costoso."),
                    ("Fijar", "Un mismo --version; compilaciones paralelas con --self-modify."),
                    ("Entregar", "ZIP separados por edición y modalidad, con sus comprobantes."),
                    ("Identificar", "Leer la modalidad incorporada al comienzo del registro."),
                ]),
        section("release1924_recovery", f"PUBLICADA · v{facts['version']}", "Recuperación aislada y Markdown legible",
                "Las dependencias de compilación y la lectura fiel del texto forman parte del contrato.",
                body=[
                    "Las compilaciones independientes usan Temp/build-env de la aplicación; el lanzador "
                    "combinado asigna cachés separadas bajo la carpeta de versiones. Si falla la preparación "
                    "sin un entorno aislado válido, la compilación se detiene antes de limpiar NumPy o usar "
                    "pip --user en el Python de la máquina. Una caché aislada válida puede reutilizarse.",
                    "Los README.md legibles con controles aislados siguen siendo editables. La decodificación "
                    "estricta reconoce la BOM y conserva los bytes. Un NUL decodificado, un exceso de controles "
                    "o una codificación malformada siguen provocando el rechazo antes de sustituir el lienzo.",
                    "Evidencia fechada: la campaña del 8 de noviembre verificó las cuatro compilaciones reales "
                    "y sus ejecutables empaquetados con versión 1.92.3 y modalidades correctas. Pasaron la "
                    "integridad, las auditorías de datos públicos, 26 pruebas de aislamiento y el lint específico. "
                    "Esta actualización documental no renombra esos paquetes ni certifica otra instalación, "
                    "reinicio o ejecución con modelos en vivo.",
                ], deck_points=[
                    ("Caché", "Entornos aislados de la aplicación; sin temporales en perfiles de usuario."),
                    ("Fallo", "Detenerse antes de tocar el Python global si no hay caché válida."),
                    ("Lienzo", "Conservar texto y bytes legibles; rechazar los binarios reales."),
                    ("Evidencia", "Cuatro compilaciones del 8 de noviembre, con su identidad real 1.92.3."),
                ]),
        section("release1923", "CONSERVADO DE v1.92.3", "Descargas, escritura y distribución en Windows",
                "Descargas, tecleo, actualizaciones y ejecución en Windows",
                body=["Torrenter permite gestionar las descargas de cada cuenta desde el chat y el panel de control agéntico. El Editor en vivo y Terminater admiten hasta 250 WPM. El actualizador distribuye el desinstalador y conserva la bóveda. Cada compilación mantiene un bloqueo sobre el entorno de Python correspondiente a sus dependencias.",
                      "Las compilaciones con dependencias distintas pueden coexistir. Un bloqueo del sistema operativo protege la preparación y toda la compilación. El paquete 1.92.3 entrega el desinstalador verificado y conserva la bóveda data.keys existente."], deck_points=[
                    ('Tecleo', 'Editor en vivo: 40–250 WPM. Terminater: 20–250 WPM.'),
                    ('Descargas', 'El chat, ACP y XT comparten la cola de Jobs de la cuenta.'),
                    ('Actualización', 'Distribuye el desinstalador verificado y conserva la bóveda.'),
                    ('Compilación', 'Bloquea el entorno que corresponde a la huella de dependencias.'),
                ]),
        section("release1911", "OCTUBRE DE 2026 · v1.91.1", "Arreglos del Prompt Flow y nombres cortos de tools",
                "Tag 9915938a, con fecha del 27 de octubre de 2026; publicado como el release Latest.",
                body=[
                    "Un parche sobre v1.91.0. Cada chain carga el historial de su propia conversación, así que una ejecución de Prompt "
                    "Flow conserva su propia memoria y nunca se contesta con otra conversación.",
                    "Una Decisión equals acepta una respuesta que empieza con la palabra esperada, y el Prompt "
                    "anterior pide sólo esa palabra en la primera línea. El uso de una ejecución de flow se registra para "
                    "la cuenta dueña de ella.",
                    "Telegrammer envía como el bot cuando la solicitud dice 'using the bot'. Un agent wrapped "
                    "llamado por su nombre corto se resuelve y se registra como [TOOL-ALIAS]. No se agregó ningún agent, tool, skill "
                    "ni migración.",
                ], points=[
                    ("Historial", "Cada ejecución y cada usuario leen sólo su propia conversación."),
                    ("Decisiones", "'## YES - ...' es igual a YES; 'Yesterday' no."),
                    ("Enrutamiento", "'Using the bot' envía como el bot; los nombres cortos de tools siguen funcionando."),
                    ("Inventario de esa versión", "86 agents; 110 tools; 220 migraciones; "
                     "64 módulos JS; 29 hojas de estilo."),
                ]),
        section("release191", "HEREDADO DE v1.91.0", "Configuraciones reales para el comportamiento del editor y de la terminal",
                "Tag a771d27c, con fecha del 23 de octubre de 2026, y publicado en GitHub ese día.",
                body=[
                    "Las pestañas Live Editor, Terminater y Voz comparten un esquema, almacenamiento autenticado por cuenta "
                    "y revisiones optimistas. La migración 0220 agrega InteractionSettings. El comportamiento de la cuenta llega "
                    "al editor real y al único TerminalHub; la apariencia del browser/cuenta se queda local.",
                    "Evidencia del source del 23 de octubre: pasaron 17 revisiones visibles en el browser, incluida voz genuina del sistema operativo "
                    "terminando antes de la primera tecla de la terminal. La ejecución de regresión de la implementación pasó 929 de "
                    "931 pruebas; fallaron dos aserciones existentes de la documentación del README. Esta revisión de la documentación "
                    "restaura esas secciones; sus 94 pruebas enfocadas pasaron, incluidas las dos aserciones del README.",
                    "v1.91.0 se publicó en GitHub el 23 de octubre de 2026. Estos documentos regenerados no "
                    "afirman un nuevo build del ejecutable ni una aceptación instalada. El tag existente se conserva.",
                ], points=[
                    ("Diálogo", "Ritmo, enseñanza, comportamiento de la terminal, narración, apariencia y vistas previas del borrador."),
                    ("Runtime", "Snapshots reales de la configuración, revisiones de la revisión y recibos de narración cancelables."),
                    ("Compatibilidad", "Los flows heredados con valores explícitos los conservan; los flows nuevos pueden heredar los valores predeterminados."),
                    ("Inventario de esa versión", "86 agents; 110 tools; 220 migraciones; "
                     "64 módulos JS; 29 hojas de estilo."),
                ]),
        section("release190", "HEREDADO DE v1.90.0", "Editar, enseñar y conservar el control de quien aprende",
                "v1.89.0 introdujo la edición y el guardado nativo; v1.90.0 lleva Interactor y las correcciones de intención.",
                body=[
                    "El tag anotado v1.90.0 apunta a ebc5c3b4; esta actualización de la documentación empezó en d274f89c, "
                    "el commit siguiente, también presente en origin/main. Un tag y las pruebas del source no establecen que "
                    "un ejecutable instalado por separado se haya recompilado o aceptado.",
                    "Interactor agrega un tool de módulo, no una plantilla de agent de workflow. La migración 0218 siembra su "
                    "fila de Tool y un ejemplo del catálogo. La vinculación completa de los tools habilitados, la selección de Compact mode y las etiquetas "
                    "de costo comparten tool_gate_table. El bundle del editor sin conexión incluye la extensión de enseñanza.",
                ], points=[
                    ("Edición", "Guardar como nativo, source exacto, historial de deshacer y persistencia que detecta conflictos."),
                    ("Enseñanza", "Lecturas frescas sin guardar, segmentos cortos de escritura, campos para quien aprende y sugerencias locales."),
                    ("Recuperación", "Pausas acotadas por visibilidad de la pestaña y una distribución usable con el canvas angosto."),
                    ("Inventario de esa versión", "86 agents; 67 wrapped; 110 tools integrados; "
                     "219 migraciones. Conteos de la revisión de octubre de 2026."),
                ]),
        section("editor_evidence", "VERIFICACIÓN FECHADA", "Mantén separadas las evidencias del source, del modelo y del congelado",
                "Son ejecuciones registradas del 21 al 22 de octubre, no pruebas que la generación de la documentación vuelve a correr en silencio.",
                table={"columns": ["Alcance", "Resultado registrado y límite"], "widths": [0.30, 0.70], "rows": [
                    ["Edición en el canvas / 21 oct", "29 puntos de revisión visibles distintos; guardado nativo, tipos de archivo, codificación, conflictos y copias de PDF."],
                    ["Interactor / 21 oct", "35/35 revisiones, incluidos tres casos configurados con un modelo real; ejecuciones posteriores de la UI agregan cobertura de interrupción y recuperación."],
                    ["Modos DEV finales / 21 oct", "19/19 revisiones visibles; 136 pasaron + 2 saltadas entre 138 pruebas enfocadas de Django."],
                    ["v1.89.0 congelado más viejo", "Ejecución real del cargador congelado: 16 pasaron, 2 fallaron después de la revisión visual (ausencia de pestaña y distribución angosta)."],
                    ["Protecciones del asistente / 22 oct", "179 pruebas pasaron; la repetición exacta de la solicitud instalada pasó. Efectos de tools controlados; sin cuenta ni notificación reales."],
                    ["Paquete nuevo de v1.90.0", "Esta revisión de la documentación no afirma ninguna nueva aceptación del paquete instalado."],
                ]}, deck="table"),
    ]
