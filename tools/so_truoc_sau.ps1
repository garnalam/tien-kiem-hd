# Bang so truoc/sau cac tranh class da sua vu khi: trai = tranh dang trong game, phai = ban sua PixelLab (sua/thu/<ten>_vk1.png)
# powershell -File tools/so_truoc_sau.ps1 <ra.png> <ten> <nhan> <ten> <nhan> ...
param($Ra, [Parameter(ValueFromRemainingArguments=$true)]$Ds)
Add-Type -AssemblyName System.Drawing
$Goc = Split-Path $PSScriptRoot -Parent; $n = $Ds.Count / 2; $K = 384
$b = New-Object System.Drawing.Bitmap (2 * (2 * $K + 24)), ([math]::Ceiling($n / 2) * ($K + 34))
$g = [System.Drawing.Graphics]::FromImage($b); $g.Clear([System.Drawing.Color]::FromArgb(24, 22, 30))
$g.InterpolationMode = 'NearestNeighbor'; $g.PixelOffsetMode = 'Half'; $f = New-Object System.Drawing.Font 'Arial', 15, ([System.Drawing.FontStyle]::Bold)
for ($i = 0; $i -lt $n; $i++) {
  $x = ($i % 2) * (2 * $K + 24); $y = [math]::Floor($i / 2) * ($K + 34)
  foreach ($j in 0, 1) {
    $p = if ($j -eq 0) { "$Goc\ui\cay_ky_nang\tranh\$($Ds[2*$i]).png" } else { "$Goc\gen_ai\dau_vao\ui\cay_ky_nang\sua\thu\$($Ds[2*$i])_vk1.png" }
    $a = [System.Drawing.Bitmap]::FromFile($p); $g.DrawImage($a, $x + $j * $K, $y + 30, $K, $K); $a.Dispose()
  }
  $g.DrawString("$($i+1). $($Ds[2*$i+1])   (trai: dang dung | phai: da sua)", $f, [System.Drawing.Brushes]::Gold, $x + 4, $y + 4)
}
$b.Save($Ra); $g.Dispose(); $b.Dispose()
