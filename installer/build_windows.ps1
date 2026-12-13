$ErrorActionPreference = 'Stop'
python -m pip install -r requirements.txt
pyinstaller --noconfirm --onefile --name PriceChangeExplainer --add-data "sample_data;sample_data" main.py
Write-Host 'Executable built in dist/. Create the signed/unsigned installer with Inno Setup using installer/price-change-explainer.iss.'
