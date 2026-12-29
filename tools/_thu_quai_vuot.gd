extends SceneTree
## Thử quái nhảy qua khe nứt: người đứng bên kia khe, quái phải sang được; và đánh nó giữa lúc đang nhảy thì không được kẹt trong khe.
## Godot --headless --path . --script tools/_thu_quai_vuot.gd
func _lun(q: Node3D) -> float:      # thân quái lún vào vật cản bao nhiêu (0 = chỉ chạm mép)
	for r in [0.38, 0.3, 0.2, 0.05]:
		var tv := PhysicsShapeQueryParameters3D.new()
		var h := SphereShape3D.new(); h.radius = r; tv.shape = h; tv.collision_mask = 1
		tv.transform.origin = q.position + Vector3(0, 0.9, 0)
		if root.get_world_3d().direct_space_state.intersect_shape(tv, 1).is_empty(): return 0.38 - r
	return 0.4


func _initialize() -> void:
	change_scene_to_file("res://canh/kim/chien_truong_co/chien_truong_co.tscn")
	await create_timer(1.5).timeout
	var nv: Node3D = current_scene.get_node("NhanVat")
	var ds: Array = current_scene.get_node("ChienDau").get_children().filter(func(q): return "loai" in q and q.loai == "quy")
	for q in current_scene.get_node("ChienDau").get_children():      # mỗi lượt chỉ một con vào đánh: con khác ở yên, khỏi giành lượt áp sát của nó
		if "loai" in q:
			if q in ds: q.vung = PackedFloat32Array([999, 999, 1, 1, 0])
			else: q.queue_free()
	Engine.time_scale = 2.0
	var a := OS.get_cmdline_user_args()
	var doi := int(a[0]) if a.size() else 0      # lệch kiểu đánh
	var loi := 0
	var n := 0
	for i in ds.size():
		var q = ds[i]
		q.vung = PackedFloat32Array()          # bài này chỉ thử cú nhảy: bỏ vùng để người đứng đâu nó cũng đuổi
		var g := Vector3(q.nha.x, 0, q.nha.z)
		var h := Vector3(0.45, 0, 0.9).normalized() * (1.0 if i % 2 == 0 else -1.0)      # thẳng góc với khe
		var nguoi_ := g + h * 4.5
		var bo := g - h * 3.2
		q._nhay_len(-h)                       # dựng nó dậy ở bờ bên này
		await create_timer(1.5).timeout
		if not q._trong(bo, 1) or not q._trong(nguoi_, 1): print("  %d bỏ qua: chỗ đứng vướng" % i); continue
		q.position = bo; q.nha = bo; q._doi(q.DUOI); q.ket = 0.0; n += 1
		var kieu: String = ["thuong", "thuong", "hat", "danh", "troi", "mang", "nam", "bong"][(i + doi) % 8]
		var da := false; var gan := 99.0; var nhay := 0
		for t in 240:
			await physics_frame
			nv.mau = 99999; nv.position = Vector3(nguoi_.x, nv.position.y, nguoi_.z)
			if q.trang_thai == q.VUOT and q.lo_nhay: nhay += 1
			if q.trang_thai == q.VUOT and q.lo_nhay and q.dong_ho > q.VUOT_LAY + q.vuot_lau * 0.5 and not da:
				da = true
				match kieu:
					"hat": q.hat_tung(6.0)
					"danh": q.trung_don(3.0, Vector3(4, 0, 0))
					"troi": q.troi_chan(0.5)
					"mang": q.mang_di(q.position, 1.0); q.mang = 0.3
					"nam": q.dang("guc", 0.0, 0.5)
					"bong": q.nhot_nuoc(0.4, 1.5)
			gan = minf(gan, Vector2(q.position.x - nguoi_.x, q.position.z - nguoi_.z).length())
			if gan < q.so.tam: break
		await create_timer(0.8).timeout
		var tot: bool = gan < q.so.tam + 0.3 and _lun(q) < 0.1 and not q.lo_nhay and q.collision_mask == 5 and nhay > 0
		if not tot: loi += 1
		print("  %d %-6s nhảy %d nhịp, gần nhất %.1f, lún %.2f, tt %d %s" % [i, kieu, nhay, gan, _lun(q), q.trang_thai, "" if tot else "<<< LỖI"])
		q.trung_don(9999.0, Vector3.ZERO, true)
	print("thử %d con, SỐ LỖI %d" % [n, loi])
	quit()
