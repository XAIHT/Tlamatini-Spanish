"""Tlamatini-Controller: su fila de agente, su herramienta de chat y dos tarjetas del catálogo."""

from django.db import migrations

AGENT = "Tlamatini-Controller"
TOOL = "Chat-Agent-Tlamatini-Controller"

# (category, sort_rank, text)
PROMPTS = (
    ("getting_started", 45, (
        "**Revisar mis créditos y casillas**\n"
        "Usa chat_agent_tlamatini_controller en una sola llamada. Lee los créditos de Usage y después el estado de esta página.\n"
        "No cambies nada.\n"
        "Dime los créditos disponibles, cuándo se renuevan y qué casillas están activas.\n"
        "Termina con END-RESPONSE."
    )),
    ("getting_started", 46, (
        "**Cambiar mi modelo de razonamiento si tengo créditos**\n"
        "[[ Modelo nuevo — OPCIONAL, predeterminado: solo dime el actual ]]\n"
        "[[ Créditos necesarios — OPCIONAL, predeterminado: 100 ]]\n"
        "Usa el valor predeterminado de lo que quede sin llenar. No preguntes.\n"
        "Usa chat_agent_tlamatini_controller en una sola llamada. Lee los créditos de Usage.\n"
        "Después lee el modelo Chained reasoning en Config > Models.\n"
        "Pon el modelo nuevo solo si escribí uno y tengo más créditos de los necesarios. No cambies nada más.\n"
        "Dime los créditos, el modelo de antes y el de ahora. Si algo no se hizo, explica por qué.\n"
        "Termina con END-RESPONSE."
    )),
)


def seed(apps, schema_editor):
    """Siempre encendido, también en Compact mode: este agente nunca se bloquea (compact_mode.ALWAYS_ON_*)."""
    for model, label in (("Agent", AGENT), ("Tool", TOOL)):
        table = apps.get_model("agent", model)
        prefix = model.lower()
        rows = table.objects.filter(**{prefix + "Description": label})
        if rows.exists():
            rows.update(**{prefix + "Content": "true"})
            continue
        primary_key = "id" + model
        number = (table.objects.order_by("-" + primary_key).values_list(primary_key, flat=True).first() or 0) + 1
        table.objects.create(**{
            primary_key: number,
            prefix + "Name": f"{prefix}-{number}",
            prefix + "Description": label,
            prefix + "Content": "true",
        })

    prompts = apps.get_model("agent", "Prompt")
    for category, rank, content in PROMPTS:
        if prompts.objects.filter(promptContent=content).exists():
            continue
        number = (prompts.objects.order_by("-idPrompt").values_list("idPrompt", flat=True).first() or 0) + 1
        prompts.objects.create(idPrompt=number, promptName=f"prompt-{number}",
                               promptContent=content, category=category, sort_rank=rank)


def unseed(apps, schema_editor):
    apps.get_model("agent", "Agent").objects.filter(agentDescription=AGENT).delete()
    apps.get_model("agent", "Tool").objects.filter(toolDescription=TOOL).delete()
    apps.get_model("agent", "Prompt").objects.filter(
        promptContent__in=[content for _, _, content in PROMPTS],
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("agent", "0233_ui_preferences")]
    operations = [migrations.RunPython(seed, unseed)]
