# Windows 用(追加インストール不要)
# 使い方: powershell -ExecutionPolicy Bypass -File convert\windows.ps1 small   (small / std / big)
param([ValidateSet('small', 'std', 'big')][string]$Size = 'small')

# 英字の大小を区別するため、ハッシュテーブルではなく Dictionary を使う
function Load($name) {
    $map = New-Object 'System.Collections.Generic.Dictionary[char,char]'
    $json = Get-Content -Raw (Join-Path $PSScriptRoot "..\font\$name") | ConvertFrom-Json
    foreach ($p in $json.PSObject.Properties) {
        $map[[char][Convert]::ToInt32($p.Name, 16)] = [char][Convert]::ToInt32($p.Value, 16)
    }
    return , $map
}
$small = Load 'pua_map.json'
$big = Load 'pua_big_map.json'
$back = New-Object 'System.Collections.Generic.Dictionary[char,char]'
foreach ($m in $small, $big) { foreach ($e in $m.GetEnumerator()) { $back[$e.Value] = $e.Key } }

$text = Get-Clipboard -Raw
if (-not $text) { Write-Host 'クリップボードに文章がありません'; exit 1 }
$out = New-Object System.Text.StringBuilder
foreach ($c in $text.Normalize().ToCharArray()) {
    if ($back.ContainsKey($c)) { $c = $back[$c] }
    if ($Size -eq 'small' -and $small.ContainsKey($c)) { $c = $small[$c] }
    if ($Size -eq 'big' -and $big.ContainsKey($c)) { $c = $big[$c] }
    [void]$out.Append($c)
}
Set-Clipboard -Value $out.ToString()
Write-Host "変換しました: $Size"
