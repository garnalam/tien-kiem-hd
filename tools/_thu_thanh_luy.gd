extends SceneTree
## Đi thử Thành Lũy Hắc Biên bằng phím như người chơi: từ trại lên bậc, qua cổng lớn ra chiến trường; hai bức tường chặn đúng chỗ; cổng hai chiều với Doanh Trại; ai cũng có lời.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_thanh_luy_hac_bien.gd -- loi|chan|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/thanh_luy_hac_bien/thanh_luy_hac_bien.tscn"
const LOI := {
	"nam_len_cong": [Vector2(0, 46), Vector2(0, 34), Vector2(0, 28), Vector2(0, 22), Vector2(0, 14), Vector2(0, 4), Vector2(0, -6), Vector2(0, -20), Vector2(0, -34), Vector2(0, -46.4)],
	"xuong_lai": [Vector2(0, -20), Vector2(0, -6), Vector2(0, 8), Vector2(0, 18), Vector2(0, 25), Vector2(0, 33), Vector2(0, 45)],
	"san_tuong_tay": [Vector2(0, 14), Vector2(-10, 16.6), Vector2(-22, 16.6), Vector2(-35, 16)],
	"san_tuong_dong": [Vector2(0, 14), Vector2(10, 16.6), Vector2(22, 16.6), Vector2(38, 15), Vector2(43, 14.6)],
	"lo_ren": [Vector2(0, 42), Vector2(-10, 38), Vector2(-18, 35.4), Vector2(-29, 35.6)],
	"trai_leu": [Vector2(0, 40), Vector2(8, 40), Vector2(16, 38.4), Vector2(22, 36.6)],
	"bai_tay": [Vector2(0, -12), Vector2(-8, -15.6), Vector2(-28, -15), Vector2(-38, -16)],
	"bai_dong": [Vector2(0, -12), Vector2(12, -15.6), Vector2(28, -16), Vector2(38, -16)],
	"bai_tay_bac": [Vector2(0, -30), Vector2(-14, -31), Vector2(-26, -36), Vector2(-35, -41)],
	"bai_dong_bac": [Vector2(0, -30), Vector2(14, -31), Vector2(26, -36), Vector2(35, -41)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"tuong_tu_nam_tay": [Vector2(-14, 10), Vector2(0, -1), "z", 4.4, -1],
	"tuong_tu_nam_dong": [Vector2(20, 10), Vector2(0, -1), "z", 4.4, -1],
	"tuong_tu_bac_tay": [Vector2(-24, -12), Vector2(0, 1), "z", -1, 1],
	"tuong_tu_bac_dong": [Vector2(24, -12), Vector2(0, 1), "z", -1, 1],
	"lan_can_tay": [Vector2(-20, 18), Vector2(0, 1), "z", 21, 1],
	"lan_can_dong": [Vector2(20, 18), Vector2(0, 1), "z", 21, 1],
	"tuong_ke_tay": [Vector2(-14, 27), Vector2(0, -1), "z", 21.4, -1],
	"tuong_ke_dong": [Vector2(14, 27), Vector2(0, -1), "z", 21.4, -1],
	"bac_roi_tay": [Vector2(0, 26), Vector2(-1, 0), "x", -5.4, -1],
	"bac_roi_dong": [Vector2(0, 26), Vector2(1, 0), "x", 5.4, 1],
	"cong_canh_tay": [Vector2(0, 2), Vector2(-1, 0), "x", -5.4, -1],
	"cong_canh_dong": [Vector2(0, 2), Vector2(1, 0), "x", 5.4, 1],
	"mep_tay": [Vector2(-36, -20), Vector2(-1, 0), "x", -46, -1],
	"mep_dong": [Vector2(36, -20), Vector2(1, 0), "x", 46, 1],
	"mep_bac_tay": [Vector2(-20, -42), Vector2(0, -1), "z", -50, -1],
	"mep_bac_dong": [Vector2(20, -42), Vector2(0, -1), "z", -50, -1],
	"trai_tay": [Vector2(-30, 44), Vector2(-1, 0), "x", -46, -1],
	"trai_dong": [Vector2(30, 42), Vector2(1, 0), "x", 46, 1],
	"trai_nam": [Vector2(-14, 46), Vector2(0, 1), "z", 51, 1],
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
	if not await _cho_canh("ThanhLuyHacBien"): print("<<< SAI không mở được map"); quit(1); return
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
				if String(n.name).begins_with("LinhHang"):
					if LT.cua(n).ten != "Lính Giữ Hàng": _kiem("lính đứng hàng", false, n.name)
				elif not LT.NGUOI.has(String(n.name)): _kiem("lời thoại", false, n.name)
				elif not ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % LT.NGUOI[String(n.name)].cd): _kiem("chân dung", false, n.name)
				else:
					for d in LT.NGUOI[String(n.name)]:
						if d in ["ten", "cd"]: continue
						for c in LT.NGUOI[String(n.name)][d].chon:
							if c[2] != "" and not LT.NGUOI[String(n.name)].has(c[2]): _kiem("đoạn kế", false, "%s %s" % [n.name, c[2]])
		_kiem("đủ 28 người, ai cũng có lời", so == 28 and loi == 0, str(so))
	elif phan == "cong":
		for k in [["Bac", Vector2(0, -44), Vector2(0, -1)], ["Dong", Vector2(41, 14.6), Vector2(1, 0)]]:
			nv.position = Vector3(k[1].x, MatCao.cao_tai(k[1].x, k[1].y) + 0.1, k[1].y)
			for i in 150:
				_di(k[2])
				await physics_frame
			_di(Vector2.ZERO)
			_kiem("cổng %s còn khóa" % k[0], current_scene.name == "ThanhLuyHacBien" and not root.get_node("ChuyenCanh").dang, str(_p()))
		nv.position = Vector3(0, -5.9, 46)
		await physics_frame
		await _ra(Vector2(0, 1))
		_kiem("Thành Lũy -> Doanh Trại", await _cho_canh("DoanhTrai"))
		_kiem("đứng ở cổng bắc Doanh Trại", _p().distance_to(Vector2(0, -19.2)) < 1.8, str(_p()))
		_kiem("đi tiếp xuống được", await _toi(Vector2(0, -14)), str(_p()))
		await _ra(Vector2(0, -1))
		_kiem("Doanh Trại -> Thành Lũy", await _cho_canh("ThanhLuyHacBien"))
		_kiem("đứng ở lối nam", _p().distance_to(Vector2(0, 46.6)) < 1.8, "%s cao %.2f" % [_p(), nv.position.y])
		_kiem("đi tiếp lên bậc", await _toi(Vector2(0, 25)), "%s cao %.2f" % [_p(), nv.position.y])
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
