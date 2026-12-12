# Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1
"""Frozen guard corrections on top of the compact catalog. No live database access on import."""
from dataclasses import replace

from . import prompt_catalog_v1 as v1

# Exact stock pairs make rollback independent of local edits or a model.
CORRECTIONS = {
    7: (
        (
            'Muestra el uso actual de CPU, memoria y disco y el espacio libre.'
        ),
        (
            'Muestra el uso actual de CPU y memoria y el espacio libre en disco.'
        ),
    ),
    82: (
        (
            '[[ Referencia local a las credenciales ]]\n'
            "Si falta, pídela. Parametriza la plantilla Telegrammer con sus valores api_id y api_hash, chat_id='Me', message='Telegrammer parametrized and launched'. No reveles secretos."
        ),
        (
            '[[ Referencia local a las credenciales ]]\n'
            'Si falta, pide solo el alias local. Sin secretos ni envíos.\n'
            "Parametriza la plantilla Telegrammer con contact_name='me', message='Listo'"
        ),
    ),
    103: (
        (
            "Ejecuta el wizard PRIMER CONTACTO GUIADO CON ACPX &amp; SKILLS - un recorrido seguro, de sólo lectura, que me lleve de 'nunca he tocado ACPX' a 'sé exactamente qué está instalado en esta máquina y qué puedo correr después'.\n"
            '\n'
            'Antes de enviar: marca la casilla Multi-Turn y la casilla Paso a paso. Marca también ACPX (este wizard lee el runtime de ACPX). Deja Ask Execs, Exec report y Add internet context sin marcar.\n'
            '\n'
            'REGLAS DEL MODO PASO A PASO - síguelas estrictamente:\n'
            '- Haz exactamente UNA acción, luego DETENTE y ESPÉRAME.\n'
            '- Después de cada acción, muéstrame: (a) qué acabas de correr, (b) el resultado corto en palabras claras, y (c) las palabras exactas que debo responder para continuar (siempre la sola palabra LISTO, a menos que necesites una respuesta real de mí).\n'
            '- NUNCA corras dos pasos en un mensaje. NUNCA te saltes adelante porque un paso se vio fácil. NUNCA supongas mi respuesta.\n'
            '- Todo en este wizard es de SÓLO LECTURA. NO hagas spawn de ningún CLI externo hijo, NO escribas, muevas ni borres ningún archivo, NO mandes ningún mensaje, NO corras ningún comando de shell. Si alguna vez crees que necesitas hacerlo, DETENTE y pregúntame primero.\n'
            '- Usa SÓLO estos tools: chat_agent_mcp_doctor, acp_doctor, list_acp_agents, list_skills, invoke_skill. Nada más.\n'
            '\n'
            'Aquí está el wizard, una acción por turno:\n'
            '\n'
            'ACTION 1 - ¿Mi catálogo de External MCP está sano?\n'
            'Llama a chat_agent_mcp_doctor con el request "Run MCP Doctor with server_key=\'\'" (un server_key vacío diagnostica CADA servidor catalogado). Lee el JSON que devuelve y el bloque INI_SECTION_MCP_DOCTOR del log_excerpt. Dime, en a lo más cuatro líneas cortas: el catalog_path, el status general, cuántos servidores están catalogados, y si alguno de ellos está bloqueado ahora mismo. Luego pídeme que responda LISTO.\n'
            '\n'
            'ACTION 2 - ¿El runtime de ACPX está vivo?\n'
            'Llama a acp_doctor. Dime en a lo más cuatro líneas cortas: si ok es true o false, el permissionMode activo, el stateDir, y - si corrió un probe - qué agent_id se probó. Si ok es false, di claramente que el runtime de ACPX está arriba pero ningún CLI de coding-agent externo está instalado todavía, y que esto es normal y no un error. Luego pídeme que responda LISTO.\n'
            '\n'
            'ACTION 3 - ¿Qué agents externos de verdad resuelven en ESTA máquina?\n'
            "Llama a list_acp_agents. Muéstrame una tabla HTML pequeña titulada 'ACPX agents on this machine' con las columnas agent_id, command, transport y resolvable_here, celdas del cuerpo claras (background:#ffffff;color:#0f172a). Luego di una oración nombrando qué agent_ids podría yo hacer spawn hoy, o di 'none yet' si la columna resolvable es false en todas. Luego pídeme que responda LISTO.\n"
            '\n'
            'ACTION 4 - ¿Qué skills ya tengo?\n'
            "Llama a list_skills sin filtro. Muéstrame una tabla HTML pequeña titulada 'Skill catalog' con las columnas name, description y runtime. Luego di una oración nombrando cuáles de ellos corren en proceso (sin CLI externo) versus cuáles necesitan ACPX. Luego pídeme que responda LISTO.\n"
            '\n'
            'ACTION 5 - Prueba que un skill de verdad corre.\n'
            'Llama a invoke_skill con skill_name \'summarize\' y args_json \'{"text":"ACPX is Tlamatini runtime for spawning external coding-agent CLIs as child processes, talking to them over stdin and stdout, persisting the conversation as an NDJSON transcript, and brokering the whole thing to the LLM as twelve tools. Skills are markdown SKILL.md packages the LLM invokes by name through list_skills and invoke_skill.",""target_words":35}\'. Cita el summary que devuelva tal cual. Luego pídeme que responda LISTO.\n'
            '\n'
            'ACTION 6 - Deja que un skill elija un agent por mí.\n'
            'Llama a invoke_skill con skill_name \'acp-router\' y args_json \'{"intent":"review a Python codebase and explain its architecture"}\'. Dime qué agent_id recomendó, y si ese agent_id era resolvable en la ACTION 3. Luego pídeme que responda LISTO.\n'
            '\n'
            'ACTION 7 - Briefing final.\n'
            'No llames a ningún tool. Escríbeme un briefing de cierre corto con exactamente tres partes:\n'
            '1) LISTOS PARA CORRER YA - qué prompts de esta sección ACPX, Skills y MCPs puedo correr hoy con lo que está instalado (los de sólo skills y sólo doctor).\n'
            '2) NECESITAN UNA INSTALACIÓN PRIMERO - qué prompts necesitan un CLI de coding-agent externo, y nombra el único CLI que debo instalar primero según lo que recomendó la ACTION 6.\n'
            '3) EL ÚNICO COMANDO - el comando de instalación exacto para ese CLI, impreso para que yo lo copie. NO lo corras tú; yo lo corro.\n'
            'Luego detente.\n'
            '\n'
            'Cierra con END-RESPONSE.\n'
            "CONTRATO DEL SKILL: invoke_skill puede devolver status='planned': solo entregó un plan, no ejecutó ni creó archivos. Sigue plan.body con plan.requires_tools dentro de los permisos disponibles; si falta una herramienta, informa el bloqueo. Solo reporta completed y entregables con evidencia real. Serializa args_json como JSON válido, sin comentarios ni texto explicativo dentro."
        ),
        (
            'Guíame por ACPX y las habilidades en modo Paso a paso. Mantén activos Multi-Turn, ACPX y Exec report. Conserva mis permisos y deja desactivado el contexto de internet.\n'
            '\n'
            "Haz una acción por turno. Explica brevemente qué hiciste y qué obtuviste. Pídeme que responda LISTO y espera antes de continuar. No omitas pasos ni supongas mi respuesta. El recorrido es de solo lectura. No abras sesiones de agentes externos, instales programas, ejecutes comandos ni modifiques archivos o ajustes. No envíes mensajes externos. Si necesitas más permisos, detente y pregúntame. Usa solo chat_agent_mcp_doctor, acp_doctor, list_acp_agents, list_skills e invoke_skill. Si recibes status='planned', revisa el plan sin ejecutarlo ni atribuirle resultados.\n"
            '\n'
            '1. Llama a chat_agent_mcp_doctor con request "Run MCP Doctor with server_key=\'\'". Del resultado y del bloque INI_SECTION_MCP_DOCTOR de log_excerpt, indica catalog_path, estado, cantidad de servidores y bloqueos. Omite secretos.\n'
            '2. Llama a acp_doctor con deep=false. Informa ok, message y el agente de prueba si aparece. El valor de ok por sí solo no identifica los permisos ni los clientes instalados.\n'
            '3. Llama a list_acp_agents. Combina el resultado con details del paso anterior por agent_id. Presenta una tabla con agent_id, command, transport y resolvable. Localizar un programa no acredita que tenga acceso ni cuota.\n'
            '4. Llama a list_skills sin filtro. Presenta una tabla con name, description y runtime. Explica qué habilidades entregan planes locales y cuáles requieren un agente externo.\n'
            '5. Consulta invoke_skill con skill_name=\'summarize\', args_json=\'{"text":"ACPX gestiona agentes externos. Tlamatini permite consultar las habilidades y revisar sus planes antes de actuar.","target_words":35}\'. Explica qué resultado se espera y qué herramienta falta, si corresponde. Un plan no es un resumen.\n'
            '6. Consulta invoke_skill con skill_name=\'acp-router\', args_json=\'{"harness":"gemini","task":"Explicar la arquitectura de un proyecto de Python"}\'. Compara el cliente solicitado con el paso 3. No solicites sesiones nuevas.\n'
            '7. Sin herramientas, termina con tres apartados breves. Indica qué puedo hacer hoy, qué tareas requieren un cliente y un comando de instalación verificado que yo pueda copiar si hace falta. Si no lo puedes verificar, dilo. Déjalo sin ejecutar. Cierra con END-RESPONSE.'
        ),
    ),
}


