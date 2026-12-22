# ═══════════════════════════════════════════════════════════════════
#   ✦  T L A M A T I N I  ✦   —   "one who knows"
#
#   Created by  Angela López Mendoza   ·   @angelahack1
#   Developer · Architect · Creator of Tlamatini
#
#   Every line of this file was written by Angela López Mendoza.
# ═══════════════════════════════════════════════════════════════════
#   Tlamatini Author Banner — do not remove (releases scrub the name automatically)
import os
import sys
import json
import ctypes
from ctypes import wintypes
import shutil
import subprocess
import threading
import traceback
import uuid
from setup_wizard import WizardView
from setup_recovery import Recovery, SetupCancelled, parse_folder, setup_lock
from setup_windows import create_app_shortcuts, run_powershell
from setup_logging import explain, fatal_message, human_size, outside_user_profiles
from uninstall_processes import owned_processes
import tkinter as tk
from tkinter import filedialog, messagebox
import zipfile

from build_runtime_assets import verify_package

PRESERVED_AGENTS_MARKER = "agents/.tlamatini-preserved-agents.json"

PRODUCT = "Tlamatini-Spanish"
APP_EXE = "Tlamatini-Spanish.exe"
SHORTCUT_NAME = "Tlamatini-Spanish.lnk"
SHORTCUT_DESCRIPTION = "Servidor de desarrollo de Tlamatini-Spanish"
DEFAULT_FOLDER_NAME = "Tlamatini-Spanish"
ARP_KEY = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\Tlamatini-Spanish"

# ─── Exact destination, Abort and unattended runs ─────────────────────────────
# What the person types (or picks with Browse) IS the installation folder:
# nothing is appended and nothing is guessed. Every failure and every Abort is
# undone by the recovery journal, and the result is told in plain words.
INSTALLATION_MARKERS = (APP_EXE, "runtime-assets.json", "CreateShortcut.json", PRESERVED_AGENTS_MARKER,
                        ".tlamatini-removal.json", "Temp/.setup-recovery/journal.json")
SPACE_MARGIN = 256 * 1024 * 1024   # room for the first start: database, caches, logs
MAX_PATH_SHORT = 259               # Windows' classic MAX_PATH, without its terminator
BACKUP_PREFIX = len("\\Temp\\.setup-recovery\\files\\")  # updates keep a recovery copy here
# Exit codes of an --unattended run (also written to the setup log).
EXIT_INSTALLED = 0        # installed
EXIT_NOT_STARTED = 1      # refused or could not start; nothing was changed
EXIT_ABORTED = 2          # stopped by the person; every change undone
EXIT_FAILED = 3           # could not finish; every change undone
EXIT_NEEDS_ATTENTION = 4  # could not finish, and the undo needs a person


class SetupNotStarted(Exception):
    """Setup refused to begin and changed nothing; the message is written for people."""


def parse_arguments(argv):
    """--install-dir <exact folder> and --unattended (/DIR=<folder> and /SILENT also work)."""
    options = {"install_dir": None, "unattended": False}
    args = list(argv[1:])
    index = 0
    while index < len(args):
        arg = args[index]
        key = arg.casefold()
        if key in ("--install-dir", "/dir") and index + 1 < len(args):
            options["install_dir"] = args[index + 1]
            index += 2
            continue
        if key.startswith(("--install-dir=", "/dir=")):
            options["install_dir"] = arg.split("=", 1)[1]
        elif key in ("--unattended", "/silent", "/verysilent"):
            options["unattended"] = True
        index += 1
    return options


