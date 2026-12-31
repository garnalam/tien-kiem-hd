extends SceneTree
## Đi thử Ốc Đảo trấn bằng phím như người chơi: mọi lối phải thông, bể, mương, nhà, ruộng, vách phải chặn, cổng bắc hai chiều với Lục Châu, cổng nam còn khóa, ai cũng có lời thoại riêng.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_oc_dao_tran.gd -- loi|chan|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/hoa/oc_dao_tran/oc_dao_tran.tscn"
const LOI := {
	"nam_len_bac": [Vector2(0, 26), Vector2(0, 5), Vector2(7.2, 5), Vector2(7.2, -8), Vector2(3.4, -12), Vector2(3.4, -18.4), Vector2(-4.6, -18.4), Vector2(-4.6, -27)],
	"vong_tay_qua_phien_da": [Vector2(3.4, -18.4), Vector2(0, -18.4), Vector2(-3.4, -18.4), Vector2(-3.4, -12), Vector2(-7.4, -8), Vector2(-7.4, 5), Vector2(0, 5)],
	"len_xem_nuoc": [Vector2(0, 6), Vector2(0, 2.4), Vector2(0, 1.0), Vector2(0, 5)],
	"nha_tay": [Vector2(-7.4, 0), Vector2(-20, 1.4), Vector2(-22, 2), Vector2(-39.4, 1.9), Vector2(-37.4, -4)],
	"ruong_dua": [Vector2(-22, 2), Vector2(-22.6, 13.4), Vector2(-32, 13.4)],
	"tay_bac": [Vector2(-7.4, -9), Vector2(-11, -11.4), Vector2(-28, -11.6), Vector2(-28.6, -17)],
	"hien_ba_cu": [Vector2(-14, -11), Vector2(-16, -13.2), Vector2(-16, -14.8)],
	"phoi_nho": [Vector2(7.2, -9), Vector2(11, -11.4), Vector2(30, -11.2), Vector2(37, -13)],
	"gian_dong": [Vector2(17, 1.6), Vector2(21.4, 0), Vector2(21.4, -4.6), Vector2(21.4, -9.6), Vector2(14.4, -11), Vector2(14.4, -16)],
	"nha_dong": [Vector2(7.4, 0), Vector2(17, 1.6), Vector2(37.6, 1)],
	"dong_nam": [Vector2(0, 16), Vector2(18, 16), Vector2(30, 16.4), Vector2(36.6, 17), Vector2(36.6, 12), Vector2(36, 4)],
	"cua_nha_tay_bac": [Vector2(-20, -12), Vector2(-19.9, -14.8)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"be_tay": [Vector2(-7.4, -3), Vector2(1, 0), "x", -5.0, 1], "be_dong": [Vector2(7.4, -3), Vector2(-1, 0), "x", 5.0, -1], "be_bac": [Vector2(3.4, -11), Vector2(0, 1), "z", -8.8, 1], "be_nam": [Vector2(3.4, 4), Vector2(0, -1), "z", 1.6, -1], "xuong_be": [Vector2(0, 5), Vector2(0, -1), "z", 0.3, -1],
	"muong_dong": [Vector2(3.4, -14), Vector2(-1, 0), "x", 1.4, -1], "muong_tay": [Vector2(-3.4, -15), Vector2(1, 0), "x", -1.4, 1], "tuong_dong": [Vector2(-4.6, -25), Vector2(1, 0), "x", -1.8, 1], "tuong_tay": [Vector2(-4.6, -25), Vector2(-1, 0), "x", -7.4, -1], "ngo_dong": [Vector2(5.0, -20), Vector2(0, -1), "z", -24.7, -1], "vach_tay": [Vector2(-14, -23), Vector2(0, -1), "z", -24.7, -1], "vach_dong": [Vector2(20, -23), Vector2(0, -1), "z", -24.7, -1],
	"nha_tay": [Vector2(-27.4, 0), Vector2(0, -1), "z", -2.3, -1], "nha_dong": [Vector2(30.3, 0), Vector2(0, -1), "z", -3.3, -1], "nha_tay_bac": [Vector2(-19.9, -12), Vector2(0, -1), "z", -15.7, -1], "nha_phoi": [Vector2(24.3, -11), Vector2(0, -1), "z", -15.3, -1], "nha_dong_nam": [Vector2(29.6, 16), Vector2(0, -1), "z", 12.3, -1],
	"ruong_bac": [Vector2(-33, 2), Vector2(0, 1), "z", 4.0, 1], "ruong_dong": [Vector2(-23.4, 9), Vector2(-1, 0), "x", -25.6, -1], "lac_da": [Vector2(-15.6, 0), Vector2(0, -1), "z", -2.8, -1], "cho_ngu": [Vector2(18, 21), Vector2(0, -1), "z", 18.6, -1], "quay_nho": [Vector2(23, 17), Vector2(0, -1), "z", 14.9, -1],
	"mep_tay": [Vector2(-37, 2), Vector2(-1, 0), "x", -40.6, -1], "mep_dong": [Vector2(38, 3), Vector2(1, 0), "x", 40.6, 1], "go_nam": [Vector2(-36, 22), Vector2(0, 1), "z", 26.4, 1], "go_dong_nam": [Vector2(36, 20), Vector2(0, 1), "z", 24.2, 1],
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
	if not await _cho_canh("OcDaoTran"): print("<<< SAI không mở được map"); quit(1); return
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
		_kiem("đủ 18 người, ai cũng có lời", so == 18 and loi == 0, str(so))
	elif phan == "cong":
		nv.position = Vector3(0, 0.1, 24)
		for i in 200:
			_di(Vector2(0, 1))
			await physics_frame
		_di(Vector2.ZERO)
		_kiem("cổng nam còn khóa", current_scene.name == "OcDaoTran" and not root.get_node("ChuyenCanh").dang and _p().y < 28.8, str(_p()))
		for x in [-3.4, -5.8]:
			nv.position = Vector3(x, 0.1, -26)
			await physics_frame
			_di(Vector2(0, -1))
			for i in 300:
				await physics_frame
				if root.get_node("ChuyenCanh").dang: break
			_di(Vector2.ZERO)
			_kiem("trấn -> Lục Châu, lối x = %s" % x, await _cho_canh("LucChau"), str(_p()) if is_instance_valid(nv) else "")
			_kiem("đứng ở lối nam Lục Châu", _p().distance_to(Vector2(0, 33)) < 1.5, str(_p()))
			_di(Vector2(0, 1))
			for i in 500:
				await physics_frame
				if root.get_node("ChuyenCanh").dang: break
			_di(Vector2.ZERO)
			_kiem("Lục Châu -> trấn", await _cho_canh("OcDaoTran"))
			_kiem("đứng ở lối bắc của trấn", _p().distance_to(Vector2(-4.6, -25.2)) < 1.5, str(_p()))
			_kiem("đi tiếp vào trấn", await _toi(Vector2(-4.6, -13)), str(_p()))
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
