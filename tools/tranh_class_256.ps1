# Thu 40 tranh class ve 256x256 (co dung trong game, cung co voi khung cu dong PixelLab).
# Vao: gen_ai/ui/cay_ky_nang/do_moi/phai/tranh_<phai>_<trai|phai>_<nam|nu>.png (do cat_cay_ky_nang.ps1 cat)
#      Kiem nam: do_moi/anh_kiem.png, do_moi/kiem_tien.png
#      Tam nao da sua bang PixelLab thi lay ban sua: gen_ai/dau_vao/ui/cay_ky_nang/sua/<ten>.png (256)
# Ra:  gen_ai/ui/cay_ky_nang/do_moi/phai/t256/<phai>_<trai|phai>_<nam|nu>.png
Add-Type -AssemblyName System.Drawing
$Goc = Split-Path $PSScriptRoot
$Moi = "$Goc\gen_ai\ui\cay_ky_nang\do_moi"; $Sua = "$Goc\gen_ai\dau_vao\ui\cay_ky_nang\sua"; $Ra = "$Moi\phai\t256"
New-Item -ItemType Directory -Force $Ra | Out-Null
foreach ($ph in 'kiem','thuong','cung','con','truong','quat','dao','tieu','riu','dan') { foreach ($gi in 'nam','nu') { foreach ($be in 'trai','phai') {
    $ten = "${ph}_${be}_${gi}"
    $vao = "$Moi\phai\tranh_$ten.png"
    if ($ph -eq 'kiem' -and $gi -eq 'nam') { $vao = if ($be -eq 'trai') { "$Moi\anh_kiem.png" } else { "$Moi\kiem_tien.png" } }
    if (Test-Path "$Sua\$ten.png") { $vao = "$Sua\$ten.png" }
    if (-not (Test-Path $vao)) { "THIEU $ten"; continue }
    $a = [Drawing.Image]::FromFile($vao)
    $b = New-Object Drawing.Bitmap 256, 256, ([Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $g = [Drawing.Graphics]::FromImage($b); $g.Clear([Drawing.Color]::FromArgb(255, 6, 6, 14))
    if ($a.Width -eq 256) { $g.InterpolationMode = 'NearestNeighbor' } else { $g.InterpolationMode = 'HighQualityBicubic' }
    $g.PixelOffsetMode = 'HighQuality'; $g.DrawImage($a, 0, 0, 256, 256); $g.Dispose(); $a.Dispose()
    $b.Save("$Ra\$ten.png"); $b.Dispose()
}}}
"xong: $((Get-ChildItem $Ra).Count) tranh"