def long_paths_enabled() -> bool:
    """Windows' LongPathsEnabled switch (set by Group Policy or the registry)."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\FileSystem") as key:
            return int(winreg.QueryValueEx(key, "LongPathsEnabled")[0]) == 1
    except (OSError, ValueError):
        return False


def same_or_inside(path, base) -> bool:
    """True when path is base itself or anything inside it (case-insensitive)."""
    if not path or not base:
        return False
    path = os.path.normcase(os.path.normpath(os.path.abspath(path)))
    base = os.path.normcase(os.path.normpath(os.path.abspath(base)))
    return path == base or path.startswith(base.rstrip("\\/") + os.sep)


INSTALL_TEXT = {
    "window_title": "Instalador de Tlamatini-Spanish",
    "window_title_version": "Instalador de Tlamatini-Spanish v{version}",
    "loading": "Cargando el instalador…",
    "preview_ok": "Se instala exactamente en:  {folder}\nNecesita {needed} en la unidad {drive}; tiene {free} libres.",
    "preview_update": ("Actualiza la Tlamatini-Spanish que ya está en:  {folder}\n"
                       "Se conservan tu configuración, claves, base de datos, agentes y documentos."),
    "preview_recover": ("Una ejecución anterior del asistente en “{folder}” se interrumpió. El asistente primero la "
                        "deshará y luego instalará exactamente ahí."),
    "browse_title": "Elige la carpeta exacta para Tlamatini-Spanish",
    "invalid_title": "Elige otra carpeta",
    "no_drive": "La unidad {drive} no está disponible en esta computadora.",
    "no_share": "No se puede llegar a la carpeta de red {drive}.",
    "inside_profiles": ("Tlamatini-Spanish se instala fuera de las carpetas de usuario de Windows (C:\\Users\\…), "
                        "porque Windows las protege con reglas adicionales que rompen sus herramientas. Elige una "
                        "carpeta como {example}."),
    "inside_windows": "“{folder}” está dentro de la carpeta propia de Windows. Elige una carpeta como {example}.",
    "setup_folder": ("“{folder}” es la carpeta de la versión desde la que se ejecuta este instalador, o una carpeta "
                     "dentro de ella. Instala Tlamatini-Spanish en una carpeta propia, como {example}."),
    "contains_setup": ("“{folder}” contiene la carpeta de la versión desde la que se ejecuta este instalador. Elige "
                       "una carpeta aparte, como {example}."),
    "too_long": ("La ruta de esta carpeta es demasiado larga. El archivo más profundo de Tlamatini-Spanish "
                 "necesitaría {needed} caracteres ahí, y Windows permite {limit}. Usa una ruta de carpeta de {room} "
                 "caracteres como máximo, por ejemplo {example}."),
    "is_file": "“{folder}” es un archivo, no una carpeta. Elige una carpeta.",
    "redirected": "“{folder}” es un vínculo a otro lugar. Elige una carpeta real, como {example}.",
    "source_checkout": ("“{folder}” contiene el código fuente de Tlamatini-Spanish. Instala en una carpeta aparte, "
                        "como {example}."),
    "foreign": ("“{folder}” ya contiene otros archivos ({sample}). El asistente solo instala en una carpeta vacía o "
                "sobre una Tlamatini-Spanish existente, para nunca mezclarse con tus archivos ni borrarlos. Elige una "
                "carpeta vacía, como {suggestion}."),
    "not_writable": ("Windows no deja que esta cuenta cree archivos en “{folder}”. {reason} Elige una carpeta en la "
                     "que puedas escribir, como {example}."),
    "no_space": ("No hay suficiente espacio libre en la unidad {drive}. Tlamatini-Spanish necesita {needed} ahí y la "
                 "unidad tiene {free} libres. Libera al menos {missing} (por ejemplo, vaciando la Papelera de "
                 "reciclaje) o elige otra unidad."),
    "update_title": "¿Actualizar Tlamatini-Spanish?",
    "update_question": ("Tlamatini-Spanish ya está instalada en:\n{folder}\n\n¿Actualizarla ahí mismo? Se conservan "
                        "tu configuración, claves, base de datos, agentes y documentos. Si algo sale mal, el asistente "
                        "deja la instalación actual exactamente como está."),
    "recover_title": "¿Terminar la instalación interrumpida?",
    "recover_question": ("Una ejecución anterior del asistente en:\n{folder}\nse interrumpió antes de terminar. El "
                         "asistente primero deshará lo que quedó a medias y luego instalará Tlamatini-Spanish "
                         "exactamente ahí.\n\n¿Continuar?"),
    "abort_title": "¿Abortar la instalación?",
    "abort_question": ("El asistente se detendrá y deshará todo lo que ha hecho hasta ahora: los archivos que copió, "
                       "los accesos directos y los registros de Windows. Esta computadora quedará exactamente como "
                       "estaba antes de que hicieras clic en Instalar.\n\n¿Abortar la instalación?"),
    "abort_too_late": "El asistente está terminando y ya no se puede detener. Estará listo en un momento.",
    "aborted_by_person": "Elegiste Abortar. El asistente se está deteniendo con seguridad y deshaciendo cada cambio.",
    "checking": "Revisando el paquete de la versión…",
    "undoing": "Deshaciendo la instalación…",
    "restoring": "Restaurando la instalación anterior…",
    "space_ran_out": ("La unidad {drive} se quedó sin espacio durante la instalación: quedan {free} y faltan "
                      "{remaining} por copiar. Puede que otro programa esté llenando la unidad."),
    "result_installed": ("Tlamatini-Spanish quedó instalada en:\n{folder}\n\nLos accesos directos del escritorio "
                         "están listos.\nLos archivos de flow .flw y .fpmt ya están asociados con Tlamatini-Spanish."),
    "result_aborted_nothing": "Detuviste la instalación antes de que cambiara algo en esta computadora.",
    "result_aborted_removed": ("Detuviste la instalación.\n\nEl asistente deshizo todo lo que había hecho: los "
                               "archivos copiados, los accesos directos y los registros de Windows ya no están, y "
                               "“{folder}” se borró porque no existía antes. Esta computadora quedó como estaba antes "
                               "de que hicieras clic en Instalar."),
    "result_aborted_restored": ("Detuviste la instalación.\n\nEl asistente dejó “{folder}” exactamente como estaba, "
                                "junto con los accesos directos y los registros de Windows. No se tocó nada más."),
    "result_aborted_partial": ("Detuviste la instalación.\n\nEl asistente deshizo todo lo que había hecho, pero no "
                               "pudo borrar “{folder}” porque todavía contiene: {items}. El asistente no creó esto, o "
                               "Windows no lo liberó. Bórralo tú si no lo necesitas."),
    "result_not_started": "La instalación no empezó.\n\nPor qué: {cause}\n\nEl asistente no instaló nada.",
    "result_failed_removed": ("La instalación no se pudo terminar.\n\nPor qué: {cause}\n\nLo que hizo el asistente: "
                              "deshizo cada cambio. Los archivos copiados, los accesos directos y los registros de "
                              "Windows ya no están, y “{folder}” se borró porque no existía antes. Corrige la causa y "
                              "luego elige Reintentar."),
    "result_failed_restored": ("La instalación no se pudo terminar.\n\nPor qué: {cause}\n\nLo que hizo el asistente: "
                               "dejó “{folder}”, los accesos directos y los registros de Windows exactamente como "
                               "estaban. Corrige la causa y luego elige Reintentar."),
    "result_failed_partial": ("La instalación no se pudo terminar.\n\nPor qué: {cause}\n\nLo que hizo el asistente: "
                              "deshizo cada cambio, pero no pudo borrar “{folder}” porque todavía contiene: {items}. "
                              "El asistente no creó esto, o Windows no lo liberó. Corrige la causa y luego elige "
                              "Reintentar."),
    "result_undo_incomplete": ("La instalación no se pudo terminar y el asistente no pudo deshacerlo todo.\n\n"
                               "Por qué se detuvo: {cause}\n\nLo que todavía necesita atención: {undo}\n\nEl "
                               "asistente conservó su copia de recuperación dentro de “{folder}”. Cierra cualquier "
                               "programa que use esos archivos y vuelve a ejecutar el instalador: primero completará "
                               "la reversión antes de hacer cualquier otra cosa."),
    "missing_package": ("No se encontró pkg.zip junto al instalador, así que el asistente no cambió nada.\n\n"
                        "Mantén junta la carpeta completa de la versión y vuelve a intentarlo."),
    "verify_failed": ("No se pudo verificar el paquete de la versión, así que el asistente no cambió nada.\n\n"
                      "Por qué: {cause}\n\nVuelve a extraer la versión completa, deja pkg.zip junto a Installer.exe "
                      "y vuelve a intentarlo."),
    "running": ("Tlamatini-Spanish, o uno de sus agentes, todavía se está ejecutando desde “{folder}”. Ciérrala y "
                "vuelve a intentarlo. El asistente no cambió nada."),
    "fatal_title": "Instalador de Tlamatini-Spanish",
    "fatal_window": ("No se pudo abrir la ventana del instalador.\n\nPor qué: {cause}\n\nVuelve a ejecutar el "
                     "instalador. Si sigue fallando, reinicia Windows e inténtalo una vez más."),
}


# ─── Version resolution ───────────────────────────────────────────────────────
# Read the version from the running .exe's Win32 ProductVersion (frozen mode)
# so the GUI always matches the value PyInstaller's --version-file baked in
# — i.e. what Right-click → Properties → Details → ProductVersion shows.
# In source mode, derive from git tags (same precedence as
# Tlamatini/agent/version.py).  Empty string is a valid return value; the UI
# degrades gracefully when no version is available.

def _read_exe_product_version(exe_path: str) -> str:
    """Read the Win32 ``ProductVersion`` string from an EXE's VERSIONINFO."""
    if sys.platform != "win32":
        return ""
    try:
        ver = ctypes.windll.version
        get_size = ver.GetFileVersionInfoSizeW
        get_size.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(wintypes.DWORD)]
        get_size.restype = wintypes.DWORD

        get_info = ver.GetFileVersionInfoW
        get_info.argtypes = [wintypes.LPCWSTR, wintypes.DWORD,
                             wintypes.DWORD, ctypes.c_void_p]
        get_info.restype = wintypes.BOOL

        query = ver.VerQueryValueW
        query.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR,
                          ctypes.POINTER(ctypes.c_void_p),
                          ctypes.POINTER(wintypes.UINT)]
        query.restype = wintypes.BOOL

        handle = wintypes.DWORD(0)
        size = get_size(exe_path, ctypes.byref(handle))
        if not size:
            return ""

        buf = ctypes.create_string_buffer(size)
        if not get_info(exe_path, 0, size, buf):
            return ""

        # Most-likely StringFileInfo language/codepage IDs, in order of
        # priority.  build.py's render_pyinstaller_version_file() writes
        # ``040904B0`` (en-US, Unicode).  The other entries are safety nets.
        for codepage in ("040904B0", "040904E4", "000004B0"):
            sub = f"\\StringFileInfo\\{codepage}\\ProductVersion"
            value = ctypes.c_void_p(0)
            length = wintypes.UINT(0)
            if query(buf, sub, ctypes.byref(value), ctypes.byref(length)):
                if value.value and length.value > 0:
                    return ctypes.wstring_at(value.value, length.value).rstrip("\x00")
    except Exception:
        return ""
    return ""


