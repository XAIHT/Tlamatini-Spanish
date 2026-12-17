# Shortcut Creator for Tlamatini-Spanish
# Reads the installation directory from CreateShortcut.json and writes
# Tlamatini-Spanish.lnk on the Desktop and in the installation folder.
#
# The shortcut opens Tlamatini-Spanish.exe DIRECTLY, exactly like Explorer's
# "Create shortcut". It used to open conhost.exe with Tlamatini-Spanish.exe as
# an argument: on locked-down computers (security tools, AppLocker,
# Constrained Language Mode) that wrapper is blocked, so the shortcut did
# nothing.
#
# The installer now writes the shortcuts itself through Windows' Shell Link
# object (setup_windows.create_app_shortcuts). This script is its fallback and
# still works on its own. It runs in Constrained Language Mode: it needs only
# Windows Script Host (cscript), and uses COM only in Full Language mode.

param(
    [switch]$DesktopOnly,
    [switch]$LocalOnly
)

$ErrorActionPreference = 'Stop'

$scriptDir = $PSScriptRoot
$configPath = Join-Path $scriptDir "CreateShortcut.json"
$linkName = "Tlamatini-Spanish.lnk"
$description = "Servidor de desarrollo de Tlamatini-Spanish"
$fullLanguage = $ExecutionContext.SessionState.LanguageMode -eq 'FullLanguage'

Write-Host "Creador de accesos directos de Tlamatini-Spanish" -ForegroundColor Cyan
Write-Host "============================" -ForegroundColor Cyan
Write-Host ""

if ($DesktopOnly -and $LocalOnly) {
    Write-Host "Error: usa -DesktopOnly o -LocalOnly, no los dos." -ForegroundColor Red
    exit 1
}
$mode = "both"
if ($DesktopOnly) { $mode = "desktop" }
if ($LocalOnly) { $mode = "local" }

# Read install directory from CreateShortcut.json
if (-not (Test-Path -LiteralPath $configPath)) {
    Write-Host "Error: no existe CreateShortcut.json en: $configPath" -ForegroundColor Red
    Write-Host "Hay que crearlo con un contenido como este:" -ForegroundColor Yellow
    Write-Host '  { "InstallDir": "D:\\Tlamatini-Spanish" }' -ForegroundColor Yellow
    exit 1
}

try {
    $config = Get-Content -LiteralPath $configPath -Raw -Encoding UTF8 | ConvertFrom-Json
} catch {
    Write-Host "Error: no se pudo leer CreateShortcut.json: $_" -ForegroundColor Red
    exit 1
}

if (-not $config.InstallDir) {
    Write-Host 'Error: falta la llave "InstallDir" en CreateShortcut.json' -ForegroundColor Red
    exit 1
}

$installDir = $config.InstallDir
if (-not (Test-Path -LiteralPath $installDir)) {
    Write-Host "Error: no existe la carpeta destino: $installDir" -ForegroundColor Red
    exit 1
}

