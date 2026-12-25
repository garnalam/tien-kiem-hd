extends SceneTree
## Đi qua cổng Đồng Cỏ Chăn Thả -> Cao Nguyên Gió -> Đồng Cỏ Chăn Thả bằng phím thật, in vị trí tới nơi.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cong_dong_co.gd -- <thu_muc_anh>
func _initialize() -> void:
	var ra := OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	await create_timer(2.0).timeout
	for b in [["Dong", 1], ["Tay", -1]]:
		var c: Node3D = current_scene.get_node("Cong/" + b[0])
		var nv: Node3D = current_scene.get_node("NhanVat")
		nv.position = Vector3(c.position.x - b[1] * 5.0, 0, c.position.z)
		var p := "ui_right" if b[1] > 0 else "ui_left"
		if InputMap.has_action("di_xuong"):
			p = "di_phai" if b[1] > 0 else "di_trai"
		var cu := current_scene.name
		Input.action_press(p)
		for i in 80:
			await create_timer(0.1).timeout
			if current_scene and current_scene.name != cu:
				break
		Input.action_release(p)
		await create_timer(2.6).timeout
		nv = current_scene.get_node("NhanVat")
		print(cu, " qua cổng ", b[0], " -> ", current_scene.name, " ở ", nv.position)
		root.get_texture().get_image().save_png(ra + "cong_%s.png" % b[0])
	quit()
