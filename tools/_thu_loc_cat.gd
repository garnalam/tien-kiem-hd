extends SceneTree
## Chụp lốc cát lúc nổi lên, đang xoáy, lúc tan. Godot --path . --rendering-driver vulkan --script tools/_thu_loc_cat.gd -- <thu_muc_anh> [mức góc nhìn 0-2]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	change_scene_to_file("res://canh/hoa/hoang_sa/hoang_sa.tscn")
	await create_timer(1.0).timeout
	var l := current_scene.get_node("LocCat")
	current_scene.get_node("MayQuay").muc = int(a[1]) if a.size() > 1 else 1
	current_scene.get_node("NhanVat").position = Vector3(-14, 0, 26.5)
	l.ke = 3
	l.t = 0.0
	var so := 0
	for cho: float in [1.2, 2.4, 4.0, 4.12, 4.24, 4.36, 6.0, 8.0, 10.0, 12.0, 14.2, 15.2]:
		while l.t < cho:
			await process_frame
		current_scene.get_node("NhanVat").position = l.position + Vector3(-4.2, 0, 2.2)
		root.get_texture().get_image().save_png("%s/loc_%02d.png" % [a[0], so])
		so += 1
	# đo: cùng chỗ đứng, có lốc rồi không có lốc
	RenderingServer.viewport_set_measure_render_time(root.get_viewport_rid(), true)
	for co: bool in [true, false, true, false]:
		var g := 0.0
		for i in 90:
			l.t = 7.0 if co else -9.0
			l.visible = co
			await process_frame
			if i >= 30:
				g += RenderingServer.viewport_get_measured_render_time_gpu(root.get_viewport_rid())
		print("GPU ", "co loc   " if co else "khong loc", " %.1f ms" % (g / 60.0))
	quit()