# A trailing backslash would escape the closing quote of a native argument.
$installDir = (Resolve-Path -LiteralPath $installDir).Path.TrimEnd('\')
$exePath = Join-Path $installDir "Tlamatini-Spanish.exe"
$iconPath = Join-Path $installDir "Tlamatini.ico"

Write-Host "Carpeta destino:          $installDir" -ForegroundColor White
Write-Host "El acceso directo abre:   $exePath" -ForegroundColor White

if (-not (Test-Path -LiteralPath $exePath)) {
    Write-Host "Error: falta Tlamatini-Spanish.exe en: $exePath" -ForegroundColor Red
    exit 1
}

if (Test-Path -LiteralPath $iconPath) {
    Write-Host "Icono:                    $iconPath" -ForegroundColor White
} else {
    Write-Host "Aviso: falta Tlamatini.ico - el acceso directo usa el icono incluido en el .exe." -ForegroundColor Yellow
    $iconPath = $exePath
}
Write-Host ""

# Windows Script Host writes the shortcuts. Every shortcut is deleted first and
# checked afterwards, so a success can never be an old file left behind.
$vbsScript = @"
Option Explicit
Dim objArgs, objShell, objFSO, strInstallDir, strLinkName, strExe, strIcon
Dim strDescription, strMode, intFailures
Set objArgs = WScript.Arguments
strInstallDir = objArgs(0)
strLinkName = objArgs(1)
strExe = objArgs(2)
strIcon = objArgs(3)
strDescription = objArgs(4)
strMode = objArgs(5)
intFailures = 0
Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

Sub MakeLink(strPath)
    Dim objLink
    On Error Resume Next
    If objFSO.FileExists(strPath) Then objFSO.DeleteFile strPath, True
    Set objLink = objShell.CreateShortcut(strPath)
    objLink.TargetPath = strExe
    objLink.Arguments = ""
    objLink.WorkingDirectory = strInstallDir
    objLink.Description = strDescription
    objLink.WindowStyle = 1
    objLink.IconLocation = strIcon & ",0"
    objLink.Save
    If Err.Number <> 0 Then
        WScript.Echo "[ERROR] " & strPath & ": " & Err.Description
        intFailures = intFailures + 1
        Err.Clear
    ElseIf Not objFSO.FileExists(strPath) Then
        WScript.Echo "[ERROR] " & strPath & ": Windows no guardo el acceso directo."
        intFailures = intFailures + 1
    Else
        WScript.Echo "[OK] Creado (abre el programa directamente): " & strPath
    End If
End Sub

If strMode <> "local" Then MakeLink objShell.SpecialFolders("Desktop") & "\" & strLinkName
If strMode <> "desktop" Then MakeLink strInstallDir & "\" & strLinkName
WScript.Quit intFailures
"@

$vbsPath = Join-Path $scriptDir "CreateShortcut_Temp.vbs"
$created = $false
try {
    $vbsScript | Out-File -LiteralPath $vbsPath -Encoding ASCII
    $output = & cscript.exe //NoLogo $vbsPath $installDir $linkName $exePath $iconPath $description $mode 2>&1
    $output | ForEach-Object { Write-Host $_ }
    $created = ($LASTEXITCODE -eq 0)
} catch {
    Write-Host "[!] Windows Script Host no pudo ejecutarse: $_" -ForegroundColor Yellow
} finally {
    Remove-Item -LiteralPath $vbsPath -ErrorAction SilentlyContinue
}

# Windows Script Host may be switched off or blocked by policy. In Full
# Language mode PowerShell can still use the same Shell object through COM;
# Constrained Language Mode forbids COM, so there it is a clear failure.
if (-not $created) {
    if (-not $fullLanguage) {
        Write-Host "Error: Windows Script Host no pudo crear los accesos directos, y este PowerShell funciona en Constrained Language Mode, que no permite el fallback COM." -ForegroundColor Red
        Write-Host "Haz clic derecho en Tlamatini-Spanish.exe dentro de $installDir y elige 'Crear acceso directo'." -ForegroundColor Yellow
        exit 1
    }
    Write-Host "Creando los accesos directos con el fallback COM de PowerShell..." -ForegroundColor White
    try {
        $shell = New-Object -ComObject WScript.Shell
        $links = @()
        if ($mode -ne "local") { $links += Join-Path $shell.SpecialFolders.Item("Desktop") $linkName }
        if ($mode -ne "desktop") { $links += Join-Path $installDir $linkName }
        foreach ($lnkPath in $links) {
            if (Test-Path -LiteralPath $lnkPath) { Remove-Item -LiteralPath $lnkPath -Force }
            $sc = $shell.CreateShortcut($lnkPath)
            $sc.TargetPath = $exePath
            $sc.Arguments = ""
            $sc.WorkingDirectory = $installDir
            $sc.Description = $description
            $sc.WindowStyle = 1
            $sc.IconLocation = "$iconPath,0"
            $sc.Save()
            if (-not (Test-Path -LiteralPath $lnkPath)) { throw "Windows no guardo el acceso directo $lnkPath" }
            Write-Host "[OK] Creado (abre el programa directamente): $lnkPath" -ForegroundColor Green
        }
    } catch {
        Write-Host "Error al crear los accesos directos con PowerShell: $_" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "Listo: accesos directos creados." -ForegroundColor Green
Write-Host ""
Write-Host "Ahora puedes:" -ForegroundColor Cyan
Write-Host "  1. Hacer doble clic en el acceso directo del escritorio" -ForegroundColor White
Write-Host "  2. Hacer doble clic en 'Tlamatini-Spanish.lnk' dentro de $installDir" -ForegroundColor White
Write-Host "  3. Anclar el acceso directo a la barra de tareas o a Inicio" -ForegroundColor White
exit 0
