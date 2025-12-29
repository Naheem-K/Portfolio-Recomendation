<#
PowerShell helper to run setup_postgres.sql as a Postgres superuser.
Usage example (from backend\scripts):
    .\setup_postgres.ps1 -SuperUser postgres -SuperPass "supersecret" -Host localhost -Port 5432
#>
param(
    [string]$SuperUser = "postgres",
    [string]$SuperPass = "",
    [string]$Host = "localhost",
    [int]$Port = 5432,
    [string]$SqlFile = "./setup_postgres.sql"
)

if ($SuperPass -ne "") {
    $env:PGPASSWORD = $SuperPass
}

$psqlCmd = "psql -U $SuperUser -h $Host -p $Port -f `"$SqlFile`""
Write-Host "Executing: $psqlCmd"

$process = Start-Process -FilePath pwsh -ArgumentList "-NoProfile","-Command",$psqlCmd -NoNewWindow -Wait -PassThru
if ($process.ExitCode -ne 0) {
    Write-Error "psql exited with code $($process.ExitCode). Check the output above for details."
} else {
    Write-Host "Postgres setup script completed successfully."
}
