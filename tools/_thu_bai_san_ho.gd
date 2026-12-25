extends "res://tools/_thu_cong_do.gd"
## Đi thử Bãi San Hô: lối tây, cổng nam khóa, lội nước, mép nước sâu, vách đá, san hô, đước (tắt quái cho khỏi bị đánh).
## Godot --path . --rendering-driver vulkan --script tools/_thu_bai_san_ho.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["loi_tay", Vector3(-44, 0.1, -17), 1, 0, 3],
	["cong_nam", Vector3(3, 0.1, 33), 0, 1, 3],
	["lach_den", Vector3(-30, 0.1, -4), 0, 1, 3],
	["lach_sang", Vector3(-20, 0.1, -8), 0, 1, 3.4],
	["mep_sau_tay", Vector3(-34, 0.1, 8), 0, 1, 3],
	["mep_sau_dong", Vector3(36, 0.1, 10), 0, 1, 3],
	["vuon_san_ho", Vector3(34, 0.1, -1), 1, 0, 4],
	["vuon_dong", Vector3(50, 0.1, -6), 0, 1, 4],
	["choi", Vector3(31, 0.1, -13), 0, -1, 2.4],
	["vach_bac", Vector3(4, 0.1, -15), 0, -1, 2.4],
	["vach_tay", Vector3(-40, 0.1, -19), 0, -1, 2.2],
	["mep_dong", Vector3(49, 0.1, -9), 1, 0, 2.6],
	["vung_trieu", Vector3(26, 0.1, -9), 0, -1, 2],
	["duoc_tay", Vector3(-4, 0.1, 29), -1, 0, 2.6],
	["duoc_dong", Vector3(12, 0.1, 30), 1, 0, 2.6],
	["mep_nam_tay", Vector3(-5, 0.1, 38), -1, 1, 2.4],
	["mep_nam_dong", Vector3(12, 0.1, 38), 1, 1, 2.4],
	["mep_tay", Vector3(-49, 0.1, 0), -1, 0, 2.2],
	["goc_tay_nam", Vector3(-48, 0.1, 2), 0, 1, 2.4]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/thuy/bai_san_ho/bai_san_ho.tscn")
	await create_timer(1.0).timeout
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q:
			q.queue_free()
