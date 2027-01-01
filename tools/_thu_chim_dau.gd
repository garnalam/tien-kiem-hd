extends SceneTree
## Chim ưng Tuyết Lĩnh: trúng đòn, bị hất, trói, cuốn, đè nằm lúc đang đậu (cả con trên tổ, trên đá) thì sau đó phải về đúng chỗ đậu lại; bị hạ thì mọc lại là đang đậu; người vào vùng thì con nào cũng cất cánh.
## Godot --headless --path . --script tools/_thu_chim_dau.gd
var loi := 0
var cd: Node3D

func _chim() -> Array: return cd.get_children().filter(func(q): return "loai" in q and q.loai == "chim_ung" and not q.is_queued_for_deletion() and q.con_song())
func _yen(q: Node3D) -> bool: return q.trang_thai == q.DAO and q.dau_t >= q.DAP_LAU and q.position.distance_to(q.nha) < 0.5 and absf(q.do_bay - q.dau_o) < 0.05 and q.cao == 0.0
func _kiem(t: String, ok: bool) -> void:
	if not ok: loi += 1
	print("%s %s" % ["ĐẠT " if ok else "<<< SAI", t])

func _initialize() -> void:
	change_scene_to_file("res://canh/kim/tuyet_linh/tuyet_linh.tscn")
	await create_timer(1.5).timeout
	cd = current_scene.get_node("ChienDau"); var nv: Node3D = current_scene.get_node("NhanVat"); nv.mau = 99999
	Engine.time_scale = 4.0; Engine.physics_ticks_per_second = 240
	var ds := _chim()
	_kiem("vào map: %d con, đậu yên %d, trên cao %d" % [ds.size(), ds.filter(_yen).size(), ds.filter(func(q): return q.dau_o > 0.0).size()], ds.size() == 15 and ds.filter(_yen).size() == 15 and ds.filter(func(q): return q.dau_o > 0.0).size() == 4)
	var kieu := {"đánh": func(q): q.trung_don(3.0, Vector3(4, 0, 0)), "đánh nặng": func(q): q.trung_don(3.0, Vector3(8, 0, 0), true), "hất": func(q): q.hat_tung(6.0), "trói": func(q): q.troi_chan(1.0), "cuốn": func(q): q.mang_di(q.position + Vector3(1, 0, 0), 1.0); q.mang = 0.5, "đè nằm": func(q): q.dang("guc", 0.0, 0.8), "nhốt": func(q): q.nhot_nuoc(0.6, 1.5)}
	for t in kieu:
		for q in ds: kieu[t].call(q)
		await create_timer(0.3).timeout
		var ngo := ds.filter(_yen).size()
		await create_timer(9.0).timeout
		_kiem("%s lúc đang đậu: rời chỗ %d, đậu lại đúng chỗ %d/15 %s" % [t, 15 - ngo, ds.filter(_yen).size(), ds.filter(func(q): return not _yen(q)).map(func(q): return [q.trang_thai, q.position.snapped(Vector3.ONE * .1), q.nha.snapped(Vector3.ONE * .1), q.do_bay])], ds.filter(_yen).size() == 15)
	for p in [Vector2(-29, -25), Vector2(21, -21)]:      # đứng ngoài vùng thì không hạ được, nên phải vào từng vùng
		nv.position = Vector3(p.x, MatCao.cao_tai(p.x, p.y) + 0.1, p.y); await physics_frame; await physics_frame
		for q in ds.filter(func(q): return q._nguoi_trong_vung()): q.trung_don(9999.0, Vector3.ZERO, true)
	nv.position = Vector3(0, 0.1, 34)
	await create_timer(3.0).timeout
	_kiem("hạ hết: còn %d" % _chim().size(), _chim().is_empty())
	await create_timer(16.0).timeout
	ds = _chim()
	_kiem("mọc lại: %d con, đậu yên %d" % [ds.size(), ds.filter(_yen).size()], ds.size() == 15 and ds.filter(_yen).size() == 15)
	for p in [Vector2(-29, -25), Vector2(21, -21)]:
		nv.position = Vector3(p.x, MatCao.cao_tai(p.x, p.y) + 0.1, p.y)
		var bon := ds.filter(func(q): return q._nguoi_trong_vung()); var gio := {}
		for i in 60 * 5:
			await physics_frame
			for q in bon:
				if q.trang_thai != q.DAO and not gio.has(q): gio[q] = i / 60.0
		_kiem("người vào vùng %s: cất cánh %d/%d, từ giây %.1f tới %.1f" % [p, gio.size(), bon.size(), gio.values().min() if gio else 0.0, gio.values().max() if gio else 0.0], bon.size() > 0 and gio.size() == bon.size())
	print("CHIM ĐẬU: SỐ LỖI %d" % loi); quit()
