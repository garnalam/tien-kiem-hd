extends SceneTree
## Đi thử Phế Tích Cổ Quốc bằng phím như người chơi: mọi lối phải thông; tường, cột, đài nước, hầm mộ, cồn phải chặn; cổng Cồn Cát Hát hai chiều, hầm mộ khóa; đi đại lộ không bị quái nào đuổi; quái nào cũng đánh được.
## Godot --headless --path . --script tools/_thu_phe_tich_co_quoc.gd -- loi [0-2]|chan|cong|tranh|nguoi|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/hoa/phe_tich_co_quoc/phe_tich_co_quoc.tscn"
const LOI := {
	"dai_lo": [Vector2(-51, 0), Vector2(-36, 0), Vector2(-20, 0), Vector2(5, 0), Vector2(9, 5), Vector2(16, 5), Vector2(20, 6), Vector2(38, 6.9), Vector2(46, 7), Vector2(46, 4.6)],
	"duong_tranh": [Vector2(-51, 0), Vector2(-36, 0), Vector2(5, 0), Vector2(9, 5), Vector2(16, 5), Vector2(20, 6.6), Vector2(38, 6.9), Vector2(46, 7)],
	"cong_bac": [Vector2(-1, -2), Vector2(5, -10), Vector2(10, -16), Vector2(10, -19), Vector2(20, -17), Vector2(28, -18.6), Vector2(38, -16)],
	"chan_tuong": [Vector2(-13, -2), Vector2(-13, -12), Vector2(-17.6, -16.4), Vector2(-22, -17.2), Vector2(-28.6, -18.4), Vector2(-31, -14), Vector2(-31, -6)],
	"sau_cot_bac": [Vector2(-33, -4), Vector2(-23.4, -5), Vector2(-23.4, -9.6), Vector2(-23, -5), Vector2(-14, -5), Vector2(-12, -12), Vector2(0, -12), Vector2(17, -10), Vector2(29, -12), Vector2(38, -10)],
	"sau_cot_nam": [Vector2(-34, 4), Vector2(-23.6, 6), Vector2(-23, 12), Vector2(-14, 14.6), Vector2(-4, 14.6), Vector2(8, 14), Vector2(17, 14.8), Vector2(29, 14.8), Vector2(29.6, 8), Vector2(29.6, 14)],
	"vong_dai_nuoc": [Vector2(5, 0), Vector2(8, -5), Vector2(16, -5), Vector2(20, 0), Vector2(14, 6), Vector2(6, 4)],
	"nha_do": [Vector2(-35, 3), Vector2(-35, 11), Vector2(-36.6, 12.4), Vector2(-38, 15), Vector2(-42, 15.6), Vector2(-42.6, 13.6), Vector2(-43, 8)],
	"bac_da": [Vector2(-12, 14.8), Vector2(-17, 18.6), Vector2(-21, 19.8)],
	"gian_nho": [Vector2(39, 7), Vector2(42, 12), Vector2(46.8, 18.4), Vector2(52, 18.4)],
	"quanh_ham": [Vector2(46, 7), Vector2(38.4, 2), Vector2(38.4, -9), Vector2(46, -10), Vector2(50.6, -10)],
	"noi_chuyen": [Vector2(-50, 0), Vector2(-49.8, -6.4), Vector2(-50, 0), Vector2(-50.2, 6.6)],
	"goc_tay_nam": [Vector2(-38, 0), Vector2(-41, 5), Vector2(-42.6, 11)],
	"ngoai_tuong_bac": [Vector2(-50, 0), Vector2(-47, -6), Vector2(-42.4, -9.6)],
	"goc_nam": [Vector2(8, 14), Vector2(13, 20), Vector2(24, 19), Vector2(38, 16)],
}
const CHAN := {
	"khe_bac": [Vector2(-24, -9.4), Vector2(0, -1), "z", -12.6, -1], "khe_nam": [Vector2(-23.6, 12.2), Vector2(0, 1), "z", 17.4, 1],
	"tuong_bac_tay": [Vector2(-22, -18), Vector2(0, -1), "z", -23.0, -1], "tuong_bac_giua": [Vector2(-5, -18), Vector2(0, -1), "z", -22.8, -1], "cong_bac": [Vector2(10, -18), Vector2(0, -1), "z", -22.6, -1], "bich_hoa": [Vector2(28, -18), Vector2(0, -1), "z", -22.4, -1], "thap_dong": [Vector2(44.2, -16), Vector2(0, -1), "z", -21.4, -1], "thap_tay": [Vector2(-16, -17), Vector2(0, -1), "z", -21.4, -1],
	"cot_bac": [Vector2(-7, -4), Vector2(0, -1), "z", -7.4, -1], "cot_xich": [Vector2(24, 14), Vector2(0, -1), "z", 10.6, -1], "cot_nga": [Vector2(-11, 15), Vector2(0, -1), "z", 12.4, -1], "dai_nuoc_tay": [Vector2(4, 0), Vector2(1, 0), "x", 8.6, 1], "dai_nuoc_nam": [Vector2(12, 7), Vector2(0, -1), "z", 3.6, -1],
	"ham_nam": [Vector2(46, 8), Vector2(0, -1), "z", 2.3, -1], "ham_bac": [Vector2(46, -10), Vector2(0, 1), "z", -5.0, 1], "ham_tay": [Vector2(38, -1), Vector2(1, 0), "x", 42.4, 1], "tuong_dong": [Vector2(52.6, -9), Vector2(1, 0), "x", 57.6, 1], "vom_nam": [Vector2(-43.4, 5.8), Vector2(-0.82, -0.57), "x", -46.6, -1], "tuong_cong_bac": [Vector2(-33, -6), Vector2(-0.82, -0.57), "x", -37.6, -1], "tuong_cong_nam": [Vector2(-43, 10.6), Vector2(-1, 0), "x", -46.6, -1],
	"nha_do": [Vector2(-39, 18), Vector2(0, 1), "z", 21.0, 1], "bac_da": [Vector2(-21, 18), Vector2(0, 1), "z", 23.6, 1], "mep_nam": [Vector2(20, 20), Vector2(0, 1), "z", 27.0, 1], "mep_dong": [Vector2(52, 8), Vector2(1, 0), "x", 58.4, 1], "tay_bac": [Vector2(-48, -10), Vector2(-0.6, -0.8), "z", -17.0, -1], "tay_nam": [Vector2(-51, 14), Vector2(-0.6, 0.8), "z", 25.4, 1],
}
const CAO := [[Vector2(0, 0), 0.0], [Vector2(-50, 0), 0.0], [Vector2(46, 7), 0.0], [Vector2(28, -12), 0.0]]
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
	if phan != "quai" and phan != "tranh":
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
			var lp := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1
			for ten in LOI:
				if lp >= 0 and LOI.keys().find(ten) % 3 != lp: continue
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
			await _dat(Vector2(46, 7.5))
			_di(Vector2(0, -1))
			for i in 500: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			_kiem("hầm mộ khóa: đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name], current_scene.name == "PheTichCoQuoc" and nv.position.z > 2.6)
			for v in [[Vector2(-1, 0), Vector2(-50, 0), "ConCatHat"], [Vector2(1, 0), Vector2.ZERO, "PheTichCoQuoc"]]:      # sang Cồn Cát Hát rồi đi ngược lại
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
				_kiem("cổng -> %s: đứng ở %s" % [current_scene.name, nv.position.snapped(Vector3(.1, .1, .1))], current_scene.name == v[2])
		"nguoi":      # hai người đứng đúng chỗ, có tên, có lời, tới gần nói chuyện được
			for ten in ["NguoiRapHoaVan", "ThoDoGiengCan"]:
				var n: Node3D = current_scene.get_node(ten)
				var l: Dictionary = load("res://ui/hoi_thoai/loi_thoai.gd").NGUOI.get(ten, {})
				var thieu := []
				for k in l:
					if l[k] is Dictionary:
						for c in l[k].get("chon", []):
							if c.size() > 2 and c[0] == "hoi" and not l.has(c[2]): thieu.append(c[2])
				await _dat(Vector2(n.position.x + 3.4, n.position.z))
				var toi := await _toi(Vector2(n.position.x + 1.3, n.position.z))
				_kiem("%s: tên %s, chân dung %s, nhánh thiếu %s, tới gần %s" % [ten, l.get("ten"), l.get("cd"), thieu, _p().distance_to(Vector2(n.position.x, n.position.z))], l.size() > 3 and thieu.is_empty() and ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % l.get("cd")) and _p().distance_to(Vector2(n.position.x, n.position.z)) < 2.4)
		"tranh":      # đi hết đại lộ tới cửa hầm: không con nào đuổi, không mất máu
			nv.mau = 99999.0
			var ds: Array = LOI["duong_tranh"]
			await _dat(ds[0])
			var duoi := {}
			var m0: float = nv.mau
			for i in range(1, ds.size()):
				if not await _toi(ds[i]): loi += 1
				for q in current_scene.get_node("ChienDau").get_children():
					if "loai" in q and q.trang_thai == q.DUOI: duoi["%s %s" % [q.loai, q.nha]] = true
			_di(Vector2.ZERO)
			_kiem("đi đại lộ: mất %d máu, quái đuổi: %s" % [int(m0 - nv.mau), duoi.keys()], nv.mau == m0 and duoi.is_empty())
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			var ph := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1      # chia 10 phần chạy cùng lúc
			print("số quái ", ds.size())
			if ph >= 0: ds = ds.filter(func(q): return ds.find(q) % 10 == ph)
			for q in ds:
				var n: Vector3 = q.nha
				var cho := Vector2(n.x, n.z)
				for k in 48:      # đứng cách 3, 4, 5 đơn vị, chỗ nào trống
					var t := Vector2(n.x, n.z) + Vector2.from_angle(k * TAU / 16.0) * (3.0 + k / 16)
					var tr := PhysicsPointQueryParameters3D.new()
					tr.collision_mask = 1
					var tia := PhysicsRayQueryParameters3D.create(Vector3(n.x, 1.0 + n.y, n.z), Vector3(t.x, 1.0 + n.y, t.y), 1, [])
					tr.position = Vector3(t.x, 1.0 + n.y, t.y)
					if q._do_vung(Vector3(t.x, 0, t.y)) < 0.9 and nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty() and nv.get_world_3d().direct_space_state.intersect_point(tr).is_empty() and absf(MatCao.cao_tai(t.x, t.y) - MatCao.cao_tai(n.x, n.z)) < 0.3:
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
