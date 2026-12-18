$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$revision = '4745751855d15ff5fc9aaed29c32ad3ec7a5d409'
$folder = 'data/raw/bmd'
if (Test-Path $folder) { throw 'Inventory exists. Use run.cmd audit and preserve the original.' }
New-Item -ItemType Directory -Path data/raw -Force | Out-Null
$tmp = "data/raw/$([guid]::NewGuid())"
New-Item -ItemType Directory -Path $tmp | Out-Null
foreach ($file in 'train.csv','additional_metadata.csv'){
 Invoke-WebRequest -UseBasicParsing "https://raw.githubusercontent.com/sani002/BMD-HS-Dataset/$revision/$file" -OutFile "$tmp/$file"
}
$tree = Invoke-RestMethod "https://api.github.com/repos/sani002/BMD-HS-Dataset/git/trees/${revision}?recursive=1"
if ($tree.truncated -or $tree.sha -eq $null) { throw 'Incomplete inventory' }
$tree.tree | Where-Object {$_.path -like '*.wav'} | Select-Object path,size,sha | Export-Csv -NoTypeInformation "$tmp/tree.csv"
$revision | Set-Content -Encoding ascii "$tmp/revision.txt"
Rename-Item -LiteralPath $tmp -NewName bmd
