extends SceneTree
## Đi thử Rừng Trúc Xanh bằng phím như người chơi: lối phải thông, vách và hồ sâu phải chặn, độ cao đồi, bậc, dốc, suối phải đúng.
## Godot --headless --path . --script tools/_thu_rung_truc.gd -- loi|chan|cong|quai|vach   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn"
const LOI := {
	"dong_tay": [Vector2(43, 3), Vector2(30, 4), Vector2(16, 6), Vector2(0, 5.4), Vector2(-15, 7), Vector2(-30, 6), Vector2(-43, 5)],
	"bac_da_len_bac": [Vector2(0, 5), Vector2(0, -12), Vector2(-1, -20), Vector2(-4, -28), Vector2(-4, -36)],
	"bai_bia": [Vector2(0, -13), Vector2(8, -19), Vector2(16, -19), Vector2(25, -21.6)],
	"doc_dong": [Vector2(34, 4), Vector2(34, -18.4), Vector2(25, -21.6), Vector2(34, -18.4), Vector2(34, 4)],
	"vong_nam": [Vector2(-2, 6), Vector2(-6, 13), Vector2(-4, 20), Vector2(8, 23), Vector2(22, 20), Vector2(28, 12), Vector2(28, 5)],
	"tay_nam": [Vector2(-6, 13), Vector2(-19, 14), Vector2(-27, 15), Vector2(-30, 6)],
	"co_thu": [Vector2(-1, -20), Vector2(-14, -20.6), Vector2(-26, -15), Vector2(-36, -24.4)],
	"da_buoc_qua_ho": [Vector2(-6, 0), Vector2(-9.6, 0.4), Vector2(-14.4, 1.6), Vector2(-16.9, 1.2), Vector2(-22, 2.6)],
}
const CHAN := {
	"vach_tay": [Vector2(-28, -4), Vector2(0, -1), "z", -9.6, -1], "vach_giua": [Vector2(16, -3), Vector2(0, -1), "z", -7.4, -1], "vach_dong": [Vector2(41, -6), Vector2(0, -1), "z", -10.4, -1],
	"roi_vach_tay": [Vector2(-26, -14), Vector2(0, 1), "z", -9.8, 1], "roi_vach_giua": [Vector2(16, -12), Vector2(0, 1), "z", -7.4, 1], "roi_thac": [Vector2(-13.2, -14), Vector2(0, 1), "z", -8.8, 1],
	"bac_mep_tay": [Vector2(0, -7), Vector2(-1, 0), "x", -3.7, -1], "bac_mep_dong": [Vector2(0, -7), Vector2(1, 0), "x", 3.7, 1], "doc_mep_tay": [Vector2(34, -10), Vector2(-1, 0), "x", 31.0, -1], "doc_mep_dong": [Vector2(34, -10), Vector2(1, 0), "x", 37.2, 1],
	"ho_sau": [Vector2(-14, 2), Vector2(0, -1), "z", -1.2, -1], "mep_nam": [Vector2(6, 25), Vector2(0, 1), "z", 29.4, 1], "mep_bac": [Vector2(16, -34), Vector2(0, -1), "z", -37.8, -1], "mep_tay": [Vector2(-39, 18), Vector2(-1, 0), "x", -44, -1], "mep_dong": [Vector2(40, 14), Vector2(1, 0), "x", 44, 1], "suoi_bac": [Vector2(-15, -31), Vector2(-0.3, -1), "z", -38.4, -1],
}
const CAO := [[Vector2(0, 0), 0.0], [Vector2(0, -7.3), 1.5], [Vector2(0, -13), 3.0], [Vector2(34, -10.5), 1.5], [Vector2(18, -20), 3.0], [Vector2(-30, -14), 3.0], [Vector2(40, -20), 3.0], [Vector2(-14.6, -28.6), 2.7], [Vector2(-18.6, 12.4), -0.32], [Vector2(-14.4, 1.6), 0.06], [Vector2(-4, -35), 3.0]]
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

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi"
	change_scene_to_file(CANH)
	await create_timer(1.2).timeout
	nv = current_scene.get_node("NhanVat")
	Engine.time_scale = 4.0
	Engine.physics_ticks_per_second = 240
	if phan != "quai" and phan != "vach":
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
			for v in [[Vector2(-40, 5), Vector2(-1, 0), "TÂY"], [Vector2(-4, -34), Vector2(0, -1), "BẮC"]]:
				await _dat(v[0])
				_di(v[1])
				for i in 700: await physics_frame
				_di(Vector2.ZERO)
				for i in 200: await physics_frame
				print("CỔNG %s (khóa): đứng ở %s, cảnh %s" % [v[2], nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
				if current_scene.name != "RungTrucXanh": loi += 1
			for v in [[Vector2(1, 0), Vector2(41, 3), "ChoThaoDuoc"], [Vector2(0, -1), Vector2.ZERO, "RungTrucXanh"]]:      # sang chợ rồi đi ngược lại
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
		"vach":      # người đứng dưới chân vách, quái trên đồi (và ngược lại): phải nhảy qua mà tới được
			nv.mau = 9999999.0
			var goi := [[Vector2(16, -4.2), "hau_dau_dan", Vector2(16, -10)], [Vector2(-28, -13.4), "ran_truc", Vector2(-28, -6.6)]]
			for g in goi:
				for q in current_scene.get_node("ChienDau").get_children():
					if "loai" in q and q.loai == g[1]:
						q.position = Vector3(g[2].x, MatCao.cao_tai(g[2].x, g[2].y), g[2].y)
						q.nha = q.position
						await _dat(g[0])
						var m0: float = nv.mau
						var i := 0
						while i < 2400 and nv.mau >= m0:
							await physics_frame
							i += 1
						var ok: bool = nv.mau < m0
						print("QUA VÁCH %s: %s sau %.1f giây, quái ở %s" % [g[1], "đánh trúng người" if ok else "<<< KHÔNG TỚI ĐƯỢC", i / 60.0, q.position.snapped(Vector3(.1, .1, .1))])
						if not ok: loi += 1
						break
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			print("số quái ", ds.size())
			for q in ds:
				var n: Vector3 = q.nha
				var cho := Vector2(n.x, n.z)
				for k in 16:      # đứng cách 4 đơn vị, chỗ nào trống
					var t := Vector2(n.x, n.z) + Vector2.from_angle(k * TAU / 16.0) * 4.0
					var tr := PhysicsPointQueryParameters3D.new()
					tr.collision_mask = 1
					var tia := PhysicsRayQueryParameters3D.create(Vector3(n.x, 1.0 + n.y, n.z), Vector3(t.x, 1.0 + n.y, t.y), 1)
					tr.position = Vector3(t.x, 1.0 + n.y, t.y)
					if nv.get_world_3d().direct_space_state.intersect_ray(tia).is_empty() and nv.get_world_3d().direct_space_state.intersect_point(tr).is_empty() and absf(MatCao.cao_tai(t.x, t.y) - n.y) < 0.3:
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
