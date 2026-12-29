extends SceneTree
## Đi thử Tuyết Lĩnh bằng phím như người chơi: ba tầng nối nhau qua hai bậc đá và dốc tuyết; vách, vực, rào, cạnh bậc phải chặn; cổng hai chiều; quái không vào chỗ nghỉ ở trạm gác; quái nào cũng đánh được.
## Godot --headless --path . --script tools/_thu_tuyet_linh.gd -- loi [0-2]|chan|cong|nghi [0-2]|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/tuyet_linh/tuyet_linh.tscn"
const LOI := {
	"len_dinh": [Vector2(0, 37), Vector2(0, 30), Vector2(1, 20), Vector2(3.8, 11), Vector2(3.8, 1), Vector2(-3, -3), Vector2(-9, -7), Vector2(-10.6, -12), Vector2(-10.6, -20), Vector2(-6, -24), Vector2(3, -25.6), Vector2(8, -26)],
	"xuong": [Vector2(3, -25.6), Vector2(-6, -24), Vector2(-10.6, -20), Vector2(-10.6, -11), Vector2(-3, -3), Vector2(3.8, 1), Vector2(3.8, 11), Vector2(1, 20), Vector2(0, 36)],
	"dong": [Vector2(1, 20), Vector2(14, 17.6), Vector2(28, 17), Vector2(42, 16)],
	"tay": [Vector2(1, 20), Vector2(-14, 14.6), Vector2(-26, 13.6), Vector2(-34, 12), Vector2(-34, 2.4), Vector2(-24, 1.4), Vector2(-14, -2), Vector2(-9, -7)],
	"vung_lung_t": [Vector2(-24, 1.4), Vector2(-30, -6), Vector2(-32, -16)],
	"vung_lung_b": [Vector2(-9, -7), Vector2(-17.6, -13), Vector2(-20, -20), Vector2(-26, -24)],
	"vung_lung_d": [Vector2(3.8, 1), Vector2(10, -3), Vector2(22, -6)],
	"vung_dinh": [Vector2(6, -26), Vector2(16, -22), Vector2(24, -22)],
	"vung_chan_t": [Vector2(0, 28), Vector2(-6, 22.6), Vector2(-14, 24), Vector2(-28, 24)],
	"vung_chan_d": [Vector2(1, 20), Vector2(14, 24), Vector2(28, 24)],
	"sau_thap": [Vector2(6, -28), Vector2(5.6, -34), Vector2(12, -35), Vector2(17, -33)],
}
const CHAN := {
	"dinh_n": [Vector2(3, -19), Vector2(0, 1), "z", -15.4, 1],
	"dinh_d": [Vector2(26, -24), Vector2(1, 0), "x", 29.6, 1],
	"dinh_t": [Vector2(-10, -30), Vector2(-1, 0), "x", -15, -1],
	"dinh_b": [Vector2(-2, -33), Vector2(0, -1), "z", -39, -1],
	"lung_n": [Vector2(15, 2), Vector2(0, 1), "z", 5.4, 1],
	"lung_t": [Vector2(-38, -10), Vector2(-1, 0), "x", -44.6, -1],
	"lung_b": [Vector2(-28, -31), Vector2(0, -1), "z", -39, -1],
	"len_lung": [Vector2(13, 10), Vector2(0, -1), "z", 5.2, -1],
	"len_lung_t": [Vector2(-20, 11), Vector2(0, -1), "z", 5.6, -1],
	"len_dinh": [Vector2(10, -10), Vector2(0, -1), "z", -14.4, -1],
	"len_dinh_t": [Vector2(-20, -28), Vector2(1, 0), "x", -14.4, 1],
	"vuc_1": [Vector2(24, -4), Vector2(1, 0), "x", 31.6, 1],
	"vuc_2": [Vector2(38, 14), Vector2(0, -1), "z", 10.6, -1],
	"vuc_3": [Vector2(24, -10), Vector2(1, -0.2), "x", 32, 1],
	"bac1_t": [Vector2(3.8, 5), Vector2(-1, 0), "x", 0.7, -1],
	"bac1_d": [Vector2(3.8, 5), Vector2(1, 0), "x", 6.9, 1],
	"doc_t": [Vector2(-34, 7), Vector2(-1, 0), "x", -37.3, -1],
	"doc_d": [Vector2(-34, 7), Vector2(1, 0), "x", -30.7, 1],
	"bac2_t": [Vector2(-10.6, -16), Vector2(-1, 0), "x", -13.7, -1],
	"bac2_d": [Vector2(-10.6, -16), Vector2(1, 0), "x", -7.5, 1],
	"chan_t": [Vector2(-38, 20), Vector2(-1, 0), "x", -45.4, -1],
	"chan_n": [Vector2(14, 28), Vector2(0, 1), "z", 36.6, 1],
	"chan_nd": [Vector2(38, 26), Vector2(0.7, 0.7), "x", 45.8, 1],
	"lan_t": [Vector2(0, 37), Vector2(-1, 0), "x", -4.6, -1],
	"lan_d": [Vector2(0, 37), Vector2(1, 0), "x", 4.6, 1],
	"thap": [Vector2(11, -26), Vector2(0, -1), "z", -29.4, -1],
	"lua": [Vector2(1, -27), Vector2(0, -1), "z", -30.4, -1],
}
const CAO := [[Vector2(0, 30), 0.0], [Vector2(3.8, 5.5), 1.2], [Vector2(-34, 7.1), 1.2], [Vector2(-3, -3), 2.4], [Vector2(-10.6, -15.8), 3.6], [Vector2(3, -25.6), 4.8], [Vector2(30, 17), 0.0]]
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
			await _dat(Vector2(42, 16))
			_di(Vector2(1, 0))
			for i in 500: await physics_frame
			_di(Vector2.ZERO)
			for i in 200: await physics_frame
			print("CỔNG ĐÔNG (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "TuyetLinh" or nv.position.x > 47.0: loi += 1
			for v in [[Vector2(0, 1), Vector2(0, 36.4), "res://canh/kim/dong_tuyet/dong_tuyet.tscn"], [Vector2(-1, 0), Vector2.ZERO, CANH], [Vector2(0, 1), Vector2.ZERO, "res://canh/kim/dong_tuyet/dong_tuyet.tscn"]]:      # sang từng map cũ rồi đi ngược lại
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
		"nghi":      # dụ quái rồi chạy về trạm gác: không con nào theo sang, không bị bắn
			nv.mau = 99999.0
			var cac := [[Vector2(21, -22), Vector2(7, -26.6)], [Vector2(20, -20), Vector2(14, -27)], [Vector2(-9, -7), Vector2(3, -26)]]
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
							if "loai" in q and pow((q.position.x - 6.0) / 13.4, 2) + pow((q.position.z + 31.0) / 6.2, 2) < 1.0 and q.trang_thai != q.CHET: len_ += 1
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