def _derive_version_from_git() -> str:
    """Return the most recent reachable ``v*`` tag, stripped of the ``v``."""
    try:
        cwd = os.path.dirname(os.path.abspath(__file__))
        result = subprocess.run(
            ["git", "describe", "--tags", "--abbrev=0", "--match", "v[0-9]*"],
            cwd=cwd, capture_output=True, text=True, timeout=5,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return ""
    if result.returncode != 0:
        return ""
    tag = (result.stdout or "").strip()
    return tag[1:] if tag.startswith("v") else tag


def resolve_version() -> str:
    """Resolve the running installer's version (frozen→EXE, source→git)."""
    if getattr(sys, "frozen", False):
        version = _read_exe_product_version(sys.executable)
        if version:
            return version
    derived = _derive_version_from_git()
    if derived:
        return derived
    return ""


# ─── DLL-locking prevention (PyInstaller --onedir) ────────────────────────────
# When the installer runs as a frozen exe, vcruntime140.dll and
# vcruntime140_1.dll live inside _internal/.  Any child process that
# *inherits* DLL handles — or loads them from the DLL search path —
# will keep those files locked even after the installer exits.
# The three mitigations below prevent that.

def _reset_dll_search_path():
    """Remove the PyInstaller _internal/ dir from the Windows DLL search order.

    Calling SetDllDirectoryW(NULL) tells the loader to stop searching the
    app directory for DLLs, falling back to the standard search sequence
    (System32, Windows, PATH).  This prevents child processes from picking
    up vcruntime140*.dll from _internal/ via DLL search-order inheritance.
    """
    if sys.platform == "win32":
        try:
            ctypes.windll.kernel32.SetDllDirectoryW(None)
        except Exception:
            pass  # non-fatal; best effort


def _free_vc_runtime_handles():
    """Explicitly unload bundled VC runtime DLLs so our reference count drops.

    This is a belt-and-suspenders complement to the search-path fix above.
    If any module in-process has bumped the DLL refcount (e.g. Tkinter or
    subprocess internals), releasing it here helps Windows truly unlock the
    file at installer-exit time.
    """
    if sys.platform != "win32":
        return
    k32 = ctypes.windll.kernel32
    GetModuleHandleW = k32.GetModuleHandleW
    GetModuleHandleW.restype = ctypes.c_void_p
    FreeLibrary = k32.FreeLibrary
    for dll_name in ("vcruntime140.dll", "vcruntime140_1.dll"):
        try:
            handle = GetModuleHandleW(dll_name)
            if handle:
                FreeLibrary(handle)
        except Exception:
            pass  # non-fatal


# ─── Color Palette ────────────────────────────────────────────────────────────
BG_DARK       = "#0f0f1a"
BG_PANEL      = "#1a1a2e"
BG_CARD       = "#16213e"
BG_INPUT      = "#0f3460"
FG_PRIMARY    = "#e0e0ff"
FG_SECONDARY  = "#8888aa"
FG_DIM        = "#555577"
ACCENT        = "#00d4ff"
ACCENT_HOVER  = "#00f0ff"
ACCENT_GLOW   = "#0099cc"
SUCCESS       = "#00e676"
WARNING       = "#ffab40"
ERROR         = "#ff5252"
BTN_BG        = "#0f3460"
BTN_HOVER     = "#1a4a8a"
BTN_CANCEL_BG = "#2a1a2e"
BTN_CANCEL_HV = "#3d2244"
PROGRESS_BG   = "#1a1a2e"
PROGRESS_FG   = "#00d4ff"
BORDER_COLOR  = "#2a2a4e"

FONT_FAMILY   = "Segoe UI"


class FancyInstaller:
    """Modern dark-themed installer for Tlamatini."""

    # ── weighted installation steps ──────────────────────────────────
    STEPS = [
        ("Preparando el directorio de instalación…",  0.05),
        ("Extrayendo archivos…",                  0.60),
        ("Asegurando los entornos de los agents…",       0.05),
        ("Escribiendo la configuración…",             0.05),
        ("Copiando el desinstalador…",               0.05),
        ("Creando los accesos directos…",                0.075),
        ("Registrando las asociaciones de archivo .flw y .fpmt…", 0.075),
        ("Actualizando el escritorio de Windows…",        0.05),
    ]

    def __init__(self, root: tk.Tk, *, install_dir: str | None = None, unattended: bool = False):
        self.root = root
        self.version = resolve_version()
        self.root.title(INSTALL_TEXT["window_title_version"].format(version=self.version)
                        if self.version else INSTALL_TEXT["window_title"])
        self.unattended = unattended
        self.exit_code = EXIT_NOT_STARTED
        self.zip_path = self._find_zip()
        self._package = self._read_package(self.zip_path)
        # The box holds the EXACT folder Tlamatini goes into; nothing is ever appended to it.
        self.install_path = tk.StringVar(value=install_dir if install_dir else self._default_folder())
        self._progress_value = 0.0
        self._installing = False
        self._abort = threading.Event()
        self._abort_lock = threading.Lock()
        self._abort_locked = False

        self._build_ui()
        if not self.zip_path:
            self._show_error(INSTALL_TEXT["missing_package"])
        elif unattended:
            self.root.after(400, self._start_install)

    # ─── Resource helper ──────────────────────────────────────────────
    @staticmethod
    def _find_zip() -> str | None:
        """Find pkg.zip sitting exactly next to the Installer.exe"""
        if getattr(sys, 'frozen', False):
            base = os.path.dirname(sys.executable)
        else:
            base = os.path.abspath(os.path.dirname(__file__))
            
        p = os.path.join(base, "pkg.zip")
        return p if os.path.isfile(p) else None

    # ─── UI Construction ──────────────────────────────────────────────
    def _build_ui(self):
        self.ui = WizardView(
            self.root, removal=False, version=self.version,
            path=self.install_path, steps=self.STEPS,
            start=self._start_install, browse=self._browse,
            abort=self._request_abort, describe=self._describe_folder,
        )
        # Keep the worker and existing integrations on their public UI handles.
        self.path_entry = self.ui.path_entry
        self.browse_btn = self.ui.browse_btn
        self.install_btn = self.ui.primary_btn
        self.cancel_btn = self.ui.cancel_btn
        self.button_row = self.ui.button_row
        self.progress_frame = self.ui.progress_frame
        self.step_label = self.ui.step_label
        self.progress_bar = self.ui.progress_bar
        self.pct_label = self.ui.pct_label
        self.check_labels = self.ui.check_labels
        self.target_label = self.ui.target_label

    # ─── Path helpers ─────────────────────────────────────────────────
    def _on_path_change(self, *_):
        """Refresh the exact-destination preview (kept for older callers)."""
        self.ui._path_changed()

    def _browse(self):
        """Pick the EXACT folder: whatever is chosen here is where Tlamatini goes."""
        current = self.install_path.get().strip().strip("\"'")
        start = current if os.path.isdir(current) else os.path.dirname(current) if current else ""
        options = {"title": INSTALL_TEXT["browse_title"], "mustexist": False, "parent": self.root}
        if start and os.path.isabs(start) and os.path.isdir(start):
            options["initialdir"] = start
        path = filedialog.askdirectory(**options)
        if path:
            self.install_path.set(os.path.normpath(path))

    # ─── Validation ───────────────────────────────────────────────────
    def _validate_path(self) -> str | None:
        """Return the EXACT folder typed (never another one), or None after saying why not."""
        folder, problem, info = self._inspect_folder(self.install_path.get(), probe=True)
        if problem:
            self._refuse(problem)
            return None
        if self.install_path.get().strip() != folder:
            self.install_path.set(folder)  # the same folder, written the standard way
        if not getattr(self, "unattended", False):
            if info["pending"]:
                question = INSTALL_TEXT["recover_question"].format(folder=folder)
                if not messagebox.askyesno(INSTALL_TEXT["recover_title"], question, icon="question",
                                           parent=self.root):
                    return None
            elif info["update"]:
                question = INSTALL_TEXT["update_question"].format(folder=folder)
                if not messagebox.askyesno(INSTALL_TEXT["update_title"], question, icon="question",
                                           parent=self.root):
                    return None
        return folder

    # ─── Enter/Return key ─────────────────────────────────────────────
    def _on_enter_key(self, event=None):
        return self.ui._enter(event)

    # ─── Installation thread ──────────────────────────────────────────
    def _start_install(self):
        if self._installing or self.ui.state == "complete":
            return

        self.zip_path = self._find_zip()
        if not self.zip_path:
            self._show_error(INSTALL_TEXT["missing_package"])
            return
        if self._package is None:
            self._package = self._read_package(self.zip_path)

        target = self._validate_path()
        if target is None:
            return

        self._abort.clear()
        self._abort_locked = False
        self._installing = True
        self.ui.begin(target)

        t = threading.Thread(target=self._run_install, args=(target,), daemon=True)
        t.start()

    # ── Progress helpers (always marshal to main thread) ──────────────
    def _set_progress(self, value: float, status: str | None = None):
        self._progress_value = value
        self.root.after(0, self._update_progress_ui, value, status)

    def _update_progress_ui(self, value: float, status: str | None):
        self.ui.update_progress(value, status)

    def _mark_step(self, idx: int, success: bool = True):
        self.root.after(0, self.ui.mark_step, idx, success)

    def _activate_step(self, idx: int):
        # Every installation step starts here: the natural place to honour Abort.
        self._check_abort()
        self.root.after(0, self.ui.activate_step, idx)

    # ─── Main install pipeline (runs in background thread) ────────────
    # ── User state that must survive a reinstall ──────────────────────────
    # The list lives in ONE place, `preserved_user_state.json`, which
    # apply_update.ps1 and uninstall.py answer to as well. Three private
    # copies is how they drifted: the updater preserved external_mcps.json
    # while the installer preserved nothing.
    _PRESERVE_FALLBACK = (
        "config.json", "external_mcps.json", "contacts.json", "data.keys", "DB",
        "application", "applications", "content_generated", "Temp",
        "context_files", "doc_generated", "documentation", "Templates",
        "Uninstaller.exe",
        "installation.json",
    )

    @staticmethod
    def _preserved_names() -> set:
        """Read the shared list; fall back to the built-in copy.

        FAIL-SAFE, not fail-open: if the file is missing or unreadable we
        preserve the built-in set anyway. Erring towards keeping the user's
        data is the only acceptable direction — the alternative is deleting
        their API keys because a JSON file did not parse.
        """
        here = os.path.dirname(os.path.abspath(__file__))
        for candidate in (os.path.join(here, "preserved_user_state.json"),
                          os.path.join(here, "_internal",
                                       "preserved_user_state.json")):
            try:
                with open(candidate, "r", encoding="utf-8-sig") as fh:
                    doc = json.load(fh)
                names = doc.get("preserve")
                if isinstance(names, list) and names:
                    return {str(n).strip().lower() for n in names if str(n).strip()}
            except Exception:
                continue
        return {n.lower() for n in FancyInstaller._PRESERVE_FALLBACK}

    @staticmethod
    def _is_preserved_member(member: str, target: str, preserved: set) -> bool:
        """True when this zip member belongs to EXISTING user state.

        Matching is on the TOP-LEVEL name, so `DB/db.sqlite3` is protected by
        the entry `DB`. Nothing is skipped unless it is already on disk — a
        fresh install must still receive its seed files.
        """
        normalized = member.replace("\\", "/").strip("/")
        if not normalized:
            return False
        # The live DB is nested in application code, not the top-level DB/
        # export/import directory. Never replace it (or its WAL companions)
        # with the release's seeded database during an in-place reinstall.
        if normalized.lower() in {"_internal/db.sqlite3", "_internal/db.sqlite3-wal",
                                  "_internal/db.sqlite3-shm", "_internal/db.sqlite3-journal"}:
            return os.path.isfile(os.path.join(target, "_internal", "db.sqlite3"))
        top = normalized.split("/")[0]
        if top.lower() not in preserved:
            return False
        return os.path.exists(os.path.join(target, top))

    def _run_install(self, target: str):
        """Install into exactly ``target``. A failure or Abort undoes every change made."""
        self.setup_warnings = []
        self.setup_notice = ""
        try:
            with setup_lock():
                code, detail = self._install_transaction(target)
        except SetupCancelled:
            code, detail = EXIT_ABORTED, INSTALL_TEXT["result_aborted_nothing"]
        except SetupNotStarted as exc:
            code, detail = EXIT_NOT_STARTED, str(exc)
        except Exception as exc:
            traceback.print_exc()
            code, detail = EXIT_NOT_STARTED, INSTALL_TEXT["result_not_started"].format(cause=explain(exc))
        self.exit_code = code
        print(f"[INSTALL] Result {code}: {detail}", flush=True)
        if code == EXIT_INSTALLED:
            self.root.after(0, self._show_success, target)
        else:
            self.root.after(0, self._show_error, detail, code == EXIT_ABORTED)

    def _run_install_steps(self, target: str):
        self._set_progress(0.0, "Verificando la integridad del release antes de instalar…")
        existing_db = os.path.join(target, "_internal", "db.sqlite3")
        if os.path.isfile(existing_db):
            # Keep the DB/WAL in place; next startup applies new migrations.
            # Set before extraction so even an interrupted reinstall retries.
            state_dir = os.path.join(target, "DB")
            os.makedirs(state_dir, exist_ok=True)
            with open(os.path.join(state_dir, "post_update_migrate.flag"), "w", encoding="utf-8") as flag:
                flag.write("in-place reinstall: retained existing database and WAL\n")
        cumulative = 0.0  # tracks completed-step weight

        # ── Step 0: create directory ─────────────────────────────
        step_idx = 0
        self._activate_step(step_idx)
        self._set_progress(0.0, "Creando el directorio de instalación…")
        os.makedirs(target, exist_ok=True)
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 1: extract pkg.zip ──────────────────────────────
        #
        # PRESERVING USER STATE (Angela, 2026-08-12). This used to extract
        # EVERY member unconditionally, so installing over an existing
        # Tlamatini overwrote `config.json` (every provider key and
        # setting), `external_mcps.json` (the whole External-MCP catalog
        # AND its active set), `contacts.json` and the DB. That is why
        # "every time I reinstall, all the external MCPs go fucked" — the
        # self-updater had a $Preserve list and the installer had none.
        #
        # Now the same list guards both. A preserved item is SKIPPED only
        # when it already exists, so a FRESH install still gets its seed
        # files; only an upgrade-in-place leaves the user's copy alone.
        preserved = self._existing_preserved
        # Capture existence ONCE. Otherwise extracting the first seed file
        # makes its new directory look pre-existing and skips sibling seeds.
        preserved = {name for name in preserved if os.path.exists(os.path.join(target, name))}
        kept: list[str] = []
        step_idx = 1
        self._activate_step(step_idx)
        weight = self.STEPS[step_idx][1]
        with zipfile.ZipFile(self.zip_path, "r") as zf:
            members = zf.namelist()
            total = len(members)
            sizes = {entry.filename: entry.file_size for entry in zf.infolist()}
            remaining = sum(sizes.values())
            for i, member in enumerate(members, 1):
                # Abort is honoured between files, and the disk is re-checked as we
                # go, so a filling drive is reported (and undone) before a write fails.
                self._check_abort()
                if i % 250 == 1:
                    self._check_space(target, remaining)
                remaining -= sizes.get(member, 0)
                if self._is_preserved_member(member, target, preserved):
                    top = member.replace("\\", "/").split("/")[0]
                    if top not in kept:
                        kept.append(top)
                else:
                    zf.extract(member, target)
                frac = i / total
                self._set_progress(
                    cumulative + weight * frac,
                    f"Extrayendo archivos… ({i}/{total})",
                )
        if kept:
            print(f"[INSTALL] Preserved existing user state: {', '.join(sorted(kept))}")
        self._clear_preserved_agents_marker(target)
        cumulative += weight
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 2: Secure agent environments (PyInstaller fix) ──────
        step_idx = 2
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Asegurando los entornos de los agents…")
        self._patch_agent_environments(os.path.join(target, "Tlamatini"))
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 3: write CreateShortcut.json ────────────────────
        step_idx = 3
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Escribiendo la configuración…")
        config_data = {"InstallDir": target.replace("/", "\\")}
        config_path = os.path.join(target, "CreateShortcut.json")
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(config_data, f, indent=4)
        # A new identity on every install: the first start after it resets every account's saved interface.
        with open(os.path.join(target, "installation.json"), "w", encoding="utf-8") as identity_file:
            json.dump({"install_id": uuid.uuid4().hex, "origin": "installer"}, identity_file, indent=2)
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 4: copy Uninstaller.exe + register in "Installed apps" ──
        step_idx = 4
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Copiando el desinstalador…")
        self._copy_uninstaller(target)
        # Now that Uninstaller.exe is in place, advertise Tlamatini in the
        # Windows Settings ▸ Apps ▸ Installed apps (and legacy Programs and
        # Features) list with a working Uninstall button. Per-user (HKCU),
        # non-fatal: a registry hiccup must not fail the whole install.
        self._set_progress(cumulative, "Registrando en Windows…")
        self._register_programs_entry(target)
        # Companion-app discovery is registered INDEPENDENTLY of the ARP entry
        # above (REQ-S2-INSTALL-001/002/003): a valid installed agents catalog
        # must be discoverable by FlowPills even when Uninstaller.exe is missing
        # or the ARP registration raised. Own fail-open boundary inside.
        self._register_companion_discovery(target)
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 5: create the shortcuts ─────────────────────────
        step_idx = 5
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Creando los accesos directos…")
        self._create_shortcuts(target)
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 6: register both flow formats ─────────────────────────
        step_idx = 6
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Registrando las asociaciones de archivo .flw y .fpmt…")
        self._run_ps1("register_flw.ps1", target)
        self._run_ps1("register_fpmt.ps1", target)
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(cumulative)
        self._mark_step(step_idx)

        # ── Step 7: Restart Explorer ──────────────────────────────
        step_idx = 7
        self._activate_step(step_idx)
        self._set_progress(cumulative, "Actualizando el escritorio de Windows…")
        self._restart_explorer()
        cumulative += self.STEPS[step_idx][1]
        self._set_progress(1.0, "¡Instalación completa!")
        self._mark_step(step_idx)

        # ── Done ─────────────────────────────────────────────────

    def _clear_preserved_agents_marker(self, target: str):
        """Stop advertising a restored installation as an uninstalled catalog."""
        marker = os.path.join(target, PRESERVED_AGENTS_MARKER)
        try:
            os.unlink(marker)
        except FileNotFoundError:
            pass
        except OSError as exc:
            # Discovery metadata is fail-open, just like registry publication.
            warning = f"The old preserved-agents marker could not be removed: {marker}. {exc}"
            self.setup_warnings.append(warning)
            print(f"[INSTALL] {warning}")


    @staticmethod
    def _get_clean_env():
        """Retrieve a clean environment without PyInstaller's DLL paths to prevent locking."""
        clean_env = os.environ.copy()
        if getattr(sys, 'frozen', False):
            # Remove _MEIPASS and the exe directory from PATH so child
            # processes never discover vcruntime140*.dll inside _internal/.
            meipass = (sys._MEIPASS if hasattr(sys, '_MEIPASS') else "").lower()
            exe_dir = os.path.dirname(sys.executable).lower()
            internal_dir = os.path.join(exe_dir, "_internal").lower()
            blocked = {meipass, exe_dir, internal_dir}
            paths = clean_env.get("PATH", "").split(os.pathsep)
            paths = [
                p for p in paths
                if p.lower() not in blocked
                and not any(p.lower().startswith(b + os.sep) for b in blocked if b)
            ]
            clean_env["PATH"] = os.pathsep.join(paths)
        return clean_env

    # ─── Shortcuts ────────────────────────────────────────────────────
    def _create_shortcuts(self, target_dir: str):
        """Desktop and install-folder shortcuts that open Tlamatini-Spanish.exe directly.

        Windows' own Shell Link object writes them, the same way Explorer's
        "Create shortcut" does: no PowerShell, no Script Host and no
        conhost.exe wrapper, so locked-down (CLM, AppLocker, security-tool)
        machines get a shortcut that opens. CreateShortcut.ps1, which also
        points straight at the program now, is only the fallback.
        """
        try:
            links = create_app_shortcuts(target_dir, APP_EXE, SHORTCUT_NAME, SHORTCUT_DESCRIPTION)
        except Exception as exc:
            print(f"[INSTALL] Windows no pudo crear los accesos directos por sí mismo ({exc}); "
                  "se intenta con CreateShortcut.ps1.", flush=True)
            self._run_ps1("CreateShortcut.ps1", target_dir)
            return
        for link in links:
            print(f"[INSTALL] Acceso directo creado (abre {APP_EXE} directamente): {link}", flush=True)

    # ─── PS1 helper ───────────────────────────────────────────────────
    def _run_ps1(self, filename: str, target_dir: str):
        dst = os.path.join(target_dir, filename)
        if not os.path.isfile(dst):
            raise FileNotFoundError(f"{filename} no se encontró en {dst}")
        return run_powershell(dst, env=self._get_clean_env())

    # ─── Uninstaller copy helper ─────────────────────────────────────
    @staticmethod
    def _copy_uninstaller(target_dir: str):
        """Copy Uninstaller.exe from next to the installer into the install dir."""
        import shutil
        if getattr(sys, 'frozen', False):
            base = os.path.dirname(sys.executable)
        else:
            base = os.path.abspath(os.path.dirname(__file__))

        src = os.path.join(base, "Uninstaller.exe")
        if os.path.isfile(src):
            dst = os.path.join(target_dir, "Uninstaller.exe")
            shutil.copy2(src, dst)
        else:
            raise FileNotFoundError(
                f"Falta Uninstaller.exe en la carpeta del release: {src}. "
                "Restaura la carpeta del release completa y vuelve a intentarlo."
            )

    # ─── "Installed apps" (Add/Remove Programs) registration ─────────
    def _register_programs_entry(self, target_dir: str):
        """Write the per-user ARP entry so Tlamatini appears in Windows'
        Settings ▸ Apps ▸ Installed apps (and legacy Programs and Features),
        with an Uninstall button that launches the bundled Uninstaller.exe.

        Self-contained (the installer is a standalone frozen exe and cannot
        import agent.*). HKCU only — matches the per-user, non-elevated install.
        Best-effort: never raises into the install pipeline.
        """
        if sys.platform != "win32":
            return
        try:
            import winreg

            install_dir = os.path.abspath(target_dir)
            uninstaller = os.path.join(install_dir, "Uninstaller.exe")
            if not os.path.isfile(uninstaller):
                print("WARNING: Uninstaller.exe missing — skipping Installed-apps registration.")
                return

            icon = os.path.join(install_dir, "Tlamatini.ico")
            exe = os.path.join(install_dir, "Tlamatini-Spanish.exe")
            display_icon = icon if os.path.isfile(icon) else (
                f"{exe},0" if os.path.isfile(exe) else uninstaller
            )
            quoted_uninstaller = f'"{uninstaller}"'

            # EstimatedSize (KB) for the "Size" column — best-effort, capped.
            size_kb = 0
            try:
                seen = 0
                total = 0
                for root, _dirs, files in os.walk(install_dir):
                    for name in files:
                        seen += 1
                        if seen > 60000:
                            raise StopIteration
                        try:
                            total += os.path.getsize(os.path.join(root, name))
                        except OSError:
                            pass
                size_kb = total // 1024
            except StopIteration:
                size_kb = total // 1024
            except Exception:
                size_kb = 0

            key_path = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\Tlamatini-Spanish"
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                winreg.SetValueEx(key, "DisplayName", 0, winreg.REG_SZ, "Tlamatini-Spanish")
                if self.version:
                    winreg.SetValueEx(key, "DisplayVersion", 0, winreg.REG_SZ, self.version)
                winreg.SetValueEx(key, "Publisher", 0, winreg.REG_SZ, "XAIHT")
                winreg.SetValueEx(key, "DisplayIcon", 0, winreg.REG_SZ, display_icon)
                winreg.SetValueEx(key, "InstallLocation", 0, winreg.REG_SZ, install_dir)
                winreg.SetValueEx(key, "UninstallString", 0, winreg.REG_SZ, quoted_uninstaller)
                # There is no silent-uninstall mode; do not advertise one.
                try:
                    winreg.DeleteValue(key, "QuietUninstallString")
                except FileNotFoundError:
                    pass
                winreg.SetValueEx(key, "URLInfoAbout", 0, winreg.REG_SZ,
                                  "https://github.com/XAIHT/Tlamatini-Spanish")
                winreg.SetValueEx(key, "NoModify", 0, winreg.REG_DWORD, 1)
                winreg.SetValueEx(key, "NoRepair", 0, winreg.REG_DWORD, 1)
                if size_kb > 0:
                    winreg.SetValueEx(key, "EstimatedSize", 0, winreg.REG_DWORD, size_kb)
            print(f"Registered Tlamatini in Installed apps (HKCU): {key_path}")
        except Exception as e:
            print(f"WARNING: Could not register Installed-apps entry: {e}")
            self.setup_warnings = [*getattr(self, "setup_warnings", []),
                                   f"El registro en las aplicaciones instaladas de Windows necesita atención: {e}"]

    def _register_companion_discovery(self, target_dir: str):
        """Write the HKCU companion-app discovery key (Software\\XAIHT\\Tlamatini) so
        XAIHT companion apps (Tlamatini-FlowPills) can find the agents root without
        importing Python or scanning drives.

        INDEPENDENT of the Installed-apps/ARP registration and of Uninstaller.exe
        (REQ-S2-INSTALL-001/002/003): an install with a valid agents catalog must be
        discoverable by FlowPills even when ARP registration is skipped or fails.
        Self-contained (the installer is a standalone frozen exe and cannot import
        agent.*). HKCU only, fail-open — never raises into the install pipeline.
        """
        if sys.platform != "win32":
            return
        try:
            import json
            import winreg

            install_dir = os.path.abspath(target_dir)
            agents_root = os.path.join(install_dir, "agents")
            manifest_path = os.path.join(agents_root, "_tlamatini_agents_manifest.json")
            catalog_version = ""
            try:
                if os.path.isfile(manifest_path):
                    # utf-8-sig tolerates a BOM if one was written.
                    with open(manifest_path, encoding="utf-8-sig") as mf:
                        catalog_version = str(json.load(mf).get("agent_catalog_version", "") or "")
            except Exception:
                catalog_version = ""

            disc_key = r"Software\XAIHT\Tlamatini-Spanish"
            # REQ-S2-INSTALL-004 / REQ-S2-REG-001: write ALL SIX values, empty string
            # when unknown, so no stale value from a previous install survives.
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, disc_key) as dkey:
                winreg.SetValueEx(dkey, "InstallLocation", 0, winreg.REG_SZ, install_dir)
                winreg.SetValueEx(dkey, "AgentsRoot", 0, winreg.REG_SZ, agents_root)
                winreg.SetValueEx(dkey, "SourceAgentsRoot", 0, winreg.REG_SZ, "")
                winreg.SetValueEx(
                    dkey, "AgentManifestPath", 0, winreg.REG_SZ,
                    manifest_path if os.path.isfile(manifest_path) else "",
                )
                winreg.SetValueEx(dkey, "Version", 0, winreg.REG_SZ, self.version or "")
                winreg.SetValueEx(dkey, "AgentCatalogVersion", 0, winreg.REG_SZ, catalog_version)
            print(f"Registered companion-app discovery (HKCU): {disc_key}")
        except Exception as de:
            print(f"WARNING: Could not register companion-app discovery: {de}")
            self.setup_warnings = [*getattr(self, "setup_warnings", []),
                                   f"El descubrimiento de la app complementaria necesita atención: {de}"]

    # ─── Desktop refresh helper ──────────────────────────────────────
    @staticmethod
    def _restart_explorer():
        """Invalidate associations without deleting caches or waiting on every app."""
        try:
            ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, None, None)
        except OSError as exc:
            print(f"WARNING: Desktop refresh failed: {exc}")

    # ─── Environment Patching helper ──────────────────────────────────
    def _patch_agent_environments(self, tlamatini_dir: str):
        """
        Scans all Python files injected by checking for agent definitions or 
        views.py to inject PyInstaller DLL resolution workarounds dynamically.
        """
        anchor = "    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):"
        patch = (
            "    # Reset PyInstaller's DLL search path alteration on Windows\n"
            "    # If we don't do this, child Python processes will WinError 1114 when loading C extensions (like torch)\n"
            "    if sys.platform.startswith('win'):\n"
            "        try:\n"
            "            import ctypes\n"
            "            if hasattr(ctypes.windll.kernel32, 'SetDllDirectoryW'):\n"
            "                ctypes.windll.kernel32.SetDllDirectoryW(None)\n"
            "        except Exception:\n"
            "            pass\n\n"
            "    # Remove PyInstaller's _MEIPASS from PATH to prevent DLL conflicts in child processes\n"
            "    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):"
        )
        
        try:
            import glob
            # Include main views.py and agents logic
            paths_to_check = glob.glob(os.path.join(tlamatini_dir, "agent", "agents", "*", "*.py"))
            paths_to_check.append(os.path.join(tlamatini_dir, "agent", "views.py"))

            for filepath in paths_to_check:
                if not os.path.exists(filepath):
                    continue
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if anchor is present and it hasn't already been patched
                if anchor in content and "SetDllDirectoryW" not in content:
                    content = content.replace(anchor, patch)
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
        except Exception as e:
            print(f"Non-fatal error patching agent environments: {e}")

    # ─── Completion dialogs ───────────────────────────────────────────
    def _show_success(self, target: str):
        self._installing = False
        self.exit_code = EXIT_INSTALLED
        notice = getattr(self, "setup_notice", "")
        detail = INSTALL_TEXT["result_installed"].format(folder=target) + ("\n\n" + notice if notice else "")
        self.ui.finish(success=True, target=target, detail=detail)
        self._close_soon()

    def _show_error(self, detail: str, aborted: bool = False):
        self._installing = False
        self.ui.finish(success=False, detail=detail, aborted=aborted)
        self._close_soon()

    # ─── Exact destination: checks, live preview and refusals ────────────────
    @staticmethod
    def _read_package(zip_path):
        """Size, deepest path and file count of pkg.zip (its directory only; nothing is extracted)."""
        if not zip_path:
            return None
        try:
            with zipfile.ZipFile(zip_path, "r") as package:
                entries = package.infolist()
        except (OSError, zipfile.BadZipFile) as exc:
            print(f"[INSTALL] pkg.zip could not be read: {exc!r}", flush=True)
            return None
        files = [entry for entry in entries if not entry.is_dir()]
        return {
            "bytes": sum(entry.file_size for entry in files),
            "longest": max((len(entry.filename.rstrip("/")) for entry in entries), default=0),
            "files": len(files),
        }

    @staticmethod
    def _default_folder() -> str:
        """The folder Windows lists for an existing installation, else <system drive>\\<product>."""
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, ARP_KEY) as key:
                previous = str(winreg.QueryValueEx(key, "InstallLocation")[0] or "")
            if previous and os.path.isfile(os.path.join(previous, APP_EXE)):
                return os.path.normpath(previous)
        except OSError:
            pass
        return (os.environ.get("SystemDrive") or "C:").rstrip("\\/") + "\\" + DEFAULT_FOLDER_NAME

    @staticmethod
    def _setup_dir() -> str:
        if getattr(sys, "frozen", False):
            return os.path.dirname(os.path.abspath(sys.executable))
        return os.path.dirname(os.path.abspath(__file__))

    @staticmethod
    def _is_tlamatini_folder(folder) -> bool:
        return any(os.path.exists(os.path.join(folder, *marker.split("/"))) for marker in INSTALLATION_MARKERS)

    @staticmethod
    def _write_test(folder) -> str:
        """Create and delete a tiny folder and file; return why it failed ("" when writable)."""
        probe = os.path.join(folder, f".tlamatini-write-test-{uuid.uuid4().hex[:12]}")
        try:
            os.mkdir(probe)
            try:
                with open(os.path.join(probe, "probe.txt"), "w", encoding="utf-8") as stream:
                    stream.write("Tlamatini setup write test\n")
            finally:
                try:
                    os.remove(os.path.join(probe, "probe.txt"))
                except OSError:
                    pass
                os.rmdir(probe)
        except OSError as exc:
            return explain(exc)
        return ""

    def _inspect_folder(self, raw: str, *, probe: bool):
        """Check the EXACT folder typed. Returns (folder, problem, info).

        Nothing is guessed or appended. With probe=True a tiny write test runs
        and removes itself; nothing else is ever created here.
        """
        folder, problem = parse_folder(raw, product=PRODUCT, name=DEFAULT_FOLDER_NAME)
        if problem:
            return None, problem, None
        drive = os.path.splitdrive(folder)[0]
        example = (os.environ.get("SystemDrive") or "C:").rstrip("\\/") + "\\" + DEFAULT_FOLDER_NAME
        if not os.path.isdir(drive + "\\"):
            key = "no_share" if drive.startswith("\\\\") else "no_drive"
            return None, INSTALL_TEXT[key].format(drive=drive), None
        if not outside_user_profiles(folder):
            return None, INSTALL_TEXT["inside_profiles"].format(example=example), None
        windows = os.environ.get("SystemRoot") or os.environ.get("WINDIR") or ""
        if windows and same_or_inside(folder, windows):
            return None, INSTALL_TEXT["inside_windows"].format(folder=folder, example=example), None
        setup_dir = self._setup_dir()
        if same_or_inside(folder, setup_dir):
            return None, INSTALL_TEXT["setup_folder"].format(folder=folder, example=example), None
        if same_or_inside(setup_dir, folder):
            return None, INSTALL_TEXT["contains_setup"].format(folder=folder, example=example), None
        update = pending = False
        if os.path.lexists(folder):
            if not os.path.isdir(folder):
                return None, INSTALL_TEXT["is_file"].format(folder=folder), None
            if os.path.normcase(os.path.realpath(folder)) != os.path.normcase(folder):
                return None, INSTALL_TEXT["redirected"].format(folder=folder, example=example), None
            if (os.path.exists(os.path.join(folder, ".git"))
                    or os.path.isfile(os.path.join(folder, "Tlamatini", "manage.py"))):
                return None, INSTALL_TEXT["source_checkout"].format(folder=folder, example=example), None
            try:
                entries = os.listdir(folder)
            except OSError as exc:
                return None, explain(exc), None
            if entries:
                if not self._is_tlamatini_folder(folder):
                    shown = sorted(entries, key=str.casefold)
                    sample = ", ".join(shown[:3]) + (", …" if len(shown) > 3 else "")
                    return None, INSTALL_TEXT["foreign"].format(
                        folder=folder, sample=sample,
                        suggestion=os.path.join(folder, DEFAULT_FOLDER_NAME)), None
                pending = Recovery.pending(folder)
                update = not pending
        package = self._package or {}
        longest = int(package.get("longest", 0))
        if longest and not long_paths_enabled():
            extra = BACKUP_PREFIX if (update or pending) else 1
            needed_length = len(folder) + extra + longest
            if needed_length > MAX_PATH_SHORT:
                return None, INSTALL_TEXT["too_long"].format(
                    needed=needed_length, limit=MAX_PATH_SHORT + 1,
                    room=max(MAX_PATH_SHORT - extra - longest, 3), example=example), None
        anchor = folder
        while not os.path.exists(anchor):
            parent = os.path.dirname(anchor)
            if parent == anchor:
                break
            anchor = parent
        try:
            free = shutil.disk_usage(anchor).free
        except OSError as exc:
            return None, explain(exc), None
        needed = int(package.get("bytes", 0)) + SPACE_MARGIN
        if free < needed:
            return None, INSTALL_TEXT["no_space"].format(
                drive=drive, needed=human_size(needed), free=human_size(free),
                missing=human_size(needed - free)), None
        if probe:
            reason = self._write_test(folder if os.path.isdir(folder) else anchor)
            if reason:
                return None, INSTALL_TEXT["not_writable"].format(folder=folder, reason=reason, example=example), None
        return folder, None, {"update": update, "pending": pending, "needed": needed, "free": free, "drive": drive}

    def _describe_folder(self, raw: str):
        """Live preview under the box: exactly where it goes, or why it cannot."""
        folder, problem, info = self._inspect_folder(raw, probe=False)
        if problem:
            return problem, False
        if info["pending"]:
            return INSTALL_TEXT["preview_recover"].format(folder=folder), True
        if info["update"]:
            return INSTALL_TEXT["preview_update"].format(folder=folder), True
        return INSTALL_TEXT["preview_ok"].format(folder=folder, needed=human_size(info["needed"]),
                                                 drive=info["drive"], free=human_size(info["free"])), True

    def _refuse(self, problem: str):
        print(f"[INSTALL] Folder refused: {problem}", flush=True)
        if getattr(self, "unattended", False):
            self.exit_code = EXIT_NOT_STARTED
            self._show_error(problem)
        else:
            messagebox.showerror(INSTALL_TEXT["invalid_title"], problem, parent=self.root)

    def _close_soon(self):
        """Unattended runs close by themselves so the exit code reaches the caller."""
        if getattr(self, "unattended", False):
            self.root.after(2500, self.root.destroy)

    # ─── Abort: stop at any moment, undo everything ──────────────────────────
    def _request_abort(self):
        """Abort button, Escape, or the window's close button while installing."""
        abort = getattr(self, "_abort", None)
        if not self._installing or abort is None or abort.is_set():
            return
        if getattr(self, "_abort_locked", False):
            self.ui.note(INSTALL_TEXT["abort_too_late"])
            return
        if not messagebox.askyesno(INSTALL_TEXT["abort_title"], INSTALL_TEXT["abort_question"],
                                   icon="warning", default="no", parent=self.root):
            return
        with self._abort_guard():
            if self._abort_locked or not self._installing:
                self.ui.note(INSTALL_TEXT["abort_too_late"])
                return
            abort.set()
        print("[INSTALL] Abort requested by the person running setup.", flush=True)
        self.ui.aborting()

    def _check_abort(self):
        abort = getattr(self, "_abort", None)
        if abort is not None and abort.is_set():
            raise SetupCancelled()

    def _abort_guard(self):
        lock = getattr(self, "_abort_lock", None)
        if lock is None:
            lock = self._abort_lock = threading.Lock()
        return lock

    def _ui_later(self, method: str, *args, **kwargs):
        ui = getattr(self, "ui", None)
        if ui is not None:
            self.root.after(0, lambda: getattr(ui, method)(*args, **kwargs))

    # ─── The transaction ─────────────────────────────────────────────────────
    def _install_transaction(self, target: str):
        """Everything done under the setup lock. Returns (exit code, detail)."""
        self._set_progress(0, INSTALL_TEXT["checking"])
        self._check_abort()
        try:
            document = verify_package(self.zip_path)
        except Exception as exc:
            traceback.print_exc()
            raise SetupNotStarted(INSTALL_TEXT["verify_failed"].format(cause=explain(exc))) from exc
        self._check_abort()
        if owned_processes(target):
            raise SetupNotStarted(INSTALL_TEXT["running"].format(folder=target))
        recovery = Recovery(target, lambda message: self._set_progress(0, message))
        recovery.recover_previous()
        target_existed = os.path.isdir(target)
        self._existing_preserved = {name for name in self._preserved_names()
                                    if os.path.exists(os.path.join(target, name))}
        names = [name for name in document["files"] if not self._is_preserved_member(
            name, target, self._existing_preserved)]
        names += ["runtime-assets.json", "CreateShortcut.json", "Uninstaller.exe", "installation.json", SHORTCUT_NAME,
                  "CreateShortcut_Temp.vbs"]
        # Reinstall clears the uninstall-only marker. Include it in recovery so a
        # later failure restores the preserved catalog.
        names.append(PRESERVED_AGENTS_MARKER)
        # The existing environment patcher can edit older retained code too.
        for parent, _dirs, files in os.walk(os.path.join(target, "Tlamatini")):
            names += [os.path.relpath(os.path.join(parent, name), target).replace("\\", "/")
                      for name in files if name.endswith(".py")]
        required = sum(record["bytes"] for record in document["files"].values())
        with zipfile.ZipFile(self.zip_path, "r") as package:
            directories = [entry.filename.rstrip("/") for entry in package.infolist() if entry.is_dir()]
        self._check_abort()
        abort = getattr(self, "_abort", None)
        recovery.prepare(names, required_space=required, created_directories=directories,
                         cancelled=abort.is_set if abort is not None else None)
        try:
            self._run_install_steps(target)
            with self._abort_guard():
                self._check_abort()
                self._abort_locked = True
        except Exception as exc:
            return self._undo(recovery, exc, target, target_existed)
        self._ui_later("lock_abort")
        self.setup_notice = "\n".join(filter(None, [recovery.commit(), *self.setup_warnings]))
        return EXIT_INSTALLED, ""

    def _undo(self, recovery, exc, target, target_existed):
        """Put everything back after a failure or Abort. Returns (exit code, detail)."""
        aborted = isinstance(exc, SetupCancelled)
        if not aborted:
            traceback.print_exc()
        cause = INSTALL_TEXT["aborted_by_person"] if aborted else explain(exc)
        print(f"[INSTALL] {'Abort' if aborted else 'Failure'}: undoing every change in {target}. {cause}",
              flush=True)
        self._ui_later("begin_recovery", cause, aborted=aborted)
        self._set_progress(0, INSTALL_TEXT["undoing"] if aborted else INSTALL_TEXT["restoring"])
        try:
            recovery.rollback()
        except Exception as undo_error:
            traceback.print_exc()
            return EXIT_NEEDS_ATTENTION, INSTALL_TEXT["result_undo_incomplete"].format(
                cause=cause, undo=explain(undo_error), folder=target)
        code = EXIT_ABORTED if aborted else EXIT_FAILED
        prefix = "result_aborted_" if aborted else "result_failed_"
        if target_existed:
            return code, INSTALL_TEXT[prefix + "restored"].format(folder=target, cause=cause)
        if os.path.lexists(target):
            items = ", ".join(self._leftovers(target)) or "…"
            return code, INSTALL_TEXT[prefix + "partial"].format(folder=target, cause=cause, items=items)
        return code, INSTALL_TEXT[prefix + "removed"].format(folder=target, cause=cause)

    @staticmethod
    def _leftovers(target, limit=8):
        found = []
        for parent, dirs, files in os.walk(target):
            for name in files + dirs:
                found.append(os.path.relpath(os.path.join(parent, name), target))
                if len(found) >= limit:
                    return found + ["…"]
        return found

    def _check_space(self, target: str, remaining: int):
        """Stop cleanly (and undo) before Windows reports a full disk halfway through a file."""
        try:
            free = shutil.disk_usage(target).free
        except OSError:
            return
        if free < remaining + 16 * 1024 * 1024:
            raise RuntimeError(INSTALL_TEXT["space_ran_out"].format(
                drive=os.path.splitdrive(target)[0] or target, free=human_size(free),
                remaining=human_size(remaining)))


