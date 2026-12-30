# ═══════════════════════════════════════════════════════════════════════════════
#   ✦  T L A M A T I N I  ✦   —   "one who knows"
#
#   Created by  Angela López Mendoza   ·   @angelahack1
#   Developer · Architect · Creator of Tlamatini
# ═══════════════════════════════════════════════════════════════════════════════
#   Tlamatini Author Banner — do not remove (releases scrub the name automatically)
"""HandGI gestures written as stages: names, rules and the file HandGI imports.

The sign and action names come from the ability list (the bundled one, or the one the
installed Tlachihuani answers), so a new sign needs no change here.  The rules mirror
HandGI's own ``GestureStateMachine.Validate``; HandGI checks everything again and always
has the last word.  Pure and stdlib-only.
"""

import json
import os
import re
import unicodedata
import uuid

INDIFFERENT, PRESENT, NOT_PRESENT = "Indifferent", "Present", "Not present"
CONDITIONS = (PRESENT, NOT_PRESENT, INDIFFERENT)
FRAME_CORNERS = {"Front Left Hand Frame": "upper left", "Back Left Hand Frame": "lower left",
                 "Front Right Hand Frame": "upper right", "Back Right Hand Frame": "lower right"}
OPPOSITE = {"upper left": "lower right", "lower right": "upper left", "lower left": "upper right", "upper right": "lower left"}

# HandGI stores the action as a number; new ones are only ever added at the end.
ACTION_NUMBERS = {name: number for number, name in enumerate((
    "None", "MoveWindow", "CloseWindow", "MinimizeWindow", "MaximizeWindow", "RestoreWindow", "OpenStart",
    "PageUp", "PageDown", "ResizeWindow", "AltTab", "CtrlTab"))}
KEY_NUMBERS = {"Alt": 1, "Ctrl": 2}

_ACTION_WORDS = {
    "move": "MoveWindow", "mover ventana": "MoveWindow", "resize": "ResizeWindow", "cambiar tamano": "ResizeWindow",
    "close": "CloseWindow", "cerrar": "CloseWindow", "cerrar ventana": "CloseWindow", "minimize": "MinimizeWindow",
    "minimizar": "MinimizeWindow", "minimizar ventana": "MinimizeWindow", "maximize": "MaximizeWindow",
    "maximizar": "MaximizeWindow", "maximizar ventana": "MaximizeWindow", "restore": "RestoreWindow",
    "restaurar": "RestoreWindow", "restaurar ventana": "RestoreWindow", "start menu": "OpenStart", "open start": "OpenStart",
    "start": "OpenStart", "abrir inicio": "OpenStart", "inicio": "OpenStart", "next page": "PageDown",
    "previous page": "PageUp", "prev page": "PageUp", "pagina siguiente": "PageDown", "pagina anterior": "PageUp",
    "re pag": "PageUp", "av pag": "PageDown", "alt tab": "AltTab", "switch applications": "AltTab", "ctrl tab": "CtrlTab",
    "switch tabs": "CtrlTab", "mute": "MuteToggle", "unmute": "MuteToggle", "silencio": "MuteToggle", "silenciar": "MuteToggle",
    "mute or unmute": "MuteToggle", "volume up": "VolumeUp", "louder": "VolumeUp", "subir volumen": "VolumeUp",
    "volume down": "VolumeDown", "quieter": "VolumeDown", "bajar volumen": "VolumeDown", "volume lever": "VolumeLever",
    "lever": "VolumeLever", "palanca": "VolumeLever", "nothing": "None", "does nothing": "None", "none": "None", "nada": "None",
}
_SIGN_WORDS = {
    "fist": "Closed fist", "puno": "Closed fist", "puno cerrado": "Closed fist", "palm": "Open hand", "open palm": "Open hand",
    "mano abierta": "Open hand", "palma": "Open hand", "palma abierta": "Open hand", "back of hand": "Back of the hand",
    "dorso": "Back of the hand", "dorso de la mano": "Back of the hand", "v sign": "Peace and love", "victory": "Peace and love",
    "peace": "Peace and love", "amor y paz": "Peace and love", "paz": "Peace and love", "thumbs up": "Thumb up",
    "pulgar arriba": "Thumb up", "thumbs down": "Thumb down", "pulgar abajo": "Thumb down", "open claw": "Claw open",
    "garra abierta": "Claw open", "closed claw": "Claw closed", "pinch": "Claw closed", "garra cerrada": "Claw closed",
    "any": "Present", "presente": "Present", "any sign": "Present", "absent": "Not present", "ausente": "Not present",
    "no presente": "Not present", "out of view": "Not present", "ignore": "Indifferent", "ignored": "Indifferent",
    "indiferente": "Indifferent", "anything": "Indifferent", "cualquiera": "Indifferent",
}