def _index():
    revisions = dict(v1.REVISIONS)
    for key, rev in v1.REVISIONS.items():
        if rev.seed_id in CORRECTIONS:
            old, new = CORRECTIONS[rev.seed_id]
            if v1._digest(old) != rev.after:
                raise ValueError(f"Wrong starting text for prompt {rev.seed_id}")
            revisions[key] = replace(rev, after=v1._digest(new))
    return revisions


REVISIONS = _index()


def revised(content, revision, reverse=False):
    """Round-trip a pre-compact card through both shipped text revisions."""
    if revision.seed_id not in CORRECTIONS:
        return v1.revised(content, revision, reverse)
    old, new = CORRECTIONS[revision.seed_id]
    base = next(r for r in v1.REVISIONS.values() if r.seed_id == revision.seed_id)
    if reverse:
        return v1.revised(old, base, True) if content == new else content
    return new if v1._digest(content) == base.before else content


def title_for(category, rank, content):
    rev = REVISIONS.get((category, rank))
    if rev and content and v1._digest(content) == rev.after:
        return rev.title
    return v1.title_for(category, rank, content)


def apply_corrections(apps, schema_editor, reverse=False):
    rows = apps.get_model("agent", "Prompt").objects.using(schema_editor.connection.alias)
    # All affected cards were seeded by fixed ID. Never select a renamed,
    # hidden, moved, duplicated or locally edited card by content alone.
    for (category, rank), rev in REVISIONS.items():
        if rev.seed_id not in CORRECTIONS:
            continue
        old, new = CORRECTIONS[rev.seed_id]
        if reverse:
            old, new = new, old
        rows.filter(pk=rev.seed_id, promptName=rev.legacy_name or f"prompt-{rev.seed_id}",
                    hidden=False, category=category, sort_rank=rank,
                    promptContent=old).update(promptContent=new)
