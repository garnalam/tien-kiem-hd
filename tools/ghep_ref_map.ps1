# Ghep anh ref cho prompt map: moi map mot anh 1536x1024 gom
#   A = phong cach game (anh chup trong game), B = bo cuc tu kho, C = nhan vat.
# Goi: powershell -File tools/ghep_ref_map.ps1 gen_ai/ban_do/kim/map_kim.json
param([string]$Json)
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System; using System.Drawing; using System.Drawing.Imaging;
public static class Khung {
  // Vung co hinh: khac mau goc trai tren va khong trong suot
  public static Rectangle Bao(Bitmap b, Rectangle r) {
    Color nen = b.GetPixel(r.X, r.Y);
    int x0 = r.Right, y0 = r.Bottom, x1 = r.X, y1 = r.Y;
    for (int y = r.Y; y < r.Bottom; y++) for (int x = r.X; x < r.Right; x++) {
      Color c = b.GetPixel(x, y);
      if (c.A < 30) continue;
      if (Math.Abs(c.R - nen.R) + Math.Abs(c.G - nen.G) + Math.Abs(c.B - nen.B) < 24 && Math.Abs(c.A - nen.A) < 30) continue;
      if (x < x0) x0 = x; if (y < y0) y0 = y; if (x > x1) x1 = x; if (y > y1) y1 = y;
    }
    return x1 < x0 ? r : new Rectangle(x0, y0, x1 - x0 + 1, y1 - y0 + 1);
  }
}
"@
$du = Get-Content -Raw -Encoding UTF8 $Json | ConvertFrom-Json
$ra = Join-Path (Split-Path $Json) 'ref'
New-Item -ItemType Directory -Force $ra | Out-Null
$jpg = Join-Path $ra 'jpg'
New-Item -ItemType Directory -Force $jpg | Out-Null
$maJpg = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$thamSo = New-Object System.Drawing.Imaging.EncoderParameters 1
$thamSo.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 92L

$W = 1536; $H = 1024
$nenTo = [System.Drawing.Color]::FromArgb(21, 20, 31)
$vang = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(243, 196, 92))
$den = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(26, 22, 38))
$chu = New-Object System.Drawing.Font 'Segoe UI', 15, ([System.Drawing.FontStyle]::Bold)
$chuNho = New-Object System.Drawing.Font 'Segoe UI', 13

function Nhan($g, [string]$tag, [string]$noi, $x, $y) {
  $g.FillRectangle($vang, $x, $y, 34, 30)
  $g.DrawString($tag, $chu, $den, $x + 7, $y + 1)
  $g.DrawString($noi, $chuNho, [System.Drawing.Brushes]::Gainsboro, $x + 42, $y + 4)
}
function Ve($g, $anh, $src, $x, $y, $w, $h, [bool]$pixel) {
  # Ve vua khung, giu ti le, dat giua
  $ti = [math]::Min($w / $src.Width, $h / $src.Height)
  $dw = [int]($src.Width * $ti); $dh = [int]($src.Height * $ti)
  $g.InterpolationMode = if ($pixel) { 'NearestNeighbor' } else { 'HighQualityBicubic' }
  $g.PixelOffsetMode = 'Half'
  $dst = New-Object System.Drawing.Rectangle ([int]($x + ($w - $dw) / 2)), ([int]($y + ($h - $dh) / 2)), $dw, $dh
  $g.DrawImage($anh, $dst, $src, [System.Drawing.GraphicsUnit]::Pixel)
  $g.DrawRectangle([System.Drawing.Pens]::DimGray, $dst)
}

# Cat san nhan vat (nua trai, mat truoc)
$nv = @{}
foreach ($ten in ($du.map | ForEach-Object { $_.nv_list } | Sort-Object -Unique)) {
  $b = New-Object System.Drawing.Bitmap ($du.nv + "$ten.png")
  $nv[$ten] = @{ anh = $b; vung = [Khung]::Bao($b, (New-Object System.Drawing.Rectangle 0, 0, ([int]($b.Width / 2)), $b.Height)) }
}

foreach ($m in $du.map) {
  $bm = New-Object System.Drawing.Bitmap $W, $H
  $g = [System.Drawing.Graphics]::FromImage($bm)
  $g.Clear($nenTo)
  $g.TextRenderingHint = 'AntiAlias'
  $coNv = $m.nv_list.Count -gt 0

  # A
  if ($m.a) {
    $a = [System.Drawing.Image]::FromFile($m.a)
    Nhan $g 'A' 'ART STYLE - copy this look' 16 12
    Ve $g $a (New-Object System.Drawing.Rectangle 0, 0, $a.Width, $a.Height) 16 52 960 940 $true
  } else {
    $a = [System.Drawing.Image]::FromFile($du.a_game)
    Nhan $g 'A' 'ART STYLE + CAMERA - copy this look (ignore UI)' 16 12
    Ve $g $a (New-Object System.Drawing.Rectangle 0, 170, 1280, 445) 16 52 960 334 $false
  }
  $a.Dispose()

  # C
  if ($coNv) {
    Nhan $g 'C' 'PLAYER CHARACTERS - draw at the same small size as in A' 16 404
    $n = $m.nv_list.Count; $o = [int](960 / $n)
    for ($i = 0; $i -lt $n; $i++) {
      $c = $nv[$m.nv_list[$i]]
      Ve $g $c.anh $c.vung (16 + $i * $o + 8) 470 ($o - 16) 400 $true
    }
  }

  # B
  $nb = $m.b.Count
  Nhan $g 'B' 'LAYOUT IDEA ONLY - shapes, not style' 992 12
  $hb = [int]((956 - ($nb - 1) * 16) / $nb)
  for ($i = 0; $i -lt $nb; $i++) {
    $p = $m.b[$i]; if (-not [System.IO.Path]::IsPathRooted($p)) { $p = $du.kho + $p }
    $b = [System.Drawing.Image]::FromFile($p)
    $src = if ($m.b_cat) { $k = $m.b_cat[$i]; New-Object System.Drawing.Rectangle $k[0], $k[1], ($k[2] - $k[0]), ($k[3] - $k[1]) } else { New-Object System.Drawing.Rectangle 0, 0, $b.Width, $b.Height }
    Ve $g $b $src 992 (52 + $i * ($hb + 16)) 528 $hb (-not $m.b_cat)
    $b.Dispose()
  }

  $g.Dispose()
  $bm.Save((Join-Path $ra "$($m.id).png"), [System.Drawing.Imaging.ImageFormat]::Png)
  # Ban JPEG nhe de nhung vao HTML
  $bm.Save((Join-Path $jpg "$($m.id).jpg"), $maJpg, $thamSo)
  $bm.Dispose()
  "ok $($m.id)"
}
