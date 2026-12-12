<!-- Tlamatini — creado por Angela López Mendoza · @angelahack1 -->
# Verificación de agentes postcuánticos · 11 y 12 de diciembre de 2026

**El Panel de Control Agéntico aprobó las 18 comprobaciones en cada edición.** La prueba en inglés terminó el 11 de diciembre y la de español el 12, en horario de la Ciudad de México. Ambas usaron Chrome visible, instalaciones aisladas del código fuente y procesos reales de los agentes, sin simular el transporte. Las dos terminaron con código 0 y sin errores del navegador.

## Qué se verificó en el panel

- Los seis [agentes postcuánticos](../post-quantum-agents.md) aparecieron en la paleta y guardaron su configuración. Al deshacer la eliminación de KyberVerifSign se recuperaron el nodo y sus ajustes.
- Parametrizer mostró los 17 campos de salida. Al guardar y reabrir el flujo, se conservaron las cuatro conexiones y la asignación de `public_key_path` de KyberKeyGen a `recipient_public_key_path` de KyberEncryptor.
- KyberEncryptor creó un archivo CMS AuthEnvelopedData con ML-KEM-1024, HKDF-SHA256, AES-256-KW y AES-256-GCM. KyberDecryptor recuperó el contenido original byte por byte. El cifrado y descifrado con certificado también funcionaron. Al alterar el archivo cifrado, el descifrador rechazó la operación sin escribir datos en claro.
- KyberSigner generó una firma separada ML-DSA-87. KyberVerifSign la validó con la clave pública, sin atribuir confianza a una autoridad certificadora, y rechazó el contenido modificado. KyberCertIssuer emitió una raíz y certificados independientes para firma y cifrado. El verificador reconoció la confianza del certificado de firma al recibir la raíz explícitamente. Las pruebas conservaron intacto el almacén de confianza del sistema.

Ambas ediciones registraron el mismo SHA-256 del archivo recuperado, `f106a4fef5fc35f5c820cdf884b3fe1076170e4251747b75db14adeb5f04ca4a`. Cada repositorio guarda los resultados y los nombres de las capturas en `Temp/pqc-agents-visible/summary.json`.

## Chat real del 12 de diciembre

La prueba en Chrome usó una cuenta aislada, archivos sintéticos y el modelo en la nube configurado en Ollama, `deepseek-v4.1-flash:cloud`. Comprobó las seis entradas del catálogo, los dos tipos de claves, el cifrado y recuperación de 293 bytes, la firma separada, su verificación con clave pública y la creación de una raíz privada. Cada caso exige una ejecución nueva que termine correctamente con los parámetros solicitados, su resultado estructurado y una fila de éxito visible en Exec Report.

En la primera ejecución en inglés, tres solicitudes necesitaron un segundo intento porque el modelo intercaló texto entre rutas entrecomilladas. Los agentes rechazaron las solicitudes incompletas sin escribir archivos. Los seis agentes nuevos ahora conservan los valores completos al interpretar los parámetros y recuperar las rutas literales. Las pruebas cubren frases en ambos idiomas y comprueban que los parámetros desconocidos se sigan rechazando.

Los primeros arranques del servidor registraron los ajustes habituales de energía de Windows, NVIDIA y Ollama. Ahora los dos programas de prueba definen `TLAMATINI_SKIP_GPU_PERF=1` en el proceso del servidor aislado para omitir ese paso. El arranque normal de la aplicación conserva su comportamiento.

En las ejecuciones finales se completaron las siete solicitudes de cada idioma con una operación exitosa por solicitud, sin reintentos. Los informes se guardaron en `Temp/pqc-chat-visible/run-1797092471682544400/summary.json` para inglés y `Temp/pqc-chat-visible/run-1797092185289638600/summary.json` para español. La repetición en inglés también confirmó que el servidor omitió los ajustes del equipo.

## Comprobaciones del código fuente

| Comprobación | Inglés | Español |
|---|---|---|
| Regresión final de las pruebas seleccionadas de Django | 138/138 | 138/138 |
| Criptografía nativa, Windows DPAPI y copias portables de los agentes | 40/40 | 40/40 |
| Comprobación previa de integración, migraciones y documentación | 33/33 | 33/33 |
| Interfaz de los seis agentes y estilos distintos de las dos variantes de KeyGen | 8/8 | 8/8 |
| Migraciones aisladas, coherencia de modelos, archivos de ejecución, automodificación y autoactualización | Aprobada | Aprobada |
| Chat con modelo real y Exec Report | 7/7 | 7/7 |
| Migración local con un agente, una herramienta y un ejemplo por nombre | 0227 · 6/6 | 0229 · 6/6 |
| Ruff sobre los archivos Python modificados y nuevos | 38/38 | 38/38 |
| ESLint, sintaxis de JavaScript y espacios en Git con finales de línea de Windows | Aprobada | Aprobada |

Algunas pruebas están en varios grupos. En una ejecución general anterior pasaron 132 de 132 pruebas en inglés y 131 de 132 en español. La prueba que falló esperaba `NEW FILES` y la vista previa mostraba correctamente `ARCHIVOS NUEVOS`. Tras corregir la aserción, pasaron las pruebas de integración y documentación en ambas ediciones.

Las pruebas detectaron que un certificado podía declarar algoritmos de firma distintos dentro y fuera de la parte firmada. El motor ahora exige ML-DSA-87 sin parámetros en ambos identificadores X.509. Los casos de prueba incluyen certificados finales y raíces con identificadores incorrectos y firmas matemáticamente válidas.

Los resultados finales de regresión están en `Temp/pqc-regressions/1797092796095307200/results.json` para inglés y `Temp/pqc-regressions/1797092845043714300/results.json` para español. Las seis etapas terminaron con código cero en ambas ediciones. Tras la migración se verificó el catálogo mediante consultas de solo lectura. Los archivos locales `*-source-catalog.log`, `*-targeted-quality.json`, `*-final-ruff.log` y `*-final-whitespace-exit.txt` conservan los resultados. La revisión con `git -c core.whitespace=cr-at-eol diff --check` reconoció los finales CRLF sin modificar la configuración de los repositorios.

## Limitaciones

En la prueba general de Node fallaron cuatro casos de decodificación de texto del lienzo en cada edición porque el objeto de prueba carece de `editor.inspect`. La revisión general de Python también detectó importaciones sin uso o varias instrucciones en una línea en archivos ajenos a estos agentes, entre ellos `test_remote_mobile_views.py`, `test_remote_response_files.py` y `scripts/verify_latexer_spacing.py`.

Los registros locales por edición incluyen `*-final-crypto.log`, `*-resumed-integration.log` y `*-final-node.log` en `C:/Development/XAIHT/outputs/pqc-agents-20261211`. Las regresiones anteriores se encuentran en `Temp/pqc-regressions/1797018629328690200` para inglés y `Temp/pqc-regressions/1797018817896923100` para español. Esta verificación abarca el código fuente. No acredita el instalador, la interoperabilidad con terceros, la validación FIPS 140 ni el cumplimiento de CNSA.
