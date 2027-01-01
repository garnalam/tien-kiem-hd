extends SceneTree
## Đi thử Đồi Bậc Thang bằng phím như người chơi: đường dốc lên đủ sáu bậc, từ đường rẽ được vào từng bậc ruộng, vách bậc phải chặn, cổng đông hai chiều với Đồng Cỏ, hai cổng khóa không đi được, bấm vào ai cũng có lời thoại riêng.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_doi_bac_thang.gd -- loi|chan|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/tho/doi_bac_thang/doi_bac_thang.tscn"
const LOI := {
	"nam_len_bac": [Vector2(-1, 39), Vector2(-1, 32), Vector2(-6, 20), Vector2(-14, 10), Vector2(-20, 2), Vector2(-20, -4), Vector2(-13, -12), Vector2(-2, -20.6), Vector2(7, -24), Vector2(7, -30), Vector2(2, -36), Vector2(1, -39)],
	"dong_vao": [Vector2(44, -5), Vector2(43.4, 8), Vector2(43, 20), Vector2(38, 30), Vector2(24, 34), Vector2(10, 34.4), Vector2(0, 34)],
	"bac_1_dong": [Vector2(-6, 18.4), Vector2(2, 17.6), Vector2(18, 17.4), Vector2(30, 17)], "bac_1_tay": [Vector2(-6.6, 18.6), Vector2(-14, 18.6), Vector2(-27, 17.4), Vector2(-40, 18)],
	"bac_2_dong": [Vector2(-16.4, 6.4), Vector2(-8, 6.4), Vector2(13, 5.4), Vector2(28, 5)], "bac_2_tay": [Vector2(-18, 5.4), Vector2(-24, 5), Vector2(-38, 4.6)],
	"bac_3_choi": [Vector2(-20, -3), Vector2(-26, -2.6), Vector2(-32, -2.2)], "bac_3_dong": [Vector2(-19, -5.6), Vector2(-10, -5.6), Vector2(3, -5.8), Vector2(17, -6.4)],
	"bac_4_dong": [Vector2(-6, -17), Vector2(2, -15.8), Vector2(15, -15.8), Vector2(27, -16)], "bac_4_tay": [Vector2(-10, -14.6), Vector2(-18, -16), Vector2(-33, -16.4)],
	"bac_5_tay": [Vector2(5.4, -25.4), Vector2(-4, -25.6), Vector2(-24, -25.4), Vector2(-38, -25)], "bac_5_dong": [Vector2(8, -25), Vector2(14, -25.6), Vector2(27, -26)],
	"len_dinh": [Vector2(5, -32.6), Vector2(-4, -35.4), Vector2(-14, -34), Vector2(-26, -32.4), Vector2(-26, -37)], "bai_nam_tay": [Vector2(-1, 35), Vector2(-14, 35), Vector2(-26, 35.6), Vector2(-36, 34)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"vach_1_len": [Vector2(18, 26.6), Vector2(0, -1), "z", 23.6, -1], "vach_1_xuong": [Vector2(18, 21.8), Vector2(0, 1), "z", 25.4, 1], "vach_1_tay": [Vector2(-25, 26), Vector2(0, -1), "z", 23, -1],
	"vach_2_len": [Vector2(12, 14.4), Vector2(0, -1), "z", 12, -1], "vach_2_xuong": [Vector2(12, 10.6), Vector2(0, 1), "z", 13.4, 1], "vach_3_len": [Vector2(12, 2), Vector2(0, -1), "z", -0.8, -1], "vach_3_xuong": [Vector2(12, -2), Vector2(0, 1), "z", 0.6, 1],
	"vach_4_len": [Vector2(9, -10), Vector2(0, -1), "z", -13, -1], "vach_4_xuong": [Vector2(9, -13.2), Vector2(0, 1), "z", -10.6, 1], "vach_5_len": [Vector2(-25, -18.6), Vector2(0, -1), "z", -21, -1], "vach_5_xuong": [Vector2(14, -23.6), Vector2(0, 1), "z", -21, 1],
	"vach_6_len": [Vector2(-10, -28), Vector2(0, -1), "z", -31.4, -1], "vach_6_xuong": [Vector2(-10, -32.8), Vector2(0, 1), "z", -29.4, 1], "dong_len_ruong": [Vector2(41, 5), Vector2(-1, 0), "x", 36, -1], "ruong_roi_dong": [Vector2(33, 5), Vector2(1, 0), "x", 38, 1],
	"choi_nha": [Vector2(-34, -2.2), Vector2(0, -1), "z", -4, -1], "dinh_bac": [Vector2(-26, -38), Vector2(0, -1), "z", -41.4, -1], "dinh_dong": [Vector2(-26, -37), Vector2(1, 0), "x", -21, 1], "mep_tay": [Vector2(-43, 18), Vector2(-1, 0), "x", -48, -1],
	"mep_nam": [Vector2(20, 38), Vector2(0, 1), "z", 43, 1], "mep_dong": [Vector2(45, 33), Vector2(1, 0), "x", 48.4, 1], "mep_bac": [Vector2(-3, -36), Vector2(0, -1), "z", -43, -1],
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
	if not await _cho_canh("DoiBacThang"): print("<<< SAI không mở được map"); quit(1); return
	if phan == "loi":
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
		for k in [["Bac", Vector2(1.2, -39), Vector2(0, -1)], ["Nam", Vector2(-1, 39), Vector2(0, 1)]]:
			nv.position = Vector3(k[1].x, MatCao.cao_tai(k[1].x, k[1].y) + 0.1, k[1].y)
			for i in 150:
				_di(k[2])
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("cổng %s còn khóa" % k[0], current_scene.name == "DoiBacThang" and not root.get_node("ChuyenCanh").dang, str(_p()))
		nv.position = Vector3(43.6, 0.1, -6)
		await physics_frame
		await _ra(Vector2(0.94, -0.34))
		_kiem("đồi -> Đồng Cỏ", await _cho_canh("DongCo"))
		_kiem("đứng ở lối tây Đồng Cỏ", _p().distance_to(Vector2(-48.6, 2)) < 1.8, str(_p()))
		_kiem("đi tiếp vào Đồng Cỏ", await _toi(Vector2(-44, 2)), str(_p()))
		await _ra(Vector2(-1, 0))
		_kiem("Đồng Cỏ -> đồi", await _cho_canh("DoiBacThang"))
		_kiem("đứng ở lối đông của đồi", _p().distance_to(Vector2(43.4, -7)) < 2.2, str(_p()))
		_kiem("đi tiếp vào đồi", await _toi(Vector2(43.4, 4)), str(_p()))
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
