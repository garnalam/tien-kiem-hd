extends SceneTree
## Đi thử Kiếm Trủng: Đảo Đá Cao Nhất bằng phím như người chơi: bậc, bốn cầu, quanh trụ phải thông; mép vực, cầu, trụ, tường bắc phải chặn; cổng Chân Núi hai chiều;
## đứng ở chiếu nghỉ và lên tới đầu bậc không bị quái nào đuổi; quái nào cũng đánh được; hạ đủ bốn thầy thì trùm mới xuống, trùm chết thì phải gọi lại từ đầu.
## Godot --headless --path . --script tools/_thu_kiem_trung_dinh.gd -- loi [0-2]|chan|cong|tranh|nguoi|trum|quai [0-9]   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/kiem_trung_dinh/kiem_trung_dinh.tscn"
const LOI := {
	"len_san": [Vector2(0, 38), Vector2(0, 28), Vector2(0, 17), Vector2(0, 11), Vector2(0, 28), Vector2(0, 38)],
	"duong_tranh": [Vector2(0, 38), Vector2(-7, 36), Vector2(7, 32), Vector2(0, 28), Vector2(0, 15.4)],
	"vong_tru": [Vector2(0, 11), Vector2(8, 6), Vector2(10, 0), Vector2(8, -7), Vector2(0, -10), Vector2(-8, -7), Vector2(-10, 0), Vector2(-8, 6), Vector2(0, 11)],
	"cau_tb": [Vector2(-8, -7), Vector2(-18.4, -9.5), Vector2(-24.4, -12.55), Vector2(-30.4, -15.6), Vector2(-35.4, -17), Vector2(-39, -19.6), Vector2(-35.4, -22), Vector2(-31.6, -19)],
	"cau_db": [Vector2(8, -7), Vector2(18.4, -9.5), Vector2(24.4, -12.55), Vector2(30.4, -15.6), Vector2(35.4, -17), Vector2(38.6, -20.4), Vector2(35.4, -22), Vector2(31.6, -19)],
	"cau_tn": [Vector2(-8, 6), Vector2(-14, 5.6), Vector2(-19.6, 7.9), Vector2(-25.1, 10), Vector2(-30.4, 12.1), Vector2(-35.4, 12), Vector2(-39, 15), Vector2(-35.4, 18), Vector2(-32, 15)],
	"cau_dn": [Vector2(8, 6), Vector2(14, 5.6), Vector2(19.6, 7.9), Vector2(25.1, 10), Vector2(30.4, 12.1), Vector2(35.4, 12), Vector2(38, 14), Vector2(35.4, 18), Vector2(32, 15)],
	"truoc_lau": [Vector2(-10, 0), Vector2(-14, -9), Vector2(-7, -11.6), Vector2(0, -14.6), Vector2(7, -11.6), Vector2(14, -9), Vector2(10, 0)],
	"noi_chuyen": [Vector2(0, 38), Vector2(8.4, 36.4), Vector2(0, 30), Vector2(0, 17), Vector2(-2.2, 7.2)],
}
const CHAN := {
	"mep_tay": [Vector2(-21, 1), Vector2(-1, 0), "x", -25.6, -1], "mep_dong": [Vector2(21, 1), Vector2(1, 0), "x", 25.6, 1], "mep_nam_tay": [Vector2(-9, 14), Vector2(0, 1), "z", 19.0, 1], "mep_nam_dong": [Vector2(8.6, 13), Vector2(0, 1), "z", 19.0, 1], "bac_dinh": [Vector2(0, -13), Vector2(0, -1), "z", -17.2, -1],
	"lau_tay": [Vector2(-8.6, -12), Vector2(0, -1), "z", -15.6, -1], "lau_dong": [Vector2(8.6, -12), Vector2(0, -1), "z", -15.6, -1], "tru_nam": [Vector2(1, 9), Vector2(0, -1), "z", 3.4, -1], "tru_bac": [Vector2(0, -10), Vector2(0, 1), "z", -4.2, 1], "tru_tay": [Vector2(-10, 0), Vector2(1, 0), "x", -4.8, 1], "tru_dong": [Vector2(10, 0), Vector2(-1, 0), "x", 4.8, -1],
	"cau_tb_nam": [Vector2(-24.4, -12.55), Vector2(-0.45, 0.89), "z", -10.2, 1], "cau_tb_bac": [Vector2(-24.4, -12.55), Vector2(0.45, -0.89), "z", -14.9, -1], "cau_dn_nam": [Vector2(25.1, 10), Vector2(-0.37, 0.93), "z", 12.2, 1], "cau_dn_bac": [Vector2(25.1, 10), Vector2(0.37, -0.93), "z", 7.8, -1],
	"dao_tb_bac": [Vector2(-37, -22), Vector2(0, -1), "z", -26.4, -1], "dao_tb_tay": [Vector2(-39, -19), Vector2(-1, 0), "x", -44.4, -1], "dao_db_dong": [Vector2(38, -19), Vector2(1, 0), "x", 44.4, 1], "dao_tn_nam": [Vector2(-36, 17), Vector2(0, 1), "z", 21.6, 1], "dao_dn_nam": [Vector2(36, 17.6), Vector2(0, 1), "z", 21.6, 1], "dao_dn_tay": [Vector2(33, 17.8), Vector2(-1, 0), "x", 26.4, -1],
	"bac_tay": [Vector2(0, 23), Vector2(-1, 0), "x", -4.6, -1], "bac_dong": [Vector2(0, 23), Vector2(1, 0), "x", 4.6, 1], "chieu_tay": [Vector2(-9, 33), Vector2(-1, 0), "x", -13.8, -1], "chieu_dong": [Vector2(9, 36.6), Vector2(1, 0), "x", 13.8, 1], "chieu_bac": [Vector2(-7.4, 31), Vector2(0, -1), "z", 26.2, -1], "chieu_nam": [Vector2(-7, 37), Vector2(0, 1), "z", 41.0, 1],
}
const THAY := {"thay_gay": Vector2(-35.4, -19.4), "thay_manh": Vector2(35.4, -19.4), "thay_song": Vector2(-35.4, 14.6), "thay_lua": Vector2(35.4, 14.6)}
const CAO := [[Vector2(0, 10), 0.0], [Vector2(0, 36), -6.0], [Vector2(0, 22.9), -3.0], [Vector2(-12, 33), -6.0], [Vector2(6.6, 27.4), -6.0], [Vector2(-35.4, -17), 0.0], [Vector2(25.1, 10), 0.0]]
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
	if phan not in ["quai", "tranh", "trum"]:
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
			for v in [[Vector2(0, 1), Vector2(0, 38), "KiemTrungChanNui"], [Vector2(0, -1), Vector2.ZERO, "KiemTrungDinh"]]:      # xuống Chân Núi rồi leo ngược lên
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
			for ten in ["CoThanhLoanGiuTru", "ThamTung"]:
				var n: Node3D = current_scene.get_node(ten)
				var l: Dictionary = load("res://ui/hoi_thoai/loi_thoai.gd").NGUOI.get(ten, {})
				var thieu := []
				for k in l:
					if l[k] is Dictionary:
						for c in l[k].get("chon", []):
							if c.size() > 2 and c[0] == "hoi" and not l.has(c[2]): thieu.append(c[2])
				await _dat(Vector2(n.position.x, n.position.z + 3.4))
				var toi := await _toi(Vector2(n.position.x, n.position.z + 1.3))
				_kiem("%s: tên %s, chân dung %s, nhánh thiếu %s, tới gần %s" % [ten, l.get("ten"), l.get("cd"), thieu, _p().distance_to(Vector2(n.position.x, n.position.z))], l.size() > 3 and thieu.is_empty() and ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % l.get("cd")) and _p().distance_to(Vector2(n.position.x, n.position.z)) < 2.4)
		"tranh":      # từ chiếu nghỉ lên đầu bậc: không con nào đuổi, không mất máu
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
			_kiem("đứng nghỉ và lên bậc: mất %d máu, quái đuổi: %s" % [int(m0 - nv.mau), duoi.keys()], nv.mau == m0 and duoi.is_empty())
		"trum":      # chưa đủ bốn thầy thì chưa có trùm; đủ bốn thì có; trùm chết thì mất, phải hạ lại đủ bốn
			nv.mau = 9999999.0
			var cd: Node = current_scene.get_node("ChienDau")
			var dem := func(l: String) -> Array: return cd.get_children().filter(func(q: Node) -> bool: return "loai" in q and q.loai == l and not q.is_queued_for_deletion() and q.trang_thai != q.CHET)
			_kiem("vào map: chưa có trùm, đang chờ %s" % [cd.cho_goi.keys()], dem.call("trum_bong").is_empty() and cd.cho_goi.has("trum_bong"))
			await _dat(Vector2(0, 12))
			for lan in 2:
				for l in THAY:
					_kiem("lượt %d, trước khi hạ %s: chưa có trùm" % [lan + 1, l], dem.call("trum_bong").is_empty())
					if dem.call(l).is_empty():      # lượt sau: thả lại ngay cho khỏi chờ 90 giây, người đứng xa để nó hiện ra
						cd._tha(l, Vector3(THAY[l].x, 0, THAY[l].y))
						await create_timer(0.4).timeout
					await _dat(THAY[l] + Vector2(0, 2.4))      # phải lên tận đảo: đứng ngoài vùng thì không hạ được
					for k in 40:      # đợi thầy đang quỳ đứng dậy hẳn mới đánh được
						await create_timer(0.2).timeout
						if dem.call(l).size() and dem.call(l)[0].con_song(): break
					dem.call(l)[0].trung_don(99999.0, Vector3(0.1, 0, 0))
					await create_timer(2.6).timeout
				await _dat(Vector2(0, 12))
				var ds: Array = dem.call("trum_bong")
				_kiem("lượt %d, hạ đủ bốn thầy: trùm ra ở %s" % [lan + 1, ds[0].position.snapped(Vector3(.1, .1, .1)) if ds.size() else "không có"], ds.size() == 1)
				if ds.is_empty(): break
				var t0: Vector3 = ds[0].position
				nv.mau = 9999999.0
				for k in 9: await create_timer(1.0).timeout
				_kiem("trùm vòng qua trụ tới chỗ người: từ %s tới %s, người ở %s, trúng %d máu" % [t0.snapped(Vector3(.1, .1, .1)), ds[0].position.snapped(Vector3(.1, .1, .1)), _p(), int(9999999.0 - nv.mau)], ds[0].position.z > 4.5 and nv.mau < 9999999.0)
				ds[0].trung_don(99999.0, Vector3(0.1, 0, 0))
				await create_timer(4.0).timeout
				_kiem("lượt %d, trùm chết: %d con còn, sổ hạ %s" % [lan + 1, dem.call("trum_bong").size(), cd.da_ha.keys()], dem.call("trum_bong").is_empty() and cd.da_ha.is_empty())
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
