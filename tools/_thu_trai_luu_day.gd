extends "res://tools/_thu_cong_do.gd"
## Đi thử Trại Lưu Đày: ba cổng khóa, năm nhà, hai bồn đất, bếp chung, chum nước, bảng tin, dây phơi, xe kéo, mép vách nam.
## Godot --path . --rendering-driver vulkan --script tools/_thu_trai_luu_day.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["duong_bac", Vector3(0, 0.1, -6), 0, -1, 3.6],
	["cong_bac", Vector3(0, 0.1, -28), 0, -1, 1.6],
	["canh_cong_bac", Vector3(2.4, 0.1, -26), 1, 0, 1.0],
	["duong_tay", Vector3(-6, 0.1, 0), -1, 0, 4.4],
	["cong_tay", Vector3(-40, 0.1, 0), -1, 0, 1.6],
	["duong_dong", Vector3(6, 0.1, 0), 1, 0, 4.4],
	["cong_dong", Vector3(40, 0.1, 0), 1, 0, 1.6],
	["cua_nha_go", Vector3(-30, 0.1, -9), 0, -1, 1.8],
	["quanh_nha_go", Vector3(-23.4, 0.1, -13), 0, -1, 3.0],
	["sau_nha_go", Vector3(-24, 0.1, -26.6), -1, 0, 1.6],
	["cua_leu_la", Vector3(-14.8, 0.1, -9), 0, -1, 1.6],
	["dong_leu_la", Vector3(-8.2, 0.1, -13), 0, -1, 2.4],
	["bon_hoa", Vector3(-8.4, 0.1, -6), 0, -1, 1.2],
	["giua_bon_va_leu", Vector3(-3, 0.1, -13.4), -1, 0, 2.6],
	["bon_trong", Vector3(8.4, 0.1, -6), 0, -1, 1.2],
	["thang_nha_san", Vector3(15.2, 0.1, -10), 0, -1, 1.6],
	["quanh_nguoi_va_luoi", Vector3(19.4, 0.1, -13.4), 1, -1, 1.6],
	["giua_san_va_dat", Vector3(24.4, 0.1, -12), 0, -1, 2.8],
	["cua_nha_dat", Vector3(31.2, 0.1, -9), 0, -1, 1.6],
	["dong_nha_dat", Vector3(39.4, 0.1, -10), 0, -1, 2.4],
	["bep_tay", Vector3(-4.6, 0.1, 9), 0, 1, 2.2],
	["bep_nam", Vector3(-3, 0.1, 25.4), 1, 0, 1.6],
	["bep_dong", Vector3(4.6, 0.1, 9), 0, 1, 2.0],
	["mep_vach_giua", Vector3(3, 0.1, 25), 0, 1, 1.4],
	["mep_vach_tay", Vector3(-10, 0.1, 25), -1, 1, 3.0],
	["mep_vach_dong", Vector3(10, 0.1, 25), 1, 1, 3.0],
	["cua_leu_vai", Vector3(-22, 0.1, 20.6), -1, 0, 1.8],
	["bac_leu_vai", Vector3(-22, 0.1, 7.4), -1, 0, 3.0],
	["tay_leu_vai", Vector3(-39.4, 0.1, 9.6), 0, 1, 2.6],
	["chum_nuoc", Vector3(18.4, 0.1, 16.4), 0, -1, 1.2],
	["sau_chum", Vector3(13.4, 0.1, 7.4), 1, 0, 2.6],
	["bang_tin", Vector3(33.2, 0.1, 12.6), 0, -1, 1.2],
	["day_phoi", Vector3(26, 0.1, 17.6), 0, 1, 1.2],
	["xe_keo", Vector3(33, 0.1, 15.6), 1, 1, 1.4],
	["goc_dong_nam", Vector3(39.4, 0.1, 14), 0, 1, 2.4],
	["ngoai_bang_tin", Vector3(37.6, 0.1, 9), -1, 0, 1.2]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hac_vuc/trai_luu_day/trai_luu_day.tscn")
