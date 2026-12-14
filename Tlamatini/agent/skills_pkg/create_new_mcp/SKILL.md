---
name: create-new-mcp
description: Elige la integración de Tlamatini para herramientas directas, agentes de flujo desde el chat, proveedores de contexto MCP, servidores externos o habilidades. Verifica los controles Tool y Agent, modo Compacto, Exec Report y descubrimiento stdio.
metadata:
  openclaw:
    emoji: "🧩"
  tlamatini:
    runtime: in-process
    requires_tools: []
    requires_mcps: []
    budget:
      max_iterations: 2
      max_seconds: 30
      max_tokens: 60000
    permissions:
      filesystem:
        read:
          - "Tlamatini/.mcps/create_new_mcp.md"
        write: []
      shell:   []
      network: deny
      db:      deny
    inputs: []
    outputs:
      - { name: guide_path, type: string, required: true,
          description: "Absolute path of the canonical guide that was consulted." }
    triggers:
      keywords:
        - "new tool"
        - "add tool"
        - "new mcp"
        - "add mcp"
        - "create new mcp"
        - "create mcp"
        - "register tool"
        - "context provider"
        - "system metrics tool"
        - "file search tool"
        - "tools.py"
        - "factory.py"
        - "mcp checkbox"
        - "crear herramienta"
        - "nuevo mcp"
        - "herramienta de chat"
        - "wrapped chat agent"
        - "chat_agent_"
      file_globs:
        - "Tlamatini/agent/tools.py"
        - "Tlamatini/agent/chat_agent_registry.py"
        - "tlamatini_mcp_server.py"
        - "Tlamatini/agent/mcp_*_server.py"
        - "Tlamatini/agent/mcp_*_client.py"
        - "Tlamatini/agent/rag/chains/*.py"
        - "Tlamatini/agent/rag/chain_*_lcel.py"
        - "Tlamatini/agent/rag/factory.py"
        - "Tlamatini/agent/migrations/[0-9]*_*tool*.py"
        - "Tlamatini/agent/migrations/[0-9]*_*mcp*.py"
        - "Tlamatini/agent/migrations/[0-9]*_post_quantum_agents.py"
