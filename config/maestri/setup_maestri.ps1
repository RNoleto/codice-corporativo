# Script PowerShell para restauração automática do Maestri em casa
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
python "$scriptDir\setup_maestri.py"