class GestureError(ValueError):
    """The gesture cannot work; the message says what to change."""


def fold(text):
    """Lowercase, without accents or punctuation: 'Left-Palm-Up Hand' == 'left palm up hand'."""
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def sign_name(text, catalog, hand=None, conditions=False):
    """The exact name HandGI uses. With *hand*, 'side hand' becomes that hand's own sign."""
    known = [item["name"] for item in catalog.get("signs", [])]
    allowed = known + (list(CONDITIONS) if conditions else [])
    word = fold(text)
    word = fold(_SIGN_WORDS.get(word, word))
    for name in allowed:
        if fold(name) == word:
            return name
    if hand:
        side = hand.capitalize()
        for name in known:
            if fold(name) in (fold(f"{side} {word}"), fold(f"{side} {word} hand")) or fold(name).replace(f"{hand} ", "") == word:
                return name
    close = [name for name in allowed if word and (word in fold(name) or set(word.split()) <= set(fold(name).split()))]
    if len(close) == 1:
        return close[0]
    hint = f" ¿Quieres decir {' o '.join(close[:4])}?" if close else ""
    raise GestureError(f"HandGI no tiene una seña llamada '{text}'.{hint} Las señas son: {', '.join(allowed)}.")


def action_name(text, catalog, kind="gesture_actions"):
    """'close window' -> 'CloseWindow', for a gesture or (kind='static_actions') for one sign."""
    known = catalog.get(kind, [])
    word = fold(text)
    alias = _ACTION_WORDS.get(word, "")
    for item in known:
        if word in (fold(item["id"]), fold(item["label"])) or item["id"] == alias or fold(re.sub(r"(?<!^)(?=[A-Z])", " ", item["id"])) == word:
            return item["id"]
    where = "un gesto" if kind == "gesture_actions" else "una sola seña"
    raise GestureError(f"'{text}' no es una acción para {where}. Usa: {', '.join(item['label'] for item in known)}.")


def _hand_of(sign, catalog):
    return next((item.get("hand", "both") for item in catalog.get("signs", []) if item["name"] == sign), "both")


def _is_sign(condition):
    return condition not in CONDITIONS


def _overlaps(first, second):
    if INDIFFERENT in (first, second) or first == second:
        return True
    if PRESENT in (first, second):
        return NOT_PRESENT not in (first, second)
    return {first, second} in ({"Claw open", "Open hand"}, {"Claw open", "Back of the hand"})


def _repeats(first, second):
    return _overlaps(first, second) and not (first == PRESENT and _is_sign(second))


