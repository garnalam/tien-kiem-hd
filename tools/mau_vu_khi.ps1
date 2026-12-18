# Cat 1 khung don danh (chien_dau/<bo>_combo.png, hang 0) lam hinh mau vu khi cho PixelLab: cat sat, phong nguyen lan, dat giua nen 256 toi.
# powershell -File tools/mau_vu_khi.ps1 <bo> <so cot> <cot> <ra.png>
param($Bo, [int]$Cot, [int]$I, $Ra)
Add-Type -AssemblyName System.Drawing
$a = [System.Drawing.Bitmap]::FromFile((Resolve-Path "chien_dau/$Bo`_combo.png"))
$o = [int]($a.Width / $Cot)
$x0 = 9999; $y0 = 9999; $x1 = -1; $y1 = -1
for ($y = 0; $y -lt $o; $y++) { for ($x = 0; $x -lt $o; $x++) {
  if ($a.GetPixel($I * $o + $x, $y).A -gt 40) { if ($x -lt $x0) { $x0 = $x }; if ($x -gt $x1) { $x1 = $x }; if ($y -lt $y0) { $y0 = $y }; if ($y -gt $y1) { $y1 = $y } } } }
$w = $x1 - $x0 + 1; $h = $y1 - $y0 + 1
$k = [math]::Max(1, [math]::Floor(240 / [math]::Max($w, $h)))
$b = New-Object System.Drawing.Bitmap 256, 256
$g = [System.Drawing.Graphics]::FromImage($b); $g.Clear([System.Drawing.Color]::FromArgb(14, 14, 28))
$g.InterpolationMode = 'NearestNeighbor'; $g.PixelOffsetMode = 'Half'
$g.DrawImage($a, (New-Object System.Drawing.Rectangle ([int]((256 - $w * $k) / 2)), ([int]((256 - $h * $k) / 2)), ($w * $k), ($h * $k)), (New-Object System.Drawing.Rectangle ($I * $o + $x0), $y0, $w, $h), 'Pixel')
$b.Save($Ra); $g.Dispose(); $b.Dispose(); $a.Dispose()
"$Bo cot $I : $w x $h, phong $k"
