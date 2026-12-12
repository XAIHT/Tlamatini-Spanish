# Tlamatini Author Banner — Created by Angela López Mendoza · @angelahack1
"""Seed six standardized PQC agents, matching tools and safe catalog examples.

Keeps legacy Kyber agents distinct. Appends identities without renumbering any
existing row and respects Compact mode. Reverse removes only these named seeds.
"""
from django.db import migrations


AGENTS = ("KyberKeyGen", "KyberEncryptor", "KyberDecryptor", "KyberSigner", "KyberVerifSign", "KyberCertIssuer")

PROMPTS = (
    (141, (
        "Tlamatini, ejecuta la **demostración de pares de claves KyberKeyGen**.\n"
        "[[ directorio absoluto de salida -- OBLIGATORIO ]]\n"
        "Si falta ese dato, pídemelo antes de ejecutar. Usa chat_agent_kyberkeygen con "
        "key_type='ML-KEM-1024', key_label='demo_recipient' y output_dir igual al directorio "
        "indicado. Crea archivos nuevos; si alguno existe, informa el rechazo y pide otra etiqueta. "
        "Informa algorithm, public_key_path, private_key_ref y key_id devueltos. Nunca imprimas, leas "
        "al chat ni copies bytes privados. La referencia DPAPI pertenece a la cuenta Windows actual. "
        "Activa Multi-Turn y Exec report. Termina con END-RESPONSE."
    )),
    (145, (
        "Tlamatini, ejecuta la **demostración de cifrado KyberEncryptor**.\n"
        "[[ archivo de entrada absoluto existente -- OBLIGATORIO ]]\n"
        "[[ ruta PEM pública ML-KEM-1024 devuelta por KyberKeyGen -- OBLIGATORIO ]]\n"
        "[[ archivo CMS de salida absoluto nuevo -- OBLIGATORIO ]]\n"
        "Pide cualquier dato sin llenar antes de ejecutar. Usa chat_agent_kyberencryptor con "
        "input_path, recipient_public_key_path y output_path. No sustituyas el agente por "
        "Kyber-Cipher heredado. Comprueba el estado e informa output_path, algorithm, "
        "recipient_key_id y bytes_processed del resultado. No muestres contenido ni secretos "
        "compartidos. No sobrescribas archivos. Activa Multi-Turn y Exec report. Termina con "
        "END-RESPONSE."
    )),
    (146, (
        "Tlamatini, ejecuta la **demostración de descifrado autenticado KyberDecryptor**.\n"
        "[[ ruta absoluta del sobre CMS existente -- OBLIGATORIO ]]\n"
        "[[ private_key_ref correspondiente devuelta por KyberKeyGen -- OBLIGATORIO ]]\n"
        "[[ ruta absoluta nueva para el archivo descifrado -- OBLIGATORIO ]]\n"
        "Pide los datos sin llenar antes de ejecutar. Usa chat_agent_kyberdecryptor con input_path, "
        "private_key_ref y output_path. No pidas bytes privados. Informa si la autenticación pasó, "
        "output_path, bytes_processed y sha256 del resultado real. Un sobre rechazado o alterado no "
        "debe crear salida en claro. No coloques texto claro en el chat ni sobrescribas archivos. "
        "Activa Multi-Turn y Exec report. Termina con END-RESPONSE."
    )),
    (143, (
        "Tlamatini, ejecuta la **demostración de firma separada KyberSigner**.\n"
        "[[ archivo de entrada absoluto existente -- OBLIGATORIO ]]\n"
        "[[ private_key_ref ML-DSA-87 devuelta por KyberKeyGen -- OBLIGATORIO ]]\n"
        "[[ ruta absoluta nueva para la firma CMS -- OBLIGATORIO ]]\n"
        "Pide los datos sin llenar antes de ejecutar. Usa chat_agent_kybersigner con input_path, "
        "private_key_ref y output_path. Conserva public_key_path de esa misma generación ML-DSA-87 "
        "para verificar después. Las claves ML-KEM no firman. Informa status, algorithm, output_path "
        "y key_id; nunca bytes privados. No sobrescribas firmas. Activa Multi-Turn y Exec report. "
        "Termina con END-RESPONSE."
    )),
    (144, (
        "Tlamatini, ejecuta la **demostración de verificación KyberVerifSign**.\n"
        "[[ archivo original absoluto existente -- OBLIGATORIO ]]\n"
        "[[ ruta de la firma CMS separada existente -- OBLIGATORIO ]]\n"
        "[[ ruta PEM pública ML-DSA-87 correspondiente -- OBLIGATORIO ]]\n"
        "Pide los datos sin llenar antes de ejecutar. Usa chat_agent_kyberverifsign con input_path, "
        "signature_path y public_key_path. Informa signature_valid, trusted y trust_status por "
        "separado tal como se devuelven. Una firma válida por sí sola no prueba la identidad ni una "
        "cadena de certificación confiable. La demostración es de solo lectura. No deduzcas confianza "
        "del nombre del archivo ni de su lectura correcta. Activa Multi-Turn y Exec report. Termina "
        "con END-RESPONSE."
    )),
    (142, (
        "Tlamatini, ejecuta la **demostración de CA local KyberCertIssuer**.\n"
        "Pide ambas rutas sin llenar antes de ejecutar. Usa un private_key_ref ML-DSA-87 devuelto por KyberKeyGen; nunca pidas bytes de la clave privada.\n"
        "La clave pública de la raíz se deriva de esa referencia privada. Deja subject_public_key_path e issuer_certificate_path vacíos para self_signed_ca.\n"
        "El certificado usa firma ML-DSA-87 y longitud de ruta de CA cero. Informa certificate_path, certificate_serial y algorithm del resultado real.\n"
        "No lo instales en almacenes de confianza, no declares confianza pública, no imprimas bytes privados ni sobrescribas archivos. Activa Multi-Turn y Exec report. Termina con END-RESPONSE.\n"
        "Usa chat_agent_kybercertissuer con estas asignaciones exactas:\n"
        "action='self_signed_ca', issuer_private_key_ref='[[ private_key_ref ML-DSA-87 devuelto por KyberKeyGen -- OBLIGATORIO ]]', common_name='Local PQC Demo CA', validity_days=30, output_path='[[ ruta absoluta nueva para el certificado raíz -- OBLIGATORIO ]]'"
    )),
)


