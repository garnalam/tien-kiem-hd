extends SceneTree
## Hoàng Thổ Cung: đứng trước giá khánh, bấm E thật rồi chụp mấy nhịp phiến đá đung đưa và vòng sóng tỏa ra.
## Godot --path . --rendering-driver vulkan --script tools/_chup_khanh.gd -- <thư mục ảnh>
var gio := 0.0
var buoc := 0
var moc := [2.6, 2.75, 2.95, 3.2, 3.5, 4.1]
var ra := ""

func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/tho/hoang_tho_cung/hoang_tho_cung.tscn")

func _phim(xuong: bool) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = KEY_E
	e.keycode = KEY_E
	e.pressed = xuong
	Input.parse_input_event(e)

func _process(delta: float) -> bool:
	gio += delta
	if gio > 1.0 and buoc == 0:
		current_scene.get_node("NhanVat").position = Vector3(19.4, 0, -12.6)
		buoc = 1
	elif gio > 2.5 and buoc == 1:
		_phim(true)
		buoc = 2
	elif buoc >= 2 and buoc - 2 < moc.size() and gio > moc[buoc - 2]:
		root.get_texture().get_image().save_png(ra + "k%d.png" % (buoc - 2))
		if buoc == 2:
			_phim(false)
			var k := current_scene.get_node("KhanhDa")
			print("tuoi ", k.tuoi, " mo hop thoai: ", root.find_children("*", "Control", true, false).filter(func(n): return n.has_method("dang_mo") and n.dang_mo()).size())
		buoc += 1
	return buoc - 2 >= moc.size()
