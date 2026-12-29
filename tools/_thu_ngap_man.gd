extends SceneTree
## Đi thử Rừng Ngập Mặn bằng phím như người chơi: mọi lối phải thông; rạch sâu, tay vịn, gốc đước, lều, nhà phải chặn; cá sấu rình dưới nước, tay nỏ biết lùi.
## Godot --headless --path . --script tools/_thu_ngap_man.gd -- loi|chan|cong|rieng|quai [0-5]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/thuy/rung_ngap_man/rung_ngap_man.tscn"
const LOI := {
	"giua": [Vector2(0, -35), Vector2(0.6, -30), Vector2(-1, -20), Vector2(1, -10), Vector2(0, 0), Vector2(0.6, 12), Vector2(0, 27), Vector2(0, 34)],
	"cau_tay": [Vector2(0, -8), Vector2(-12.6, -8), Vector2(-25, -8), Vector2(-33, -4), Vector2(-43, -3)],
	"cau_dong": [Vector2(0, -7), Vector2(14, -7), Vector2(25.6, -7), Vector2(33, -4), Vector2(43.6, -3.6)],
	"trai": [Vector2(1, -22), Vector2(14, -23), Vector2(26, -22.6), Vector2(37, -22), Vector2(37, -11), Vector2(35, -4)],
	"loi_tay": [Vector2(-33, -4), Vector2(-32, 6), Vector2(-26, 11.4), Vector2(-20, 10.8), Vector2(-12, 10), Vector2(0, 12)],
	"loi_dong": [Vector2(35, -4), Vector2(33, 5), Vector2(31.6, 12), Vector2(24, 19), Vector2(12, 23), Vector2(0, 23)],
	"nha_san": [Vector2(-1, -20), Vector2(-10, -22.4), Vector2(-19, -23), Vector2(-27.4, -22.6), Vector2(-34, -22.4), Vector2(-19, -23), Vector2(-1, -20)],
	"vung_nuoc": [Vector2(4, 18), Vector2(8.6, 17.6), Vector2(8.6, 21)],
	"sau_leu": [Vector2(21.4, -24), Vector2(34, -25.4), Vector2(34, -30)],
}
const CHAN := {
	"rach_tay_dong": [Vector2(-10, 0), Vector2(-1, 0), "x", -15.4, -1], "rach_tay_tay": [Vector2(-26, -3), Vector2(1, 0), "x", -20.4, 1], "rach_dong_tay": [Vector2(12, 0), Vector2(1, 0), "x", 17.6, 1], "rach_dong_dong": [Vector2(27, -3), Vector2(-1, 0), "x", 20.0, -1],
	"cau_tay_bac": [Vector2(-19, -8), Vector2(0, -1), "z", -10.4, -1], "cau_tay_nam": [Vector2(-19, -8), Vector2(0, 1), "z", -5.6, 1], "cau_dong_bac": [Vector2(20, -7), Vector2(0, -1), "z", -9.4, -1], "cau_dong_nam": [Vector2(20, -7), Vector2(0, 1), "z", -4.6, 1],
	"cau_trai_tay": [Vector2(37, -15), Vector2(-1, 0), "x", 34.8, -1], "cau_trai_dong": [Vector2(37, -15), Vector2(1, 0), "x", 39.2, 1], "cau_san_bac": [Vector2(-24, -23), Vector2(0, -1), "z", -24.9, -1], "san_nam": [Vector2(-32, -21.6), Vector2(0, 1), "z", -19.6, 1], "san_tay": [Vector2(-36, -21.6), Vector2(-1, 0), "x", -38.4, -1], "san_dong": [Vector2(-27.6, -29), Vector2(1, 0), "x", -25.6, 1],
	"nha": [Vector2(-33, -21.6), Vector2(0, -1), "z", -24.0, -1], "leu": [Vector2(28, -23), Vector2(0, -1), "z", -26.4, -1], "duoc": [Vector2(-9.6, -8), Vector2(0, -1), "z", -11.0, -1], "cau_da_tay": [Vector2(0, 34), Vector2(-1, 0), "x", -3.2, -1], "cau_da_dong": [Vector2(0, 34), Vector2(1, 0), "x", 3.2, 1],
	"nam": [Vector2(-10, 22), Vector2(0, 1), "z", 31.8, 1], "bac_tay": [Vector2(-10, -28), Vector2(-0.3, -1), "z", -35.6, -1], "thuyen": [Vector2(29.5, -21), Vector2(0, 1), "z", -15.4, 1], "tay_nam": [Vector2(-40, 5), Vector2(0, 1), "z", 11.4, 1], "mui_dong_nam": [Vector2(34, 19), Vector2(1, 0), "x", 39.4, 1],
}
const CAO := [[Vector2(0, 0), 0.0], [Vector2(-19, -8), 0.0], [Vector2(-32, -21.6), 0.0], [Vector2(0, 34), 0.0], [Vector2(8.6, 17.6), -0.62], [Vector2(-24.6, 8), -0.6], [Vector2(-34, -2), 0.0]]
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
		if q.loai == loai and c == null: c = q
		else: q.queue_free()
	_dat_quai(c, cho)
	return c