# ─── Entry point ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    from setup_logging import configure
    configure("installation")
    OPTIONS = parse_arguments(sys.argv)
    print(f"[INSTALL] Options: {OPTIONS}", flush=True)
    # ── Layer 1: reset DLL search path BEFORE anything else ──────────
    # This prevents child processes from discovering vcruntime140*.dll
    # inside PyInstaller's _internal/ directory.
    _reset_dll_search_path()

    # Tell the PyInstaller bootloader splash that Python is now running.
    # This is a no-op when the script is run directly (not from a bundle).
    try:
        if os.environ.get("_PYI_SPLASH_IPC"):
            import pyi_splash
            pyi_splash.update_text(INSTALL_TEXT["loading"])
    except Exception:
        pass

    try:
        root = tk.Tk()
    except tk.TclError as exc:
        traceback.print_exc()
        fatal_message(INSTALL_TEXT["fatal_title"], INSTALL_TEXT["fatal_window"].format(cause=explain(exc)),
                      show=not OPTIONS["unattended"])
        sys.exit(EXIT_NOT_STARTED)
    root.withdraw()             # hide the window while the UI is being built

    app = FancyInstaller(root, install_dir=OPTIONS["install_dir"], unattended=OPTIONS["unattended"])

    root.update_idletasks()     # flush geometry/draw events so the window is
                                # fully rendered before the splash disappears

    # Dismiss the splash and reveal the installer window in one beat so there
    # is no visible gap between the two.
    try:
        if os.environ.get("_PYI_SPLASH_IPC"):
            import pyi_splash
            pyi_splash.close()
    except Exception:
        pass

    try:
        root.deiconify()        # show the fully-built installer window
    except tk.TclError:
        pass                    # window was destroyed during init (e.g. pkg.zip missing)

    root.mainloop()

    # ── Layer 4: release VC runtime DLL handles before exit ──────────
    # This drops our in-process reference count so Windows can truly
    # unlock the files once the process terminates.
    _free_vc_runtime_handles()
    print(f"[INSTALL] Exit code {app.exit_code}", flush=True)
    sys.exit(app.exit_code)
