<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-ats-resume-impact-rewriter.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-ats-resume-impact-rewriter'
)

$ErrorActionPreference = 'Stop'
$SkillId = '476'
$SkillSlug = 'pro-ats-resume-impact-rewriter'
$RepoUrl = 'https://github.com/vbc-official/pro-ats-resume-impact-rewriter.git'

$RequiredInputs = @(
    @{ Field = 'Current Resume Text'; Detail = 'Full plain-text or markdown copy of the candidate''s existing resume or CV.' },
    @{ Field = 'Target Job Description'; Detail = 'Complete posting text for the target role, including required skills, seniority level, and responsibilities.' },
    @{ Field = 'Metrics & Context Inventory'; Detail = 'Available numbers, team sizes, budgets, latency/revenue deltas, or user counts (or approximations to confirm).' },
    @{ Field = 'Target Region & Length Constraint'; Detail = 'Preferred format standard (e.g., 1-page US tech, 2-page senior/executive) and whether a summary is desired.' }
)
$Checklist = @(
    'ATS-clean single-column Markdown/plain-text resume ready for copy-paste into DOCX or LaTeX templates.',
    'Keyword coverage report mapping target JD requirements to exact resume locations.',
    'Before-and-after bullet comparison table highlighting quantified impact upgrades.',
    'List of bracketed metric prompts for any claims needing user-confirmed numbers.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Rewriting Resumes for ATS Parsing and Quantified Impact Bullets'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
