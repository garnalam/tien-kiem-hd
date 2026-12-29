extends SceneTree
## Đi thử Kiếm Trủng: Chân Núi bằng phím như người chơi: lối phải thông, vực và vách phải chặn, độ cao trên bậc, cầu, đảo phải đúng.
## Godot --headless --path . --script tools/_thu_kiem_trung_chan.gd -- loi|chan|cong|quai   (chạy bốn phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn"
const LOI := {
	"dong_len_chieu_nghi": [Vector2(41, -6), Vector2(30, -6), Vector2(14, -5), Vector2(2, -7), Vector2(0, -15), Vector2(0, -27), Vector2(2, -29.6)],
	"cau_treo_ra_dao": [Vector2(2, -29.6), Vector2(8, -29.6), Vector2(20.8, -30), Vector2(28, -30), Vector2(28, -28), Vector2(20.8, -30), Vector2(8, -29.6), Vector2(1, -29.4), Vector2(0, -20), Vector2(0, -12)],
	"vao_nha": [Vector2(2, -7), Vector2(-14, -3), Vector2(-27.8, -5.2)],
	"nam": [Vector2(2, -5), Vector2(4, 8), Vector2(4, 20)],
	"vong_tay_nam": [Vector2(4, 20), Vector2(-9, 17), Vector2(-17, 17), Vector2(-23.6, 16.8), Vector2(-25, 9.6), Vector2(-29, 4.6), Vector2(-28, 0)],
	"vong_dong_nam": [Vector2(4, 20), Vector2(17, 17), Vector2(22, 16.5), Vector2(30, 15.6), Vector2(36, 14.6), Vector2(36.4, 8), Vector2(26, 6), Vector2(24, 0)],
}
## tên: chỗ đứng, hướng đi, trục phải bị chặn, giá trị không được vượt qua, 1 = không được lớn hơn, -1 = không được nhỏ hơn
const CHAN := {
	"vuc_giua": [Vector2(24, -12), Vector2(0, -1), "z", -17.0, -1], "vuc_dong": [Vector2(40, -8), Vector2(0, -1), "z", -15.4, -1], "vuc_canh_bac": [Vector2(11, -12), Vector2(0, -1), "z", -17.6, -1],
	"vach_bac": [Vector2(-14, -14), Vector2(0, -1), "z", -19.6, -1], "nha": [Vector2(-33, -4), Vector2(0, -1), "z", -7.4, -1], "sau_nha": [Vector2(-18, -14), Vector2(-1, 0.02), "x", -23.0, -1], "goc_tay_bac": [Vector2(-40.4, -4), Vector2(0, -1), "z", -12.6, -1],
	"bac_mep_tay": [Vector2(0, -21), Vector2(-1, 0), "x", -4.0, -1], "bac_mep_dong": [Vector2(0, -21), Vector2(1, 0), "x", 4.0, 1], "chieu_nghi_nam": [Vector2(6, -29.6), Vector2(0, 1), "z", -26.6, 1], "chieu_nghi_bac": [Vector2(6, -29.6), Vector2(0, -1), "z", -32.2, -1], "chieu_nghi_dong": [Vector2(6, -28), Vector2(1, 0), "x", 9.2, 1], "chieu_nghi_tay": [Vector2(0, -29), Vector2(-1, 0), "x", -4.6, -1],
	"cau_nam": [Vector2(14, -29.8), Vector2(0, 1), "z", -28.4, 1], "cau_bac": [Vector2(14, -29.8), Vector2(0, -1), "z", -31.4, -1], "dao_nam": [Vector2(28, -28), Vector2(0, 1), "z", -24.4, 1], "dao_bac": [Vector2(27, -32.4), Vector2(0, -1), "z", -36.2, -1], "dao_dong": [Vector2(30.6, -29), Vector2(1, 0), "x", 35.4, 1], "dao_tay_nam": [Vector2(23, -29), Vector2(-0.5, 1), "z", -24.6, 1],
	"mep_tay": [Vector2(-38, 8), Vector2(-1, 0), "x", -44.6, -1], "mep_nam": [Vector2(4, 24), Vector2(0, 1), "z", 29.6, 1], "mep_dong": [Vector2(39, 13), Vector2(1, 0), "x", 45.0, 1],
}
## chỗ đứng: độ cao phải có
const CAO := [[Vector2(0, -8), 0.0], [Vector2(0, -21.2), 3.0], [Vector2(2, -29.6), 6.0], [Vector2(8.4, -29.6), 6.0], [Vector2(14.5, -29.8), 5.4], [Vector2(20.5, -30), 6.0], [Vector2(28, -30), 6.0], [Vector2(0, -33.4), 6.7]]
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
	if phan != "quai":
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
			await _dat(Vector2(0, -30))
			_di(Vector2(0, -1))
			for i in 900: await physics_frame
			_di(Vector2.ZERO)
			for i in 240: await physics_frame
			print("CỔNG BẮC (khóa): đứng ở %s, cảnh %s" % [nv.position.snapped(Vector3(.1, .1, .1)), current_scene.name])
			if current_scene.name != "KiemTrungChanNui" or nv.position.z < -38.0: loi += 1
			for v in [[Vector2(1, 0), Vector2(41, -6.4), "ChienTruongCo"], [Vector2(0, -1), Vector2.ZERO, "KiemTrungChanNui"]]:      # sang đông rồi đi ngược lại
				if v[1] != Vector2.ZERO: await _dat(v[1])
				else: await _dat(Vector2(-34.7, -11))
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
		"quai":
			nv.mau = 9999999.0
			var ds := []
			for q in current_scene.get_node("ChienDau").get_children():
				if "loai" in q: ds.append(q)
			print("số bóng kiếm ", ds.size())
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
				print("QUÁI ở %s cao %.1f: %s sau %.1f giây" % [Vector2(n.x, n.z), q.position.y, "đánh trúng người" if ok else "<<< KHÔNG ĐÁNH ĐƯỢC", i / 60.0])
				if not ok: loi += 1
				q.trung_don(99999.0, Vector3(0.1, 0, 0)) if q.has_method("trung_don") else null
				for j in 30: await physics_frame
	print("PHẦN %s: SỐ LỖI %d" % [phan, loi])
	quit()
