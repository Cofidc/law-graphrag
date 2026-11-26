# 启动阶段 5 演示服务：.\scripts\serve.ps1 [--offline] [--port 18000] [--replay-speed 1.0]
$env:PYTHONUTF8 = '1'
$root = Split-Path -Parent $PSScriptRoot
& (Join-Path $root '.venv\Scripts\python.exe') (Join-Path $root 'scripts\serve.py') @args
exit $LASTEXITCODE
