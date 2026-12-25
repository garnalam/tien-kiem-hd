extends SceneTree
## Đưa nhân vật tới gần từng Ma Ảnh, ghi chỗ của chúng theo thời gian và chụp lúc chúng đứng ở điểm dừng.
## Godot --path . --rendering-driver vulkan --script tools/_xem_ma_anh.gd -- <canh.tscn> <thư mục ảnh>
var gio := 0.0
var lan := 0
func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])
	Engine.time_scale = 1.0
func _process(d: float) -> bool:
	gio += d
	if gio < 1.5: return false
	var ma := current_scene.get_children().filter(func(n): return n.name.begins_with("MaAnh"))
	if lan == 0:
		lan = 1
		for m in ma:
			if m.dung_tai.size() > 0:
				var i: int = 0 if m.name == "MaAnhThuSinh" else 4
				m.position = m.duong[i]; m._toi_diem(i)
		current_scene.get_node("NhanVat").position = Vector3(-21, 0, -8)
	elif lan == 1 and gio > 3.5:
		lan = 2
		root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[1] + "/ma_1.png")
		current_scene.get_node("NhanVat").position = Vector3(19, 0, -6.4)
	elif lan == 2 and gio > 5.5:
		lan = 3
		root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[1] + "/ma_2.png")
	elif lan >= 3 and gio > 5.5 + (lan - 2) * 5:
		lan += 1
		for m in ma: print(m.name, " ", m.position.snapped(Vector3.ONE * 0.1), " ", m.dang)
		if lan == 8:
			root.get_texture().get_image().save_png(OS.get_cmdline_user_args()[1] + "/ma_3.png")
	return lan >= 8
