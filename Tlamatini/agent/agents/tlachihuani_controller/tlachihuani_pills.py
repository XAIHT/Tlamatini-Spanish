# ═══════════════════════════════════════════════════════════════════════════════
#   ✦  T L A M A T I N I  ✦   —   "one who knows"
#
#   Created by  Angela López Mendoza   ·   @angelahack1
#   Developer · Architect · Creator of Tlamatini
# ═══════════════════════════════════════════════════════════════════════════════
#   Tlamatini Author Banner — do not remove (releases scrub the name automatically)
"""Flow pills (.fpmt) written as steps, and the check of what Flow Pills will accept.

A pool agent cannot import ``agent.*``, so the document is built here; a test keeps it
valid for ``agent/services/prompt_flow_panel.py::validate_flow``.  Flow Pills has no tool
loop: a step with Multi-Turn or ACPX is refused there, so none is ever written.
Pure and stdlib-only.
"""

import json
import os
from datetime import datetime

FORMAT, VERSION = "tlamatini-prompting-flow", 2
KINDS = {"prompt", "programmed_prompt", "decision", "feed_embeddings", "flush_embeddings",
         "clean_history", "user_input", "user_commentary", "terminater"}
LABELS = {"prompt": "Prompt", "programmed_prompt": "Programmed Prompt", "decision": "Decision",
          "feed_embeddings": "Feed Embeddings", "flush_embeddings": "Flush Embeddings", "clean_history": "Clean History",
          "user_input": "User Input", "user_commentary": "User Commentary", "terminater": "Terminater"}
# These agents work only inside a running Tlamatini, so a flow that needs them cannot run in Flow Pills alone.
NEEDS_TLAMATINI = {"tlamatini_controller": "Tlamatini-Controller", "tlamatini-controller": "Tlamatini-Controller",
                   "terminater": "Terminater"}
MAX_BYTES = 5 * 1024 * 1024


class PillError(ValueError):
    """The pill cannot work; the message says what to change."""


def build(args):
    """{'name', 'steps': [...], 'max_steps'} -> the .fpmt document."""
    name = " ".join(str(args.get("name") or "").split())
    if not name or len(name) > 120:
        raise PillError("Dale a la píldora un nombre de 1 a 120 caracteres.")
    raw = args.get("steps") or []
    if not isinstance(raw, (list, tuple)) or not raw:
        raise PillError("La píldora necesita por lo menos un paso, por ejemplo: 1 prompt: Di hola.")
    if len(raw) > 500:
        raise PillError("Una píldora tiene 500 pasos como máximo.")
    most = args.get("max_steps", 500)
    if isinstance(most, bool) or not isinstance(most, int) or not 1 <= most <= 5000:
        raise PillError("El límite de pasos debe ser de 1 a 5,000.")
    items, numbers = [], []
    for index, item in enumerate(raw, 1):
        if not isinstance(item, dict) or item.get("type") not in KINDS:
            raise PillError(f"El paso {index} no es algo que una píldora pueda hacer.")
        if item.get("multi_turn") or item.get("acpx"):
            raise PillError("Flow Pills no puede usar Multi-Turn ni ACPX. Haz este trabajo como flujo agéntico (.flw), "
                            "o ejecuta la píldora en el Prompt Flow Panel de Tlamatini.")
        number = int(item.get("number") or index)
        if number in numbers:
            raise PillError(f"Hay dos pasos con el número {number}.")
        numbers.append(number)
        items.append({**item, "number": number})
    order = [item["number"] for item in items if item["type"] != "user_commentary"]
    if not order:
        raise PillError("Una píldora necesita por lo menos un paso además de los comentarios.")
    nodes, edges = [], []
    for row, item in enumerate(items):
        number, kind = item["number"], item["type"]
        text = str(item.get("text") or "")
        config = {"text": text}
        if kind in ("prompt", "programmed_prompt"):
            if not text.strip():
                raise PillError(f"Al paso {number} le falta su texto.")
            config.update(multi_turn=False, acpx=False)
        if kind == "programmed_prompt":
            delay = item.get("delay_seconds", 0)
            if isinstance(delay, bool) or not isinstance(delay, (int, float)) or not 0 <= delay <= 86400:
                raise PillError(f"Paso {number}: una píldora espera de 0 a 86,400 segundos.")
            when = str(item.get("scheduled_at") or "")
            if when:
                try:
                    if datetime.fromisoformat(when.replace("Z", "+00:00")).tzinfo is None:
                        raise ValueError
                except ValueError:
                    raise PillError(f"Paso {number}: escribe la hora con su zona, por ejemplo "
                                    "2027-01-05T09:00:00-06:00.") from None
            config.update(delay_seconds=delay, scheduled_at=when)
        if kind == "feed_embeddings" and not text.strip():
            config["text"] = "{{last_output}}"
        if kind == "decision":
            comparison = item.get("comparison", "contains")
            if comparison in ("contains", "not_contains", "equals") and not item.get("value"):
                raise PillError(f"Paso {number}: di qué palabra busca la decisión.")
            config.update(comparison=comparison, value=str(item.get("value") or ""), case_sensitive=bool(item.get("case_sensitive")))
        if kind == "terminater":
            if not text.strip():
                raise PillError(f"Al paso {number} le falta un comando.")
            config["action"] = "run"
        nodes.append({"id": f"s{number}", "type": kind, "label": str(item.get("label") or LABELS[kind])[:120],
                      "x": 520 if kind == "user_commentary" else 120, "y": 80 + row * 170, "config": config})
        if kind == "user_commentary":
            continue

        def link(target, branch, number=number):
            if target in (None, "", "end"):
                return
            if int(target) not in order:
                raise PillError(f"El paso {number} va al paso {target}, que no existe.")
            edges.append({"id": f"e{len(edges) + 1}", "source": f"s{number}", "target": f"s{int(target)}", "branch": branch})

        if kind == "decision":
            if "end" in (item.get("yes"), item.get("no")):
                # A decision always needs both ways out: an ending is a step that only clears nothing.
                end = _ending(nodes, items, row)
                order.append(end)
                for way in ("yes", "no"):
                    if item.get(way) == "end":
                        item[way] = str(end)
            link(item.get("yes"), "yes")
            link(item.get("no"), "no")
        elif "next" in item:
            link(item["next"], "next")
        else:
            position = order.index(number)
            if position + 1 < len([i for i in items if i["type"] != "user_commentary"]):
                link(order[position + 1], "next")
    flow = {"format": FORMAT, "version": VERSION, "name": name, "start": f"s{order[0]}", "max_steps": most,
            "nodes": nodes, "edges": edges}
    problem = check_pill(flow)
    if problem:
        raise PillError(problem)
    return flow


