extends SceneTree
## Đi thử Liên Hoa Trạch bằng phím như người chơi: vòng quanh hồ, đình, bãi bùn phải thông; nước sâu, tay vịn cầu phải chặn; yêu ngư trồi lên phun nước, né được, đánh được.
## Godot --headless --path . --script tools/_thu_lien_hoa.gd -- loi|chan|cong|quai|rieng   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/thuy/lien_hoa_trach/lien_hoa_trach.tscn"
const LOI := {
	"vong_ho": [Vector2(22, 0), Vector2(20.6, -10), Vector2(12.4, -17.6), Vector2(0, -19), Vector2(-12.4, -17.6), Vector2(-20.6, -10), Vector2(-22, 0), Vector2(-20.6, 9), Vector2(-12.8, 16.6), Vector2(0, 18), Vector2(12.8, 16.6), Vector2(20.6, 9), Vector2(22, 0)],
	"len_dinh": [Vector2(0, 18), Vector2(0, 14), Vector2(0, 3.4), Vector2(0, 0.6)],
	"ra_dinh": [Vector2(0, 0.6), Vector2(0, 3.4), Vector2(0, 15)],
	"cau_tay": [Vector2(-22, 0), Vector2(-35, -0.6), Vector2(-42, -0.6)],
	"cau_dong": [Vector2(22, 0), Vector2(35, -0.6), Vector2(42, -0.6)],
	"bun_tay": [Vector2(-24, 9), Vector2(-28, 14), Vector2(-33, 22), Vector2(-27, 23.6), Vector2(-20, 22.4), Vector2(-14, 21)],
	"bun_dong": [Vector2(24, 9), Vector2(28, 14), Vector2(33, 22), Vector2(27, 23.6), Vector2(20, 22.4), Vector2(14, 21)],
	"loi_quanh_dao_bac": [Vector2(-12, -14), Vector2(-6, -12.4), Vector2(0, -12), Vector2(6, -12.4), Vector2(12, -14)],
}
const CHAN := {
	"ho_tu_dao_bac": [Vector2(0, -15), Vector2(0, 1), "z", -10.2, 1], "ho_tu_dao_tay": [Vector2(-17, -0.6), Vector2(1, 0), "x", -12.0, 1], "ho_tu_dao_dong": [Vector2(17, -0.6), Vector2(-1, 0), "x", 12.0, -1], "ho_tu_dao_nam": [Vector2(6, 14), Vector2(0, -1), "z", 9.4, -1],
	"mep_nam": [Vector2(0, 27), Vector2(0, 1), "z", 31.8, 1], "mep_bac": [Vector2(0, -27), Vector2(0, -1), "z", -32, -1], "cau_tay_nam": [Vector2(-40, -0.6), Vector2(0, 1), "z", 2.6, 1], "cau_tay_bac": [Vector2(-40, -0.6), Vector2(0, -1), "z", -3.8, -1],
	"cau_dinh_tay": [Vector2(0, 7), Vector2(-1, 0), "x", -2.2, -1], "cau_dinh_dong": [Vector2(0, 7), Vector2(1, 0), "x", 2.2, 1], "lan_can_dinh": [Vector2(1.6, 0.4), Vector2(1, 0), "x", 3.6, 1], "ban_tra": [Vector2(0, 1), Vector2(0, -1), "z", -1.4, -1],
	"bun_tay_ra": [Vector2(-38, 24), Vector2(-1, 0), "x", -45.4, -1], "bun_nam_ra": [Vector2(34, 28), Vector2(0, 1), "z", 33.2, 1], "cau_cheo": [Vector2(-16.5, -13.8), Vector2(0.7, 0.7), "x", -12.4, 1],
}
const CAO := [[Vector2(0, 18), 0.0], [Vector2(0, 0.6), 0.42], [Vector2(0, 9), 0.0], [Vector2(-34, 24), 0.0], [Vector2(0, -11.6), -0.7], [Vector2(-28, 16), -0.7]]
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

