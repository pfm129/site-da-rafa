$ErrorActionPreference = 'Stop'
$stage = 'C:\Users\luiz\Documents\Codex\2026-12-05\os\work\site-da-rafa-pages-public'
$dist = 'P:\Users\asasa\Documents\Codex\2026-12-05\referenced-chatgpt-conversation-this-is-an\work\rafaela-claude\dist'
$root = (Resolve-Path -LiteralPath $stage).Path

if (!(Test-Path -LiteralPath (Join-Path $dist 'index.html'))) {
  throw "Expected built index not found in $dist"
}
if ((git -C $stage remote get-url origin) -ne 'https://github.com/pfm129/site-da-rafa.git') {
  throw 'Unexpected Pages remote'
}

foreach ($relativePath in (git -C $stage ls-files)) {
  $target = [IO.Path]::GetFullPath((Join-Path $root ($relativePath -replace '/', '\')))
  if (!$target.StartsWith($root + '\', [StringComparison]::OrdinalIgnoreCase)) {
    throw "Refusing path outside deploy staging: $target"
  }
  if (Test-Path -LiteralPath $target) {
    Remove-Item -LiteralPath $target -Recurse -Force
  }
}

Get-ChildItem -LiteralPath $dist -Force | ForEach-Object {
  Copy-Item -LiteralPath $_.FullName -Destination $root -Recurse -Force
}
New-Item -ItemType File -Path (Join-Path $root '.nojekyll') -Force | Out-Null

$index = Join-Path $root 'index.html'
$html = Get-Content -LiteralPath $index -Raw
if ($html -notmatch 'name="robots"') {
  $html = $html.Replace('<head>', '<head>' + [Environment]::NewLine + '    <meta name="robots" content="noindex, nofollow" />')
}
Set-Content -LiteralPath $index -Value $html -Encoding utf8

git -C $stage add -A
git -C $stage commit -m 'Remove Mikasa section and birthday clutter'
if ($LASTEXITCODE -ne 0) { throw 'Deploy commit failed' }
git -C $stage push origin main
if ($LASTEXITCODE -ne 0) { throw 'Deploy push failed' }
'Pushed latest site build.'
