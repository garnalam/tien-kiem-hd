extends SceneTree
## Đi thử Ốc đảo Lục Châu bằng phím như người chơi: mọi lối phải thông; lòng hồ sâu, vách, giếng, máng, tường phải chặn; cổng hai chiều; quái không sang bờ bắc; quái nào cũng đánh được.
## Godot --headless --path . --script tools/_thu_luc_chau.gd -- loi [0-2]|chan|cong|nghi [0-2]|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/hoa/luc_chau/luc_chau.tscn"
const LOI := {
	"bo_nam": [Vector2(43, -5), Vector2(36, -4), Vector2(29.4, -2), Vector2(22, 4), Vector2(10, 7), Vector2(-8, 7), Vector2(-20, 4.6), Vector2(-28, 4), Vector2(-27, -4), Vector2(-28, -11), Vector2(-31, -14)],
	"tay_bac": [Vector2(-31, -14), Vector2(-31, -24), Vector2(-24, -27), Vector2(-14, -27), Vector2(-3.4, -27.4), Vector2(-3, -36)],
	"bo_bac": [Vector2(-3.4, -27.4), Vector2(2, -26.4), Vector2(9, -27), Vector2(21, -27.6), Vector2(29, -23), Vector2(30.6, -14), Vector2(31, -6)],
	"xuong_nam": [Vector2(-1, 7), Vector2(-1, 20), Vector2(0, 28), Vector2(0, 35)],
	"dong_nam": [Vector2(29.4, -2), Vector2(33, 6), Vector2(23, 14), Vector2(22, 21), Vector2(10, 21), Vector2(-1, 20)],
	"tay_nam": [Vector2(-28, 4), Vector2(-28, 16), Vector2(-24, 22), Vector2(-14, 21), Vector2(-1, 20)],
	"dinh": [Vector2(2, -26.4), Vector2(0.6, -21), Vector2(3, -15), Vector2(10, -13.6), Vector2(10, -16), Vector2(8, -18), Vector2(10, -13.6), Vector2(-3, -14), Vector2(-3, -11)],
	"loi_nuoc": [Vector2(-10, 4), Vector2(-10, 1), Vector2(-19, -1.6), Vector2(-24, -8), Vector2(-23.6, -16)],
	"gian_nho": [Vector2(-28, 9), Vector2(-32.2, 8.8), Vector2(-32.2, 14), Vector2(-32.2, 18), Vector2(-28, 18)],
	"leu": [Vector2(-28, 3.4), Vector2(-34, 3), Vector2(-33.6, 0.4), Vector2(-34, 3), Vector2(-39, 1)],
	"goc_nam": [Vector2(20, 24), Vector2(28, 24), Vector2(33.6, 23.6), Vector2(37.6, 17), Vector2(37.8, 10)],
	"goc_tay_nam": [Vector2(-24, 22), Vector2(-31, 23.4), Vector2(-28, 29), Vector2(-12, 29.4), Vector2(-10.6, 27)],
}
const CHAN := {
	"ho_nam": [Vector2(0, 5), Vector2(0, -1), "z", -1.2, -1], "ho_nam_d": [Vector2(14, 4), Vector2(0, -1), "z", -4.8, -1], "ho_bac": [Vector2(-3, -12), Vector2(0, 1), "z", -5.2, 1], "ho_tay": [Vector2(-29, -10), Vector2(1, 0), "x", -22.4, 1], "ho_dong": [Vector2(29, -10), Vector2(-1, 0), "x", 22.4, -1],
	"gieng": [Vector2(-8, -14), Vector2(0, -1), "z", -16.7, -1], "gieng_d": [Vector2(-3, -19), Vector2(-1, 0), "x", -5.8, -1], "ban_dinh": [Vector2(10, -16), Vector2(0, -1), "z", -18.6, -1], "lung_dinh": [Vector2(10, -25), Vector2(0, 1), "z", -21.2, 1],
	"mang": [Vector2(18, 13), Vector2(0, -1), "z", 10, -1], "lac_da": [Vector2(23, 12), Vector2(0, -1), "z", 9.2, -1], "leu_thung": [Vector2(-36.2, 3.4), Vector2(0, -1), "z", 0.0, -1],
	"tuong_nam_t": [Vector2(-1, 33.6), Vector2(-1, 0), "x", -3.2, -1], "tuong_nam_d": [Vector2(1, 33.6), Vector2(1, 0), "x", 3.0, 1],
	"mep_tay": [Vector2(-37, -13), Vector2(-1, 0), "x", -41.6, -1], "mep_dong": [Vector2(38, 9.4), Vector2(1, 0), "x", 41.6, 1], "mep_bac": [Vector2(17, -29), Vector2(0, -1), "z", -34, -1], "mep_nam": [Vector2(20, 28.4), Vector2(0, 1), "z", 33.6, 1], "mep_tn": [Vector2(-31, 23.4), Vector2(-0.7, 0.7), "z", 31.0, 1], "vach_bac_t": [Vector2(-5, -36), Vector2(-1, 0), "x", -12.4, -1], "vach_bac_d": [Vector2(-3, -36), Vector2(1, 0), "x", 1.0, 1], "vach_dong_b": [Vector2(42, -5), Vector2(0, -1), "z", -10.0, -1], "vach_dong_n": [Vector2(42, -5), Vector2(0, 1), "z", 0.4, 1],
	"da": [Vector2(-22, 13), Vector2(0, -1), "z", 9.4, -1], "u_gieng": [Vector2(-3.6, -30.6), Vector2(-1, 0), "x", -6.5, -1],
}
const CAO := [[Vector2(-1, 7), 0.0], [Vector2(-31, -20), 1.5], [Vector2(31, 17), 1.5], [Vector2(-14, 21), 1.5], [Vector2(8, -17), 0.4], [Vector2(-10, -0.6), -0.55], [Vector2(6, 9), -0.4], [Vector2(0, 33), 0.0], [Vector2(-3, -36), 0.0]]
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
			for k in [[Vector2(-4, -35.4), Vector2(0, -1), "BẮC"]]:      # cổng nam đã mở sang Ốc Đảo trấn: thử trong _thu_oc_dao_tran.gd
				await _dat(k[0])
				_di(k[1])
				for i in 500: await physics_frame
				_di(Vector2.ZERO)
				for i in 200: await physics_frame
				print("CỔNG %s (khóa): đứng ở %s, cảnh %s" % [k[2], nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
				if current_scene.name != "LucChau" or absf(nv.position.z) > 40.0: loi += 1
			for v in [[Vector2(1, 0), Vector2(40, -5), "HoangSa"], [Vector2(-1, 0), Vector2.ZERO, "LucChau"]]:      # sang Hoàng Sa rồi đi ngược lại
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
		"nghi":      # dụ quái rồi chạy về bờ bắc: không con nào theo sang, không bị bắn
			nv.mau = 99999.0
			var cac := [[Vector2(-16, -27.6), Vector2(-8, -23)], [Vector2(22, -27.4), Vector2(10, -16)], [Vector2(-24, -21.6), Vector2(-3, -14)]]
			var ph := int(OS.get_cmdline_user_args()[1]) if OS.get_cmdline_user_args().size() > 1 else -1
			for c in (cac if ph < 0 else [cac[ph]]):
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
							if "loai" in q and pow((q.position.x - 1.0) / 17.6, 2) + pow((q.position.z + 19.0) / 8.6, 2) < 1.0 and q.trang_thai != q.CHET: len_ += 1
				_kiem("dụ %d con ở %s rồi về %s: mất %d máu, quái lọt vào chỗ nghỉ %d lượt" % [theo, c[0], c[1], int(m0 - nv.mau), len_], nv.mau == m0 and len_ == 0)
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