def seed(apps, schema_editor):
    compact = apps.get_model("agent", "CompactState").objects.filter(pk=1, active=True).exists()
    for model in ("Agent", "Tool"):
        table = apps.get_model("agent", model)
        prefix = model.lower()
        primary_key = "id" + model
        for agent in AGENTS:
            label = agent if model == "Agent" else "Chat-Agent-" + agent
            if table.objects.filter(**{prefix + "Description": label}).exists():
                continue
            number = (table.objects.order_by("-" + primary_key).values_list(primary_key, flat=True).first() or 0) + 1
            table.objects.create(**{
                primary_key: number,
                prefix + "Name": f"{prefix}-{number}",
                prefix + "Description": label,
                prefix + "Content": "false" if compact else "true",
            })
    prompts = apps.get_model("agent", "Prompt")
    for rank, content in PROMPTS:
        if prompts.objects.filter(promptContent=content).exists():
            continue
        number = (prompts.objects.order_by("-idPrompt").values_list("idPrompt", flat=True).first() or 0) + 1
        prompts.objects.create(idPrompt=number, promptName=f"prompt-{number}",
                               promptContent=content, category="security_recon", sort_rank=rank)


def unseed(apps, schema_editor):
    apps.get_model("agent", "Agent").objects.filter(agentDescription__in=AGENTS).delete()
    apps.get_model("agent", "Tool").objects.filter(
        toolDescription__in=["Chat-Agent-" + name for name in AGENTS],
    ).delete()
    apps.get_model("agent", "Prompt").objects.filter(
        promptContent__in=[content for _, content in PROMPTS],
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("agent", "0228_hide_voice_commands_section")]
    operations = [migrations.RunPython(seed, unseed)]
