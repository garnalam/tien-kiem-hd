extends SceneTree
## Thử quái Đầm Độc. 1: Thiềm Yêu lè lưỡi, trúng đòn, ngã; Thiềm Vương chồm đè. 2: rắn nước mổ, không qua cầu, ngã.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_dam_doc.gd -- <thu_muc_anh> <1|2>
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/hac_vuc/dam_doc/dam_doc.tscn")
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	if OS.get_cmdline_user_args()[1] == "1":
		await _thiem()
	else:
		await _ran()
	quit()


func _doi(s: float) -> void:
	await create_timer(s).timeout


func _anh(ten: String) -> void:
	await process_frame
	root.get_texture().get_image().save_png(ra + "q_" + ten + ".png")


func _quai(loai: String) -> Array:
	return cd.get_children().filter(func(q): return "loai" in q and q.loai == loai)


func _tt(ds: Array) -> String:
	return ", ".join(ds.filter(func(q): return is_instance_valid(q)).map(func(q): return "tt%d k%d (%.1f,%.2f,%.1f) nhà %.1f máu %.0f" % [q.trang_thai, q.hinh.frame, q.position.x, q.position.y, q.position.z, q.position.distance_to(q.nha), q.mau]))


func _mot(loai: String, ten: String, lech: Vector3, n: int) -> Node3D:
	var y: Node3D = _quai(loai)[0]
	for q in cd.get_children().filter(func(q): return "loai" in q and q != y):
		q.queue_free()
	print(loai, " đầu: ", _tt([y]))
	nv.mau = nv.mau_toi_da
	nv.position = y.position + lech
	for k in n:
		await _doi(0.2)
		if k % 2 == 1:
			await _anh("%s_%d" % [ten, k])
		print("  ", _tt([y]), " người %.0f" % nv.mau)
	y.trung_don(200, Vector3(2, 0, 0), true)
	await _doi(0.12)
	await _anh(ten + "_dau")
	return y


func _nga(y: Node3D, ten: String) -> void:
	y.trung_don(9999, Vector3(2, 0, 0), true)
	for k in 3:
		await _doi(0.35)
		await _anh("%s_nga_%d" % [ten, k])


func _thiem() -> void:
	var v: Node3D = _quai("thiem_vuong")[0]
	var vt := v.position
	var y := await _mot("thiem_yeu", "thiem", Vector3(3.4, 0, 0.3), 12)
	await _nga(y, "thiem")
	change_scene_to_file("res://canh/hac_vuc/dam_doc/dam_doc.tscn")
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	y = await _mot("thiem_vuong", "vuong", Vector3(-4.4, 0, 0.4), 16)
	await _nga(y, "vuong")
	print("vương ở ", vt)


func _ran() -> void:
	print("tất cả: ", cd.get_children().filter(func(q): return "loai" in q).map(func(q): return "%s (%.1f,%.1f)" % [q.loai, q.position.x, q.position.z]))
	var y := await _mot("ran_nuoc", "ran", Vector3(3.6, 0, 0.3), 10)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-17, 0.3, -0.6)             # đứng giữa cầu tây
	await _doi(5.0)
	print("người giữa cầu: ", _tt([y]), " người %.0f" % nv.mau)
	nv.position = Vector3(0, 0.1, 1)                  # sang bãi giữa
	await _doi(6.0)
	print("người ở bãi giữa: ", _tt([y]), " người %.0f" % nv.mau)
	nv.position = y.position + Vector3(3, 0, 0)
	await _doi(0.4)
	await _nga(y, "ran")
