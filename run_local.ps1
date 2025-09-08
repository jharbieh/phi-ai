<#
Simple helper to create a virtualenv and install requirements on Windows PowerShell (pwsh).
Usage: From repo root run `./run_local.ps1` or `pwsh ./run_local.ps1`.
#>

param(
    [switch]$Dev
)

Write-Host "Creating virtual environment .venv..."
python -m venv .venv

Write-Host "Activating virtual environment..."
# This works in pwsh
.\.venv\Scripts\Activate.ps1

Write-Host "Upgrading pip and installing core requirements..."
python -m pip install --upgrade pip
pip install -r requirements.txt

if ($Dev) {
    Write-Host "Installing development requirements..."
    pip install -r requirements-dev.txt
}

Write-Host "Done. Activate with: .\\.venv\\Scripts\\Activate.ps1"
