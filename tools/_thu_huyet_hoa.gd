extends "res://tools/_thu_cong_do.gd"
## Đi thử Cánh Đồng Huyết Hoa: bậc gò, mép gò, cột xích, cả vòng đường, ba nhà, bàn thuốc, bếp cháo, lối nam, cổng đông.
## Godot --path . --rendering-driver vulkan --script tools/_thu_huyet_hoa.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["len_go", Vector3(0, 0.1, 18), 0, -1, 3.0],
	["di_ngang_go", Vector3(-1, 0.1, 7.4), -1, 0, 2.0],
	["mep_go_tay", Vector3(-9, 0.1, 8), -1, 0, 1.6],
	["mep_go_dong", Vector3(9, 0.1, 8), 1, 0, 1.6],
	["mep_go_bac", Vector3(2, 0.1, -3), 0, -1, 2.0],
	["mep_go_nam_tay", Vector3(-6, 0.1, 7.6), 0, 1, 1.6],
	["mep_go_nam_dong", Vector3(6, 0.1, 7.6), 0, 1, 1.6],
	["giua_cot_tay", Vector3(-4.4, 0.1, 2), -1, 0, 1.4],
	["sap_xich_dong", Vector3(4, 0.1, 6), 1, 0, 1.4],
	["chin_muoi_chin", Vector3(-1.2, 0.1, -1.9), -1, 0, 1.0],
	["xuong_go", Vector3(0, 0.1, 9), 0, 1, 2.6],
	["vong_nam_tay", Vector3(-2, 0.1, 24.6), -1, -1, 3.2],
	["vong_tay_nam", Vector3(-14.5, 0.1, 20), -1, -1, 3.0],
	["vong_tay", Vector3(-22.4, 0.1, 12), 0, -1, 3.2],
	["vao_bai_thuoc", Vector3(-21, 0.1, 5.6), -1, 0, 1.6],
	["sau_ban_thuoc", Vector3(-28.4, 0.1, 3.4), -1, 0, 2.4],
	["nam_ban_thuoc", Vector3(-28.6, 0.1, 8.4), -1, 0, 1.8],
	["nha_thuoc", Vector3(-31.6, 0.1, 2.0), 0, -1, 1.4],
	["vong_tay_bac", Vector3(-19.6, 0.1, -4), 1, -1, 3.0],
	["vong_bac", Vector3(-13, 0.1, -15), 1, -1, 3.2],
	["bep_chao", Vector3(-4.6, 0.1, -18.4), -1, -1, 1.8],
	["sau_bep", Vector3(-12.6, 0.1, -21.8), 1, 0, 1.6],
	["nha_chung", Vector3(0, 0.1, -20), 0, -1, 1.8],
	["quanh_nguoi_that_nut", Vector3(3, 0.1, -20.6), 1, -1, 1.8],
	["chum_nuoc", Vector3(7.2, 0.1, -20.6), 1, -1, 1.8],
	["bac_sang_dong", Vector3(4, 0.1, -17.4), 1, 0, 2.8],
	["vong_dong_bac", Vector3(16, 0.1, -14.8), 1, 1, 2.8],
	["nha_nghi", Vector3(28, 0.1, -12), 0, -1, 1.6],
	["mep_bai_nghi", Vector3(30, 0.1, -9), 1, 0, 1.6],
	["vong_dong", Vector3(25.6, 0.1, -7), 0, 1, 3.0],
	["vong_dong_nam", Vector3(25.6, 0.1, 7), -1, 1, 3.0],
	["vong_nam_dong", Vector3(21, 0.1, 14.6), -1, 1, 3.6],
	["bam_mep_trong", Vector3(4, 0.1, 21.8), -1, -1, 1.8],
	["bam_mep_ngoai", Vector3(-6, 0.1, 25), -1, 1, 2.4],
	["loi_nam", Vector3(0, 0.1, 26), 0, 1, 1.6],
	["mep_loi_nam", Vector3(1.6, 0.1, 30), 1, 1, 1.2],
	["thu_cong_nam", Vector3(0, 0.1, 33), 0, 1, 1.6],
	["sang_dong", Vector3(27, 0.1, 5.6), 1, 0, 3.0],
	["cong_dong", Vector3(39.4, 0.1, 8.4), 1, 0, 1.4],
	["cong_do_di_tiep", null, 1, 0, 1.0],
	["quay_lai_huyet_hoa", null, -1, 0, 3.6]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hac_vuc/huyet_hoa/huyet_hoa.tscn")
