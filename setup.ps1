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
$Cookie = New-Object System.Net.Cookie("session", $env:AOC_SESSION, "/", ".adventofcode.com")
$Session.Cookies.Add($Cookie)
$Headers = @{ "User-Agent" = "https://github.com" }

$Url = "https://adventofcode.com"
$InputPath = Join-Path -Path $Dir -ChildPath "input.txt"

try {
    $Response = Invoke-WebRequest -Uri $Url -WebSession $Session -Headers $Headers -UseBasicParsing
    # Write UTF-8 without BOM so Python's read_text() parses cleanly
    [System.IO.File]::WriteAllText($InputPath, $Response.Content)
} catch {
    Write-Error "Failed to download input. Check your AOC_SESSION cookie or verify the puzzle has unlocked."
    exit 1
}

# 4. Create empty sample.txt
$SamplePath = Join-Path -Path $Dir -ChildPath "sample.txt"
if (-not (Test-Path $SamplePath)) {
    New-Item -ItemType File -Path $SamplePath | Out-Null
}

# 5. Generate Python starter solution
$SolutionPath = Join-Path -Path $Dir -ChildPath "solution.py"
if (-not (Test-Path $SolutionPath)) {
    $Template = @'
from pathlib import Path


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    base_dir = Path(__file__).parent
    
    # Switch between "sample.txt" and "input.txt" while testing
    raw_data = (base_dir / "input.txt").read_text(encoding="utf-8")
    parsed = parse(raw_data)

    print("Part 1:", part1(parsed))
    print("Part 2:", part2(parsed))
'@
    [System.IO.File]::WriteAllText($SolutionPath, $Template)
}

Write-Host "Ready: $Dir" -ForegroundColor Green
