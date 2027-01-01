extends SceneTree
## Thử quái Bãi San Hô: kỳ nhông nấp dưới nước, trồi lên, đánh, người bỏ đi thì lặn xuống lại; cua đá giả đá, tỉnh, đánh, ngã, mọc lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_san_ho.gd -- <thu_muc_anh>
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/thuy/bai_san_ho/bai_san_ho.tscn")
	_chay()


func _doi(s: float) -> void:
	await create_timer(s).timeout


func _anh(ten: String) -> void:
	await process_frame
	root.get_texture().get_image().save_png(ra + "s_" + ten + ".png")


func _quai(loai: String) -> Array:
	return cd.get_children().filter(func(q): return "loai" in q and q.loai == loai)


func _tt(ds: Array) -> String:
	return ", ".join(ds.map(func(q): return "tt%d k%d (%.1f,%.2f,%.1f) nhà %.1f máu %.0f%s" % [q.trang_thai, q.hinh.frame, q.position.x, q.position.y, q.position.z, q.position.distance_to(q.nha), q.mau, "" if q.hinh.visible else " an"]))


func _thu(loai: String, i: int, lech: Vector3) -> void:
	var y: Node3D = _quai(loai)[i]
	var n: Vector3 = y.nha
	y.trung_don(500, Vector3.ZERO, false)
	print(loai, " đánh lúc nấp: ", _tt([y]))
	nv.mau = nv.mau_toi_da
	nv.position = n + lech
	for k in 5:
		await _doi(0.3)
		await _anh("%s_len_%d" % [loai, k])
	print("  tỉnh: ", _tt([y]))
	for k in 5:
		await _doi(0.3)
		await _anh("%s_danh_%d" % [loai, k])
	print("  đánh: ", _tt([y]), "  máu người ", nv.mau)
	y.trung_don(200, Vector3(3, 0, 0), true)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(3, 0, 26)
	await _doi(9.0)
	print("  bỏ đi 9 giây: ", _tt([y]))
	nv.mau = nv.mau_toi_da
	nv.position = n + lech
	await _doi(2.4)
	y.trung_don(9999, Vector3(2, 0, 0), true)
	for k in 4:
		await _doi(0.3)
		await _anh("%s_nga_%d" % [loai, k])
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(3, 0, 26)


func _chay() -> void:
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	current_scene.get_node("MayQuay").muc = 1
	print("lúc đầu: ", _tt(_quai("nhong_den")), "\n  cua: ", _tt(_quai("cua_da")))
	await _thu("nhong_den", 2, Vector3(1.2, 0, -5.4))
	await _thu("cua_da", 0, Vector3(1.0, 0, 4.8))
	await _doi(16.6)
	print("mọc lại: ", _tt(_quai("nhong_den")), "\n  cua: ", _tt(_quai("cua_da")))
	quit()
