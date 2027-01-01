extends SceneTree
## Thử quái Rừng Tro: yêu mộc đứng im, tới gần thì tỉnh, đuổi, đánh; bỏ đi thì về chỗ đứng im lại; đánh chết, mọc lại; quỷ trồi lên.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_rung_tro.gd -- <thu_muc_anh>
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/moc/rung_tro/rung_tro.tscn")
	_chay()


func _doi(s: float) -> void:
	await create_timer(s).timeout


func _anh(ten: String) -> void:
	await process_frame
	root.get_texture().get_image().save_png(ra + "q_" + ten + ".png")


func _quai(loai: String) -> Array:
	return cd.get_children().filter(func(q): return "loai" in q and q.loai == loai)


func _tt(ds: Array) -> String:
	return ", ".join(ds.map(func(q): return "tt%d k%d (%.1f,%.1f,%.1f) nhà %.1f máu %.0f%s" % [q.trang_thai, q.hinh.frame, q.position.x, q.position.y, q.position.z, q.position.distance_to(q.nha), q.mau, "" if q.hinh.visible else " an"]))


func _chay() -> void:
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	current_scene.get_node("MayQuay").muc = 1
	print("lúc đầu lớn: ", _tt(_quai("yeu_moc")), "\n        con: ", _tt(_quai("yeu_moc_nho")), "\n        quỷ: ", _tt(_quai("quy")))
	var y: Node3D = _quai("yeu_moc")[0]
	nv.position = y.nha + Vector3(0, 0, 8.0)
	await _doi(0.8)
	await _anh("im")
	print("cách 8: ", _tt([y]))
	y.trung_don(500, Vector3.ZERO, false)
	print("đánh lúc giả cây: ", _tt([y]))
	nv.position = y.nha + Vector3(0.4, 0, 4.6)
	for i in 5:
		await _doi(0.28)
		await _anh("tinh_%d" % i)
	print("tỉnh: ", _tt([y]))
	for i in 5:
		await _doi(0.3)
		await _anh("danh_%d" % i)
	print("đánh: ", _tt([y]), "  máu người ", nv.mau)
	y.hat_tung(6.0)
	y.trung_don(200, Vector3(3, 0, 0), true)
	print("trúng đòn: ", _tt([y]))
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-2, 0, 2)
	await _doi(8.0)
	await _anh("ve")
	print("bỏ đi 8 giây: ", _tt([y]))
	nv.mau = nv.mau_toi_da
	nv.position = y.nha + Vector3(1.0, 0, 5.0)
	await _doi(1.8)
	var n := y.nha as Vector3
	y.trung_don(9999, Vector3(2, 0, 0), true)
	for i in 4:
		await _doi(0.3)
		await _anh("nga_%d" % i)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-27, 0, 19)
	await _doi(1.6)
	await _anh("quy")
	print("quỷ: ", _tt(_quai("quy")))
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(0, 0, 4)
	await _doi(15.0)
	print("mọc lại: ", _tt(_quai("yeu_moc")), "  đúng chỗ cũ: ", _quai("yeu_moc").any(func(q): return q.nha.distance_to(n) < 0.2), "\n quỷ: ", _tt(_quai("quy")))
	quit()
