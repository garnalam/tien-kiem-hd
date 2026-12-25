extends SceneTree
## Quay phi kiếm từng khung, bước thời gian cố định để soi độ mượt.
## Godot --path . --rendering-driver vulkan --fixed-fps 30 --script tools/_quay_phi_kiem.gd -- <thư mục> <số khung> <giây bắt đầu> x,z
var khung := 0
var so := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/kim/vo_duong/vo_duong.tscn")


func _process(_d: float) -> bool:
	khung += 1
	var a := OS.get_cmdline_user_args()
	if current_scene == null or khung < 4:
		return false
	if khung == 4:
		var p := a[3].split(",")
		current_scene.get_node("NhanVat").position = Vector3(float(p[0]), 0, float(p[1]))
		for n in root.find_children("*", "CanvasLayer", true, false):
			n.visible = false
	if khung == 50:
		for n in root.find_children("PhiKiem*", "Node3D", true, false):
			n.t = float(a[2])
	if khung > 64:
		root.get_texture().get_image().save_jpg("%s/k_%03d.jpg" % [a[0], so], 0.92)
		so += 1
	return so >= int(a[1])
