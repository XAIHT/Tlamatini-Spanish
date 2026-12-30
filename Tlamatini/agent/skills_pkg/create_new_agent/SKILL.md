---
name: create-new-agent
description: Consulta la guía de nueve pasos antes de crear o renombrar un agente de flujo. Incluye plantillas, nombres, filas Agent y Tool, conexiones, Parametrizer, generación de flujos, automodificación y actualización.
metadata:
  openclaw:
    emoji: "📘"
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
          - "Tlamatini/.agents/workflows/create_new_agent.md"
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
        - "new agent"
        - "add agent"
        - "create agent"
        - "scaffold agent"
        - "create new agent"
        - "add a workflow agent"
        - "register a new ACP agent"
        - "agent contract"
        - "agent migration"
        - "agentDescription"
        - "crear agente"
        - "nuevo agente"
      file_globs:
        - "Tlamatini/agent/agents/**/*"
        - "Tlamatini/agent/migrations/[0-9]*.py"
        - "Tlamatini/agent/static/agent/js/acp-*.js"
        - "Tlamatini/agent/static/agent/css/agentic_control_panel.css"
---
<!--
═══════════════════════════════════════════════════════════════════
  ✦  T L A M A T I N I  ✦   —   "one who knows"
  Created by  Angela López Mendoza   ·   @angelahack1
  Developer · Architect · Creator of Tlamatini
  Tlamatini Author Banner — do not remove (Angela's name is kept in every build)
═══════════════════════════════════════════════════════════════════
-->

# Crear un agente de flujo

> Última versión publicada: **[v2.5.0](../../../../docs/changes/2026-12-29-v2.5.0.md)**.


> **HEADLESS IS FORBIDDEN. VISIBLE FOREGROUND EXECUTION ONLY.** Every command, automated test, diagnostic, script, build, agent and browser must run in a visible foreground window on Angela's real desktop. Use forked CMD/PowerShell windows, `execute_forked_window: true`, and `headless: false`. Monitor live; if visibility cannot be confirmed, do not run. Read the [mandatory execution policy](../../../../TestsVisiblesAndVisibleExecutionFromClaude2Codex.md).

Consulta `create-new-agent` para conocer el contrato y `tlamatini-new-acp-agent` para planear su implementación. Parte de la [guía canónica](../../../.agents/workflows/create_new_agent.md). Aquí las rutas que empiezan con `agent/` son relativas a `Tlamatini/`.

## Nueve pasos para un agente de flujo

1. Registra el nombre exacto en `agent/services/agent_paths.py::display_name_from_agent_type` antes de crear las filas. En `agent/agents/<name>/` crea `<name>.py` y `config.yaml`. Sigue el arranque de Shoter. Establece `FOR_DISABLE_CONSOLE_CTRL_HANDLER=1` antes de importar bibliotecas externas y revisa `_IS_REANIMATED` antes de configurar los registros. Al reanudar conserva el registro anterior. Crea el PID al iniciar y retíralo en `finally`. Espera a que terminen los agentes de destino antes de iniciarlos de nuevo.
2. Agrega la vista autenticada y su ruta en `agent/views.py` y `agent/urls.py`. Valida la sesión y el directorio, permite conectar y desconectar en ambos sentidos y conserva el resto del YAML.
3. Crea la fila `Agent` con el nombre exacto. Revisa el grafo de migraciones de cada edición. Conserva preferencias e identificadores existentes.
4. Define un degradado único de cuatro colores y sus reglas normal y hover en `agentic_control_panel.css`. La barra lateral hereda el estilo mediante `applyAgentToolIconStyle`.
5. Revisa las conexiones en `acp-agent-connectors.js`, `acp-canvas-core.js`, `acp-canvas-undo.js` y `acp-file-io.js`. Respeta la puntuación. Prueba el diálogo, las ediciones, deshacer, rehacer, guardar y volver a abrir un archivo `.flw`.
6. En `agentic_skill.md` de FlowCreator, incluye parámetros, capacidades y selección. En `monitoring-prompt.pmt` de FlowHypervisor, documenta tiempos, mensajes, errores y silencios esperados. Mantén conexiones, ciclo de vida, campos protegidos y resultados en `agent/services/agent_contracts.py`. Emite una sección `INI_SECTION_<TYPE>` completa y atómica tanto al terminar como al rechazar. Parametrizer obtiene sus fuentes del catálogo generado.
7. Actualiza la fila exacta de `agents_descriptions.md`, README, Book, `agent/Tlamatini.md` y los manuales pertinentes. Para Multi-Turn sigue `create-new-mcp`. Registra un `ChatWrappedAgentSpec`, la fila Tool `Chat-Agent-<Display>` y un Prompt seguro. Verifica ambos controles, vista previa, Exec Report y conversión de argumentos tipados en `_mapToolArgsToAgentConfig`. Usa un título breve, conserva los nombres de las herramientas y las medidas de seguridad y asigna un orden sin cambiar los identificadores existentes. Ejecuta `python/python.exe -u scripts/prompt_catalog_visible.py` y mantén Chrome en primer plano.
8. Ejecuta las regresiones, Ruff, ESLint y las pruebas con navegador visible. Comprueba migraciones pendientes y regenera el catálogo según se indica abajo.
9. Verifica por separado la automodificación y la actualización. Revisa `copy_source_assets.py`, archivos de ejecución, entrega de migraciones y dependencias de cada intérprete en `build.py`. Ejecuta `sweep_self_modify.py` y `sweep_self_update.py`. Distingue las pruebas de código fuente de las de instalación.

## Ejemplo poscuántico

Distingue `KyberKeyGen` (`kyberkeygen`) de `LegacyBufferKeys` heredado (`legacybufferkeys`). `KyberEncryptor` y `KyberDecryptor` usan ML-KEM-1024 para establecer el secreto. `KyberSigner`, `KyberVerifSign` y `KyberCertIssuer` emplean ML-DSA-87 para las firmas. Pasa únicamente referencias protegidas a claves privadas. Consulta los [parámetros y pruebas](../../../../docs/post-quantum-agents.md).

## Precauciones de implementación

- Respeta los campos de conexión. `source_agents` observa entradas, `target_agents` inicia destinos y `output_agents` conserva conexiones especiales de Stopper, Ender y Cleaner. Consulta los casos particulares en la guía canónica.
- Guarda archivos temporales en `TLAMATINI_TEMP` dentro de la aplicación y plantillas en `TLAMATINI_TEMPLATES`. Mantén los destinos explícitos, las protecciones de Mover/Deleter y el alcance de borrado.
- Reutiliza `dialog_theme.css` y `dialog_policy.js`. Comprueba `ACP.canEdit()`, compensa `ACP.zoom`, usa `LONG_OPERATION_DISABLED_MENU_BUTTONS` y `restoreMenuControlsAfterOperation()`, y actualiza `STATIC_VERSION` si cambia la interfaz.

## Resultado

Devuelve en `guide_path` la ruta resuelta de `Tlamatini/.agents/workflows/create_new_agent.md` después de leerla. La planificación por sí sola no acredita instalación ni pruebas.

## Comprobaciones de flujos, modelos y empaquetado

- Regenera `agent/agents/flowcreator/flow_catalog.json` con `python scripts/update_flow_catalog.py` y repite con `--check`. Contrasta conexiones y ciclo de vida con el [inventario](../../../../docs/agent-coverage.md). Declara las entradas de Ender aparte de su lista de terminación. Distingue las salidas L/G de Counter. Parametrizer exige una fuente, un destino y `_parametrizer_mappings` válidos. Verifica la geometría antes de enviar entradas al escritorio. `input_sent` solo acredita entrega.
- Para modelos, motores y voces sigue la [configuración de modelos](../../../../docs/model_configuration.md). Cada entrada de `model_settings.py::FIELDS` necesita un consumidor real. Respeta `"@config"`, los valores explícitos y los vacíos opcionales. Aplica argumentos de chat después de resolver los valores heredados. Localiza el módulo portátil mediante `get_agents_root()` y `CONFIG_PATH`. Mantén los agentes portátiles independientes de Django.
- Para servicios persistentes consulta [Terminater](../../../../docs/terminater.md) y su API local con token. Incluye los módulos web y el comando de verificación en el ejecutable. Conserva los motores portátiles con la plantilla. Distingue el estado semántico del código de salida. Comprueba `check_agent_runtimes` en fuente y en una compilación autorizada sin depender de la copia para automodificación.
- Para un agente que recibe pasos o maneja otro programa usa [Tlachihuani-Controller](../../../../docs/tlachihuani-controller.md) como ejemplo. Prueba Parametrizer como su origen y como su destino: el texto de otro agente nunca debe convertirse en un paso. Aparta su revisión de compilación del programa instalado en la computadora que compila.
