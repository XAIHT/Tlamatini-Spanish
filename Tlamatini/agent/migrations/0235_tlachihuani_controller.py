"""Tlachihuani-Controller: su fila de agente, su herramienta de chat y tres tarjetas del catálogo."""

from django.db import migrations

AGENT = "Tlachihuani-Controller"
TOOL = "Chat-Agent-Tlachihuani-Controller"

# (categoría, orden, texto). Las tres solo leen o preparan: nada empieza por sí solo.
PROMPTS = (
    ("getting_started", 47, (
        "**Conectar mi teléfono, paso a paso**\n"
        "Usa chat_agent_tlachihuani_controller en una sola llamada: check phone.\n"
        "Después dime lo primero que falta, con palabras sencillas. Una sola instrucción.\n"
        "Espera a que yo diga \"listo\" antes de darme la siguiente.\n"
        "Nunca me pidas una contraseña ni una llave.\n"
        "Termina con END-RESPONSE."
    )),
    ("getting_started", 48, (
        "**Preparar un gesto con la mano**\n"
        "[[ Qué debe hacer el gesto — OPCIONAL, predeterminado: cerrar la ventana activa ]]\n"
        "[[ Cómo quiero mover la mano — OPCIONAL, predeterminado: mano abierta y después puño cerrado, con la mano izquierda ]]\n"
        "Usa el valor predeterminado de lo que quede sin llenar. No preguntes.\n"
        "Usa chat_agent_tlachihuani_controller en una sola llamada. Lee guide gestures, y después crea el gesto y guárdalo.\n"
        "Déjalo apagado. Dime su nombre, sus etapas y cómo probarlo en Practice.\n"
        "Termina con END-RESPONSE."
    )),
    ("getting_started", 49, (
        "**¿Qué puede hacer Tlachihuani en esta computadora?**\n"
        "Usa chat_agent_tlachihuani_controller en una sola llamada: status y después list abilities. No cambies nada.\n"
        "Dime en pocas palabras qué partes están en marcha y cinco cosas que podría pedirte que hagas con ellas.\n"
        "Termina con END-RESPONSE."
    )),
)


def _compact(apps):
    """En Compact mode una fila nueva empieza apagada, como la de cualquier otro agente nuevo."""
    return apps.get_model("agent", "CompactState").objects.filter(pk=1, active=True).exists()


def seed(apps, schema_editor):
    flag = "false" if _compact(apps) else "true"
    for model, label in (("Agent", AGENT), ("Tool", TOOL)):
        table = apps.get_model("agent", model)
        prefix = model.lower()
        if table.objects.filter(**{prefix + "Description": label}).exists():
            continue
        primary_key = "id" + model
        number = (table.objects.order_by("-" + primary_key).values_list(primary_key, flat=True).first() or 0) + 1
        table.objects.create(**{
            primary_key: number,
            prefix + "Name": f"{prefix}-{number}",
            prefix + "Description": label,
            prefix + "Content": flag,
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
    dependencies = [("agent", "0234_tlamatini_controller")]
    operations = [migrations.RunPython(seed, unseed)]
