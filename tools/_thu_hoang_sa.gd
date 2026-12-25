extends "res://tools/_thu_cong_do.gd"
## Đi thử Hoàng Sa: lối vào, vòng cháy, khe thông, leo đụn từ phía đông, trèo sườn dốc phía tây (phải tuột xuống), ao, xe, xương, các mép (tắt quái).
## Godot --path . --rendering-driver vulkan --script tools/_thu_hoang_sa.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["duong_nam", Vector3(-9, 0.1, 35), 0, -1, 3],
	["vao_vong", Vector3(-19, 0.1, 17), 0, -1, 3],
	["khe_thong", Vector3(-6, 0.1, 1.4), 1, 0, 3.4],
	["leo_dun_dong", Vector3(19, 0.1, -16), -1, 0, 2.2],
	["qua_song_tuot", Vector3(12, 0.1, -15), -1, 0, 3],
	["treo_suon_tay", Vector3(-3, 0.1, -16), 1, 0, 3.4],
	["treo_dun_nam_tay", Vector3(-2, 0.1, 20), 1, 0, 3.4],
	["leo_dun_nam_dong", Vector3(20, 0.1, 21), -1, 0, 3],
	["cong_tay", Vector3(-46, 0.1, -1), -1, 0, 2.6],
	["cong_dong", Vector3(46, 0.1, -11.6), 1, 0, 2.6],
	["ao", Vector3(-43, 0.1, -13), -1, 0, 2.6],
	["xe", Vector3(-39.6, 0.1, 20), 0, -1, 2.4],
	["xuong", Vector3(26, 0.1, 16), 0, -1, 2.4],
	["cay_kho", Vector3(37.4, 0.1, 8), 0, -1, 2.4],
	["nui_tay", Vector3(-36, 0.1, -18), 0, -1, 2.4],
	["bac_giua", Vector3(-9, 0.1, -20), 0, -1, 2.6],
	["bac_dong", Vector3(20, 0.1, -20), 0, -1, 2.6],
	["nui_dong", Vector3(40, 0.1, -20), 0, -1, 2.4],
	["mep_dong", Vector3(48, 0.1, 6), 1, 0, 2.4],
	["con_dong_nam", Vector3(34, 0.1, 18), 0, 1, 3.4],
	["con_tay_nam", Vector3(-44, 0.1, 14), 0, 1, 3.4],
	["goc_nam_tay", Vector3(-13, 0.1, 34), -1, 1, 2.6],
	["goc_nam_dong", Vector3(-3, 0.1, 36), 1, 1, 3]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/hoa/hoang_sa/hoang_sa.tscn")
	await create_timer(1.0).timeout
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q:
			q.queue_free()
