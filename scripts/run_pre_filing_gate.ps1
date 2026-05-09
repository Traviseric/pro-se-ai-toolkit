<#
.SYNOPSIS
  Mechanical pre-filing gate for the pro-se-ai-toolkit.

.DESCRIPTION
  Runs structural checks on a filing folder to confirm the citation
  verification gate has been completed. This is NOT a substitute for
  human verification — it only checks that the artifacts exist and
  that no row of the manifest is in BLOCKED status.

  See docs/CITATION_VERIFICATION_GATE.md and docs/PRE_FILING_CHECKLIST.md
  for the full process.

.PARAMETER FilingFolder
  Absolute or relative path to the filing folder. Must contain a
  _CITATION_SOURCES subfolder.

.EXAMPLE
  .\run_pre_filing_gate.ps1 -FilingFolder "C:\MyCase\2_MOTIONS\response-to-motion"

.NOTES
  Part of the pro-se-ai-toolkit:
  https://github.com/Traviseric/pro-se-ai-toolkit

  Not legal advice. See DISCLAIMER.md.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$FilingFolder
)

$ErrorActionPreference = 'Stop'

function Write-Status {
    param([string]$Status, [string]$Message)
    $color = switch ($Status) {
        'PASS'    { 'Green' }
        'FAIL'    { 'Red' }
        'WARN'    { 'Yellow' }
        default   { 'White' }
    }
    Write-Host "[$Status] " -ForegroundColor $color -NoNewline
    Write-Host $Message
}

# Resolve the path
try {
    $resolved = Resolve-Path -LiteralPath $FilingFolder -ErrorAction Stop
    $FilingFolder = $resolved.Path
} catch {
    Write-Status 'FAIL' "Filing folder not found: $FilingFolder"
    exit 2
}

Write-Host ""
Write-Host "Pre-Filing Gate" -ForegroundColor Cyan
Write-Host "===============" -ForegroundColor Cyan
Write-Host "Filing folder: $FilingFolder"
Write-Host ""

$failures = 0

# Check 1: _CITATION_SOURCES folder exists
$citationFolder = Join-Path $FilingFolder '_CITATION_SOURCES'
if (-not (Test-Path -LiteralPath $citationFolder -PathType Container)) {
    Write-Status 'FAIL' "_CITATION_SOURCES folder missing at: $citationFolder"
    $failures++
} else {
    Write-Status 'PASS' "_CITATION_SOURCES folder exists"
}

# Check 2: citation_manifest.csv exists
$citationManifest = Join-Path $citationFolder 'citation_manifest.csv'
if (-not (Test-Path -LiteralPath $citationManifest -PathType Leaf)) {
    Write-Status 'FAIL' "citation_manifest.csv missing"
    $failures++
} else {
    Write-Status 'PASS' "citation_manifest.csv exists"

    # Check 3: No BLOCKED rows in citation manifest
    try {
        $rows = Import-Csv -LiteralPath $citationManifest
        $blocked = @($rows | Where-Object { $_.final_status -eq 'BLOCKED' })
        if ($blocked.Count -gt 0) {
            Write-Status 'FAIL' "citation_manifest.csv has $($blocked.Count) row(s) with final_status=BLOCKED"
            foreach ($row in $blocked) {
                Write-Host "       - id=$($row.id) authority=$($row.authority) cite=$($row.claimed_citation)"
            }
            $failures++
        } else {
            Write-Status 'PASS' "All $($rows.Count) citation rows have non-BLOCKED status"
        }

        # Check 4: Every row with a non-blank source has a non-blank sha256
        $missingHash = @($rows | Where-Object {
            $_.local_source_path -and -not $_.sha256
        })
        if ($missingHash.Count -gt 0) {
            Write-Status 'FAIL' "$($missingHash.Count) row(s) have local_source_path but no sha256"
            foreach ($row in $missingHash) {
                Write-Host "       - id=$($row.id) source=$($row.local_source_path)"
            }
            $failures++
        } else {
            Write-Status 'PASS' "All sourced rows have a sha256 hash"
        }
    } catch {
        Write-Status 'WARN' "Could not parse citation_manifest.csv: $_"
    }
}

# Check 5: fact_claim_manifest.csv exists
$factManifest = Join-Path $citationFolder 'fact_claim_manifest.csv'
if (-not (Test-Path -LiteralPath $factManifest -PathType Leaf)) {
    Write-Status 'WARN' "fact_claim_manifest.csv missing (required only if filing makes material factual assertions)"
} else {
    Write-Status 'PASS' "fact_claim_manifest.csv exists"

    try {
        $rows = Import-Csv -LiteralPath $factManifest
        $blocked = @($rows | Where-Object { $_.status -eq 'BLOCKED' })
        if ($blocked.Count -gt 0) {
            Write-Status 'FAIL' "fact_claim_manifest.csv has $($blocked.Count) row(s) with status=BLOCKED"
            $failures++
        } else {
            Write-Status 'PASS' "All $($rows.Count) factual claim rows have non-BLOCKED status"
        }
    } catch {
        Write-Status 'WARN' "Could not parse fact_claim_manifest.csv: $_"
    }
}

# Check 6: Verification report exists
$reportFiles = Get-ChildItem -LiteralPath $citationFolder -Filter 'CITATION_VERIFICATION_REPORT*.md' -ErrorAction SilentlyContinue
if ($reportFiles.Count -eq 0) {
    Write-Status 'FAIL' "No CITATION_VERIFICATION_REPORT*.md found"
    $failures++
} else {
    Write-Status 'PASS' "$($reportFiles.Count) verification report(s) found"
}

# Check 7: saved_sources folder exists and is non-empty
$savedSources = Join-Path $citationFolder 'saved_sources'
if (-not (Test-Path -LiteralPath $savedSources -PathType Container)) {
    Write-Status 'WARN' "saved_sources/ folder missing (acceptable if all sources are in <case_slug>/ subfolders)"
} else {
    $sourceCount = @(Get-ChildItem -LiteralPath $savedSources -File).Count
    if ($sourceCount -eq 0) {
        Write-Status 'WARN' "saved_sources/ folder is empty"
    } else {
        Write-Status 'PASS' "saved_sources/ has $sourceCount file(s)"
    }
}

# Final verdict
Write-Host ""
if ($failures -eq 0) {
    Write-Status 'PASS' "Pre-filing gate passed mechanical checks."
    Write-Host ""
    Write-Host "Reminder: This script does not replace human verification." -ForegroundColor Yellow
    Write-Host "Run the full pre-filing checklist in docs/PRE_FILING_CHECKLIST.md" -ForegroundColor Yellow
    Write-Host "before submitting the filing." -ForegroundColor Yellow
    exit 0
} else {
    Write-Status 'FAIL' "Pre-filing gate failed: $failures issue(s) found above."
    Write-Host ""
    Write-Host "Do not file. Fix the issues, then re-run." -ForegroundColor Red
    exit 1
}
