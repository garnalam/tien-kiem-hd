#!/bin/sh
# Đóng gói bản chơi thử: ban_choi/TienKiemHD.exe + TienKiemHD.pck (dùng chính bộ chạy Godot đang có, không cần export templates).
cd "$(dirname "$0")/.." || exit 1
GD="${GD:-C:/Users/itadori-tran/Downloads/Godot_v4.7.2-stable_win64.exe}"      # thư mục chứa Godot; để chỗ khác thì: GD=<thư mục> sh tools/dong_goi.sh
mkdir -p ban_choi && touch ban_choi/.gdignore
"$GD/Godot_v4.7.2-stable_win64_console.exe" --headless --path . --import
"$GD/Godot_v4.7.2-stable_win64_console.exe" --headless --path . --export-pack Windows ban_choi/TienKiemHD.pck || exit 1
cp "$GD/Godot_v4.7.2-stable_win64.exe" ban_choi/TienKiemHD.exe
cp ui/phong_chu/OFL_ark_pixel.txt ban_choi/giay_phep_phong_chu.txt
ls -la ban_choi
