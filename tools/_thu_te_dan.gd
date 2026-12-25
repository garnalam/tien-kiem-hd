extends "res://tools/_thu_cong_do.gd"
## Đi thử Tế Đàn: hai bậc, vành lan can, năm cột, thềm cổng, đống gạch, các mép, hai cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_te_dan.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["len_dan", Vector3(0, 0.1, 30), 0, -1, 3.0],
	["xuong_dan", Vector3(3, 0.1, 19), 0, 1, 2.6],
	["len_dan_lech", Vector3(5.4, 0.1, 29), 0, -1, 2.6],
	["cot_kim_nam", Vector3(0, 0.1, -9), 0, -1, 1.4],
	["cot_kim_bac", Vector3(0, 0.1, -18), 0, 1, 1.4],
	["cot_moc", Vector3(10, 0.1, -2.8), 1, 0, 1.4],
	["cot_thuy", Vector3(9.1, 0.1, 10), 0, 1, 1.4],
	["cot_hoa", Vector3(-9.1, 0.1, 10), 0, 1, 1.4],
	["cot_tho", Vector3(-10, 0.1, -2.8), -1, 0, 1.4],
	["lan_can_tay", Vector3(-17, 0.1, 4), -1, 0, 1.6],
	["lan_can_dong", Vector3(17, 0.1, 4), 1, 0, 1.6],
	["lan_can_tay_nam", Vector3(-14, 0.1, 15), -1, 1, 1.6],
	["lan_can_dong_nam", Vector3(13, 0.1, 14), 1, 1, 1.6],
	["lan_can_tay_bac", Vector3(-14, 0.1, -9), -1, -1, 1.6],
	["lan_can_dong_bac", Vector3(14, 0.1, -9), 1, -1, 1.6],
	["len_cung", Vector3(0, 0.1, -17), 0, -1, 3.6],
	["xuong_cung", Vector3(4, 0.1, -33), 0, 1, 3.2],
	["len_cung_lech", Vector3(8, 0.1, -18), 0, -1, 3.2],
	["thu_cua_cung", Vector3(0, 0.1, -33), 0, -1, 1.4],
	["them_tay", Vector3(-6, 0.1, -32.9), -1, 0, 2.6],
	["them_dong", Vector3(6, 0.1, -32.9), 1, 0, 2.6],
	["goc_bac_tay", Vector3(-14, 0.1, -24), -1, -1, 2.0],
	["goc_bac_dong", Vector3(14, 0.1, -24), 1, -1, 2.0],
	["canh_bac_bac", Vector3(-15, 0.1, -20), 1, 0, 1.4],
	["vong_tay", Vector3(-24, 0.1, 14), 0, -1, 4.0],
	["vong_dong", Vector3(24, 0.1, 14), 0, -1, 4.0],
	["ngoai_dan_nam", Vector3(-12, 0.1, 26), 0, -1, 1.6],
	["ngoai_dan_canh_bac", Vector3(12, 0.1, 23), -1, 0, 1.6],
	["xuong_tay", Vector3(-34, 0.1, -7.4), 0, -1, 1.6],
	["xuong_dong", Vector3(33, 0.1, 15), 0, 1, 1.6],
	["dong_gach_tay_bac", Vector3(-36, 0.1, -16), -1, -1, 2.0],
	["dong_gach_dong", Vector3(36, 0.1, -4), 1, 0, 1.8],
	["mep_tay", Vector3(-38, 0.1, 16), -1, 0, 1.6],
	["mep_dong", Vector3(38, 0.1, 12), 1, 0, 1.6],
	["mep_tay_nam", Vector3(-30, 0.1, 30), -1, 1, 2.0],
	["mep_dong_nam", Vector3(30, 0.1, 30), 1, 1, 2.0],
	["mep_nam_tay", Vector3(-14, 0.1, 34), 0, 1, 1.6],
	["mep_nam_dong", Vector3(14, 0.1, 34), 0, 1, 1.6],
	["cong_nam", Vector3(0, 0.1, 33.6), 0, 1, 2.4],
	["pho_ma_ve", null, 0, -1, 3.2]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hac_vuc/te_dan/te_dan.tscn")