def _ending(nodes, items, row):
    """One shared last step for every decision branch that ends the pill."""
    for node in nodes:
        if node["label"] == "End":
            return int(node["id"][1:])
    number = max(item["number"] for item in items) + 1
    nodes.append({"id": f"s{number}", "type": "clean_history", "label": "End", "x": 420, "y": 80 + (row + 1) * 170,
                  "config": {"text": ""}})
    return number


def check_pill(flow):
    """The first reason Flow Pills would refuse this pill, or ''."""
    if not isinstance(flow, dict) or flow.get("format") != FORMAT or flow.get("version") not in (1, 2):
        return "Esta no es una píldora (.fpmt) que Flow Pills pueda leer."
    nodes, edges = flow.get("nodes"), flow.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list) or not nodes:
        return "Esta píldora no tiene pasos."
    if len(nodes) > 500 or len(edges) > 1000:
        return "Una píldora puede tener hasta 500 pasos y 1,000 conexiones."
    known = {node.get("id"): node for node in nodes if isinstance(node, dict)}
    for node in known.values():
        config = node.get("config") if isinstance(node.get("config"), dict) else {}
        if config.get("multi_turn") or config.get("acpx"):
            return (f"El paso '{node.get('label', node.get('id'))}' usa Multi-Turn o ACPX, y Flow Pills lo rechaza. Ejecuta esta píldora "
                    "en el Prompt Flow Panel de Tlamatini, o haz el trabajo como flujo agéntico (.flw).")
    ways = {(edge.get("source"), edge.get("branch", "next")): edge.get("target") for edge in edges if isinstance(edge, dict)}
    for key, node in known.items():
        if node.get("type") == "decision" and not all((key, way) in ways for way in ("yes", "no")):
            return f"La decisión '{node.get('label', key)}' necesita los dos caminos: Yes y No."
    if flow.get("start") not in known:
        return "La píldora no tiene inicio."
    reached, pending = set(), [flow["start"]]
    while pending:
        current = pending.pop()
        if current not in reached:
            reached.add(current)
            pending.extend(target for (source, _), target in ways.items() if source == current)
    lost = [node for key, node in known.items() if key not in reached and node.get("type") != "user_commentary"]
    if lost:
        return f"No se puede llegar al paso '{lost[0].get('label', lost[0].get('id'))}' desde el inicio."
    return ""


def check_file(path):
    """(problem, notes, kind) for a .flw or .fpmt file, before it is opened in Flow Pills."""
    ending = os.path.splitext(path)[1].lower()
    if ending not in (".flw", ".fpmt"):
        return "Flow Pills abre solo archivos .flw y .fpmt.", [], ""
    if not os.path.isfile(path):
        return f"No existe el archivo {path}.", [], ""
    if os.path.getsize(path) > MAX_BYTES:
        return "Este archivo pesa más de 5 MB.", [], ""
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            flow = json.load(handle)
    except (OSError, ValueError) as exc:
        return f"No se puede leer este archivo: {exc}.", [], ""
    if ending == ".fpmt":
        notes = []
        if isinstance(flow, dict) and any(isinstance(n, dict) and n.get("type") == "terminater" for n in flow.get("nodes") or []):
            notes.append("Sus pasos Terminater necesitan Tlamatini abierto.")
        return check_pill(flow), notes, "pill"
    nodes = flow.get("nodes") if isinstance(flow, dict) else None
    if not isinstance(nodes, list) or not nodes:
        return "Este flujo agéntico no tiene agentes.", [], "agents"
    names = [str(node.get("text") or node.get("type") or node.get("agentType") or "") for node in nodes if isinstance(node, dict)]
    kinds = {name.strip().lower().rsplit("-", 1)[0] if name.strip().lower().rsplit("-", 1)[-1].isdigit() else name.strip().lower()
             for name in names}
    notes = [f"{label} funciona solo mientras Tlamatini está abierto." for label in
             sorted({NEEDS_TLAMATINI[kind] for kind in kinds if kind in NEEDS_TLAMATINI})]
    if not any("starter" in kind for kind in kinds):
        return "Este flujo no tiene Starter, así que nada empezaría.", notes, "agents"
    if not any("ender" in kind for kind in kinds):
        notes.append("No tiene Ender: corre hasta que termina su último agente, o hasta que lo detienes.")
    return "", notes, "agents"
