# Builds the ZIP that photographers download: the plug-in plus an engine.exe, so they need no Python.
# Needs Python 3.12 or newer. Run: powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$py = '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { py -3 -m venv .venv }
& $py -m pip install -q --disable-pip-version-check -r requirements.txt pyinstaller==6.22.3 lupa==2.9
if ($LASTEXITCODE) { throw 'pip failed' }
foreach ($t in 'test_engine', 'test_plugin') { & $py -B "tests\$t.py"; if ($LASTEXITCODE) { throw "$t failed" } }

$src = 'WeddingAutoExposure.lrplugin'
$e = "$PSScriptRoot\$src\engine"
& $py -m PyInstaller --noconfirm --clean --log-level WARN --onedir --noconsole --name engine `
  --paths $e --add-data "$e\start.json;." --distpath build\dist --workpath build\work --specpath build "$e\main.py"
if ($LASTEXITCODE) { throw 'PyInstaller failed' }

$out = "build\zip\$src"
if (Test-Path build\zip) { Remove-Item build\zip -Recurse -Force }
New-Item -ItemType Directory $out | Out-Null
Copy-Item "$src\*.lua" $out
Copy-Item build\dist\engine $out -Recurse
Copy-Item LICENSE, NOTICE, INSTALL.txt build\zip
# Python's zipfile writes / in paths; Compress-Archive in PowerShell 5.1 writes \, which breaks on a Mac
& $py -c "import shutil; shutil.make_archive('build/WeddingAutoExposure', 'zip', 'build/zip')"
Get-Item build\WeddingAutoExposure.zip | Select-Object Name, Length
