extends SceneTree
## Thử quái Đồng Cỏ Chăn Thả. Phần 1: bò hoang lấy đà, lao trúng, lao trượt, trúng đòn, ngã, bỏ về. Phần 2: sói đuổi, cắn, không qua suối, ngã; hai bò mộng húc nhau trọn một hiệp.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_dong_co.gd -- <thu_muc_anh> <1|2>
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	if OS.get_cmdline_user_args()[1] == "1":
		await _bo()
	else:
		await _soi()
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


func _bo() -> void:
	var y: Node3D = _quai("bo_hoang")[0]
	for q in _quai("bo_hoang").slice(1):
		q.queue_free()
	print("đầu: ", _tt([y]))
	nv.position = y.position + Vector3(6.0, 0, 1.0)
	var truoc := y.position
	for k in 14:
		await _doi(0.17)
		if k in [2, 5, 7, 8, 9, 11]:
			await _anh("bo_lao_%d" % k)
		print("  đứng yên: ", _tt([y]), " người %.0f" % nv.mau, " ở ", nv.position)
	print("lao được ", "%.1f" % y.position.distance_to(truoc))
	nv.mau = nv.mau_toi_da
	for lan in 2:                                    # chờ nó khóa hướng rồi bước sang bên: phải trượt
		while not (y.trang_thai == 2 and y.dong_ho > 0.85 and y.dong_ho < 1.0):
			await process_frame
			if y.position.distance_to(nv.position) > 7.5:
				nv.position = y.position + Vector3(5.5, 0, 0.5)
		var m: float = nv.mau
		nv.position += Vector3(-y.huong_lao.z, 0, y.huong_lao.x) * 3.6
		await _doi(1.3)
		print("né lần ", lan, ": mất ", m - nv.mau, " ", _tt([y]))
	y.trung_don(400, Vector3(3, 0, 0), true)
	await _doi(0.12)
	await _anh("bo_dau")
	nv.position = Vector3(20, 0.1, 0)
	await _doi(9.0)
	print("bỏ đi 9 giây: ", _tt([y]))
	nv.position = y.position + Vector3(-4, 0, 1)
	await _doi(0.5)
	y.trung_don(9999, Vector3(2, 0, 0), true)
	for k in 3:
		await _doi(0.35)
		await _anh("bo_nga_%d" % k)


func _soi() -> void:
	print("đầu: ", _tt(_quai("soi_co")))
	var y: Node3D = _quai("soi_co")[0]
	nv.position = y.position + Vector3(-4.6, 0, 0.4)
	for k in 6:
		await _doi(0.35)
		if k % 2 == 1:
			await _anh("soi_%d" % k)
	print("đánh: ", _tt(_quai("soi_co")), " người %.0f" % nv.mau)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(16, 0.1, 9)                # đứng bên kia suối
	await _doi(5.0)
	print("qua suối: ", _tt(_quai("soi_co")), " người %.0f" % nv.mau)
	y.trung_don(9999, Vector3(2, 0, 0), true)
	nv.position = Vector3(-27, 0.1, 21)
	var h: Node3D = current_scene.get_node("BoHuc")
	var cu := -1
	for k in 230:
		await _doi(0.1)
		if h.viec != cu:
			cu = h.viec
			print("  húc: giai đoạn ", cu, " giây ", k * 0.1, " x ", h.x)
			await _doi(0.7)
			await _anh("huc_%d" % cu)
