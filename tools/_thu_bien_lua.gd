extends SceneTree
## Đi thử Biển Lửa bằng phím như người chơi: mọi lối phải thông; khe lửa, vách, lan can, thềm miếu phải chặn; lửa thở đúng nhịp; quái không lên chỗ nghỉ.
## Godot --headless --path . --script tools/_thu_bien_lua.gd -- loi|chan|cong|lua|nghi|quai [0-7]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/hoa/bien_lua/bien_lua.tscn"
const LOI := {
	"bac": [Vector2(-40, -12), Vector2(-33, -12), Vector2(-18, -12), Vector2(-8, -14), Vector2(2, -20.7), Vector2(10, -18.8), Vector2(19.4, -16.6), Vector2(26, -14)],
	"doc_nam": [Vector2(-33, -12), Vector2(-32.4, 0), Vector2(-32.4, 10), Vector2(-26, 12), Vector2(-25.5, 20), Vector2(-14, 20), Vector2(-4, 17), Vector2(1.7, 21.7), Vector2(8, 26), Vector2(12, 25)],
	"phien_da": [Vector2(-8, -14), Vector2(1.6, -9), Vector2(2, -3.4), Vector2(17, -0.6), Vector2(24, 1), Vector2(29.4, 3), Vector2(29, 14)],
	"mieu": [Vector2(26, -14), Vector2(30.6, -20.6), Vector2(29.6, -25), Vector2(29.6, -27.6), Vector2(24.4, -27.8), Vector2(34.6, -27.8), Vector2(29.6, -27.6), Vector2(29.6, -22)],
	"bo_dong": [Vector2(26, -14), Vector2(33, -13.6), Vector2(36.2, -10), Vector2(36, -4), Vector2(29.4, 3)],
	"dong_nam": [Vector2(12, 25), Vector2(19.6, 24), Vector2(29, 14), Vector2(29, 18), Vector2(32, 22), Vector2(39.5, 22), Vector2(39.5, 18.6)],
	"ve_tay": [Vector2(12, 25), Vector2(8, 26), Vector2(1.7, 21.7), Vector2(-4, 17), Vector2(-14, 20), Vector2(-25.5, 20), Vector2(-32.4, 10), Vector2(-32.4, 0), Vector2(-33, -12)],
	"quanh_quay": [Vector2(-33, -16), Vector2(-40.8, -17.6), Vector2(-40.8, -22.6), Vector2(-33, -24.4), Vector2(-25, -22.6), Vector2(-25, -14)],
	"goc_nam": [Vector2(-14, 20), Vector2(-14, 28), Vector2(-26, 28.4), Vector2(-38, 26), Vector2(-39, 21)],
	"goc_dong_nam": [Vector2(12, 25), Vector2(10, 31), Vector2(20, 30.4), Vector2(23.4, 28.4), Vector2(28, 29.6), Vector2(35.6, 29.4), Vector2(41.6, 24)],
	"goc_bac": [Vector2(-8, -14), Vector2(-10, -22), Vector2(-9, -29), Vector2(-15.6, -28.6)],
}
const CHAN := {
	"khe_tay_1": [Vector2(6, 3), Vector2(1, 0), "x", 12.6, 1], "khe_dong_1": [Vector2(24, 5), Vector2(-1, 0), "x", 17.6, -1], "khe_tay_2": [Vector2(1, -25), Vector2(1, 0), "x", 5, 1], "khe_dong_2": [Vector2(22, -10), Vector2(-1, 0), "x", 18.4, -1], "khe_nam": [Vector2(-10, 24), Vector2(1, 0), "x", -4.6, 1],
	"cau_bac_bac": [Vector2(11.8, -18.4), Vector2(0.2, -1), "z", -21.4, -1], "cau_bac_nam": [Vector2(11.8, -18.4), Vector2(-0.2, 1), "z", -15.4, 1], "vom_bac": [Vector2(1.7, 21.7), Vector2(0.7, -0.7), "z", 19.4, -1], "vom_nam": [Vector2(1.7, 21.7), Vector2(-0.7, 0.7), "z", 24, 1], "phien_bac": [Vector2(17, -0.6), Vector2(0, -1), "z", -2.9, -1], "phien_nam": [Vector2(17, -0.6), Vector2(0, 1), "z", 1.7, 1],
	"tang_dong": [Vector2(-22, -4), Vector2(1, 0), "x", -19.6, 1], "tang_nam": [Vector2(-39, 2), Vector2(0, 1), "z", 5.4, 1], "len_tang": [Vector2(-14, -4), Vector2(-1, 0), "x", -19.2, -1], "bac_bac": [Vector2(-18, -12), Vector2(0, -1), "z", -16.4, -1], "bac_nam": [Vector2(-18, -12), Vector2(0, 1), "z", -7.6, 1], "doc_tay": [Vector2(-32.4, 7), Vector2(-1, 0), "x", -36.4, -1], "doc_dong": [Vector2(-32.4, 7), Vector2(1, 0), "x", -28.6, 1],
	"mieu_truoc": [Vector2(25, -23.6), Vector2(0, -1), "z", -26.2, -1], "mieu_xuong": [Vector2(24.6, -27.8), Vector2(0, 1), "z", -26.4, 1], "ban_tho": [Vector2(29.6, -27.4), Vector2(0, -1), "z", -28.9, -1], "quay": [Vector2(-33.5, -15), Vector2(0, -1), "z", -18.7, -1], "tru_cong": [Vector2(-38, -16.4), Vector2(-1, 0), "x", -41.6, -1],
	"tay_bac": [Vector2(-38, -24.6), Vector2(-0.4, -1), "z", -29.4, -1], "bac": [Vector2(-9, -27), Vector2(0, -1), "z", -33.2, -1], "dong": [Vector2(38, -16), Vector2(1, 0), "x", 44.2, 1], "nam": [Vector2(-30, 26), Vector2(0, 1), "z", 31.6, 1], "nam_dong": [Vector2(30, 29), Vector2(0, 1), "z", 34.4, 1], "khoi_dong": [Vector2(30, 9), Vector2(1, 0), "x", 34, 1], "da": [Vector2(-8, 3.8), Vector2(-1, 0), "x", -10.8, -1],
}
const CAO := [[Vector2(-33, -12), 2.4], [Vector2(-18.1, -12), 1.8], [Vector2(-8, -14), 1.2], [Vector2(-32.4, 7), 1.8], [Vector2(11.8, -18.4), 1.1], [Vector2(1.7, 21.7), 1.5], [Vector2(17, -0.6), 0.7], [Vector2(26, -14), 0.0], [Vector2(29.6, -27.6), 0.9], [Vector2(29.6, -25.6), 0.45]]
var nv: CharacterBody3D
var loi := 0

