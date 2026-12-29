extends SceneTree
## Hai con quái về chỗ ngược hướng, đụng đầu nhau giữa đường: phải lách qua nhau mà về, không đứng đẩy nhau.
## Godot --headless --path . --script tools/_thu_ve_cho.gd
func _initialize() -> void:
	seed(5); change_scene_to_file("res://canh/kim/bang_ho/bang_ho.tscn"); await create_timer(1.2).timeout
	var cd = current_scene.get_node("ChienDau"); Engine.time_scale = 4.0; Engine.physics_ticks_per_second = 240
	var soi: Array = cd.get_children().filter(func(q): return "loai" in q and q.loai == "soi" and Vector2(q.nha.x - 9, q.nha.z - 25).length() < 9)
	var a = soi[0]; var b = soi[1]; var loi := 0
	for q in soi.slice(2): q.queue_free()
	for k in 24:      # nhiều góc gặp nhau, có chỗ đúng như lúc bị kẹt thật (8.2, 23.7) và (8.0, 24.5)
		var g := k * TAU / 24.0; var h := Vector3(cos(g), 0, sin(g)); var ngang: Vector3 = Vector3(-h.z, 0, h.x) * float([0.0, 0.08, -0.15][k % 3])
		var tam := Vector3(8.1, MatCao.cao_tai(8.1, 24.1), 24.1)
		for u in [[a, 1.0], [b, -1.0]]:
			var q = u[0]; q.position = tam + h * 1.0 * u[1] + ngang * u[1]; q.nha = tam - h * 2.6 * u[1]; q.dich = q.nha; q.dang_ve = true; q.van = Vector3.ZERO; q.day = Vector3.ZERO; q.ket = 0.0; q._doi(q.DAO)
		await create_timer(4.0).timeout
		var xa: float = maxf(a.position.distance_to(a.nha) if a.dang_ve else 0.0, b.position.distance_to(b.nha) if b.dang_ve else 0.0)
		if xa > 0.6: loi += 1; print("  góc %d: còn cách chỗ %.1f <<< KẸT" % [roundi(rad_to_deg(g)), xa])
	for k in 6:      # con kia đứng chiếm đúng chỗ của nó: đứng cạnh cũng tính là về tới, hồi đầy máu
		var h := Vector3.FORWARD.rotated(Vector3.UP, k * TAU / 6.0); var cho := Vector3(8.1, MatCao.cao_tai(8.1, 24.1), 24.1)
		b.position = cho; b.nha = cho; b.dich = cho; b.dang_ve = false; b._doi(b.DAO); b.set_physics_process(false)
		a.position = cho + h * 3.0; a.nha = cho; a.dich = cho; a.dang_ve = true; a.mau = 1.0; a.van = Vector3.ZERO; a._doi(a.DAO)
		await create_timer(4.0).timeout
		if a.mau < a.so.mau: loi += 1; print("  chỗ bị chiếm, hướng %d: chưa hồi máu <<< KẸT" % (k * 60))
	print("VỀ CHỖ: 30 lượt, SỐ LỖI %d" % loi); quit()
