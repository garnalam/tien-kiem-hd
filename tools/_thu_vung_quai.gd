extends SceneTree
## Thử vùng quái của một map (số liệu tools/vung_quai.py):
##   duong  đi dọc mọi lối đi: không con nào được đuổi, không mất máu.
##   danh   từng con: người đứng trong vùng gần nó thì phải bị đánh trúng.
##   roi    từng vùng: vào thì quái lao ra; ra thì cả bọn không bước khỏi vùng, thôi đánh, về chỗ, hồi máu; đứng ngoài bắn không hạ được; vào trong thì hạ được và mọc lại.
##   vay    đứng yên giữa từng vùng: cả đàn phải tản ra vây quanh, không dồn cục, chỉ vài con ra đòn cùng lúc, con nào cũng có lượt.
## py -X utf8 tools/vung_quai.py json <tệp>   rồi   Godot --headless --path . --script tools/_thu_vung_quai.gd -- <tệp> <map, vd kim/bang_ho/bang_ho> duong|danh|roi|vay [phần thứ mấy] [chia mấy phần]
var nv: CharacterBody3D
var cd: Node3D
var loi := 0
var cho := Vector2.ZERO
var giu := false

func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var d: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(a[0]))[a[1]]
	var thu := int(a[3]) if a.size() > 3 else 0
	var chia := int(a[4]) if a.size() > 4 else 1
	change_scene_to_file("res://canh/%s.tscn" % a[1])
	await create_timer(1.2).timeout
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	for g in current_scene.get_node("Cong").get_children(): g.set_physics_process(false); g.set_deferred("monitoring", false)
	Engine.time_scale = 4.0
	Engine.physics_ticks_per_second = 240
	physics_frame.connect(func() -> void:
		if giu:
			nv.position = Vector3(cho.x, MatCao.cao_tai(cho.x, cho.y) + 0.05, cho.y)
			nv.velocity = Vector3.ZERO)
	giu = true
	var qs: Array = _quai()
	var goi: int = cd.cho_goi.size()      # trùm phải hạ đủ bọn canh mới ra (loài có `doi`)
	if qs.size() + goi != int(d.so): _sai("có %d con và %d trùm chờ gọi, phải là %d" % [qs.size(), goi, int(d.so)])
	for q in qs:
		if q._do_vung(q.nha) > 1.0: _sai("%s ở %s đứng ngoài vùng (%.2f)" % [q.loai, _t(q.nha), q._do_vung(q.nha)])
	await call("_" + a[2], d, thu, chia)
	print("%s %s %d: SỐ LỖI %d" % [a[1].get_file(), a[2], thu, loi])
	quit()

func _quai() -> Array:
	return cd.get_children().filter(func(q: Node) -> bool: return "loai" in q and not q.is_queued_for_deletion())

func _t(p: Vector3) -> Vector2:
	return Vector2(snappedf(p.x, 0.1), snappedf(p.z, 0.1))

func _sai(s: String) -> void:
	loi += 1
	print("  <<< SAI ", s)

func _giay(g: float) -> void:
	for i in int(g * 60.0): await physics_frame

func _dang_danh(q: Node) -> bool:
	return q.trang_thai == 1 or q.trang_thai == 2

func _trong(p: Vector2) -> bool:
	var tv := PhysicsShapeQueryParameters3D.new()
	var h := SphereShape3D.new()
	h.radius = 0.45
	tv.shape = h
	tv.collision_mask = 1
	tv.exclude = [nv.get_rid()]
	tv.transform.origin = Vector3(p.x, MatCao.cao_tai(p.x, p.y) + 0.9, p.y)
	return cd.get_world_3d().direct_space_state.intersect_shape(tv, 1).is_empty()

