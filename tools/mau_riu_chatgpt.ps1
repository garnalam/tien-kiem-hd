# Ghep 4 khung don danh cua nhan vat Riu (phong 4 lan) lam anh mau vu khi gui ChatGPT: gen_ai/chatgpt_cay_ky_nang/ref/vu_khi_<riu_nam|riu_nu>.png
Add-Type -AssemblyName System.Drawing
$Goc = Split-Path $PSScriptRoot -Parent
foreach ($v in @(@('tho_riu_nu', 20, @(0, 1, 7, 14), 'riu_nu'), @('tho_riu', 17, @(0, 3, 9, 12), 'riu_nam'))) {
  $a = [System.Drawing.Bitmap]::FromFile("$Goc\chien_dau\$($v[0])_combo.png"); $o = [int]($a.Width / $v[1])
  $b = New-Object System.Drawing.Bitmap (4 * $o * 4), (4 * $o)
  $g = [System.Drawing.Graphics]::FromImage($b); $g.Clear([System.Drawing.Color]::FromArgb(236, 232, 220))
  $g.InterpolationMode = 'NearestNeighbor'; $g.PixelOffsetMode = 'Half'
  for ($i = 0; $i -lt 4; $i++) { $g.DrawImage($a, (New-Object System.Drawing.Rectangle ($i * 4 * $o), 0, (4 * $o), (4 * $o)), (New-Object System.Drawing.Rectangle ($v[2][$i] * $o), 0, $o, $o), 'Pixel') }
  $b.Save("$Goc\gen_ai\chatgpt_cay_ky_nang\ref\vu_khi_$($v[3]).png"); $g.Dispose(); $b.Dispose(); $a.Dispose()
}
