param(
    [string]$App = 'app.main:app',
    [string]$AppHost = '0.0.0.0',
    [int]$Port = 8000
)

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$docsUrl = "http://127.0.0.1:$Port/docs"

Write-Host "Iniciando Uvicorn com Poetry..."

$projectRoot = Resolve-Path "$PSScriptRoot\.."

$process = Start-Process `
    -FilePath "poetry" `
    -ArgumentList @(
        "run",
        "python",
        "-m",
        "uvicorn",
        $App,
        "--reload",
        "--host",
        $AppHost,
        "--port",
        $Port
    ) `
    -WorkingDirectory $projectRoot `
    -NoNewWindow `
    -PassThru

Write-Host "Uvicorn iniciado com PID $($process.Id)."
Write-Host "Aguardando o Swagger ficar disponível em $docsUrl..."

$swaggerAvailable = $false

for ($i = 0; $i -lt 30; $i++) {
    try {
        $response = Invoke-WebRequest `
            -Uri $docsUrl `
            -UseBasicParsing `
            -TimeoutSec 2

        if ($response.StatusCode -eq 200) {
            $swaggerAvailable = $true
            break
        }
    }
    catch {
        Start-Sleep -Seconds 1
    }
}

if ($swaggerAvailable) {
    Start-Process $docsUrl
    Write-Host "Swagger aberto no navegador."
}
else {
    Write-Warning "Swagger não ficou disponível em 30 segundos."
}

Write-Host "Para parar o servidor, finalize o processo PID $($process.Id)"