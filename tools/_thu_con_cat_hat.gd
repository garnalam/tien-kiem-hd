extends SceneTree
## Đi thử Cồn Cát Hát bằng phím như người chơi: mọi lối phải thông; lều, bếp, đá, tháp, cồn phải chặn; cổng Hoàng Sa và cổng Phế Tích Cổ Quốc hai chiều; đi đường tránh không bị quái nào đuổi; quái nào cũng đánh được.
## Godot --headless --path . --script tools/_thu_con_cat_hat.gd -- loi [0-2]|chan|cong|tranh|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/hoa/con_cat_hat/con_cat_hat.tscn"
const LOI := {
	"duong_chinh": [Vector2(-49, -6), Vector2(-42, -6.6), Vector2(-30, -8), Vector2(-18, -8), Vector2(-7, -5), Vector2(-4, 1.4), Vector2(4, 1.4), Vector2(6, -4), Vector2(16, -8), Vector2(27, -9), Vector2(40, -10.6), Vector2(49, -12)],
	"duong_tranh": [Vector2(-42, -6.6), Vector2(-37, 1), Vector2(-31, 8.6), Vector2(-12, 9.4), Vector2(0.4, 9), Vector2(11, 9), Vector2(28, 9), Vector2(34.6, 2), Vector2(36, -9.8)],
	"xuong_hoc": [Vector2(0, 5), Vector2(0.6, 13), Vector2(-0.4, 22), Vector2(0, 29), Vector2(-12, 32), Vector2(0, 35), Vector2(12, 32), Vector2(0, 29)],
	"leu_to": [Vector2(0, -5), Vector2(-3, -8), Vector2(-3, -10)],
	"gia_dao": [Vector2(8, -6), Vector2(10, -11), Vector2(16, -15), Vector2(20, -18), Vector2(26, -16)],
	"thap_do": [Vector2(36, -10), Vector2(35, -14.6), Vector2(35, -20), Vector2(29.8, -15.6), Vector2(41, -14.8)],
	"da_hat": [Vector2(-30, -9), Vector2(-28, -14), Vector2(-20, -14.6), Vector2(-32, -14.6)],
	"leu_tay": [Vector2(-30, -6), Vector2(-28, 1), Vector2(-22, 4), Vector2(-14, 4), Vector2(-13, -4)],
	"leu_dong": [Vector2(12, -6), Vector2(11, 4), Vector2(18, 4), Vector2(26, 4), Vector2(26, -6)],
	"noi_chuyen": [Vector2(-48, -6), Vector2(-43, -9.6), Vector2(-46, -6), Vector2(-46.6, -2.8)],
	"goc_nam": [Vector2(-12, 9.4), Vector2(-10, 16), Vector2(-11, 24), Vector2(-14, 29)],
	"goc_dong_nam": [Vector2(11, 9), Vector2(9, 15), Vector2(11, 21), Vector2(12, 28)],
}
const CHAN := {
	"leu_to": [Vector2(-3, -9), Vector2(0, -1), "z", -10.6, -1], "leu_trai": [Vector2(-19.4, 4), Vector2(0, -1), "z", 0.0, -1], "leu_phai": [Vector2(17, 4), Vector2(0, -1), "z", 0.0, -1], "bep": [Vector2(0, 2), Vector2(0, -1), "z", -1.0, -1], "gia_dao": [Vector2(9.8, -10.6), Vector2(0, -1), "z", -12.4, -1], "kien": [Vector2(-9.4, 7), Vector2(0, -1), "z", 5.0, -1],
	"da_hat_a": [Vector2(-27, -14.6), Vector2(0, -1), "z", -17.0, -1], "da_hat_c": [Vector2(18, 9.6), Vector2(0, 1), "z", 11.6, 1], "thap": [Vector2(38.4, -14.4), Vector2(0, -1), "z", -16.4, -1], "bac_dong": [Vector2(36, -1), Vector2(1, 0), "x", 38.8, 1], "bac_tay": [Vector2(-19, 9.6), Vector2(0, 1), "z", 12.0, 1],
	"con_bac_1": [Vector2(-12, -14), Vector2(0, -1), "z", -23.6, -1], "con_bac_2": [Vector2(5.8, -10), Vector2(0, -1), "z", -23.8, -1], "con_bac_3": [Vector2(28, -14), Vector2(0, -1), "z", -23.4, -1], "con_tay_nam": [Vector2(-34, 6), Vector2(-0.5, 0.8), "z", 13.6, 1], "con_dong_nam": [Vector2(30, 8), Vector2(0.3, 0.9), "z", 15.4, 1],
	"hoc_nam": [Vector2(0, 33), Vector2(0, 1), "z", 39.4, 1], "hoc_tay": [Vector2(-10, 32), Vector2(-1, 0), "x", -20.6, -1], "hoc_dong": [Vector2(10, 32), Vector2(1, 0), "x", 20.2, 1], "mep_dong": [Vector2(43, 1.6), Vector2(1, 0), "x", 49.0, 1], "tay_nam_cong": [Vector2(-50, 0), Vector2(-0.6, 0.8), "x", -54.6, -1],
}
const CAO := [[Vector2(0, 4), 0.0], [Vector2(-42, -6.6), 0.0], [Vector2(40, -10.6), 0.0], [Vector2(0, 32), 0.0]]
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
			for v in [[Vector2(-1, 0), Vector2(-46, -6), "HoangSa"], [Vector2(1, 0), Vector2.ZERO, "ConCatHat"], [Vector2(1, 0), Vector2(47, -12), "PheTichCoQuoc"], [Vector2(-1, 0), Vector2.ZERO, "ConCatHat"]]:      # sang từng bên rồi đi ngược lại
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
		"tranh":      # đi hết đường tránh phía nam: không con nào đuổi, không mất máu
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
			_kiem("đường tránh: mất %d máu, quái đuổi: %s" % [int(m0 - nv.mau), duoi.keys()], nv.mau == m0 and duoi.is_empty())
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
