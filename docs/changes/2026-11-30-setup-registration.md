# Reparación del instalador: asociaciones de archivos · 30 de noviembre de 2026

Versión vigente: **1.102.0-beta.1**.

El instalador registraba .flw y .fpmt, pero después podía fallar al compilar el
código temporal de Add-Type utilizado para avisar al Explorador. El registro
aportado confirma que faltaba el archivo .cs; no identifica qué lo eliminó.
La recuperación restauró los archivos y las asociaciones anteriores.

La notificación SHChangeNotify ahora se declara en memoria, sin compilar archivos
C#. Las reglas de propiedad, UserChoice y las asociaciones de otros programas se
conservan. El proceso auxiliar de instalación sigue encerrado en su propio trabajo
de Windows, con un límite de tiempo y sin ventanas adicionales en el producto.

El ejecutor usa un archivo .ps1 privado mediante -File, salida UTF-8 y errores
legibles. -EncodedCommand producía CLIXML incluso con -OutputFormat Text.
TEMP, TMP, TMPDIR, TLAMATINI_TEMP y la caché de análisis de PowerShell apuntan a
una carpeta única dentro de Temp/.setup-helpers de la instalación, fuera de los
perfiles de Windows. Se limpia al terminar el proceso auxiliar.

Los registros se guardan en ProgramData/XAIHT/Tlamatini-Spanish/SetupLogs. Si no
hay permiso, se intenta una ubicación propia de la aplicación fuera del árbol
que se desinstala y de los perfiles. Si ninguna funciona, la falta de registro
no bloquea la recuperación ni la desinstalación. Nunca se recurre a AppData.

Las pruebas de esta reparación son de código fuente y procesos reales de
Windows, con claves aisladas del Registro; no equivalen a reinstalar el producto.
Los instaladores ya generados conservan el código anterior: hay que regenerar
Installer.exe, Uninstaller.exe y el paquete con los scripts corregidos.
No se modificaron las instalaciones personales, las bases de datos ni la
configuración privada. No se creó ningún commit.

## Verificación visible

Se ejecutaron **110 comprobaciones por edición**: 6 pruebas con procesos reales
de PowerShell, 8 de ubicación de registros, 28 de recuperación y ciclo de vida,
34 de rutas del instalador y 34 del Registro de Windows aislado. Todas pasaron,
junto con el lint de Python. Las pruebas nuevas verifican la notificación nativa
sin Add-Type y con TEMP inutilizable, texto UTF-8, errores sin CLIXML, códigos
de salida no exitosos, límites de tiempo y limpieza de temporales.

Los arneses anteriores en español conservaban algunas expectativas en inglés;
se corrigieron los mensajes y las claves de prueba para comprobar el comportamiento
español real. Los cambios corresponden a pruebas, no a las asociaciones del usuario.

Evidencia local: C:/Development/XAIHT/artifacts/setup-registration-20261130/.
No se ejecutó ningún instalador compilado ni se generó un nuevo release en esta
verificación. Se conserva la versión **1.99.0**.

