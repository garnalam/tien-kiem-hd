extends SceneTree
## Giữ một phím đi thẳng: giữa sân Vân Thủy Cung -> bến đông -> Đài Tuyển Người -> quay lại -> giữa sân. Đo giây và chỗ dừng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_loi_qua_map.gd -- <thư mục ảnh>
var gio := 0.0
var pha := 0
var t := 0.0
const PHA := [["ui_right", "DaiTuyenThuy", "sang Dai Tuyen"], ["ui_right", "", "di tiep vao bo"], ["ui_left", "VanThuyCung", "ve Van Thuy Cung"], ["ui_left", "", "di tiep vao san"]]


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")


func _process(d: float) -> bool:
	gio += d
	if gio < 2.0 or current_scene == null or gio > 60.0:
		return gio > 60.0
	var cc := root.get_node_or_null("ChuyenCanh")
	if cc and cc.dang:
		return false
	var nv: Node3D = current_scene.get_node_or_null("NhanVat")
	if nv == null:
		return false
	var v: Array = PHA[pha]
	if t == 0.0:
		if pha == 0:
			nv.position = Vector3(4, 0.1, 2.4)
		for k in ["ui_left", "ui_right"]:
			Input.action_release(k)
		Input.action_press(v[0])
	t += d
	if (v[1] != "" and String(current_scene.name) == v[1]) or t > (3.0 if v[1] == "" else 14.0):
		print("PHA %s: %.1f giay, %s %s" % [v[2], t, current_scene.name, nv.position.snapped(Vector3(0.1, 0.1, 0.1))])
		root.get_texture().get_image().save_png("%s/qua_%d.png" % [OS.get_cmdline_user_args()[0], pha])
		pha += 1
		t = 0.0
	return pha >= PHA.size()
