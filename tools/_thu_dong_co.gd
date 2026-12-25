extends "res://tools/_thu_cong_do.gd"
## Đi thử Đồng Cỏ Chăn Thả: cầu, bờ suối, bãi uống nước, phiến đá qua rãnh, nhà, chuồng, bậc nam, gò thông, các mép (tắt quái).
## Godot --path . --rendering-driver vulkan --script tools/_thu_dong_co.gd -- <thu_muc_anh> [bước đầu] [bước cuối]
const TD := [
	["qua_cau", Vector3(28, 0.1, -0.6), -1, 0, 4],
	["lan_can_bac", Vector3(19, 0.1, -1), 0, -1, 1.6],
	["bo_dong_suoi", Vector3(26, 0.1, -12), -1, 0, 2.2],
	["bo_tay_suoi", Vector3(12, 0.1, -28), 1, 0, 2.2],
	["bai_uong", Vector3(8.4, 0.1, -12), 1, 0, 2.4],
	["bo_nam_suoi", Vector3(18, 0.1, 20), 1, 0, 2.4],
	["phien_nha", Vector3(-32.8, 0.1, -14), 0, -1, 3.2],
	["phien_chuong", Vector3(-7, 0.1, -15), 0, -1, 3.2],
	["ranh_chan", Vector3(-24, 0.1, -16), 0, -1, 2],
	["mang", Vector3(-13, 0.1, -16), 0, -1, 1.8],
	["sau_nha", Vector3(-33, 0.1, -40), 0, 1, 1.8],
	["dong_rom", Vector3(-20.4, 0.1, -23), 0, -1, 1.8],
	["ruong_bac", Vector3(-38, 0.1, -13), -1, 0, 2.2],
	["ruong_nam", Vector3(-41, 0.1, 15), -1, 0, 2],
	["cong_tay", Vector3(-46, 0.1, 2), -1, 0, 2.6],
	["go_thong", Vector3(42, 0.1, -25), 0, -1, 3.4],
	["bac_khe", Vector3(12, 0.1, -38), 1, 0, 2.2],
	["mep_bac", Vector3(-2, 0.1, -38), 0, -1, 2],
	["mep_dong", Vector3(48, 0.1, 10), 1, 0, 2.2],
	["mep_nam_dong", Vector3(46, 0.1, 25), 0, 1, 2.2],
	["goc_thac_dong", Vector3(37, 0.1, 24), -1, 1, 2.6],
	["tuong_nam_tay", Vector3(-24, 0.1, 23), 0, 1, 2],
	["tuong_nam_dong", Vector3(18, 0.1, 24), 1, 1, 2.6],
	["xuong_bac", Vector3(0, 0.1, 27), 0, 1, 4.6],
	["len_bac", Vector3(0, 0.1, 41.6), 0, -1, 4],
	["dung_bo", Vector3(-24, 0.1, 19.4), 0, -1, 2.4],
	["khuc_go", Vector3(-34.8, 0.1, 11), 0, -1, 1.6]
]


func _initialize() -> void:
	VIEC_ = TD
	super()
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	await create_timer(1.0).timeout
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q:
			q.queue_free()