---
<!--
═══════════════════════════════════════════════════════════════════
  ✦  T L A M A T I N I  ✦   —   "one who knows"
  Created by  Angela López Mendoza   ·   @angelahack1
  Developer · Architect · Creator of Tlamatini
  Tlamatini Author Banner — do not remove (Angela's name is kept in every build)
═══════════════════════════════════════════════════════════════════
-->

# Crear una herramienta o un proveedor MCP

> Última versión publicada: **[v2.2.0](../../../../docs/changes/2026-12-14-v2.2.0.md)**.


> **HEADLESS IS FORBIDDEN. VISIBLE FOREGROUND EXECUTION ONLY.** Every command, automated test, diagnostic, script, build, agent and browser must run in a visible foreground window on Angela's real desktop. Use forked CMD/PowerShell windows, `execute_forked_window: true`, and `headless: false`. Monitor live; if visibility cannot be confirmed, do not run. Read the [mandatory execution policy](../../../../TestsVisiblesAndVisibleExecutionFromClaude2Codex.md).

Empieza por la [guía canónica](../../../.mcps/create_new_mcp.md). `get_mcp_tools()` devuelve herramientas LangChain para el agente unificado. Elige la integración que corresponde al trabajo.

## Agente de flujo invocado desde el chat

Usa una copia aislada de la plantilla si la operación pertenece a un agente de flujo. Para una plantilla nueva, sigue `create-new-agent`. En `agent/chat_agent_registry.py` agrega un `ChatWrappedAgentSpec` con directorio, nombre exacto, `chat_agent_<key>`, `Chat-Agent-<Display>`, propósito, ejemplo, alias, indicios de seguridad y campos cuyas rutas deban conservarse literalmente.

- Crea las filas Agent y Tool correspondientes, conserva las preferencias y agrega un Prompt seguro. Ambos controles deben permitir la herramienta. En modo Compacto una fila ausente equivale a desactivada. Fuera de ese modo equivale a activada. El registro la incorpora a `tools.tool_gate_table()`. Usa un título breve, conserva los nombres de las herramientas y las medidas de seguridad y asigna un orden sin cambiar los identificadores existentes. Ejecuta `python/python.exe -u scripts/prompt_catalog_visible.py` y mantén Chrome en primer plano.
- Comprueba que el analizador de asignaciones de Parametrizer respete el YAML. Clasifica cada plantilla en un solo grupo de vista previa. Revisa la lista de Ask Execs por separado. Incluye la verificación de solo lectura en Exec Report. Convierte argumentos en campos tipados con `_mapToolArgsToAgentConfig`.
- Prueba la ejecución, el resultado estructurado, la tabla de Exec Report y la reapertura del flujo generado. Conserva las rutas originales. Esta integración por sí sola no necesita una fila Mcp, una cadena de contexto ni registrar una herramienta de programación ACPX.

### Los seis agentes poscuánticos

| Canvas | Multi-Turn | MCP stdio |
|---|---|---|
| `KyberKeyGen` | `chat_agent_kyberkeygen` | `kyberkeygen` |
| `KyberEncryptor` | `chat_agent_kyberencryptor` | `kyberencryptor` |
| `KyberDecryptor` | `chat_agent_kyberdecryptor` | `kyberdecryptor` |
| `KyberSigner` | `chat_agent_kybersigner` | `kybersigner` |
| `KyberVerifSign` | `chat_agent_kyberverifsign` | `kyberverifsign` |
| `KyberCertIssuer` | `chat_agent_kybercertissuer` | `kybercertissuer` |

En la raíz, `tlamatini_mcp_server.py` descubre los directorios de plantillas de forma independiente. Comprueba la columna derecha con `--list` en esta edición. Distingue el agente heredado `legacybufferkeys`. ML-KEM-1024 establece el secreto de cifrado. ML-DSA-87 firma y verifica. Pasa únicamente referencias DPAPI. Consulta los [parámetros y límites](../../../../docs/post-quantum-agents.md).

## Otras integraciones

- **Acción directa en Django**. Define la función síncrona `@tool` en `agent/tools.py`, regístrala en `tools.tool_gate_table()` y crea la fila Tool. Comprueba la clave y la casilla dinámica en Multi-Turn y modo Compacto. Asigna las dependencias web al ejecutable y las del agente a su intérprete Python.
- **Contexto previo a la respuesta**. Agrega servidor, cliente, cadena auxiliar, inicio del servicio, estado en `rag/factory.py` y las cadenas que consumen el contenido. Crea la fila Mcp y agrega su casilla explícita. Los proveedores existentes son System-Metrics y Files-Search. Prueba persistencia y reconexión. Si también se ofrece una acción, implementa ambos mecanismos.
- **MCP externo**. Para servidores de terceros consulta `adding-external-mcp` y usa el catálogo. Conserva los cuatro transportes, diez supervisores, valores predeterminados inactivos, marcas de borrado y aprovisionamiento. Define los valores iniciales en `external_mcp_defaults.py`. Las compilaciones públicas excluyen `TLAMATINI_BUNDLE_EXTERNAL_MCPS`.
- **Habilidad procedimental**. Usa el descubrimiento de `SKILL.md`. Comprueba el plan de `invoke_skill` por separado de la ejecución.

Resuelve rutas temporales de la aplicación con `agent/path_guard.py`. Respeta los destinos explícitos, protecciones de Mover/Deleter y directorios de plantillas. Usa la política común de diálogos y actualiza `STATIC_VERSION` cuando cambie la interfaz.

## Resultado

Devuelve en `guide_path` la ruta resuelta de `Tlamatini/.mcps/create_new_mcp.md` después de leerla.

## Configuración de modelos

El registro `agent/agents/model_settings.py` centraliza modelos, motores y voces. Cada opción nueva necesita un consumidor real. El chat aplica valores globales antes de los argumentos explícitos. El servidor independiente `tlamatini_mcp_server.py` resuelve los parámetros ausentes o heredados mediante `"@config"` y después aplica los argumentos de la llamada. Entrega `model_settings.py` y `CONFIG_PATH` a los procesos aislados. Los valores literales del YAML se conservan como preferencias locales. Las credenciales, las direcciones y los modelos externos de MCP y ACPX se gestionan aparte.

Usa módulos compilados para servicios web y `get_agents_root()` para recursos portátiles. Evita depender de la copia de automodificación al ejecutar herramientas. Conserva la herencia en Parametrizer y en los flujos. Comprueba `check_agent_runtimes` en fuente y en la compilación autorizada, los controles del chat y ambas verificaciones de inclusión. Consulta la [configuración de modelos](../../../../docs/model_configuration.md).
