# Xuat anh ref phong to, nen phang cho ChatGPT: gen_ai/chatgpt_cay_ky_nang/ref/
# powershell -File tools/ref_chatgpt_cay_ky_nang.ps1
Add-Type -AssemblyName System.Drawing
$Goc = Split-Path $PSScriptRoot -Parent
$Moi = "$Goc\gen_ai\ui\cay_ky_nang"; $Ref = "$Goc\gen_ai\chatgpt_cay_ky_nang\ref"
New-Item -ItemType Directory -Force "$Ref\nhan_vat" | Out-Null

function New-Canvas($w, $h, $mau) {
  $b = New-Object Drawing.Bitmap $w, $h, ([Drawing.Imaging.PixelFormat]::Format24bppRgb)
  $g = [Drawing.Graphics]::FromImage($b); $g.Clear([Drawing.ColorTranslator]::FromHtml($mau))
  $g.InterpolationMode = 'NearestNeighbor'; $g.PixelOffsetMode = 'Half'
  return $b, $g
}
function Export-Phong($vao, $ra, $lan, $mau) {
  $a = [Drawing.Bitmap]::FromFile($vao); $w = $a.Width * $lan; $h = $a.Height * $lan
  $b, $g = New-Canvas $w $h $mau
  $g.DrawImage($a, (New-Object Drawing.Rectangle 0, 0, $w, $h), (New-Object Drawing.Rectangle 0, 0, $a.Width, $a.Height), 'Pixel')
  $b.Save($ra); $g.Dispose(); $b.Dispose(); $a.Dispose()
}
Copy-Item "$Moi\man_moi_1_cay_goc.png" "$Ref\01_man_cay_goc.png" -Force
Copy-Item "$Moi\man_moi_2_cay_nang_cao.png" "$Ref\02_man_cay_nang_cao.png" -Force
Copy-Item "$Moi\man_moi_3_khai_danh.png" "$Ref\03_man_khai_danh.png" -Force
# 04: anh goc dinh nen ca-ro nen cat tung o 72x72, xep lai thanh luoi deu
$a = [Drawing.Bitmap]::FromFile("$Moi\do_moi\bien_chieu.png"); $b, $g = New-Canvas 1536 636 '#07070d'
$xs = 15, 104, 192, 280, 370, 17, 104, 190, 277, 364
for ($i = 0; $i -lt 10; $i++) { $hang = [math]::Floor($i / 5); $y = (17, 153)[$hang]
  $g.DrawImage($a, (New-Object Drawing.Rectangle (16 + ($i % 5) * 304), (20 + $hang * 308), 288, 288), (New-Object Drawing.Rectangle $xs[$i], $y, 72, 72), 'Pixel') }
$b.Save("$Ref\04_bieu_tuong_chieu.png"); $g.Dispose(); $b.Dispose(); $a.Dispose()
Export-Phong "$Moi\do_moi\khung.png" "$Ref\05_khung_o_va_nut.png" 3 '#6a6880'
Export-Phong "$Moi\do_moi\ky_hieu.png" "$Ref\06_ky_hieu_mot_mau.png" 3 '#17152a'
Export-Phong "$Moi\do_moi\anh_kiem.png" "$Ref\07_tranh_class_anh_kiem.png" 4 '#06060e'
Export-Phong "$Moi\do_moi\kiem_tien.png" "$Ref\08_tranh_class_kiem_tien.png" 4 '#06060e'
Export-Phong "$Moi\do_moi\nen.png" "$Ref\09_nen_dem.png" 2 '#06060e'
Copy-Item "$Goc\gen_ai\tham_chieu\ui\mau_bieu_tuong_chieu.png" "$Ref\10_chieu_chinh_kiem.png" -Force

# 20 nhan vat: mat truoc + mat nghieng, phong 6 lan
$NV = [ordered]@{ kiem_nam='kim_kiem_nam'; kiem_nu='kim_kiem'; thuong_nam='kim_giao'; thuong_nu='kim_giao_nu'; cung_nam='moc_cung'; cung_nu='moc_cung_nu'
  con_nam='moc_gay_nam'; con_nu='moc_gay'; truong_nam='thuy_truong'; truong_nu='thuy_truong_nu'; quat_nam='thuy_quat_nam'; quat_nu='thuy_quat'
  dao_nam='hoa_dai_dao'; dao_nu='hoa_dai_dao_nu'; tieu_nam='hoa_tieu4_nam'; tieu_nu='hoa_tieu4'; riu_nam='tho_riu'; riu_nu='tho_riu_nu'; dan_nam='tho_dan_nam'; dan_nu='tho_dan_nu' }
foreach ($k in $NV.Keys) {
  $a = [Drawing.Bitmap]::FromFile("$Goc\nhan_vat\$($NV[$k])_di_chuyen.png"); $o = [int]($a.Height / 9); $d = $o * 6
  $b, $g = New-Canvas ($d * 2) $d '#8a8c98'
  $i = 0; foreach ($hang in 1, 2) { $g.DrawImage($a, (New-Object Drawing.Rectangle ($i * $d), 0, $d, $d), (New-Object Drawing.Rectangle 0, ($hang * $o), $o, $o), 'Pixel'); $i++ }
  $b.Save("$Ref\nhan_vat\$k.png"); $g.Dispose(); $b.Dispose(); $a.Dispose()
}
Get-ChildItem $Ref -Recurse -File | ForEach-Object { '{0}  {1} KB' -f $_.Name, [int]($_.Length / 1KB) }
