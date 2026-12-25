extends SceneTree
## Xem đò chạy Phố Kênh qua xà soát: chụp liên tiếp từ lúc đò tới tới lúc qua hẳn, rồi bấm E nói chuyện với cô lái ở chuyến sau, đò phải dừng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_do_chay.gd -- <thư mục ảnh>
var gio := 0.0
var cho := 0.0
var so := 0
var noi := 0.0
var s0 := 0.0


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/pho_kenh/pho_kenh.tscn")


func _process(d: float) -> bool:
	gio += d
	if gio < 2.0:
		return false
	var c := current_scene
	var dc: Node3D = c.get_node("DoChay")
	var nv: Node3D = c.get_node("NhanVat")
	if so == 0:
		nv.position = Vector3(4.2, 0.1, -1.0)
		dc.s = dc.dung_o - 4.0
	cho -= d
	if cho <= 0.0 and so < 16:
		cho = 1.0
		root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[0] + "/do_%02d.png" % so)
		print("DO s=%.1f v=%.2f mo=%.2f soat=%s" % [dc.s, dc.v, dc.mo, dc.da_soat])
		so += 1
	if so == 16:
		noi += d
		if s0 == 0.0:
			dc.s = dc.dung_o - 1.0
			dc.da_soat = false
			dc.da_dung = 0.0
			nv.position = Vector3(3.4, 0.1, -3.2)
			s0 = 1.0
		if noi > 2.0 and s0 == 1.0:
			var k := InputEventKey.new()
			k.physical_keycode = KEY_E
			k.keycode = KEY_E
			k.pressed = true
			Input.parse_input_event(k)
			s0 = 2.0
		if noi > 3.0 and s0 == 2.0:
			s0 = dc.s + 1000.0
		if noi > 12.0:
			root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[0] + "/do_99.png")
			print("NOI voi co lai: ", dc.nut_nguoi.dang_noi, " do da di them ", snappedf(dc.s + 1000.0 - s0, 0.01))
			return true
	return false