def normalize(args, catalog):
    """The gesture with HandGI's own names and numbers, checked against its rules."""
    limits = catalog.get("limits", {})
    name = " ".join(str(args.get("name") or "").split())
    longest = int(limits.get("name_length", 80))
    if not name or len(name) > longest:
        raise GestureError(f"Dale al gesto un nombre de 1 a {longest} caracteres.")
    action = action_name(args.get("action") or "", catalog)
    if action == "None":
        raise GestureError("Elige qué hace el gesto, por ejemplo Close window.")
    raw = args.get("stages") or []
    if not isinstance(raw, (list, tuple)) or not raw:
        raise GestureError("El gesto necesita por lo menos una etapa, por ejemplo: etapa 1: izquierda Open hand, derecha Indifferent")
    most = int(limits.get("stages", 100))
    if len(raw) > most:
        raise GestureError(f"Un gesto tiene {most} etapas como máximo.")
    stages, seen = [], set()
    for index, item in enumerate(raw, 1):
        if not isinstance(item, dict):
            raise GestureError(f"No se puede leer la etapa {index}.")
        number = int(item.get("number") or index)
        if number in seen:
            raise GestureError(f"Hay dos etapas con el número {number}.")
        seen.add(number)
        stage = {"number": number}
        for hand in ("left", "right"):
            try:
                sign = sign_name(item.get(hand) or INDIFFERENT, catalog, hand, conditions=True)
            except GestureError as exc:
                raise GestureError(f"Etapa {number}, mano {'izquierda' if hand == 'left' else 'derecha'}: {exc}") from None
            owner = _hand_of(sign, catalog)
            if owner not in ("both", hand):
                raise GestureError(f"Etapa {number}: '{sign}' es de la mano {'izquierda' if owner == 'left' else 'derecha'}, no de la {'izquierda' if hand == 'left' else 'derecha'}.")
            hold = item.get(f"{hand}_hold_ms", limits.get("hold_ms_default", 200))
            if not isinstance(hold, int) or not 1 <= hold <= 10000:
                raise GestureError(f"Etapa {number}: la mano {'izquierda' if hand == 'left' else 'derecha'} debe sostener la seña de 1 a 10,000 ms.")
            stage[hand], stage[f"{hand}_hold_ms"] = sign, hold
            stage[f"{hand}_lock"] = bool(item.get(f"{hand}_lock"))
            stage[f"{hand}_key"] = item.get(f"{hand}_key") or ""
            if stage[f"{hand}_lock"] and not _is_sign(sign):
                raise GestureError(f"Etapa {number}: Lock necesita una seña de la mano. {sign} no puede sujetar una ventana.")
        stage["finish"] = bool(item.get("finish"))
        stage["after"] = [int(value) for value in item.get("after") or []]
        stages.append(stage)
    # Stages follow one another unless a line says 'after'; the last one finishes when none was marked.
    numbers = [stage["number"] for stage in stages]
    for position, stage in enumerate(stages):
        if not stage["after"] and position:
            stage["after"] = [stages[position - 1]["number"]]
        if any(before not in numbers or before == stage["number"] for before in stage["after"]):
            raise GestureError(f"La etapa {stage['number']} va después de una etapa que no existe.")
    if not any(stage["finish"] for stage in stages):
        stages[-1]["finish"] = True
    result = {"name": name, "action": action, "stages": stages,
              "confidence": args.get("confidence", limits.get("confidence_default", 55)),
              "time_seconds": args.get("time_seconds", limits.get("time_seconds_default", 5)),
              "lock_ms": args.get("lock_ms", limits.get("lock_ms_default", 150))}
    if args.get("replace"):
        result["replace"] = True
    _check(result)
    return result


