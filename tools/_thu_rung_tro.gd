extends "res://tools/_thu_cong_do.gd"
## Đi thử Rừng Tro: đường, cổng khóa, gốc cháy, thân đổ, vườn cây non, mép rừng (tắt quái cho khỏi bị đánh).
## Godot --path . --rendering-driver vulkan --script tools/_thu_rung_tro.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["duong_dong", Vector3(44, 0.1, 3), -1, 0, 3.6],
	["duong_bac", Vector3(0, 0.1, -14), 0, -1, 3.6],
	["cong_bac", Vector3(0.2, 0.1, -34), 0, -1, 1.6],
	["duong_tay", Vector3(-24, 0.1, -9), -1, 0, 3.6],
	["cong_tay", Vector3(-45, 0.1, -11), -1, 0, 1.8],
	["co_thu_tay_bac", Vector3(-28.6, 0.1, -13), 0, -1, 1.6],
	["co_thu_tay", Vector3(-34, 0.1, 13), -1, 0, 1.6],
	["bai_yeu_moc", Vector3(24, 0.1, -9), 0, -1, 2.6],
	["ho_khoi", Vector3(-18, 0.1, 19), -1, 0, 3.0],
	["than_do", Vector3(-30, 0.1, 26), 0, 1, 2.0],
	["vuon_tay", Vector3(14, 0.1, 22), 1, 0, 1.6],
	["vuon_bac", Vector3(18, 0.1, 15.4), 1, 0, 3.0],
	["vuon_nam", Vector3(40, 0.1, 30), -1, 0, 3.6],
	["vuon_dong", Vector3(41, 0.1, 15), 0, 1, 2.6],
	["mep_dong_bac", Vector3(40, 0.1, -28), 1, -1, 2.0],
	["mep_tay_bac", Vector3(-38, 0.1, -26), -1, -1, 2.0],
	["mep_nam", Vector3(0, 0.1, 32), 0, 1, 1.8],
	["mep_dong_nam", Vector3(40, 0.1, 32), 1, 1, 2.0],
	["mep_tay_nam", Vector3(-40, 0.1, 22), -1, 1, 2.0],
	["mep_tay", Vector3(-42, 0.1, 5), -1, 0, 1.8]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/moc/rung_tro/rung_tro.tscn")
	await create_timer(1.0).timeout
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q:
			q.queue_free()
