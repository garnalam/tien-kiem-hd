extends SceneTree
## Thử quái Hoàng Sa. Phần 1: bọ cạp vùi cát, chui lên, chích, ngã. Phần 2: cướp lục xe, đuổi, chém, không vào vòng cháy, thua thì bỏ chạy, mọc lại.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_hoang_sa.gd -- <thu_muc_anh> <1|2>
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/hoa/hoang_sa/hoang_sa.tscn")
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	if OS.get_cmdline_user_args()[1] == "1":
		await _bo_cap()
	else:
		await _cuop()
	quit()


func _doi(s: float) -> void:
	await create_timer(s).timeout


func _anh(ten: String) -> void:
	await process_frame
	root.get_texture().get_image().save_png(ra + "s_" + ten + ".png")


func _quai(loai: String) -> Array:
	return cd.get_children().filter(func(q): return "loai" in q and q.loai == loai)


func _tt(ds: Array) -> String:
	return ", ".join(ds.filter(func(q): return is_instance_valid(q)).map(func(q): return "tt%d k%d (%.1f,%.2f,%.1f) nhà %.1f máu %.0f%s" % [q.trang_thai, q.hinh.frame, q.position.x, q.position.y, q.position.z, q.position.distance_to(q.nha), q.mau, "" if q.hinh.visible else " an"]))


func _bo_cap() -> void:
	print("đầu: ", _tt(_quai("bo_cap")))
	var y: Node3D = _quai("bo_cap")[0]
	var n: Vector3 = y.nha
	await _anh("cap_dau")
	nv.position = n + Vector3(-5.0, 0, 2.0)
	for k in 5:
		await _doi(0.3)
		await _anh("cap_len_%d" % k)
	print("chui lên: ", _tt([y]))
	for k in 6:
		await _doi(0.3)
		await _anh("cap_danh_%d" % k)
	print("đánh: ", _tt([y]), " máu người ", nv.mau)
	y.trung_don(200, Vector3(3, 0, 0), true)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-23, 0, 3)
	await _doi(10.0)
	print("bỏ đi 10 giây: ", _tt(_quai("bo_cap")))
	nv.position = n + Vector3(-4.0, 0, 1.0)
	await _doi(2.6)
	y.trung_don(9999, Vector3(2, 0, 0), true)
	for k in 4:
		await _doi(0.3)
		await _anh("cap_nga_%d" % k)


func _cuop() -> void:
	await _doi(2.0)
	print("đầu: ", _tt(_quai("cuop")))
	nv.position = Vector3(-39.6, 0, 26)
	for k in 5:
		await _doi(0.5)
		await _anh("cuop_luc_%d" % k)
	var y: Node3D = _quai("cuop")[2]
	nv.mau = nv.mau_toi_da
	nv.position = y.position + Vector3(4.6, 0, 0)
	for k in 6:
		await _doi(0.28)
		await _anh("cuop_danh_%d" % k)
	print("đánh: ", _tt(_quai("cuop")), " máu người ", nv.mau)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-26, 0, 2)
	for k in 5:
		await _doi(1.0)
		var sat := 99.0
		for q in _quai("cuop"):
			sat = minf(sat, Vector2((q.position.x + 23.0) / 14.0, (q.position.z - 1.0) / 10.4).length())
		print("  người trong vòng, cướp gần nhất ", "%.2f" % sat, " máu người ", nv.mau, "  ", _tt(_quai("cuop")))
		await _anh("cuop_vong_%d" % k)
	await _doi(3.0)
	print("về: ", _tt(_quai("cuop")))
	y = _quai("cuop")[1]
	nv.mau = nv.mau_toi_da
	nv.position = y.position + Vector3(2.6, 0, 1.0)
	await _doi(0.3)
	y.trung_don(9999, Vector3(-2, 0, 0), true)
	for k in 6:
		await _doi(0.45)
		print("  chạy: ", _tt([y]))
		await _anh("cuop_chay_%d" % k)
	nv.position = Vector3(-8, 0, 30)
	await _doi(17.0)
	print("mọc lại: ", _tt(_quai("cuop")))