def _check(gesture):
    if not 25 <= gesture["confidence"] <= 99:
        raise GestureError("Pon la confianza entre 25% y 99%.")
    if not 0.1 <= gesture["time_seconds"] <= 300:
        raise GestureError("Pon un límite de tiempo entre 0.1 y 300 segundos.")
    if not 0 <= gesture["lock_ms"] <= 5000:
        raise GestureError("Pon el tiempo de sujeción entre 0 y 5,000 milisegundos.")
    stages = {stage["number"]: stage for stage in gesture["stages"]}
    following = {number: [other for other in stages.values() if number in other["after"]] for number in stages}
    for number, stage in stages.items():
        targets = following[number]
        if stage["finish"] and targets:
            raise GestureError(f"La etapa {number} es un final, así que ninguna etapa puede venir después.")
        if not stage["finish"] and not targets:
            raise GestureError(f"La etapa {number} no lleva a ningún lado. Márcala como final o agrega una etapa después.")
        for other in targets:
            if _repeats(stage["left"], other["left"]) and _repeats(stage["right"], other["right"]):
                raise GestureError(f"Las etapas {number} y {other['number']} pueden coincidir con las mismas manos. "
                                   "Cambia la seña de por lo menos una mano entre ellas.")
        for index, first in enumerate(targets):
            for second in targets[index + 1:]:
                if _overlaps(first["left"], second["left"]) and _overlaps(first["right"], second["right"]):
                    raise GestureError(f"Después de la etapa {number}, las etapas {first['number']} y {second['number']} pueden coincidir con las mismas "
                                       "manos. Elige señas distintas para cada camino.")
        locks, keys = (stage["left_lock"], stage["right_lock"]), (stage["left_key"], stage["right_key"])
        if (any(locks) or any(keys)) and not stage["finish"]:
            raise GestureError(f"Etapa {number}: Lock y las teclas sostenidas funcionan solo en una etapa final.")
        if any(keys) and (all(keys) or any(locks)):
            raise GestureError(f"Etapa {number}: sostén una sola tecla con una sola mano, sin sujetar ventanas.")
        for hand in ("left", "right"):
            if stage[f"{hand}_key"] and stage[hand] in (NOT_PRESENT, INDIFFERENT):
                raise GestureError(f"Etapa {number}: para sostener una tecla hace falta una seña o Present en la mano {'izquierda' if hand == 'left' else 'derecha'}.")
        if all(locks):
            corners = FRAME_CORNERS.get(stage["left"]), FRAME_CORNERS.get(stage["right"])
            if any(corners) and OPPOSITE.get(corners[0]) != corners[1]:
                raise GestureError(f"Etapa {number}: dos Hand Frame con Lock deben sujetar esquinas opuestas: Front Left con Back "
                                   "Right, o Back Left con Front Right.")
    finals = [stage for stage in stages.values() if stage["finish"]]
    resizes = all(stage["left_lock"] and stage["right_lock"] and FRAME_CORNERS.get(stage["left"]) for stage in finals)
    action = gesture["action"]
    if action == "ResizeWindow" and not resizes:
        raise GestureError("Resize window necesita las dos manos en cada etapa final: dos Hand Frame con Lock en esquinas opuestas, "
                           "Front Left con Back Right o Back Left con Front Right.")
    if action == "MoveWindow" and resizes:
        raise GestureError("Dos Hand Frame con Lock también cambian el tamaño de la ventana. Elige la acción Resize window.")
    if action == "MoveWindow" and any(not _is_sign(s["left"]) and not _is_sign(s["right"]) for s in finals):
        raise GestureError("Move window necesita una seña de la mano en cada etapa final. Esa mano controla el movimiento.")
    if action not in ("MoveWindow", "ResizeWindow") and any(s["left_lock"] or s["right_lock"] for s in finals):
        raise GestureError("Lock sujeta una ventana. Úsalo solo con Move window o Resize window.")
    wanted = {"AltTab": "Alt", "CtrlTab": "Ctrl"}.get(action, "")
    if any((s["left_key"] or s["right_key"]) not in ("", wanted) for s in finals):
        raise GestureError("Sostener Alt va con la acción Alt+Tab, y sostener Ctrl con Ctrl+Tab.")
    # Presence alone may prepare a gesture; no way to the end may skip every real sign.
    start = gesture["stages"][0]["number"]
    pending, visited = [start], set()
    while pending:
        number = pending.pop()
        if number in visited or _is_sign(stages[number]["left"]) or _is_sign(stages[number]["right"]):
            continue
        visited.add(number)
        if stages[number]["finish"]:
            raise GestureError("Cada camino hasta el final necesita una seña de verdad. Present, Not present e Indifferent no bastan.")
        pending.extend(other["number"] for other in following[number])
    reached, pending = set(), [start]
    while pending:
        number = pending.pop()
        if number not in reached:
            reached.add(number)
            pending.extend(other["number"] for other in following[number])
    if len(reached) != len(stages):
        lost = sorted(set(stages) - reached)
        raise GestureError(f"No se puede llegar a la etapa {lost[0]} desde la etapa {start}.")


