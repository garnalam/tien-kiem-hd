extends SceneTree
## Đi thử Rừng Thông Núi bằng phím như người chơi: lên tới cửa đá, bậc đá phía đông, khe núi phía bắc, xuống hố đất sét; vách phải chặn; cổng nam hai chiều với Thạch Sơn Phái, ba cổng khóa không đi được, bấm vào ai cũng có lời thoại riêng.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_rung_thong_nui.gd -- loi|chan|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/tho/rung_thong_nui/rung_thong_nui.tscn"
const LOI := {
	"nam_len_cua": [Vector2(0, 39), Vector2(0, 28), Vector2(0, 16), Vector2(1, 2), Vector2(2, -12), Vector2(2.6, -22), Vector2(2.6, -27.6)],
	"them_cua_hai_ben": [Vector2(2.6, -22), Vector2(2.6, -28), Vector2(-2.6, -28), Vector2(7.4, -28.2)],
	"dong": [Vector2(1, 6), Vector2(12, 6.4), Vector2(21, 5), Vector2(27, 1), Vector2(33, -4), Vector2(37, -9.6), Vector2(42, -14.6)],
	"bac_khe": [Vector2(1, -8), Vector2(-8, -13), Vector2(-17, -17), Vector2(-21, -23), Vector2(-21, -32), Vector2(-20, -39)],
	"xuong_ho_dat": [Vector2(0, 14), Vector2(-9, 15.6), Vector2(-18, 16.4), Vector2(-24, 14.6), Vector2(-26, 11), Vector2(-34, 11.6)],
	"rung_tay": [Vector2(-10, 4), Vector2(-18.6, -3.8), Vector2(-27, -10), Vector2(-37, -9.4)], "nam_dong": [Vector2(2, 26), Vector2(12.4, 25.4), Vector2(25, 32.4), Vector2(31, 34)], "nam_tay": [Vector2(-2, 32), Vector2(-16, 33.6), Vector2(-28, 34.4)],
	"rung_dong_bac": [Vector2(10, -10), Vector2(17, -12), Vector2(26, -13.6)], "rung_dong": [Vector2(13, 11), Vector2(20, 14), Vector2(31, 16), Vector2(39, 15.6)], "tang_1_nam": [Vector2(29, -.6), Vector2(33, 3), Vector2(38, 1.2)], "tang_2": [Vector2(40, -12.6), Vector2(41.6, -17.8)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"cua_da": [Vector2(2.6, -28), Vector2(0, -1), "z", -30.4, -1], "tuong_canh_cua_tay": [Vector2(-7, -24), Vector2(0, -1), "z", -27, -1], "vach_bac_tay": [Vector2(-38, -17.6), Vector2(0, -1), "z", -22, -1], "vach_bac_dong": [Vector2(24, -21.6), Vector2(0, -1), "z", -26, -1],
	"tang_1_tu_nam": [Vector2(32, 10.4), Vector2(0, -1), "z", 7.4, -1], "tang_1_roi_nam": [Vector2(33, 6), Vector2(0, 1), "z", 8.6, 1], "tang_1_tu_tay": [Vector2(27.6, -10), Vector2(1, 0), "x", 33.4, 1], "tang_2_tu_nam": [Vector2(42, -1), Vector2(0, -1), "z", -4.4, -1], "tang_2_roi_nam": [Vector2(41, -7), Vector2(0, 1), "z", -3.4, 1],
	"ho_tu_nam": [Vector2(-33, 23), Vector2(0, -1), "z", 20.4, -1], "ho_tu_bac": [Vector2(-34, 2.6), Vector2(0, 1), "z", 6, 1], "trong_ho_len_tay": [Vector2(-38, 14.4), Vector2(-1, 0), "x", -44.4, -1], "trong_ho_len_nam": [Vector2(-30, 18), Vector2(0, 1), "z", 21.8, 1],
	"khe_sang_tay": [Vector2(-21, -34), Vector2(-1, 0), "x", -24.2, -1], "khe_sang_dong": [Vector2(-21, -34), Vector2(1, 0), "x", -17.4, 1], "mep_tay": [Vector2(-42, 12 + 22), Vector2(-1, 0), "x", -48, -1], "mep_nam": [Vector2(-20, 39), Vector2(0, 1), "z", 43.4, 1], "mep_dong": [Vector2(44, 28.6), Vector2(1, 0), "x", 48.4, 1],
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
		nv.mau = 1000.0      # quái cắn dọc đường không làm hỏng bài thử lối đi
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

func _ra(h: Vector2) -> void:
	_di(h)
	for i in 400:
		await physics_frame
		if root.get_node("ChuyenCanh").dang: break
	_di(Vector2.ZERO)

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi"
	change_scene_to_file(CANH)
	if not await _cho_canh("RungThongNui"): print("<<< SAI không mở được map"); quit(1); return
	if phan == "loi":
		if OS.get_cmdline_user_args().has("khong_quai"):      # tắt quái để biết chắc kẹt vì vật cản hay vì bị húc
			current_scene.get_node("ChienDau").process_mode = Node.PROCESS_MODE_DISABLED
			for q in current_scene.get_node("ChienDau").get_children(): q.queue_free()
		for t in LOI:
			var q: Array = LOI[t]
			nv.position = Vector3(q[0].x, MatCao.cao_tai(q[0].x, q[0].y) + 0.1, q[0].y)
			await physics_frame
			var ok := true
			for d in q.slice(1):
				if not await _toi(d): ok = false; _kiem(t, false, "kẹt ở %s khi tới %s" % [_p(), d]); break
			if ok: _kiem(t, true)
	elif phan == "chan":
		for t in CHAN:
			var q: Array = CHAN[t]
			nv.position = Vector3(q[0].x, MatCao.cao_tai(q[0].x, q[0].y) + 0.1, q[0].y)
			await physics_frame
			for i in 150:
				_di(q[1])
				await physics_frame
			_di(Vector2.ZERO)
			var v: float = _p().x if q[2] == "x" else _p().y
			_kiem(t, (v - q[3]) * q[4] < 0.0 and _p().distance_to(q[0]) > 0.2, "dừng ở %s" % _p())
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
		_kiem("đủ 5 người, ai cũng có lời", so == 5 and loi == 0, str(so))
	elif phan == "cong":
		for k in [["Bac", Vector2(-20.2, -38.6), Vector2(0, -1)], ["Dong", Vector2(43.4, -15.6), Vector2(0.94, -0.34)], ["CuaDa", Vector2(2.6, -27.4), Vector2(0, -1)]]:
			nv.position = Vector3(k[1].x, MatCao.cao_tai(k[1].x, k[1].y) + 0.1, k[1].y)
			for i in 150:
				_di(k[2])
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("cổng %s còn khóa" % k[0], current_scene.name == "RungThongNui" and not root.get_node("ChuyenCanh").dang, str(_p()))
		nv.position = Vector3(0, 2.1, 38)
		await physics_frame
		await _ra(Vector2(0, 1))
		_kiem("rừng -> Thạch Sơn Phái", await _cho_canh("ThachSonPhai"))
		_kiem("đứng ở lối bắc Thạch Sơn", _p().distance_to(Vector2(18, -33.6)) < 1.8, str(_p()))
		await _ra(Vector2(0, -1))
		_kiem("Thạch Sơn Phái -> rừng", await _cho_canh("RungThongNui"))
		_kiem("đứng ở lối nam của rừng", _p().distance_to(Vector2(0, 38.4)) < 1.8, str(_p()))
		_kiem("đi tiếp vào rừng", await _toi(Vector2(0, 30)), str(_p()))
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