## Chỗ người đi tới được (lưới 1 bước loang từ đầu lối đi).
var dat := {}
func _loang(d: Dictionary) -> void:
	var bd := Vector2i(roundi(d.duong[0][0][0]), roundi(d.duong[0][0][1]))
	for r in 3:
		for x in range(-r, r + 1):
			for z in range(-r, r + 1):
				if dat.is_empty() and _trong(Vector2(bd.x + x, bd.y + z)): dat[Vector2i(bd.x + x, bd.y + z)] = true
	var hang: Array = dat.keys()
	while not hang.is_empty():
		var o: Vector2i = hang.pop_back()
		for h: Vector2i in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var m := o + h
			if dat.has(m) or absi(m.x) > 56 or m.y < nv.gioi_han_min.y or m.y > nv.gioi_han_max.y or m.x < nv.gioi_han_min.x or m.x > nv.gioi_han_max.x: continue
			if _trong(Vector2(o) + Vector2(h) * 0.5) and _trong(Vector2(m)):
				dat[m] = true
				hang.append(m)
		if hang.is_empty():      # đảo nối bằng cầu hẹp: lưới 1 mét bước hụt cầu thì dò tiếp từ giữa vùng (lối qua cầu thử bằng bài riêng của map)
			for v: Array in d.vung:
				if not dat.keys().any(func(o: Vector2i) -> bool: return (Vector2(o.x - v[0], o.y - v[1]).rotated(-deg_to_rad(v[4])) / Vector2(v[2], v[3])).length() < 0.9):
					for q in _quai():
						var g := Vector2i(roundi(q.nha.x), roundi(q.nha.z))
						if hang.is_empty() and Vector2(q.vung[0] - v[0], q.vung[1] - v[1]).length() < 0.1 and _trong(Vector2(g)):
							print("  dò riêng vùng ở ", Vector2(v[0], v[1])); dat[g] = true; hang.append(g)

func _duong(d: Dictionary, _thu_: int, _chia: int) -> void:
	for l: Array in d.duong:
		cho = Vector2(l[0][0], l[0][1])
		await _giay(0.5)
		nv.mau = 99999.0
		for i in range(1, l.size()):
			var toi := Vector2(l[i][0], l[i][1])
			while cho.distance_to(toi) > 0.01:
				cho = cho.move_toward(toi, 5.0 / 60.0)
				await physics_frame
				for q in _quai():
					if _dang_danh(q) or q.trang_thai == 8 or q.trang_thai == 9:
						_sai("%s ở %s để ý khi người đi tới %s" % [q.loai, _t(q.nha), cho.snapped(Vector2(.1, .1))])
						q.queue_free()
		if nv.mau < 99999.0: _sai("mất máu trên lối đi")

func _danh(d: Dictionary, thu: int, chia: int) -> void:
	_loang(d)
	var qs := _quai()
	for q in qs: q.process_mode = Node.PROCESS_MODE_DISABLED
	var trung := 0
	var so := 0
	for i in qs.size():
		if i % chia != thu: continue
		var q: Node3D = qs[i]
		if q.so.has("hien"): continue
		so += 1
		var n := Vector2(q.nha.x, q.nha.z)
		var ung: Array = dat.keys().filter(func(o: Vector2i) -> bool: return q._do_vung(Vector3(o.x, 0, o.y)) < 0.94 and Vector2(o).distance_to(n) > 1.5 and Vector2(o).distance_to(n) < 7.4)
		ung.sort_custom(func(x: Vector2i, y: Vector2i) -> bool: return absf(Vector2(x).distance_to(n) - 3.5) < absf(Vector2(y).distance_to(n) - 3.5))
		if ung.is_empty():
			_sai("%s ở %s: không có chỗ nào trong vùng để tới gần nó" % [q.loai, n])
			continue
		var ok := false
		for k in [0, ung.size() / 3]:
			cho = Vector2(ung[k])
			nv.mau = 99999.0
			q.process_mode = Node.PROCESS_MODE_INHERIT
			for t in 60 * 13:
				await physics_frame
				if nv.mau < 99999.0: ok = true; break
			if ok: break
		if ok: trung += 1
		else: _sai("%s ở %s không đánh trúng được người ở %s (đang ở %s, trạng thái %d)" % [q.loai, n, cho, _t(q.position), q.trang_thai])
		q.queue_free()
		await physics_frame
	print("  đánh trúng %d/%d" % [trung, so])

