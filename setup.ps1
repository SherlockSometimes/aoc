param (
    [Parameter(Mandatory=$true, Position=0)]
    [int]$Day,

    [Parameter(Position=1)]
    [int]$Year = 2026
)

# 1. Load variables from .env file if it exists
$EnvFile = Join-Path -Path $PSScriptRoot -ChildPath ".env"
if (Test-Path $EnvFile) {
    Get-Content $EnvFile | ForEach-Object {
        $Line = $_.Trim()
        if ($Line -and -not $Line.StartsWith("#") -and $Line -match "^([^=]+)=(.*)$") {
            $Key = $Matches[1].Trim()
            $Value = $Matches[2].Trim() -replace '^["'']|["'']$', ''
            [Environment]::SetEnvironmentVariable($Key, $Value, "Process")
        }
    }
}

if (-not $env:AOC_SESSION) {
    Write-Error "AOC_SESSION is not set. Add it to your .env file or system environment variables."
    exit 1
}

# 2. Create zero-padded directory (e.g., 2026\day01)
$PaddedDay = "{0:D2}" -f $Day
$Dir = Join-Path -Path $PSScriptRoot -ChildPath "$Year\day$PaddedDay"
New-Item -ItemType Directory -Force -Path $Dir | Out-Null

# 3. Download personal puzzle input
$Session = New-Object Microsoft.PowerShell.Commands.WebRequestSession
$Cookie = New-Object System.Net.Cookie("session", $env:AOC_SESSION.Trim(), "/", ".adventofcode.com")
$Session.Cookies.Add($Cookie)
$Headers = @{ "User-Agent" = "https://github.com" }

$BaseUrl = "https://adventofcode.com"
$Path = "/" + $Year + "/day/" + $Day + "/input"
$Url = $BaseUrl + $Path
$InputPath = Join-Path -Path $Dir -ChildPath "input.txt"

Write-Host "Fetching: $Url" -ForegroundColor Cyan

try {
    $Response = Invoke-WebRequest -Uri $Url -WebSession $Session -Headers $Headers -UseBasicParsing
    [System.IO.File]::WriteAllText($InputPath, $Response.Content)
    Write-Host "Downloaded input.txt" -ForegroundColor Green
} catch {
    Write-Error "Failed to download input. Check your AOC_SESSION cookie or verify the puzzle has unlocked."
    exit 1
}

# 4. Create empty sample.txt
$SamplePath = Join-Path -Path $Dir -ChildPath "sample.txt"
if (-not (Test-Path $SamplePath)) {
    New-Item -ItemType File -Path $SamplePath | Out-Null
    Write-Host "Created empty sample.txt" -ForegroundColor Green
}

# 5. Create Python starter template
$SolutionPath = Join-Path -Path $Dir -ChildPath "solution.py"
if (-not (Test-Path $SolutionPath)) {
    $Template = @"
from pathlib import Path

BASE_DIR = Path(__file__).parent


def parse(data: str):
    return data.strip().splitlines()


def part1(data):
    pass


def part2(data):
    pass


if __name__ == "__main__":
    sample_file = BASE_DIR / "sample.txt"
    input_file = BASE_DIR / "input.txt"

    if sample_file.exists() and sample_file.stat().st_size > 0:
        sample_data = parse(sample_file.read_text(encoding="utf-8"))
        print("Sample Part 1:", part1(sample_data))
        print("Sample Part 2:", part2(sample_data))

    if input_file.exists() and input_file.stat().st_size > 0:
        real_data = parse(input_file.read_text(encoding="utf-8"))
        print("Part 1:", part1(real_data))
        print("Part 2:", part2(real_data))
"@
    [System.IO.File]::WriteAllText($SolutionPath, $Template)
    Write-Host "Created solution.py" -ForegroundColor Green
}
