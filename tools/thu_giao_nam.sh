#!/bin/sh
# Kiểm 5 chiêu giáo nam trong game, không cửa sổ: 10 phần chạy cùng lúc. GD=<Godot console exe> sh tools/thu_giao_nam.sh <thư mục ghi kết quả>
O="$1"; for s in 1 2 3 4 5; do for n in 0 1; do SO=$s NUA=$n timeout 115 "$GD" --headless --fixed-fps 60 --path . --script tools/_thu_giao_nam_kn.gd > "$O/thu${s}_$n.txt" 2>&1 & done; done; wait
for s in 1 2 3 4 5; do echo "chiêu $s: $(cat "$O"/thu${s}_*.txt | grep -c '^chiêu')/21"; done
grep -h -i "error" "$O"/thu?_?.txt | grep -v "leaked at exit\|Unreferenced static\|still in use" | sort | uniq -c | head
