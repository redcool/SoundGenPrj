# ensure_yue.ps1 — 确保 yue-server(YuE2 Studio 6.0) 在线；不在则启动并等待就绪
# 路径/端口读 config\engines.json（缺省 6.0.0 / 8090）
$cfgPath = Join-Path $PSScriptRoot '..\config\engines.json'
if (Test-Path -LiteralPath $cfgPath) {
    $cfg = Get-Content -LiteralPath $cfgPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $root = $cfg.yue2.studio_root
    $port = [int]$cfg.yue2.port
    $exe  = Join-Path $root $cfg.yue2.server_exe
    $model= Join-Path $root $cfg.yue2.model
    $vae  = Join-Path $root $cfg.yue2.vae
} else {
    $root = 'H:\AI\YuE2-Studio-6.0.0-portable-windows-x64'
    $port = 8090
    $exe  = Join-Path $root 'resources\yue2-cpp\yue-server.exe'
    $model= Join-Path $root 'data\models\yue2-cpp\YuE2-3B-Q8_0.gguf'
    $vae  = Join-Path $root 'data\models\yue2-cpp\YuE2-Vae-F32.gguf'
}
$base = "http://127.0.0.1:$port"
function Probe { try { Invoke-WebRequest -Uri ($base + '/') -TimeoutSec 3 -UseBasicParsing | Out-Null; return $true } catch { return $false } }
if (Probe) { Write-Output ('UP (already) ' + $base); exit 0 }
# 若端口被旧版占用，先停掉占用该端口的进程
Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 2
Start-Process -FilePath $exe -ArgumentList @('--model', $model, '--vae', $vae, '--port', "$port", '--keep-loaded') -WorkingDirectory (Join-Path $root 'resources\yue2-cpp') -WindowStyle Hidden
for ($i=0; $i -lt 60; $i++) { Start-Sleep -Seconds 4; if (Probe) { Write-Output ('UP (started, ' + (($i+1)*4) + 's) ' + $base); exit 0 } }
Write-Output 'FAILED to start'; exit 1