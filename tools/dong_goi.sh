#!/bin/sh
# Đóng gói bản chơi thử cho người khác: ban_choi/TienKiemHD.exe + TienKiemHD.pck, soát lại, rồi nén thành ban_choi/TienKiemHD.zip
# (dùng chính bộ chạy Godot đang có, không cần export templates).
# project.godot phải giữ editor/export/convert_text_resources_to_binary=false: bật lên thì bản đồ trong bản đóng gói mất dữ liệu (lối đi NPC, sàn cao...).
cd "$(dirname "$0")/.." || exit 1
GD="${GD:-C:/Users/itadori-tran/Downloads/Godot_v4.7.2-stable_win64.exe}"      # thư mục chứa Godot; để chỗ khác thì: GD=<thư mục> sh tools/dong_goi.sh
PY="${PY:-$LOCALAPPDATA/Python/pythoncore-3.14-64/python.exe}"
C="$GD/Godot_v4.7.2-stable_win64_console.exe"; W="$(cygpath -m "$PWD")"
[ -f "$C" ] || { echo "Khong thay Godot o $GD"; exit 1; }
mkdir -p ban_choi && touch ban_choi/.gdignore
"$C" --headless --path . --import
"$C" --headless --path . --export-pack Windows ban_choi/TienKiemHD.pck || exit 1
cp "$GD/Godot_v4.7.2-stable_win64.exe" ban_choi/TienKiemHD.exe
cp ui/phong_chu/OFL_ark_pixel.txt ban_choi/giay_phep_phong_chu.txt
cp tools/huong_dan_choi.txt ban_choi/HUONG_DAN.txt
# so từng bản đồ với bản gốc, chạy ở thư mục trống để chắc chắn chỉ đọc tệp .pck
T="$(cygpath -m "$(mktemp -d)")"
M=$(grep -rl --include=*.tscn 'name="NhanVat"' canh | sed 's#^#res://#')
"$C" --headless --path . --script tools/_so_dong_goi.gd -- "$T/goc.txt" $M > /dev/null 2>&1 &
(cd "$T" && "$C" --headless --main-pack "$W/ban_choi/TienKiemHD.pck" --script "$W/tools/_so_dong_goi.gd" -- "$T/goi.txt" $M > /dev/null 2>&1) &
wait
"$PY" tools/so_dong_goi.py "$T/goc.txt" "$T/goi.txt" || { echo "BAN DONG GOI LECH DU LIEU, khong nen"; exit 1; }
rm -f ban_choi/TienKiemHD.zip
"$PY" - <<'PYEOF' || exit 1
import zipfile
with zipfile.ZipFile('ban_choi/TienKiemHD.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=5) as z:
    for t in ('TienKiemHD.exe', 'TienKiemHD.pck', 'HUONG_DAN.txt', 'giay_phep_phong_chu.txt'): z.write('ban_choi/' + t, 'TienKiemHD/' + t)
print('da nen', z.filename)
PYEOF
ls -la ban_choi
