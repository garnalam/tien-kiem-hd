extends SceneTree
## Đi thật từ Đài Tuyển Người (Kim) qua cổng đông sang Chợ Tuyết, đi tiếp vào trong, rồi quay lại.
var gio := 0.0
var b := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn")


func _in(t: String) -> void:
	print("DI ", t, ": ", current_scene.name, " ", current_scene.get_node("NhanVat").global_position.snappedf(0.01))
	gio = 0.0
	b += 1


func _process(delta: float) -> bool:
	gio += delta
	if current_scene == null or not current_scene.has_node("NhanVat"):
		return false
	if b == 0 and gio > 2.0:
		current_scene.get_node("NhanVat").global_position = Vector3(18.4, 0, 5.3)
		_in("dat o cong dong")
		Input.action_press("ui_right")
	elif b == 1 and current_scene.name == "ChoTuyet":
		Input.action_release("ui_right")
		if gio > 3.0:
			_in("vua sang")
			Input.action_press("ui_right")
	elif b == 2 and gio > 1.0:
		Input.action_release("ui_right")
		_in("di tiep vao trong")
		Input.action_press("ui_left")
	elif b == 3 and current_scene.name != "ChoTuyet" and gio > 3.0:
		_in("quay lai")
		return true
	return gio > 12.0