func _roi(d: Dictionary, thu: int, chia: int) -> void:
	_loang(d)
	for vi in d.vung.size():
		if vi % chia != thu: continue
		var v: Array = d.vung[vi]
		var tam := Vector2(v[0], v[1])
		var bon := _quai().filter(func(q: Node) -> bool: return Vector2(q.vung[0], q.vung[1]).distance_to(tam) < 0.1)
		if bon.is_empty():
			if cd.cho_goi.is_empty(): _sai("vùng %d không có con nào" % vi)
			continue
		var hien: bool = bon[0].so.has("hien")
		var trong_: Array = dat.keys().filter(func(o: Vector2i) -> bool: return bon[0]._do_vung(Vector3(o.x, 0, o.y)) < 0.9)
		var ngoai: Array = dat.keys().filter(func(o: Vector2i) -> bool: var x: float = bon[0]._do_vung(Vector3(o.x, 0, o.y)); return x > 1.0 + 2.0 / minf(v[2], v[3]) and _ngoai_het(d, Vector2(o)))
		if trong_.is_empty() or ngoai.is_empty(): _sai("vùng %d: không vào được" % vi); continue
		trong_.sort_custom(func(x: Vector2i, y: Vector2i) -> bool: return Vector2(x).distance_to(tam) < Vector2(y).distance_to(tam))
		cho = Vector2(trong_[0])
		ngoai.sort_custom(func(x: Vector2i, y: Vector2i) -> bool: return Vector2(x).distance_to(cho) < Vector2(y).distance_to(cho))
		nv.mau = 99999.0
		var ra := {}
		for t in 60 * 6:
			await physics_frame
			for q in bon:
				if _dang_danh(q): ra[q] = true
		if ra.size() * 3 < bon.size() * (0 if hien else 1): _sai("vùng %d: chỉ %d/%d con lao ra" % [vi, ra.size(), bon.size()])
		if hien and not ra.is_empty(): _sai("hươu tự đánh người")
		var dau_: float = nv.mau
		cho = Vector2(ngoai[0])
		await _giay(1.4)                                  # gai đang bay thì cho bay nốt
		nv.mau = 99999.0
		var xa := 0.0
		for t in 60 * 13:
			await physics_frame
			for q in bon: xa = maxf(xa, q._do_vung(q.position) if q.con_song() else 0.0)
		if nv.mau < 99999.0: _sai("vùng %d: ra ngoài rồi vẫn bị đánh ở %s" % [vi, cho])
		if xa > 1.03: _sai("vùng %d: có con bước ra ngoài (%.2f)" % [vi, xa])
		for q in bon:
			if q.position.distance_to(q.nha) > 3.6 or _dang_danh(q): _sai("vùng %d: %s chưa về chỗ, ở %s, chỗ cũ %s, trạng thái %d" % [vi, q.loai, _t(q.position), _t(q.nha), q.trang_thai])
		if hien: continue
		var con: Array = bon.filter(func(q: Node) -> bool: return q.con_song())      # con nào không nấp thì bắn thử từ ngoài
		if not con.is_empty():
			var q: Node3D = con[0]
			q.trung_don(9999.0, Vector3(4, 0, 0))
			if not q.con_song(): _sai("vùng %d: đứng ngoài hạ được %s" % [vi, q.loai])
			else:
				await _giay(9.0)
				if q.mau < q.so.mau: _sai("vùng %d: %s về chỗ mà không hồi máu (%.0f)" % [vi, q.loai, q.mau])
		cho = Vector2(trong_[0])
		nv.mau = 99999.0
		var chet: Node3D
		for t in 60 * 8:
			await physics_frame
			for q in bon:
				if chet == null and q.con_song() and _dang_danh(q): chet = q
			if chet: break
		if chet == null: _sai("vùng %d: vào lại mà không con nào ra" % vi); continue
		var l: String = chet.loai
		var hoi: float = chet.so.get("hoi", cd.hoi_sinh)
		var dem := func() -> int: return _quai().filter(func(q: Node) -> bool: return Vector2(q.vung[0], q.vung[1]).distance_to(tam) < 0.1).size()
		var truoc: int = dem.call()
		chet.trung_don(99999.0, Vector3(1, 0, 0), true)
		if chet.con_song(): _sai("vùng %d: đứng trong vùng mà không hạ được %s" % [vi, l])
		cho = Vector2(ngoai[0])
		await _giay(4.0)
		if dem.call() != truoc - 1: _sai("vùng %d: hạ rồi mà còn %d con" % [vi, dem.call()])
		if hoi < 40.0:
			await _giay(hoi)
			if dem.call() != truoc: _sai("vùng %d: %s không mọc lại" % [vi, l])
		print("  vùng %d: %d/%d con lao ra, mất %d máu" % [vi, ra.size(), bon.size(), 99999 - int(dau_)])

