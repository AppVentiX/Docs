<#
.SYNOPSIS
    Freezes the Automated Packaging pages as a version of the documentation (BL-540, CH-1461).

.DESCRIPTION
    Copies docs/AutomatedPackaging/ to docs/AutomatedPackaging/<major.minor>/. The product's
    release steps (guides/releasing.md, "A version of the customer documentation") run it once
    for each major.minor, at the release that starts it: 1.0.0 makes the folder 1.0.

    The folder name is all the site needs: hooks.py lists each folder of that kind as a frozen
    version, and overrides/main.html shows the version menu, the banner and the sidebar. No
    other file changes. The pages of a frozen version are left out of search and the sitemap.

    The copy leaves out what is not versioned:
      - the folders of the frozen versions, so a copy never holds a copy,
      - release-notes/ (one set for every version),
      - downloads/, tester-kit.md and tester-kit-instructions.md (for testers, before release).

    The copy is one folder deeper, so each link of a page that starts with ../ (a page of another
    part of the site) gets one more ../ in the copy.

    The script refuses, and writes nothing, when the folder exists (change a frozen version by
    hand, in its folder: a patch release of 1.0 does not make a new one), when the version is not
    x.y.z, or when the pages of this repository have changes that are not committed.

    It does not commit and does not push.

.PARAMETER Version
    The release, as x.y.z. The folder is x.y.

.PARAMETER AllowDirtyTree
    Copies although docs/AutomatedPackaging/ has changes that are not committed. A frozen version
    is the text of a commit: use this only to try the script.

.EXAMPLE
    .\scripts\New-AutomatedPackagingVersion.ps1 -Version 1.0.0
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Version,
    [switch]$AllowDirtyTree
)

$ErrorActionPreference = 'Stop'

if ($Version -notmatch '^(?<major>\d+)\.(?<minor>\d+)\.\d+$') {
    throw "The version '$Version' is not x.y.z."
}
$name = "$($Matches['major']).$($Matches['minor'])"

$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$source = Join-Path $repo 'docs/AutomatedPackaging'
$target = Join-Path $source $name
if (-not (Test-Path -LiteralPath $source -PathType Container)) { throw "No folder at $source." }
if (Test-Path -LiteralPath $target) {
    throw "The version $name exists ($target). Change a frozen version by hand; a patch release does not make a new one."
}

if (-not $AllowDirtyTree) {
    $dirty = git -C $repo status --porcelain -- 'docs/AutomatedPackaging'
    if ($LASTEXITCODE -ne 0) { throw "git status failed in $repo." }
    if ($dirty) { throw "docs/AutomatedPackaging has changes that are not committed. Commit them first, or use -AllowDirtyTree to try the script." }
}

$leaveOut = @('release-notes', 'downloads', 'tester-kit.md', 'tester-kit-instructions.md')

New-Item -ItemType Directory -Path $target | Out-Null
try {
    $copied = 0
    foreach ($item in Get-ChildItem -LiteralPath $source -Force) {
        if ($leaveOut -contains $item.Name) { continue }
        if ($item.PSIsContainer -and $item.Name -match '^\d+\.\d+$') { continue }
        Copy-Item -LiteralPath $item.FullName -Destination $target -Recurse
        $copied++
    }
    if ($copied -eq 0) { throw 'Nothing was copied.' }
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    foreach ($page in Get-ChildItem -LiteralPath $target -Filter '*.md' -Recurse) {
        $text = [System.IO.File]::ReadAllText($page.FullName)
        $deeper = [regex]::Replace($text, '\]\((?=\.\./)', '](../')
        if ($deeper -ne $text) { [System.IO.File]::WriteAllText($page.FullName, $deeper, $utf8) }
    }
    if (-not (Test-Path -LiteralPath (Join-Path $target 'index.md'))) { throw 'The copy has no index.md.' }
}
catch {
    Remove-Item -LiteralPath $target -Recurse -Force
    throw
}

$pages = (Get-ChildItem -LiteralPath $target -Filter '*.md' -Recurse).Count
Write-Host "Version ${name}: $pages pages in $target"
Write-Host 'Next: build the site (python -m properdocs build --strict), read the version menu on a page, commit the folder.'
