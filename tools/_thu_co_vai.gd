extends SceneTree
## Chụp liên tiếp một lá vải trên cọc để xem nó bay. Godot --path . --rendering-driver vulkan --script tools/_thu_co_vai.gd -- <thu_muc_anh> <x,z nhân vật> [canh]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	change_scene_to_file(a[2] if a.size() > 2 else "res://canh/hoa/hoang_sa/hoang_sa.tscn")
	await create_timer(1.0).timeout
	var p := a[1].split_floats(",")
	current_scene.get_node("NhanVat").position = Vector3(p[0], 0, p[1])
	await create_timer(1.6).timeout
	for i in 32:
		root.get_texture().get_image().save_png("%s/co_%02d.png" % [a[0], i])
		await create_timer(0.07 if i < 16 else 0.45).timeout
	quit()
