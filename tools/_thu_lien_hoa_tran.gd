extends SceneTree
## Đi thử Liên Hoa trấn bằng phím như người chơi: mọi lối phải thông, mép nước và nhà phải chặn, cổng đông hai chiều, hai cổng khóa không đi được, bấm vào ai cũng có lời thoại riêng.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_lien_hoa_tran.gd -- loi|chan|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/thuy/lien_hoa_tran/lien_hoa_tran.tscn"
const LOI := {
	"dong_vao_giua": [Vector2(38, -0.3), Vector2(33.6, 0.8), Vector2(31, 3.4), Vector2(18, 3.8), Vector2(12, 3), Vector2(0, 2)],
	"bac_xuong_ben": [Vector2(0, -28), Vector2(0, -10), Vector2(0, 12), Vector2(0, 21), Vector2(0, 23)],
	"len_mieu": [Vector2(35.2, 0.4), Vector2(35.2, -9), Vector2(35.2, -17.4)],
	"nha_ong_lao": [Vector2(0, 15.7), Vector2(12, 15.7), Vector2(20.4, 15.9), Vector2(23, 17.6), Vector2(29, 17.8)],
	"vong_tay": [Vector2(0, 15.7), Vector2(-14, 15.8), Vector2(-16, 17.9), Vector2(-30, 17.9), Vector2(-34, 17), Vector2(-34.2, 12.4), Vector2(-34.2, 6), Vector2(-33.8, 3), Vector2(-24, 3.2), Vector2(-14, 2), Vector2(0, 1.4)],
	"quan_tro": [Vector2(-9, -6), Vector2(-9, -10.6), Vector2(-14, -10), Vector2(-24, -9.9)],
	"xuong_thuyen": [Vector2(8, -6), Vector2(8, -10.4), Vector2(16, -9.9), Vector2(22, -9.9)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"quang_truong_bac": [Vector2(-5.4, -8), Vector2(0, -1), "z", -10.2, -1], "quang_truong_dong": [Vector2(12, 8), Vector2(1, 0), "x", 14.2, 1], "quang_truong_tay": [Vector2(-12, 8), Vector2(-1, 0), "x", -14.2, -1],
	"cau_dong_nam": [Vector2(39, 0), Vector2(0, 1), "z", 2.6, 1], "cau_dong_bac": [Vector2(39, 0), Vector2(0, -1), "z", -3.2, -1], "ben_nam": [Vector2(5, 23), Vector2(0, 1), "z", 25.2, 1], "bac_thang": [Vector2(0, 22), Vector2(0, 1), "z", 25.4, 1], "ben_dong": [Vector2(4, 22.6), Vector2(1, 0), "x", 7.8, 1],
	"loi_bac_tay": [Vector2(0, -20), Vector2(-1, 0), "x", -3.4, -1], "dau_loi_bac": [Vector2(1.6, -27), Vector2(0, -1), "z", -30.4, -1], "cau_mieu_tay": [Vector2(35.2, -9), Vector2(-1, 0), "x", 33.4, -1], "mieu_dong": [Vector2(37.4, -17.2), Vector2(1, 0), "x", 41.4, 1], "mieu_nha": [Vector2(35.2, -18), Vector2(0, -1), "z", -20.4, -1],
	"quan_tro_nha": [Vector2(-21, -11), Vector2(0, -1), "z", -14.2, -1], "hang_sen_nha": [Vector2(-22, 17.4), Vector2(0, -1), "z", 13.8, -1], "hang_sen_nam": [Vector2(-22, 17), Vector2(0, 1), "z", 19.6, 1], "nha_dan": [Vector2(22, 3.4), Vector2(0, -1), "z", -1.2, -1], "nha_lao": [Vector2(28, 17), Vector2(0, -1), "z", 13.8, -1], "lao_dong": [Vector2(34.6, 17.6), Vector2(1, 0), "x", 37.8, 1],
	"thuyen_dong_do": [Vector2(16, -10), Vector2(0, -1), "z", -12.6, -1], "cau_lao_nam": [Vector2(12, 15.8), Vector2(0, 1), "z", 17.6, 1], "cau_sen_bac": [Vector2(-8, 15.8), Vector2(0, -1), "z", 13.8, -1], "gian_phoi": [Vector2(-30.8, 3), Vector2(0, -1), "z", 0.2, -1],
}
var nv: CharacterBody3D
var loi := 0

func _di(h: Vector2) -> void:
	for t in [["ui_left", -h.x], ["ui_right", h.x], ["ui_up", -h.y], ["ui_down", h.y]]:
		if t[1] > 0.01: Input.action_press(t[0], t[1])
		else: Input.action_release(t[0])

func _p() -> Vector2:
	return Vector2(nv.position.x, nv.position.z)

func _toi(d: Vector2) -> bool:
	var het: float = _p().distance_to(d) / 3.0 + 2.5
	while het > 0.0 and _p().distance_to(d) > 0.5:
		_di((d - _p()).normalized())
		await physics_frame
		het -= 1.0 / 60.0
	_di(Vector2.ZERO)
	return _p().distance_to(d) <= 0.8

func _kiem(ten: String, ok: bool, them := "") -> void:
	if not ok: loi += 1
	print("%s %s %s" % ["ĐẠT " if ok else "<<< SAI", ten, them])

func _cho_canh(ten: String) -> bool:
	for i in 900:
		await physics_frame
		if current_scene != null and current_scene.name == ten and not root.get_node("ChuyenCanh").dang: break
	if current_scene == null or current_scene.name != ten: return false
	nv = current_scene.get_node("NhanVat")
	for i in 30: await physics_frame
	return true

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi"
	change_scene_to_file(CANH)
	if not await _cho_canh("LienHoaTran"): print("<<< SAI không mở được map"); quit(1); return
	if phan == "loi":
		for t in LOI:
			var q: Array = LOI[t]
			nv.position = Vector3(q[0].x, 0.1, q[0].y)
			await physics_frame
			var ok := true
			for d in q.slice(1):
				if not await _toi(d): ok = false; _kiem(t, false, "kẹt ở %s khi tới %s" % [_p(), d]); break
			if ok: _kiem(t, true)
	elif phan == "chan":
		for t in CHAN:
			var q: Array = CHAN[t]
			nv.position = Vector3(q[0].x, 0.1, q[0].y)
			await physics_frame
			for i in 150:
				_di(q[1])
				await physics_frame
			_di(Vector2.ZERO)
			var v: float = _p().x if q[2] == "x" else _p().y
			_kiem(t, (v - q[3]) * q[4] < 0.0 and nv.position.y > -0.3 and _p().distance_to(q[0]) > 0.2, "dừng ở %s" % _p())
	elif phan == "nguoi":
		var so := 0
		var LT = load("res://ui/hoi_thoai/loi_thoai.gd")
		for n in current_scene.get_children():
			if n.get_script() and String(n.get_script().resource_path).ends_with("nguoi_cho.gd"):
				so += 1
				if not LT.NGUOI.has(String(n.name)): _kiem("lời thoại", false, n.name)
				elif not ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % LT.NGUOI[String(n.name)].cd): _kiem("chân dung", false, n.name)
				else:
					for d in LT.NGUOI[String(n.name)]:
						if d in ["ten", "cd"]: continue
						for c in LT.NGUOI[String(n.name)][d].chon:
							if c[2] != "" and not LT.NGUOI[String(n.name)].has(c[2]): _kiem("đoạn kế", false, "%s %s" % [n.name, c[2]])
		_kiem("đủ 20 người, ai cũng có lời", so == 20 and loi == 0, str(so))
	elif phan == "cong":
		for k in [["Bac", Vector2(0, -27), Vector2(0, -1)], ["Nam", Vector2(0, 23), Vector2(0, 1)]]:
			nv.position = Vector3(k[1].x, 0.1, k[1].y)
			for i in 150:
				_di(k[2])
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("cổng %s còn khóa" % k[0], current_scene.name == "LienHoaTran" and not root.get_node("ChuyenCanh").dang)
		nv.position = Vector3(37, 0.1, -0.3)
		await physics_frame
		_di(Vector2(1, 0))
		for i in 200:
			await physics_frame
			if root.get_node("ChuyenCanh").dang: break
		_di(Vector2.ZERO)
		_kiem("trấn -> Liên Hoa Trạch", await _cho_canh("LienHoaTrach"), str(_p()) if is_instance_valid(nv) else "")
		_kiem("đứng ở cầu tây Liên Hoa Trạch", _p().distance_to(Vector2(-40.6, -0.6)) < 1.5, str(_p()))
		_di(Vector2(-1, 0))
		for i in 400:
			await physics_frame
			if root.get_node("ChuyenCanh").dang: break
		_di(Vector2.ZERO)
		_kiem("Liên Hoa Trạch -> trấn", await _cho_canh("LienHoaTran"))
		_kiem("đứng ở cầu đông của trấn", _p().distance_to(Vector2(37.8, -0.3)) < 1.5, str(_p()))
		_kiem("đi tiếp vào trấn", await _toi(Vector2(34, 0.6)), str(_p()))
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
