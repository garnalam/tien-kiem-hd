extends SceneTree
## Đi thử Thiên Niên Lâm bằng phím như người chơi: lối phải thông, cây, vách, hồ sâu phải chặn; hươu phải hiền, gai yêu mộc phải trúng, né được, bị cây chặn.
## Godot --headless --path . --script tools/_thu_thien_nien.gd -- loi|chan|cong|quai|rieng   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/moc/thien_nien_lam/thien_nien_lam.tscn"
const LOI := {
	"vong_quanh_cay": [Vector2(17, -4), Vector2(15.7, 0.8), Vector2(12, 4.9), Vector2(6.5, 7.6), Vector2(0, 8.6), Vector2(-6.5, 7.6), Vector2(-12, 4.9), Vector2(-15.7, 0.8), Vector2(-17, -4), Vector2(-15.7, -8.8), Vector2(-12, -12.9), Vector2(-6.5, -15.6), Vector2(-0, -16.6), Vector2(6.5, -15.6), Vector2(12, -12.9), Vector2(15.7, -8.8), Vector2(17, -4)],
	"cong_bac": [Vector2(6.5, -15.6), Vector2(9, -16), Vector2(11, -22), Vector2(9.4, -30), Vector2(10, -36.6)],
	"cong_dong": [Vector2(17, -4), Vector2(28, -3.4), Vector2(43, -3)],
	"cong_tay": [Vector2(-17, -4), Vector2(-29, -3), Vector2(-43, -3)],
	"cong_nam": [Vector2(0, 8.6), Vector2(1, 18), Vector2(0, 29)],
	"bai_tay_bac": [Vector2(-12, -13), Vector2(-20, -19), Vector2(-21.6, -21)],
	"bai_dong_bac": [Vector2(13, -12.4), Vector2(20, -19), Vector2(27, -23)],
	"bai_tay_nam": [Vector2(-12, 5), Vector2(-19, 11), Vector2(-26, 15), Vector2(-27, 7), Vector2(-27, -2.8)],
	"bai_dong_nam": [Vector2(12, 5), Vector2(19, 11), Vector2(25, 15), Vector2(27, 7), Vector2(28, -3.4), Vector2(27, -15)],
	"bai_tay_bac_sang_tay": [Vector2(-27, -15), Vector2(-27, -3)],
	"vao_hoc_cay": [Vector2(0, 8.6), Vector2(0, 1.6)],
}
const CHAN := {
	"than_cay": [Vector2(0, 5), Vector2(0, -1), "z", -2.2, -1], "sau_cay": [Vector2(0, -15), Vector2(0, 1), "z", -10.4, 1], "vach_tay_tren": [Vector2(-35, -13), Vector2(-1, 0), "x", -39.4, -1], "vach_tay_duoi": [Vector2(-35.6, 11), Vector2(-1, 0), "x", -39.4, -1],
	"ho_sau": [Vector2(-31, -19.6), Vector2(0, -1), "z", -25.2, -1], "mep_nam": [Vector2(24, 26), Vector2(0, 1), "z", 30.6, 1], "mep_bac": [Vector2(28, -33), Vector2(0, -1), "z", -37.6, -1], "mep_tay": [Vector2(-39, 19), Vector2(-1, 0), "x", -44, -1], "mep_dong": [Vector2(40, 18), Vector2(1, 0), "x", 44, 1],
}
const CAO := [[Vector2(0, 8), 0.0], [Vector2(-25.4, -23.4), -0.34], [Vector2(30, 10), 0.0]]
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
			for v in [[Vector2(-40, -3), Vector2(-1, 0), "TÂY"], [Vector2(0, 26), Vector2(0, 1), "NAM"]]:
				await _dat(v[0])
				_di(v[1])
				for i in 700: await physics_frame
				_di(Vector2.ZERO)
				for i in 200: await physics_frame
				print("CỔNG %s (khóa): đứng ở %s, cảnh %s" % [v[2], nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
				if current_scene.name != "ThienNienLam": loi += 1
			for v in [[Vector2(0, -1), Vector2(10, -35), "RungTrucXanh"], [Vector2(-1, 0), Vector2.ZERO, "ThienNienLam"], [Vector2(1, 0), Vector2(41, -3), "RungTro"], [Vector2(0, -1), Vector2.ZERO, "ThienNienLam"]]:      # sang map bên rồi đi ngược lại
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
		"rieng":      # hươu hiền; gai yêu mộc trúng, né, bị chặn
			nv.mau = 9999999.0
			var h: Node3D
			var y: Node3D
			for q in current_scene.get_node("ChienDau").get_children():
				if not "loai" in q: continue
				if q.loai == "huou_trang" and h == null: h = q
				elif q.loai == "yeu_moc_rung" and y == null: y = q
				else: q.queue_free()
			_dat_quai(y, Vector2(-24, -8.6))
			h.vung = PackedFloat32Array()
			await _dat(Vector2(h.position.x + 1.6, h.position.z + 1.6))
			var m0: float = nv.mau
			for i in 2400: await physics_frame
			_kiem("hươu để yên khi người đứng cạnh 40 giây", nv.mau == m0 and h.trang_thai == h.DAO)
			h.trung_don(10.0, Vector3(-2, 0, 0))
			var i2 := 0
			while i2 < 3000 and nv.mau >= m0:
				await physics_frame
				i2 += 1
			_kiem("bị đánh thì húc lại sau %.1f giây" % (i2 / 60.0), nv.mau < m0)
			await _dat(Vector2(0, 14))
			for i in 2400: await physics_frame
			_kiem("người đi xa thì hươu về hồ, cách chỗ cũ %.1f" % h.position.distance_to(h.nha), h.trang_thai == h.DAO and h.position.distance_to(h.nha) < 3.2)
			h.queue_free()
			var o := Vector2(y.position.x, y.position.z)
			await _dat(o + Vector2(6.6, 1.5))      # đứng yên trong tầm: gai phải trúng, yêu mộc không rời chỗ
			m0 = nv.mau
			i2 = 0
			while i2 < 2400 and nv.mau >= m0:
				await physics_frame
				i2 += 1
			_kiem("gai trúng người đứng yên sau %.1f giây, cách %.1f" % [i2 / 60.0, y.position.distance_to(nv.position)], nv.mau < m0)
			_kiem("yêu mộc không đuổi theo", Vector2(y.position.x, y.position.z).distance_to(o) < 0.3)
			for i in 400: await physics_frame
			await _dat(o + Vector2(5.4, 0))
			for i in 200: await physics_frame
			m0 = nv.mau                                  # cứ thấy gai bay thì bước ngang: phải tránh được
			var ban := 0
			var cu := {}
			var con := 0
			for i in 4800:
				for g in current_scene.get_node("ChienDau").get_children():
					if g.get_script() and g.get_script().resource_path.ends_with("gai_bay.gd"):
						if not cu.has(g.get_instance_id()):
							cu[g.get_instance_id()] = true
							ban += 1
							con = 24                       # bước ngang 0,4 giây rồi dừng, lần sau bước ngược lại
				_di(Vector2(0, 1 if ban % 2 else -1) if con > 0 else Vector2.ZERO)
				con -= 1
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("né %d gai, mất %d máu" % [ban, int(m0 - nv.mau)], ban >= 3 and nv.mau == m0)
			y.position = Vector3(-6.4, 0, -12.4)          # thân cây ngàn năm chắn giữa: không được bắn xuyên
			y.nha = y.position
			await _dat(Vector2(3.4, -0.6))
			await _dat(Vector2(0.4, -0.4))
			for i in 1200: await physics_frame
			m0 = nv.mau
			for i in 2400: await physics_frame
			_kiem("thân cây che được gai", nv.mau == m0)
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
				if q.loai == "huou_trang": q.trung_don(1.0, Vector3(0.1, 0, 0))      # hươu hiền: phải đánh nó trước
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
