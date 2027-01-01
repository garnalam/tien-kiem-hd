extends RefCounted
## Bến xe của Phu Xe: mỗi vùng một bến (số vùng như ui/ban_do/ban_do.gd VUNG).
## Chỗ đứng trong bản đồ do tools/dat_phu_xe.py đặt (nút TramXe).

const BEN := {
	1: ["Dịch Trạm", "res://canh/trung_chau/dich_tram/dich_tram.tscn"],
	2: ["Bến Cảng", "res://canh/thuy/ben_cang/ben_cang.tscn"],
	3: ["Cổng Thanh Lâm", "res://canh/moc/cong_chinh/cong_chinh.tscn"],
	4: ["Chợ Sa Mạc", "res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn"],
	5: ["Chợ Tuyết", "res://canh/kim/cho_tuyet/cho_tuyet.tscn"],
	6: ["Đài Tuyển Người", "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn"],
	7: ["Cổng Đô", "res://canh/hac_vuc/cong_do/cong_do.tscn"],
}


## Lên xe sang vùng `v`: màn hình tối dần, tới nơi thì đứng ngay trước Phu Xe ở bến đó.
static func di(v: int) -> void:
	ChuyenCanh.di_toi(BEN[v][1], "TramXe")
