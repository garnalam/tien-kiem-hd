extends "res://tools/_thu_cong_do.gd"
## Đi thử Đồng Tuyết Trắng: đường, cổng khóa, tường thành, vách đá, khe nứt, gò tuyết, mép map (tắt quái cho khỏi bị đánh).
## Godot --path . --rendering-driver vulkan --script tools/_thu_dong_tuyet.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["duong_nam", Vector3(-1, 0.1, 6), 0, 1, 3.6],
	["cong_nam", Vector3(0, 0.1, 35), 0, 1, 1.6],
	["duong_tay", Vector3(-8, 0.1, -8), -1, 0, 3.6],
	["cong_tay", Vector3(-46, 0.1, -16), -1, 0, 1.8],
	["tuong_tay", Vector3(-22, 0.1, -25), 0, -1, 1.6],
	["tuong_dong", Vector3(26, 0.1, -25), 0, -1, 1.6],
	["tru_tuong", Vector3(12, 0.1, -28.4), 1, 0, 1.6],
	["thap_dong", Vector3(8, 0.1, -25), 0, -1, 1.2],
	["go_tay_bac", Vector3(-33, 0.1, -18.6), 0, -1, 2.0],
	["go_dong_bac", Vector3(18, 0.1, -24.4), 1, 0, 3.6],
	["go_dong_nam", Vector3(24, 0.1, 21), 0, 1, 2.6],
	["mieng_o_soi", Vector3(-10, 0.1, 14), -1, 0, 3.6],
	["vach_bac_o_soi", Vector3(-33, 0.1, 9), 0, -1, 1.6],
	["vach_nam_o_soi", Vector3(-30, 0.1, 25), 0, 1, 2.0],
	["sau_vach_o_soi", Vector3(-42, 0.1, -3), 0, 1, 2.0],
	["khe_1", Vector3(20.6, 0.1, 6.5), 0, -1, 1.6],
	["khe_1_nhanh", Vector3(16, 0.1, -3.4), 0, 1, 1.6],
	["khe_2", Vector3(37, 0.1, 10.6), 0, -1, 1.6],
	["khe_3", Vector3(27.4, 0.1, 9.4), 0, 1, 1.6],
	["giua_ba_khe", Vector3(28.6, 0.1, 0), 0, 1, 2.0],
	["mep_dong", Vector3(46, 0.1, 9), 1, 0, 2.0],
	["mep_nam", Vector3(-30, 0.1, 35.4), 0, 1, 1.6],
	["mep_tay", Vector3(-48, 0.1, 8.6), -1, 0, 1.6],
	["goc_dong_nam", Vector3(43, 0.1, 35), 1, 1, 2.0]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/kim/dong_tuyet/dong_tuyet.tscn")
	await create_timer(1.0).timeout
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q:
			q.queue_free()