## Đặt một con ra chỗ thử, bỏ vùng của nó: ở đây chỉ thử lối đánh của loài (vùng quái thử ở _thu_vung_quai.gd).
func _dat_quai(q: Node3D, cho: Vector2) -> void:
	q.vung = PackedFloat32Array()
	q.position = Vector3(cho.x, MatCao.cao_tai(cho.x, cho.y), cho.y)
	q.nha = q.position
	q.khe = q.position
	q.dich = q.position

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi"
	change_scene_to_file(CANH)
	await create_timer(1.2).timeout
	nv = current_scene.get_node("NhanVat")
	Engine.time_scale = 4.0
	Engine.physics_ticks_per_second = 240
	if phan != "quai" and phan != "rieng":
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
			await _dat(Vector2(0, 33))
			_di(Vector2(0, 1))
			for i in 700: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			print("CỔNG NAM (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "RungNgapMan": loi += 1
			for v in [[Vector2(0, -1), Vector2(0, -35), "BaiSanHo"], [Vector2(0, 1), Vector2.ZERO, "RungNgapMan"]]:      # sang Bãi San Hô rồi đi ngược lại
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
		"rieng":      # cá sấu nấp dưới nước: chìm, trồi lên, đuổi lên bờ, đớp, bỏ về rồi lặn lại; tay nỏ: bắn, né được, áp sát thì lùi, bị nhà che
			nv.mau = 9999999.0
			if OS.get_cmdline_user_args().size() < 2 or OS.get_cmdline_user_args()[1] == "0":
				var s := _con("ca_sau_nuoc", Vector2(-16.8, 5.4))
				var o := Vector2(s.nha.x, s.nha.z)
				await _dat(Vector2(0, 4))
				for i in 600: await physics_frame
				_kiem("vắng người thì chìm (trạng thái %d)" % s.trang_thai, s.trang_thai == s.NAP and not s.hinh.visible)
				await _dat(o + Vector2(4, 0.5))
				var i2 := 0
				while i2 < 1200 and s.trang_thai == s.NAP:
					await physics_frame
					i2 += 1
				for i in 300: await physics_frame
				_kiem("người tới gần thì trồi lên sau %.1f giây" % (i2 / 60.0), s.hinh.visible and i2 < 1200)
				var m0: float = nv.mau
				await _dat(Vector2(-9, 5.6))                       # lùi hẳn lên bờ: nó phải bò lên theo
				i2 = 0
				while i2 < 1800 and nv.mau >= m0:
					await physics_frame
					i2 += 1
				_kiem("bò lên bờ đớp trúng sau %.1f giây, ở %s" % [i2 / 60.0, s.position.snapped(Vector3(.1, .1, .1))], nv.mau < m0 and s.position.x > -15.0)
				await _dat(Vector2(0, 30))
				for i in 4200: await physics_frame
				_kiem("mất dấu người thì về rạch lặn lại (trạng thái %d, cách chỗ cũ %.1f)" % [s.trang_thai, Vector2(s.position.x, s.position.z).distance_to(o)], s.trang_thai == s.NAP and not s.hinh.visible)
			else:
				var t := _con("lau_no", Vector2(8.6, -2.6))
				await _dat(Vector2(1.6, -2.6))
				var m0: float = nv.mau
				var i2 := 0
				while i2 < 1500 and nv.mau >= m0:
					await physics_frame
					i2 += 1
				_kiem("đứng yên cách %.1f thì trúng tên sau %.1f giây" % [t.position.distance_to(nv.position), i2 / 60.0], nv.mau < m0)
				for i in 300: await physics_frame
				m0 = nv.mau
				var ban := 0
				var cu := {}
				var con := 0
				for i in 4800:                                      # thấy tên bay thì bước ngang
					for g in current_scene.get_node("ChienDau").get_children():
						if g.get_script() and g.get_script().resource_path.ends_with("gai_bay.gd") and not cu.has(g.get_instance_id()):
							cu[g.get_instance_id()] = true
							ban += 1
							con = 24
					var v := Vector2(t.position.x - nv.position.x, t.position.z - nv.position.z).normalized()
					_di(Vector2(-v.y, v.x) * (1 if ban % 2 else -1) if con > 0 else Vector2.ZERO)
					con -= 1
					await physics_frame
				_di(Vector2.ZERO)
				_kiem("né %d mũi tên, mất %d máu" % [ban, int(m0 - nv.mau)], ban >= 3 and nv.mau == m0)
				await _dat(Vector2(t.position.x - 2.0, t.position.z))
				var d0: float = t.position.distance_to(nv.position)
				var xa := d0
				for i in 700:
					await physics_frame
					xa = maxf(xa, t.position.distance_to(nv.position))
				_kiem("áp sát %.1f thì nó lùi ra %.1f" % [d0, xa], xa > d0 + 1.0)
				m0 = nv.mau
				for i in 1500: await physics_frame
				_kiem("đứng gần vẫn bị bắn", nv.mau < m0)
				await _dat(Vector2(-34, -22))                       # nhà sàn: không ai với tới
				for i in 600: await physics_frame
				m0 = nv.mau
				for i in 1200: await physics_frame
				_kiem("trên nhà sàn không bị bắn", nv.mau == m0)
				await _dat(Vector2(t.position.x - 1.4, t.position.z))
				await _toi(Vector2(t.position.x - 1.0, t.position.z))
				var mq: float = t.mau
				for k in 16:
					if not is_instance_valid(t): break
					_di((Vector2(t.position.x, t.position.z) - _p()).normalized())
					for i in 20: await physics_frame
					for bam in [true, false]:
						var e := InputEventKey.new()
						e.physical_keycode = KEY_J
						e.keycode = KEY_J
						e.pressed = bam
						Input.parse_input_event(e)
						await process_frame
						await physics_frame
					for i in 60: await physics_frame
				_di(Vector2.ZERO)
				_kiem("đuổi chém được tay nỏ", not is_instance_valid(t) or t.mau < mq)
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			var ph := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1      # chia 6 phần chạy cùng lúc
			print("số quái ", ds.size())
			if ph >= 0: ds = ds.filter(func(q): return ds.find(q) % 6 == ph)
			for q in ds:
				var n: Vector3 = q.nha
				var cho := Vector2(n.x, n.z)
				for k in 48:      # đứng cách 3, 4, 5 đơn vị, chỗ nào trống
					var t := Vector2(n.x, n.z) + Vector2.from_angle(k * TAU / 16.0) * (3.0 + k / 16)
					var tr := PhysicsPointQueryParameters3D.new()
					tr.collision_mask = 1
					var tia := PhysicsRayQueryParameters3D.create(Vector3(n.x, 1.0 + n.y, n.z), Vector3(t.x, 1.0 + n.y, t.y), 1, current_scene.get_node("ChienDau").mep_nuoc() if q.loai == "yeu_ngu" else [])
					tr.position = Vector3(t.x, 1.0 + n.y, t.y)
					if nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty() and nv.get_world_3d().direct_space_state.intersect_point(tr).is_empty() and (absf(MatCao.cao_tai(t.x, t.y)) < 0.3 or q.loai in ["yeu_ngu", "ca_sau_nuoc"]):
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