func _vay(d: Dictionary, thu: int, chia: int) -> void:
	_loang(d)
	for vi in d.vung.size():
		if vi % chia != thu: continue
		var v: Array = d.vung[vi]
		var tam := Vector2(v[0], v[1])
		var bon := _quai().filter(func(q: Node) -> bool: return Vector2(q.vung[0], q.vung[1]).distance_to(tam) < 0.1)
		if bon.size() < 3 or bon[0].so.has("hien"): continue
		var trong_: Array = dat.keys().filter(func(o: Vector2i) -> bool: return bon[0]._do_vung(Vector3(o.x, 0, o.y)) < 0.9)
		trong_.sort_custom(func(x: Vector2i, y: Vector2i) -> bool: return Vector2(x).distance_to(tam) < Vector2(y).distance_to(tam))
		cho = Vector2(trong_[0])
		nv.mau = 99999.0
		var chong := 0.0
		var lan := 0
		var danh := 0
		var sat := 0.0
		var ai := {}
		var mat := 0.0
		for t in 60 * 14:
			await physics_frame
			if t == 360: mat = 99999.0 - nv.mau
			var ds := bon.filter(func(q: Node) -> bool: return q.trang_thai == 2)
			danh = maxi(danh, ds.size())
			for q in ds: ai[q] = true
			if t < 240 or t % 10 != 0: continue
			var c := bon.filter(func(q: Node) -> bool: return q.trang_thai == 1 or q.trang_thai == 2)
			var b := 0
			for q in c:
				var w: float = q._rong()
				if _phang(q).distance_to(cho) < q.so.tam + 0.3: sat += 1.0
				for o in c:
					if o != q and ((_phang(o) - _phang(q)) / Vector2(w * 0.6, maxf(w * 0.35, 1.0))).length() < 1.0:
						b += 1
						break
			chong += float(b) / maxi(c.size(), 1)
			lan += 1
		var suat: int = bon.map(func(q: Node) -> int: return q.suat() if is_instance_valid(q) else 0).max()
		var nhip: bool = bon[0].so.has("nhip")      # giáp trống: cả hàng cố ý đâm cùng lúc, một nhịp chỉ tính một đòn; thay vào đó xét số máu mất
		if nhip and mat > 600.0: _sai("vùng %d: đứng yên 6 giây mất tới %d máu" % [vi, mat])
		if not nhip and danh > suat: _sai("vùng %d: %d con ra đòn cùng lúc" % [vi, danh])
		if not nhip and sat / lan > suat + 0.6: _sai("vùng %d: trung bình %.1f con áp sát" % [vi, sat / lan])
		if chong / lan > 0.6: _sai("vùng %d: %d%% số con đứng chồng lên nhau" % [vi, 100 * chong / lan])
		if ai.size() < mini(bon.size(), 3) and not bon[0].so.has("neo"): _sai("vùng %d: chỉ %d con được ra đòn" % [vi, ai.size()])
		print("  vùng %d: %s %d con, chồng %d%%, áp sát %.1f, cùng lúc %d, có lượt %d, 6 giây mất %d máu" % [vi, bon[0].loai, bon.size(), 100 * chong / lan, sat / lan, danh, ai.size(), mat])


func _phang(q: Node3D) -> Vector2:
	return Vector2(q.position.x, q.position.z)


func _ngoai_het(d: Dictionary, p: Vector2) -> bool:      # chỗ đứng ngoài mọi vùng
	for v: Array in d.vung:
		if ((p - Vector2(v[0], v[1])).rotated(-deg_to_rad(v[4])) / Vector2(v[2], v[3])).length() < 1.05: return false
	return true