func _di(h: Vector2) -> void:
	for t in [["ui_left", -h.x], ["ui_right", h.x], ["ui_up", -h.y], ["ui_down", h.y]]:
		if t[1] > 0.01: Input.action_press(t[0], t[1])
		else: Input.action_release(t[0])

func _p() -> Vector2:
	return Vector2(nv.position.x, nv.position.z)

func _dat(p: Vector2) -> void:
	nv.position = Vector3(p.x, MatCao.cao_tai(p.x, p.y) + 0.1, p.y)
	await physics_frame

func _toi(d: Vector2) -> bool:
	var het: float = _p().distance_to(d) / 3.0 + 2.5
	while het > 0.0 and _p().distance_to(d) > 0.5:
		_di((d - _p()).normalized())
		await physics_frame
		het -= 1.0 / 60.0
	return _p().distance_to(d) <= 0.8

func _kiem(ten: String, ok: bool) -> void:
	if not ok: loi += 1
	print("%s %s" % ["ĐẠT " if ok else "<<< SAI", ten])

func _con(loai: String, cho: Vector2) -> Node3D:      # giữ lại đúng một con để thử riêng
	var c: Node3D
	for q in current_scene.get_node("ChienDau").get_children():
		if not "loai" in q: continue
		if q.loai == loai and Vector2(q.nha.x, q.nha.z).distance_to(cho) < 1.0 and c == null: c = q
		else: q.queue_free()
	return c

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi"
	change_scene_to_file(CANH)
	await create_timer(1.2).timeout
	nv = current_scene.get_node("NhanVat")
	Engine.time_scale = 4.0
	Engine.physics_ticks_per_second = 240
	if phan != "lua":
		for q in current_scene.get_children():
			if q.name.begins_with("LuaTho"): q.free()
	if phan != "quai" and phan != "nghi":
		for q in current_scene.get_node("ChienDau").get_children():
			if "loai" in q: q.queue_free()
	match phan:
		"loi":
			for c in CAO:
				await _dat(c[0])
				for i in 20: await physics_frame
				if absf(nv.position.y - c[1]) > 0.25:
					loi += 1
					print("  <<< SAI ĐỘ CAO ở %s: %.2f, phải là %.1f" % [c[0], nv.position.y, c[1]])
			for ten in LOI:
				var ds: Array = LOI[ten]
				await _dat(ds[0])
				var n := 0
				for i in range(1, ds.size()):
					if not await _toi(ds[i]):
						print("  <<< KẸT ở %s, đang tới %s" % [nv.position.snapped(Vector3(.1, .1, .1)), ds[i]])
						loi += 1
						break
					n = i
				_di(Vector2.ZERO)
				print("LỐI %s: %d/%d" % [ten, n, ds.size() - 1])
		"chan":
			for ten in CHAN:
				var c: Array = CHAN[ten]
				await _dat(c[0])
				_di(c[1])
				for i in 200: await physics_frame
				_di(Vector2.ZERO)
				var g: float = nv.position.x if c[2] == "x" else nv.position.z
				var ok: bool = g <= c[3] if c[4] > 0 else g >= c[3]
				if not ok: loi += 1
				print("CHẶN %s: dừng ở %s %s" % [ten, nv.position.snapped(Vector3(.1, .1, .1)), "" if ok else "<<< LỌT QUA"])
		"cong":
			await _dat(Vector2(39.5, 21))
			_di(Vector2(0, -1))
			for i in 700: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			print("CỬA ĐỘNG (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "BienLua" or nv.position.z < 16.6: loi += 1
			for v in [[Vector2(-1, 0), Vector2(-40, -12), "PhuongHoangSon"], [Vector2(0, -1), Vector2.ZERO, "BienLua"]]:      # sang Phượng Hoàng Sơn rồi đi ngược lại
				if v[1] != Vector2.ZERO: await _dat(v[1])
				_di(v[0])
				var het := 1600
				while het > 0 and (current_scene == null or current_scene.name != v[2]):
					await physics_frame
					het -= 1
				_di(Vector2.ZERO)
				await create_timer(4.0).timeout
				nv = current_scene.get_node("NhanVat")
				for i in 60: await physics_frame
				print("CỔNG -> %s: đứng ở %s" % [current_scene.name, nv.position.snapped(Vector3(.1, .1, .1))])
				if current_scene.name != v[2]: loi += 1
		"lua":      # đứng trong vệt: lửa hạ không sao, lửa phồng thì bỏng và bị hất ra; chờ lửa hạ bước qua lên miếu không mất máu; lướt qua lúc lửa phồng không sao
			nv.mau = 99999.0
			for k in 6:
				var l: Node3D = current_scene.get_node("LuaTho%d" % k)
				var d: PackedVector3Array = l.doan[0]
				var g := d[d.size() / 2]
				while not (l.muc < 0.02 and fmod(l.t, 6.6) < 0.6): await physics_frame
				await _dat(Vector2(g.x, g.z))
				var m0: float = nv.mau
				for i in 120: await physics_frame                     # khoảng 2 giây trong lúc lửa hạ
				_kiem("vệt %d lúc hạ: không mất máu" % k, nv.mau == m0)
				var i2 := 0
				while i2 < 1600 and nv.mau >= m0:
					await physics_frame
					i2 += 1
				var luc: float = l.muc
				for i in 60: await physics_frame
				_kiem("vệt %d lúc phồng (%.2f): bỏng %d, bị hất ra %.1f" % [k, luc, int(m0 - nv.mau), _p().distance_to(Vector2(g.x, g.z))], nv.mau < m0 and luc > 0.55)
			var s: Node3D = current_scene.get_node("LuaTho3")
			await _dat(Vector2(29.8, -19.0))
			while not (s.muc < 0.02 and fmod(s.t, 6.6) < 0.3): await physics_frame
			var m1: float = nv.mau
			var ok := await _toi(Vector2(29.8, -25))
			_di(Vector2.ZERO)
			_kiem("chờ lửa hạ bước lên miếu, mất %d máu" % int(m1 - nv.mau), ok and nv.mau == m1)
			await _dat(Vector2(29.8, -19.6))
			while s.muc < 0.9: await physics_frame
			m1 = nv.mau
			ok = await _toi(Vector2(29.8, -25))
			_di(Vector2.ZERO)
			_kiem("cố chạy qua lúc lửa phồng, mất %d máu" % int(m1 - nv.mau), nv.mau < m1)
			await _dat(Vector2(29.8, -20.4))
			while s.muc < 0.9 or fmod(s.t, 6.6) > 4.6: await physics_frame
			m1 = nv.mau
			_di(Vector2(0, -1))
			await physics_frame
			for bam in [true, false]:
				var e := InputEventKey.new()
				e.physical_keycode = KEY_L
				e.keycode = KEY_L
				e.pressed = bam
				Input.parse_input_event(e)
				await process_frame
				await physics_frame
			for i in 40: await physics_frame
			_di(Vector2.ZERO)
			_kiem("lướt qua lúc lửa phồng: tới z %.1f, mất %d máu" % [nv.position.z, int(m1 - nv.mau)], nv.position.z < -22.4 and nv.mau == m1)
		"nghi":      # dụ quái rồi chạy về chỗ nghỉ: không con nào theo lên, không bị bắn
			nv.mau = 99999.0
			for c in [[Vector2(-12, -12), Vector2(-26, -12)], [Vector2(-30, 14), Vector2(-32, 0)], [Vector2(-15.4, 0), Vector2(-24, -2)]]:
				await _dat(c[0])
				for i in 900: await physics_frame
				var theo := 0
				for q in current_scene.get_node("ChienDau").get_children():
					if "loai" in q and q.trang_thai == q.DUOI: theo += 1
				await _dat(c[1])
				for i in 500: await physics_frame
				var m0: float = nv.mau
				var len_ := 0
				for i in 3000:
					await physics_frame
					if i % 60 == 0:
						for q in current_scene.get_node("ChienDau").get_children():
							if "loai" in q and q.position.x < -20.6 and q.position.z < 4.4: len_ += 1
				_kiem("dụ %d con ở %s rồi về %s: mất %d máu, quái đứng trên tầng cao %d lượt" % [theo, c[0], c[1], int(m0 - nv.mau), len_], nv.mau == m0 and len_ == 0)
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			var ph := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1      # chia 8 phần chạy cùng lúc
			print("số quái ", ds.size())
			if ph >= 0: ds = ds.filter(func(q): return ds.find(q) % 8 == ph)
			for q in ds:
				var n: Vector3 = q.nha
				var cho := Vector2(n.x, n.z)
				for k in 48:      # đứng cách 3, 4, 5 đơn vị, chỗ nào trống
					var t := Vector2(n.x, n.z) + Vector2.from_angle(k * TAU / 16.0) * (3.0 + k / 16)
					var tr := PhysicsPointQueryParameters3D.new()
					tr.collision_mask = 1
					var tia := PhysicsRayQueryParameters3D.create(Vector3(n.x, 1.0 + n.y, n.z), Vector3(t.x, 1.0 + n.y, t.y), 1, [])
					tr.position = Vector3(t.x, 1.0 + n.y, t.y)
					if nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty() and nv.get_world_3d().direct_space_state.intersect_point(tr).is_empty() and absf(MatCao.cao_tai(t.x, t.y) - MatCao.cao_tai(n.x, n.z)) < 0.3:
						cho = t
						break
				await _dat(cho)
				var m0: float = nv.mau
				var i := 0
				while i < 1500 and nv.mau >= m0:
					await physics_frame
					i += 1
				var ok: bool = nv.mau < m0
				print("QUÁI "+q.loai+" ở %s cao %.1f: %s sau %.1f giây" % [Vector2(n.x, n.z), q.position.y, "đánh trúng người" if ok else "<<< KHÔNG ĐÁNH ĐƯỢC", i / 60.0])
				if not ok: loi += 1
				q.trung_don(99999.0, Vector3(0.1, 0, 0)) if q.has_method("trung_don") else null
				for j in 30: await physics_frame
	print("PHẦN %s: SỐ LỖI %d" % [phan, loi])
	quit()