def document(gesture):
    """The file that HandGI's 'Import gesture…' reads. It always arrives switched off."""
    ids = {stage["number"]: str(uuid.uuid4()) for stage in gesture["stages"]}
    states, columns = [], {}
    depth = {gesture["stages"][0]["number"]: 0}
    for stage in gesture["stages"]:
        depth.setdefault(stage["number"], 1 + min((depth.get(before, 0) for before in stage["after"]), default=0))
        row = depth[stage["number"]]
        column = columns.get(row, 0)
        columns[row] = column + 1
        state = {"Id": ids[stage["number"]], "LeftSign": stage["left"], "RightSign": stage["right"],
                 "LeftHoldMilliseconds": stage["left_hold_ms"], "RightHoldMilliseconds": stage["right_hold_ms"],
                 "X": 80 + column * 320, "Y": 80 + row * 112, "IsFinish": stage["finish"]}
        for hand in ("left", "right"):
            if stage[f"{hand}_lock"]:
                state[f"{hand.capitalize()}Lock"] = True
            if stage[f"{hand}_key"]:
                state[f"{hand.capitalize()}Modifier"] = KEY_NUMBERS[stage[f"{hand}_key"]]
        states.append(state)
    return {"FormatVersion": 1, "Gesture": {
        "Id": str(uuid.uuid4()), "Name": gesture["name"], "Enabled": False, "Action": ACTION_NUMBERS[gesture["action"]],
        "MinimumConfidence": round(gesture["confidence"] / 100, 4),
        "Sequence": {"FormatVersion": 2, "TimeWindowSeconds": gesture["time_seconds"], "LockMilliseconds": int(gesture["lock_ms"]),
                     "StartStateId": states[0]["Id"], "States": states,
                     "Transitions": [{"From": ids[before], "To": ids[stage["number"]]}
                                     for stage in gesture["stages"] for before in stage["after"]]}}}


def file_name(name, ending):
    """A Windows file name for *name*, never a path."""
    safe = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "_", name).strip(" .") or "Tlachihuani"
    if re.fullmatch(r"(?i)con|prn|aux|nul|com\d|lpt\d", safe):
        safe = "_" + safe
    return safe[:80] + ending


def write_new(folder, name, ending, value):
    """Write one new JSON file; an existing one is never replaced."""
    os.makedirs(folder, exist_ok=True)
    for number in range(1, 1000):
        path = os.path.join(folder, file_name(name if number == 1 else f"{name} {number}", ending))
        try:
            with open(path, "x", encoding="utf-8", newline="\n") as handle:
                json.dump(value, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            return path
        except FileExistsError:
            continue
    raise GestureError(f"Hay demasiados archivos llamados '{name}' en {folder}.")


def explain(gesture):
    """The stages in words, for the person."""
    lines = []
    for stage in gesture["stages"]:
        parts = [f"izquierda {stage['left']}", f"derecha {stage['right']}"]
        parts += [f"{side} lock" for hand, side in (("left", "izquierda"), ("right", "derecha")) if stage[f"{hand}_lock"]]
        parts += [f"{side} sostiene {stage[f'{hand}_key']}" for hand, side in (("left", "izquierda"), ("right", "derecha")) if stage[f"{hand}_key"]]
        if stage["finish"]:
            parts.append("finish")
        lines.append(f"stage {stage['number']}: " + ", ".join(parts))
    return "\n".join(lines)
