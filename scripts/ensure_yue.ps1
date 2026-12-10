# ensure_yue.ps1 — 确保 8090 的 yue-server(3.7) 在线；不在则启动并等待就绪
$root = 'H:\AI\YuE2-Studio-3.7.0-portable-windows-x64'
$exe  = Join-Path $root 'resources\yue2-cpp\yue-server.exe'
$model= Join-Path $root 'data\models\yue2-cpp\YuE2-3B-Q8_0.gguf'
$vae  = Join-Path $root 'data\models\yue2-cpp\YuE2-Vae-F32.gguf'
function Probe { try { Invoke-WebRequest -Uri 'http://127.0.0.1:8090/' -TimeoutSec 3 -UseBasicParsing | Out-Null; return $true } catch { return $false } }
if (Probe) { Write-Output 'UP (already)'; exit 0 }
Start-Process -FilePath $exe -ArgumentList @('--model', $model, '--vae', $vae, '--port', '8090', '--keep-loaded') -WorkingDirectory (Join-Path $root 'resources\yue2-cpp') -WindowStyle Hidden
for ($i=0; $i -lt 30; $i++) { Start-Sleep -Seconds 4; if (Probe) { Write-Output ('UP (started, ' + (($i+1)*4) + 's)'); exit 0 } }
Write-Output 'FAILED to start'; exit 1