## Chỗ đó có đứng được không: đảo, bùn, thềm nông (nước sâu cũng cao -0.7 nên phải thử theo viền chặn: từ đó đi thẳng vào đảo gần nhất không vướng viền).
func _dung_duoc(t: Vector2) -> bool:
	for d in [Vector2(0, -21), Vector2(0, 20.6), Vector2(-26, -0.6), Vector2(26, -0.6)]:
		if t.distance_to(d) > 22.0: continue
		var tia := PhysicsRayQueryParameters3D.create(Vector3(t.x, 1, t.y), Vector3(d.x, 1, d.y), 1)
		if nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty(): return true
	return false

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
			await _dat(Vector2(-41, -0.6))
			_di(Vector2(-1, 0))
			for i in 700: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			print("CỔNG TÂY (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "LienHoaTrach": loi += 1
			for v in [[Vector2(1, 0), Vector2(41, -0.6), "ChoNoi"], [Vector2(-1, 0), Vector2.ZERO, "LienHoaTrach"]]:      # sang Chợ Nổi rồi đi ngược lại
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
		"rieng":      # yêu ngư: lặn khi vắng người, trồi lên phun nước, trúng, né được, bị đá che, đánh được, không rời chỗ; đình là chỗ nghỉ
			nv.mau = 9999999.0
			var y: Node3D
			for q in current_scene.get_node("ChienDau").get_children():
				if not "loai" in q: continue
				if q.loai == "yeu_ngu" and y == null: y = q
				else: q.queue_free()
			_dat_quai(y, Vector2(-9.7, -10.8))
			var o := Vector2(y.position.x, y.position.z)
			await _dat(Vector2(0, 18))
			for i in 900: await physics_frame
			_kiem("vắng người thì lặn (trạng thái %d)" % y.trang_thai, y.trang_thai == y.NAP and not y.hinh.visible)
			await _dat(o + Vector2(-0.6, -5.6))
			var m0: float = nv.mau
			var i2 := 0
			while i2 < 2400 and nv.mau >= m0:
				await physics_frame
				i2 += 1
			_kiem("tia nước trúng người đứng yên sau %.1f giây, cách %.1f" % [i2 / 60.0, y.position.distance_to(nv.position)], nv.mau < m0)
			_kiem("đã trồi lên" , y.hinh.visible and y.cao > -0.2)
			for i in 400: await physics_frame
			await _dat(o + Vector2(0.6, -5.6))
			for i in 200: await physics_frame
			m0 = nv.mau                                  # thấy tia nước bay thì bước ngang: phải tránh được
			var ban := 0
			var cu := {}
			var con := 0
			for i in 4800:
				for g in current_scene.get_node("ChienDau").get_children():
					if g.get_script() and g.get_script().resource_path.ends_with("gai_bay.gd"):
						if not cu.has(g.get_instance_id()):
							cu[g.get_instance_id()] = true
							ban += 1
							con = 24
				_di(Vector2(1 if ban % 2 else -1, 0) if con > 0 else Vector2.ZERO)
				con -= 1
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("né %d tia nước, mất %d máu" % [ban, int(m0 - nv.mau)], ban >= 3 and nv.mau == m0)
			_kiem("không rời chỗ", Vector2(y.position.x, y.position.z).distance_to(o) < 0.1)
			await _dat(Vector2(0, 0.6))                    # ngồi trong đình: con nào cũng không với tới
			for i in 900: await physics_frame
			_kiem("người đi xa thì lặn lại (trạng thái %d)" % y.trang_thai, y.trang_thai == y.NAP and not y.hinh.visible)
			m0 = nv.mau
			for i in 1200: await physics_frame
			_kiem("trong đình không bị phun", nv.mau == m0)
			await _dat(o + Vector2(-0.4, -3.0))            # lội ra mép thềm, đánh bằng phím như người chơi
			await _toi(o + Vector2(-0.2, -1.2))
			for i in 400: await physics_frame
			var d := Vector2(nv.position.x, nv.position.z).distance_to(o)
			var mq: float = y.mau
			for k in 14:
				_di((o - _p()).normalized() * 0.3)
				await physics_frame
				for bam in [true, false]:
					var e := InputEventKey.new()
					e.physical_keycode = KEY_J
					e.keycode = KEY_J
					e.pressed = bam
					Input.parse_input_event(e)
					await process_frame
					await physics_frame
				for i in 100: await physics_frame
			_di(Vector2.ZERO)
			_kiem("chém được từ mép thềm nông, cách %.1f, máu cá %d -> %d" % [d, int(mq), int(y.mau) if is_instance_valid(y) else 0], not is_instance_valid(y) or y.mau < mq)
			if is_instance_valid(y): _kiem("bị chém không văng khỏi chỗ", Vector2(y.position.x, y.position.z).distance_to(o) < 0.1)
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			var ph := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1      # chia 3 phần chạy cùng lúc
			print("số quái ", ds.size())
			if ph >= 0: ds = ds.filter(func(q): return ds.find(q) % 3 == ph)
			for q in ds:
				var n: Vector3 = q.nha
				var cho := Vector2(n.x, n.z)
				for k in 48:      # đứng cách 3, 4, 5 đơn vị, chỗ nào trống
					var t := Vector2(n.x, n.z) + Vector2.from_angle(k * TAU / 16.0) * (3.0 + k / 16)
					var tr := PhysicsPointQueryParameters3D.new()
					tr.collision_mask = 1
					var tia := PhysicsRayQueryParameters3D.create(Vector3(n.x, 1.0 + n.y, n.z), Vector3(t.x, 1.0 + n.y, t.y), 1, current_scene.get_node("ChienDau").mep_nuoc() if q.loai == "yeu_ngu" else [])
					tr.position = Vector3(t.x, 1.0 + n.y, t.y)
					if nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty() and nv.get_world_3d().direct_space_state.intersect_point(tr).is_empty() and (absf(MatCao.cao_tai(t.x, t.y)) < 0.3 or q.loai == "yeu_ngu" and _dung_duoc(t)):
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
