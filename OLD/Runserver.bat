@echo off
echo Starting ngrok...

ngrok config add-authtoken 39p45PZ1VcPSmmP7wpMnQ1znhnH_saCCGzG9z6LFEhGdhq7g >nul

start "" ngrok http 5000

echo Waiting for ngrok to initialize...
timeout /t 3 >nul

echo -------------------------------------
echo Fetching public URL from ngrok...
echo -------------------------------------

curl -s http://127.0.0.1:4040/api/tunnels | findstr /i "public_url"

echo -------------------------------------
echo Copy the link above.
echo -------------------------------------

pause