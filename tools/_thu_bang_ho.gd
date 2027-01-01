extends SceneTree
## Đi thử Băng Hồ bằng phím như người chơi: mọi lối phải thông, đi được trên băng; chỗ băng vỡ, vách, sàn, rào phải chặn; cổng hai chiều; quái không vào sàn tập; quái nào cũng đánh được.
## Godot --headless --path . --script tools/_thu_bang_ho.gd -- loi [0-2]|chan|cong|nghi [0-2]|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/bang_ho/bang_ho.tscn"
const LOI := {
	"duong_dong": [Vector2(41, -13.4), Vector2(37.4, -11), Vector2(35.2, -5), Vector2(36.6, 3), Vector2(39.4, 11), Vector2(39.6, 20), Vector2(35.6, 27.2), Vector2(26, 28), Vector2(25.7, 22), Vector2(26, 18), Vector2(32, 18), Vector2(32, 22)],
	"qua_ho": [Vector2(39, -13), Vector2(30, -7), Vector2(22, -7), Vector2(8, -9), Vector2(-6, -7), Vector2(-16, -4), Vector2(-26, -6), Vector2(-34, -10), Vector2(-40.6, -14)],
	"len_hang": [Vector2(3, 14.6), Vector2(3, 6), Vector2(1, -6), Vector2(0, -18), Vector2(0, -23.6)],
	"bo_nam": [Vector2(25.7, 28), Vector2(15, 24.6), Vector2(5, 18), Vector2(-1, 15.4), Vector2(-10, 17), Vector2(-22, 17), Vector2(-32, 12), Vector2(-37, 2.4), Vector2(-38.4, -3), Vector2(-37, -7), Vector2(-40, -13)],
	"goc_nam": [Vector2(24, 28), Vector2(16, 28.6), Vector2(9, 28.6), Vector2(4, 24), Vector2(-8, 26.4), Vector2(-22, 27), Vector2(-33, 22.4), Vector2(-38, 23)],
	"bo_bac": [Vector2(0, -22), Vector2(-9, -21), Vector2(-19, -19), Vector2(-28, -16), Vector2(-35, -15)],
	"bo_bac_d": [Vector2(0, -22), Vector2(9, -21), Vector2(19, -18.6), Vector2(27, -17.4), Vector2(34, -16.8), Vector2(39, -15)],
	"tren_bang": [Vector2(26, 1), Vector2(24.6, -6), Vector2(16, -6.6), Vector2(9, -1), Vector2(12, 5), Vector2(20, 5)],
	"tren_bang_t": [Vector2(-24, -10), Vector2(-17, -14), Vector2(-10, -9), Vector2(-14, -4.6), Vector2(-22, -4), Vector2(-14, 8)],
	"goc_tay": [Vector2(-36, 2), Vector2(-39, 3.6), Vector2(-38, 7), Vector2(-35.6, 9), Vector2(-37, 16), Vector2(-38, 22)],
	"goc_dong": [Vector2(37.6, 6), Vector2(41, 6.6), Vector2(40.6, 14), Vector2(41, 23)],
}
const CHAN := {
	"lo_t": [Vector2(-17.4, -5), Vector2(0, -1), "z", -8.6, -1],
	"lo_t2": [Vector2(-9, -9.6), Vector2(-1, 0), "x", -14.4, -1],
	"lo_d": [Vector2(17.6, 6), Vector2(0, -1), "z", 1.4, -1],
	"lo_d2": [Vector2(26, -1), Vector2(-1, 0), "x", 20.8, -1],
	"lo_d3": [Vector2(14.6, -7), Vector2(0, 1), "z", -1.4, 1],
	"lo_d4": [Vector2(18, -8), Vector2(0, 1), "z", -2.6, 1],
	"san_t": [Vector2(18, 20), Vector2(1, 0), "x", 22.5, 1],
	"san_b": [Vector2(29, 10.6), Vector2(0, 1), "z", 13.4, 1],
	"san_d": [Vector2(39, 19), Vector2(-1, 0), "x", 35.8, -1],
	"san_n": [Vector2(32, 28), Vector2(0, -1), "z", 23.2, -1],
	"ra_t": [Vector2(25, 18), Vector2(-1, 0), "x", 22.6, -1],
	"ra_b": [Vector2(28, 17), Vector2(0, -1), "z", 13.6, -1],
	"ra_d": [Vector2(32, 20), Vector2(1, 0), "x", 35.6, 1],
	"ra_n": [Vector2(32, 20), Vector2(0, 1), "z", 23.4, 1],
	"bac_t": [Vector2(25.7, 24.8), Vector2(-1, 0), "x", 23.6, -1],
	"bac_d": [Vector2(25.7, 24.8), Vector2(1, 0), "x", 27.8, 1],
	"rao_1": [Vector2(29, -11), Vector2(1, 0), "x", 32.2, 1],
	"rao_2": [Vector2(31.6, 4), Vector2(1, 0), "x", 34, 1],
	"vach_t": [Vector2(-20, -20), Vector2(0, -1), "z", -26.2, -1],
	"vach_d": [Vector2(20, -19.4), Vector2(0, -1), "z", -25.4, -1],
	"vach_h": [Vector2(-6.2, -23.6), Vector2(0, -1), "z", -25.6, -1],
	"hang_t": [Vector2(0, -24.6), Vector2(-1, 0), "x", -5.6, -1],
	"mep_t": [Vector2(-38, 4), Vector2(-1, 0), "x", -43.6, -1],
	"mep_d": [Vector2(40, 3), Vector2(1, 0), "x", 43.8, 1],
	"mep_n": [Vector2(4, 24), Vector2(0, 1), "z", 31.2, 1],
	"mep_tn": [Vector2(-38, 23), Vector2(-0.7, 0.7), "x", -43.6, -1],
	"mep_tb": [Vector2(-40, -14), Vector2(0, -1), "z", -22.6, -1],
	"mep_db": [Vector2(41, -13.4), Vector2(0, -1), "z", -21.6, -1],
}
const CAO := [[Vector2(3, 5), -0.34], [Vector2(-10, -9), -0.34], [Vector2(29, 19), 1.15], [Vector2(25.7, 28), 0.0], [Vector2(0, -23), 0.0], [Vector2(-38, -13), 0.0], [Vector2(25.7, 24.8), 0.57]]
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
			await _dat(Vector2(0, -23.4))
			_di(Vector2(0, -1))
			for i in 500: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			print("CỔNG BẮC (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "BangHo" or nv.position.z < -28.0: loi += 1
			for v in [[Vector2(1, 0), Vector2(40, -13.4), "res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn"], [Vector2(-0.92, -0.39), Vector2.ZERO, CANH], [Vector2(-1, 0), Vector2(-40, -14), "res://canh/kim/chien_truong_co/chien_truong_co.tscn"], [Vector2(1, 0), Vector2.ZERO, CANH]]:      # sang từng map cũ rồi đi ngược lại
				if v[1] != Vector2.ZERO: await _dat(v[1])
				_di(v[0])
				var het := 1600
				while het > 0 and (current_scene == null or current_scene.scene_file_path != v[2]):
					await physics_frame
					het -= 1
				_di(Vector2.ZERO)
				await create_timer(4.0).timeout
				nv = current_scene.get_node("NhanVat")
				for i in 60: await physics_frame
				print("CỔNG -> %s: đứng ở %s" % [current_scene.name, nv.position.snapped(Vector3(.1, .1, .1))])
				if current_scene.scene_file_path != v[2]: loi += 1
		"nghi":      # dụ quái rồi chạy lên sàn tập: không con nào theo sang, không bị bắn
			nv.mau = 99999.0
			var cac := [[Vector2(18, 20), Vector2(26, 18)], [Vector2(39.4, 11), Vector2(32, 18)], [Vector2(20, 26), Vector2(25.7, 22)]]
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
							if "loai" in q and pow((q.position.x - 29.1) / 8.6, 2) + pow((q.position.z - 19.4) / 8.2, 2) < 1.0 and q.trang_thai != q.CHET: len_ += 1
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
