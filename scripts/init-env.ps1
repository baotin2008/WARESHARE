# Windows PowerShell 5.1 and PowerShell 7. Run once before starting Compose.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$path = Join-Path $root '.env'
$template = [IO.File]::ReadAllText((Join-Path $root '.env.example'))
$rng = [Security.Cryptography.RandomNumberGenerator]::Create()
try {
    foreach ($key in @('DJANGO_SECRET_KEY', 'POSTGRES_PASSWORD', 'APP_DB_PASSWORD', 'MIGRATION_PASSWORD','DEMO_PASSWORD')) {
        $bytes = New-Object byte[] 48
        $rng.GetBytes($bytes)
        $value = [BitConverter]::ToString($bytes).Replace('-', '').ToLowerInvariant()
        $template = $template.Replace("$key=", "$key=$value")
    }
    $data = [Text.Encoding]::UTF8.GetBytes($template)
    $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
    try { $stream.Write($data, 0, $data.Length) } finally { $stream.Dispose() }
} finally {
    $rng.Dispose()
}
