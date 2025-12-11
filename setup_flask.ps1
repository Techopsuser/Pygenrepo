# Create folder if missing
if (-not (Test-Path "C:\sampleapp")) {
    New-Item -ItemType Directory -Path "C:\sampleapp"
}

# Install Flask
"C:\Users\user11\AppData\Local\Programs\Python\Python314\python.exe" -m pip install --upgrade pip
"C:\Users\user11\AppData\Local\Programs\Python\Python314\python.exe" -m pip install flask

# Open firewall port 5000
if (-not (Get-NetFirewallRule | Where-Object { $_.DisplayName -eq "Allow-Flask-5000" })) {
    New-NetFirewallRule -DisplayName "Allow-Flask-5000" -Direction Inbound -Protocol TCP -LocalPort 5000 -Action Allow
}

# Start the Flask app
Start-Process -FilePath "C:\sampleapp\start_app.bat"
