extends "res://tools/_thu_cong_do.gd"
## Đi thử Đầm Độc: bốn bãi, ba cầu ván (lên ván, lan can, không rơi xuống nước), mép nước các phía, nhà sàn, giàn phơi, ba cổng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_dam_doc.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["cong_dong", Vector3(38, 0.1, -8.4), 1, 0, 1.4],
	["rao_dong_bac", Vector3(40, 0.1, -17), 1, 0, 2.0],
	["rao_dong_nam", Vector3(40, 0.1, 0), 1, 0, 2.0],
	["dong_xuong_nuoc_nam", Vector3(34, 0.1, 0), 0, 1, 2.0],
	["dong_xuong_nuoc_tay", Vector3(14, 0.1, -14), -1, 0, 2.0],
	["thang_nha_san", Vector3(21.6, 0.1, -18), 0, -1, 1.6],
	["quanh_nguoi_do_nuoc", Vector3(20.6, 0.1, -12), 0, -1, 1.4],
	["gian_phoi", Vector3(39.6, 0.1, -15), 0, -1, 1.6],
	["sau_gian_phoi", Vector3(42, 0.1, -19), -1, -1, 1.6],
	["cau_dong_qua", Vector3(31, 0.1, -0.2), -1, 0, 5.2],
	["cau_dong_lan_can_bac", Vector3(20, 0.3, -0.2), 0, -1, 1.2],
	["cau_dong_lan_can_nam", Vector3(20, 0.3, -0.2), 0, 1, 1.2],
	["canh_cau_dong", Vector3(27.6, 0.1, 3.0), -1, 0, 1.6],
	["giua_xuong_bac", Vector3(0, 0.1, -3), 0, -1, 1.8],
	["giua_xuong_dong_nam", Vector3(4, 0.1, 4), 1, 1, 1.8],
	["cau_tay_qua", Vector3(-9, 0.1, -0.6), -1, 0, 5.2],
	["cau_tay_lan_can", Vector3(-18, 0.3, -0.6), 0, 1, 1.2],
	["tay_xuong_nuoc_dong", Vector3(-28, 0.1, -10), 1, 0, 2.0],
	["tay_len_thac", Vector3(-33, 0.1, -12), 0, -1, 2.4],
	["tay_xuong_nam", Vector3(-36, 0.1, 0), 0, 1, 2.0],
	["cong_tay", Vector3(-40, 0.1, -8), -1, 0, 1.4],
	["cau_nam_qua", Vector3(1.2, 0.1, 7), 0, 1, 5.0],
	["cau_nam_lan_can", Vector3(1.2, 0.3, 15), 1, 0, 1.2],
	["nam_xuong_dong", Vector3(20, 0.1, 28), 1, 0, 2.2],
	["nam_xuong_tay", Vector3(-10, 0.1, 27), -1, 0, 2.2],
	["nam_len_bac", Vector3(8, 0.1, 23), 0, -1, 1.6],
	["cong_nam", Vector3(1.2, 0.1, 30), 0, 1, 1.8],
	["coc_cong_nam", Vector3(-2.2, 0.1, 32), 0, 1, 1.4]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hac_vuc/dam_doc/dam_doc.tscn")
