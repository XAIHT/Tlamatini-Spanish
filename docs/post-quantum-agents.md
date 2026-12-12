<!-- Tlamatini — creada por Angela López Mendoza · @angelahack1 -->
# Agentes postcuánticos de Tlamatini

[Migración de las llamadas directas en 2.0.0](../docs/changes/2026-12-12-v2.0.0.md).

Ambas ediciones usan el mismo motor criptográfico nativo. Genera un par de claves ML-KEM-1024 para cifrar y descifrar y otro par ML-DSA-87 para firmar y verificar. El modelo de chat puede solicitar estas operaciones. Los agentes las ejecutan localmente.

Usa el panel de control agéntico para crear flujos visuales, Multi-Turn para solicitar operaciones por chat o el conector stdio local para llamadas individuales. La [tabla de herramientas](../TLAMATINI_MCP.md#archivos-y-firmas-poscuánticas) muestra los nombres para ambas interfaces. Pasa únicamente rutas de archivo. La configuración y las rutas pueden quedar en los informes o en el historial del cliente.

Busca `Kyber` en el [Catálogo de prompts](prompt-catalog.md) para ver las tarjetas **132 a 137** en el orden de la tabla. Revisa la operación, las rutas y cualquier referencia `private_key_ref` devuelta por KyberKeyGen antes de enviar el borrador. Mantén las claves privadas y las contraseñas fuera del chat.

| Agente | Función |
|---|---|
| **KyberKeyGen** | Genera un par de claves ML-KEM-1024 o ML-DSA-87. Devuelve las rutas de los archivos de clave pública PEM y clave privada PKCS#8 protegida. |
| **KyberEncryptor** | Cifra un archivo en CMS AuthEnvelopedData estándar con ML-KEM-1024, HKDF-SHA256, AES-256-KW y AES-256-GCM. Rechaza una salida que ya exista. |
| **KyberDecryptor** | Descifra el archivo CMS con la clave privada ML-KEM-1024 protegida. Solo escribe los datos en un archivo nuevo si la autenticación tiene éxito. |
| **KyberSigner** | Crea una firma separada ML-DSA-87 en formato CMS. Puede incluir el certificado del firmante. La clave privada queda fuera de los registros. |
| **KyberVerifSign** | Verifica una firma CMS ML-DSA-87 separada y distingue su validez de la confianza en una CA indicada explícitamente. No modifica archivos. |
| **KyberCertIssuer** | Crea una CA privada ML-DSA-87 o emite certificados X.509 para claves ML-DSA o ML-KEM. Comprueba la identidad, la vigencia y el uso de la clave del emisor. |

## Formatos y protección

- Ambos algoritmos usan parámetros de categoría 5 del NIST. ML-KEM-1024 (FIPS 203) usa una clave pública de 1568 bytes, un encapsulado de 1568 bytes y un secreto compartido de 32 bytes. ML-DSA-87 (FIPS 204) usa una clave pública de 2592 bytes y una firma de 4627 bytes. PEM, DER y CMS añaden metadatos.
- Las claves públicas se guardan en formato SubjectPublicKeyInfo PEM. DPAPI de Windows protege cada clave privada PKCS#8 DER para la cuenta actual. Conserva el archivo `.p8.dpapi` en el equipo de origen y úsalo desde esa cuenta. El tamaño de las semillas difiere del de las claves expandidas que especifica FIPS.
- Este perfil de CMS AuthEnvelopedData admite un destinatario por archivo mediante KEMRecipientInfo (RFC 9629) y ML-KEM (RFC 9936). ML-KEM-1024 y HKDF-SHA256 permiten obtener la clave que usa AES-256-KW para proteger la clave de contenido. AES-256-GCM cifra los datos con un nonce de 12 bytes y una etiqueta de 16 bytes. La implementación no acredita cumplimiento de CNSA 2.0 ni validación FIPS 140.
- En CMS SignedData con firma separada (RFC 9882), ML-DSA-87 puro con contexto vacío firma los atributos DER que incluyen el resumen SHA-512 del contenido. Conserva el archivo original. Si la firma omite el certificado, indica `public_key_path` al verificarla.
- ML-DSA-87 firma los certificados X.509 v3 (RFC 9881 y RFC 9935). La raíz privada tiene `pathLenConstraint=0` y emite directamente certificados ML-DSA-87 para firma o ML-KEM-1024 para `keyEncipherment`. El verificador rechaza restricciones EKU y extensiones críticas desconocidas. Los agentes mantienen intacto el almacén de confianza de Windows, sin solicitar certificados públicos ni consultar OCSP o CRL.
- Para obtener `trusted=true`, indica la CA en `trusted_ca_path`. El certificado debe cumplir sus restricciones. Una firma válida (`signature_valid=true`) por sí sola no acredita la identidad ni el estado de revocación.
- Elige una ruta de salida nueva en cada ejecución. Los agentes rechazan la sobrescritura y procesan CMS en memoria con el límite de `max_input_bytes` (64 MiB de contenido de forma predeterminada).

### Abrir un flujo anterior

En los flujos guardados, las etiquetas anteriores `Kyber-KeyGen` y `kyber_keygen` corresponden a **LegacyBufferKeys** (`legacybufferkeys`). Mantén ese generador con Kyber-Cipher y Kyber-DeCipher. Cambiar el nombre del paso no convierte las claves ni los datos. Los registros heredados pueden contener claves privadas o información en claro. Para archivos nuevos elige **KyberKeyGen** (`kyberkeygen`) y usa las referencias protegidas que se describen a continuación.

## Configuración

Usa rutas locales absolutas como `C:/PQC/message.bin`. Se rechazan las rutas de red, las unidades de red asignadas y los comodines. Elige un destino nuevo incluso al reintentar. Cada plantilla incluye `source_agents: []` y `target_agents: []` para las conexiones del flujo. Los valores siguientes son los predeterminados de cada plantilla. Completa las rutas necesarias antes de ejecutar el agente.

`max_input_bytes` admite enteros desde 1 hasta el valor predeterminado mostrado. El límite se aplica al archivo original al cifrar, firmar o verificar (64 MiB) y al sobre CMS completo al descifrar (65 MiB). La firma separada tiene un límite independiente de 1 MiB. Cada archivo de clave admite hasta 64 KiB y cada certificado hasta 128 KiB.

### KyberKeyGen

Indica `output_dir` y elige `ML-KEM-1024` o `ML-DSA-87`. Inicia `key_label` con una letra ASCII o un dígito. El resto admite también `_` y `-`, con un máximo de 64 caracteres en total. La etiqueta `signer` crea juntos `signer.public.pem` y `signer.private.p8.dpapi`. Usa las referencias devueltas en `public_key_path` y `private_key_ref`.

```yaml
key_type: "ML-KEM-1024"
output_dir: ""
key_label: "key"
```

### KyberEncryptor

Indica `input_path`, `output_path` y un solo origen para la clave del destinatario. Usa `recipient_public_key_path` para una clave pública ML-KEM-1024 conocida o `recipient_certificate_path` para un certificado de encapsulación. Solo el modo con certificado acepta `trusted_ca_path`. La salida es un sobre CMS codificado en DER.

```yaml
input_path: ""
recipient_public_key_path: ""
recipient_certificate_path: ""
trusted_ca_path: ""
output_path: ""
max_input_bytes: 67108864
```

### KyberDecryptor

Indica el sobre CMS en `input_path`, el archivo protegido ML-KEM-1024 del destinatario en `private_key_ref` y un destino nuevo en `output_path`. Si falla la autenticación, no se crea el archivo en claro. Descifrar correctamente por sí solo no identifica al remitente.

```yaml
input_path: ""
private_key_ref: ""
output_path: ""
max_input_bytes: 68157440
```

### KyberSigner

Usa el archivo original en `input_path`, la clave protegida ML-DSA-87 en `private_key_ref` y una ruta nueva en `output_path` para la firma CMS separada en DER. Indica `signer_certificate_path` si quieres incluir el certificado final correspondiente a la clave. Conserva los bytes originales para verificar la firma.

```yaml
input_path: ""
private_key_ref: ""
signer_certificate_path: ""
output_path: ""
max_input_bytes: 67108864
```

### KyberVerifSign

Indica `input_path` y `signature_path`. Si la firma omite el certificado, proporciona `public_key_path`. Si indicas una clave pública junto con un certificado incluido en la firma, ambos deben coincidir. Para validar la CA emisora, exige un certificado incluido en la firma y proporciona en `trusted_ca_path` una raíz en la que ya confíes.

```yaml
input_path: ""
signature_path: ""
public_key_path: ""
trusted_ca_path: ""
max_input_bytes: 67108864
```

### KyberCertIssuer

Las dos acciones requieren una referencia ML-DSA-87 en `issuer_private_key_ref`, un `common_name` de 1 a 64 caracteres y una nueva ruta PEM en `output_path`. El campo opcional `organization` admite hasta 64 caracteres. Usa dos letras mayúsculas en `country`. Cada lista de nombres alternativos admite hasta 32 elementos de 1 a 253 caracteres ASCII imprimibles sin espacios. `validity_days` admite valores entre 1 y 3650. La vigencia del certificado final no puede superar la de la CA.

```yaml
action: "issue"
subject_public_key_path: ""
issuer_private_key_ref: ""
issuer_certificate_path: ""
common_name: ""
organization: ""
country: ""
validity_days: 365
dns_names: []
email_addresses: []
output_path: ""
```

## Ejemplo con tres pares de claves independientes

Usa una carpeta local como `C:/PQC` que contenga `message.bin`. Para facilitar la lectura, la tabla abrevia las rutas y muestra solo los nombres de archivo. Escribe la ruta absoluta completa en cada campo. En esta demostración local, realiza las operaciones con cada clave privada desde la cuenta de Windows que la generó.

| Paso | Operación y ajustes | Resultado esperado |
|---|---|---|
| 1 | Ejecuta KyberKeyGen tres veces con `output_dir=C:/PQC`. Usa `recipient` para ML-KEM-1024 y `signer` y `root` para ML-DSA-87 como etiquetas. | Tres archivos `.public.pem` y tres `.private.p8.dpapi`. |
| 2 | KyberCertIssuer con `action=self_signed_ca`, `issuer_private_key_ref=root.private.p8.dpapi`, `common_name=Local Root`, `validity_days=730`. Deja vacíos el certificado del emisor y la clave pública del titular. | Indica `output_path=root.pem`. |
| 3 | KyberCertIssuer con `action=issue`, la misma clave del emisor, `issuer_certificate_path=root.pem`, `subject_public_key_path=signer.public.pem`, `common_name=Signer` y `validity_days=365`. | Indica `output_path=signer.pem`. |
| 4 | KyberSigner · `input_path=message.bin`, `private_key_ref=signer.private.p8.dpapi`, `signer_certificate_path=signer.pem`, `output_path=message.p7s` | `status=created` |
| 5 | KyberVerifSign · `input_path=message.bin`, `signature_path=message.p7s`, `trusted_ca_path=root.pem` | `success=true`, `signature_valid=true`, `trusted=true` |
| 6 | KyberEncryptor · `input_path=message.bin`, `recipient_public_key_path=recipient.public.pem`, `output_path=message.cms` | `status=created`, `trusted=false` |
| 7 | KyberDecryptor · `input_path=message.cms`, `private_key_ref=recipient.private.p8.dpapi`, `output_path=recovered.bin` | `recovered.bin` coincide con el original byte por byte. |

Para usar un certificado de cifrado, repite el paso 3 con `subject_public_key_path=recipient.public.pem`, `common_name=Recipient` y `output_path=recipient.pem`. En el paso 6 deja vacío `recipient_public_key_path`, indica `recipient_certificate_path=recipient.pem` y `trusted_ca_path=root.pem` y elige un nombre de salida nuevo.

## Parametrizer y flujos

Cada agente emite un único bloque de resultados, por ejemplo desde `INI_SECTION_KYBERSIGNER<<<` hasta `>>>END_SECTION_KYBERSIGNER`. Los campos de texto sin usar quedan vacíos. Los indicadores comienzan en `false`, `bytes_processed` en `0` y `trust_status` en `not_evaluated`. El bloque excluye las claves privadas, los secretos compartidos y los datos en claro. Los agentes siguientes pueden ejecutarse tras un rechazo. Comprueba `success` antes de usar una ruta.

Los 17 campos son `status`, `success`, `operation`, `algorithm`, `output_path`, `public_key_path`, `private_key_ref`, `certificate_path`, `key_id`, `signature_valid`, `trusted`, `trust_status`, `bytes_processed`, `sha256`, `message`, `recipient_key_id`, `certificate_serial`.

**Starter → KyberKeyGen → Parametrizer → KyberEncryptor → Ender**

Configura las rutas de entrada y salida en KyberEncryptor. En Parametrizer asigna `public_key_path` a `recipient_public_key_path`. Guarda y vuelve a abrir el archivo `.flw` para comprobar las conexiones y la asignación. Para descifrar, utiliza `private_key_ref` del mismo par y `output_path` del cifrador.

## Cómo interpretar la verificación

| Situación | Resultado | Decisión |
|---|---|---|
| Clave conocida, sin certificado | `success=true`, `signature_valid=true`, `trusted=false` | La firma corresponde a la clave indicada. Confirma a su titular por separado. |
| Certificado incluido, sin raíz explícita | `signature_valid=true`, `trust_status=not_evaluated` | No se solicitó evaluar la confianza en el emisor. |
| Raíz explícita correcta | `success=true`, `signature_valid=true`, `trusted=true` | Se validó la confianza directa. La revocación y el nombre esperado del firmante se comprueban por separado. |
| Raíz incorrecta o comprobación de raíz sin certificado de firmante | `success=false`, `trusted=false`, posible `signature_valid=true` | Rechaza la operación aunque la firma matemática sea válida. |
| Archivo original modificado o firma dañada | `success=false`, `signature_valid=false` | Detén el flujo. Comprueba el archivo, la firma y la clave antes de reintentar. |

`status=created` indica que se creó un archivo. La verificación devuelve `valid` o `invalid`. Otros fallos devuelven `refused` o `error`. Consulta `message` para obtener detalles. El campo `sha256` corresponde a la salida del cifrado, descifrado, firma o emisión. La verificación calcula la huella del **archivo original**. La generación de claves devuelve `key_id`, una huella SHA-256 de la representación DER de la clave pública.

## Verificación reproducible

Consulta los [resultados de verificación del 11 y 12 de diciembre de 2026](verification/2026-12-11-post-quantum-agents.md) de ambas ediciones.

Las pruebas permanentes de `Tlamatini/agent/test_pqc_crypto.py` comprueban el motor real y su respuesta a entradas incorrectas. `Tlamatini/agent/test_pqc_lifecycle.py` comprueba procesos reales. `Tlamatini/agent/test_pqc_integration.py` y `Tlamatini/agent/test_pqc_surface_documentation.py` revisan el catálogo, las asignaciones de campos, los archivos del paquete y la documentación.

Desde una consola visible verificada, ejecuta `scripts/run_pqc_regressions.py` con una base de datos aislada. Usa `scripts/sync_pqc_backend.py --check` para comparar las seis copias del motor de KyberKeyGen.

```powershell
.\python\python.exe scripts/sync_pqc_backend.py --check
.\python\python.exe scripts/run_pqc_regressions.py
```

Ejecuta `scripts/pqc_agents_visible.py` para probar el panel en Chrome visible con una instalación y una base de datos aisladas. Confirma la visibilidad mediante las capturas de Shoter. La prueba revisa la paleta, los seis diálogos, las conexiones, la opción de deshacer, los archivos `.flw` guardados, Parametrizer y las operaciones criptográficas. Consulta los resultados en `Temp/pqc-agents-visible`.

El directorio de agentes y el inventario del código fuente incluyen las plantillas y los archivos `pqc_backend.py` correspondientes. `build.py` comprueba los módulos ML-KEM, ML-DSA, X.509 y CMS del Python incluido. La verificación de la aplicación empaquetada requiere compilarla e instalarla por separado.

`scripts/pqc_chat_visible.py` comprueba las seis herramientas de chat con un modelo real y el informe de ejecución activado. Sus siete solicitudes prueban ambos tipos de claves y los otros cinco agentes. Compara las tablas del informe con las filas `ChatAgentRun`, la configuración de ejecución, los resultados INI y los archivos generados. Cualquier discrepancia devuelve un código de salida distinto de cero.

Después de la prueba del panel, sustituye `<id>` por el identificador de su entorno aislado. `--start-server` usa ese entorno con `CONFIG_PATH`, `PYTHON_HOME` y `PYTHONNOUSERSITE=1` independientes. Rechaza los puertos ocupados, restaura el registro de descubrimiento solo si lo escribió la instancia de prueba y detiene únicamente su servidor y los procesos secundarios registrados. Sin esta opción, se conecta a un servidor aislado que ya esté activo en el puerto 8001 y lo deja en ejecución.

```powershell
$env:PYTHONNOUSERSITE = "1"
.\python\python.exe scripts/pqc_chat_visible.py --start-server --runtime "Temp/pqc-agents-visible/runtime-<id>" --credentials "Temp/pqc-agents-visible/login.json" --timeout 600 --hold 10
```

Ejecuta desde la raíz del repositorio en una consola verificada en primer plano. En `Temp/pqc-chat-visible`, revisa `console-waiting.png` y `browser-waiting.png` antes de crear `console.confirmed` y `browser.confirmed`, respectivamente. Mantén en privado `login.json`. Consulta `latest-run.json` y la carpeta `run-<id>` correspondiente. Las preguntas diarias de `.claude` y `.gemini` evalúan el texto de las respuestas por separado.

### Importar un flujo anterior

Ejecuta `.\python\python.exe -u scripts/pqc_agents_visible.py --names-only` para la
prueba específica en Chrome. Usa `Temp/pqc-generator-names` para verificar la
consola y el navegador visibles. La prueba carga los dos generadores, guarda una
copia y vuelve a abrirla. Conserva intacto el archivo original y no genera claves
del formato anterior.

Tras regenerar el dosier, la presentación y el atlas de arquitectura, ejecuta
`.\python\python.exe scripts/check_pqc_documentation.py`. Consulta el inventario
y la cobertura en `Temp/pqc-documentation/audit.json`.

## Fuentes normativas

- [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)
- [RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html)
- [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9882](https://www.rfc-editor.org/rfc/rfc9882.html)
- [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)
- [RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html)
