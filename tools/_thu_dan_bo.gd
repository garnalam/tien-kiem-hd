extends SceneTree
## Theo dõi đàn bò Đồng Cỏ Chăn Thả: có con nào đi lùi, xuống lòng suối, ra ngoài đồng không.
## Godot --headless --path . --script tools/_thu_dan_bo.gd
func _initialize() -> void:
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	await create_timer(1.0).timeout
	var db: Node = null
	for c in current_scene.get_children():
		if "dan" in c and "dung_yen" in c:
			db = c
	Engine.time_scale = 3.0
	var cu := {}
	var lui := 0
	var buoc := 0
	var di := {}
	var suoi := 0
	for k in 2700:
		await physics_frame
		for i in db.dan.size():
			var t: Node3D = db.dan[i].t
			if cu.has(i):
				var dx: float = t.position.x - cu[i].x
				var v: Vector3 = t.position - cu[i]
				v.y = 0
				if v.length() > 0.001:
					buoc += 1
					di[i] = di.get(i, 0.0) + v.length()
					if absf(dx) > absf(v.z) * 0.5 and (dx > 0.0) != t.phai:
						lui += 1
					if MatCao.cao_tai(t.position.x, t.position.z) < -0.2:
						suoi += 1
			cu[i] = t.position
	print("BO ", db.dan.size(), " con, ", buoc, " bước, lùi ", lui, ", xuống suối ", suoi, ", quãng đường ", di)
	quit()
