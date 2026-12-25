extends SceneTree
## Chụp quạ ở Trại Lưu Đày: đứng xa cho quạ mổ, lại gần cho bay lên chỗ đậu, và lúc cả đàn bay ngang.
## Godot --path . --rendering-driver vulkan --script tools/_thu_qua.gd -- <thu_muc>
const CHO := [[Vector3(3.0, 0, -23), 0.6, "bon_a"], [Vector3(8, 0, -7.6), 0.9, "bon_b"], [Vector3(3, 0, -23.4), 2.6, "bon_dau"], [Vector3(0, 0, 6), 3.4, "ngang_1"], [Vector3(0, 0, 6), 0.7, "ngang_2"], [Vector3(0, 0, 6), 0.7, "ngang_3"]]
var gio := 0.0
var i := -1


func _initialize() -> void:
	change_scene_to_file("res://canh/hac_vuc/trai_luu_day/trai_luu_day.tscn")


func _process(delta: float) -> bool:
	gio += delta
	if i < 0:
		if gio < 3.0:
			return false
		i = 0
		_dat()
	if gio >= CHO[i][1]:
		root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[0] + "/" + CHO[i][2] + ".png")
		i += 1
		if i >= CHO.size():
			return true
		_dat()
	return false


func _dat() -> void:
	gio = 0.0
	var nv: Node3D = current_scene.get_node("NhanVat")
	if nv.global_position.distance_to(CHO[i][0]) > 0.5:
		nv.global_position = CHO[i][0]
	if CHO[i][2] == "ngang_1":
		var q: Node = current_scene.get_node("QuaBayNgang")
		q.bay = false
		q.cho = 0.0
