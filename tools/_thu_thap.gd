extends SceneTree
## Đi thử Tháp Thiết Vệ bằng phím như người chơi: ba tầng, tường chặn đúng chỗ, thang lên xuống, cổng hai chiều với Doanh Trại, ai cũng có lời.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_thap.gd -- loi1|loi2|loi3|chan1|chan2|chan3|cong|nguoi   (chạy các phần cùng lúc cho nhanh)
const CANH := "res://canh/kim/thap_thiet_ve/thap_thiet_ve%s.tscn"
const LOI := {
	"len_thang": [Vector2(0, 16.4), Vector2(0, 11), Vector2(0, 3), Vector2(8, -6.6), Vector2(8, -11), Vector2(8, -14)],
	"xuong_thang": [Vector2(8, -14), Vector2(8, -8), Vector2(0, 2), Vector2(0, 15)],
	"hong_tay": [Vector2(0, 2), Vector2(-12, 2), Vector2(-18, 2), Vector2(-18, -6), Vector2(-18, 9), Vector2(-15, 11), Vector2(0, 11)],
	"hong_dong": [Vector2(0, 2), Vector2(12, 2), Vector2(18, 2), Vector2(18, -6), Vector2(18, 9), Vector2(15, 11), Vector2(0, 11)],
}
const LOI3 := {
	"vong_san_tay": [Vector2(0, 16.4), Vector2(0, 11), Vector2(-12, 10.6), Vector2(-12.4, -2), Vector2(-11.6, -7), Vector2(-3, -6.4 + 0.2)],
	"vong_san_dong": [Vector2(0, 11), Vector2(12, 10.6), Vector2(12.2, -2), Vector2(11.6, -7), Vector2(3, -6.2)],
	"len_san": [Vector2(0, 11), Vector2(0, 4), Vector2(-8, 0), Vector2(8, 0)],
	"hai_hong": [Vector2(0, 11), Vector2(-19, 11.4), Vector2(-19, -8), Vector2(-19, 2), Vector2(19, 2), Vector2(19, -8)],
}
## Từ chỗ đứng, bấm mãi một hướng: không được vượt quá mốc.
const CHAN := {
	"tuong_bac": [Vector2(-22, -8), Vector2(0, -1), "z", -12.4, -1],
	"tuong_tay": [Vector2(-20, 4), Vector2(-1, 0), "x", -24.8, -1],
	"tuong_dong": [Vector2(20, 4), Vector2(1, 0), "x", 24.8, 1],
	"goc_tay_bac": [Vector2(-20, -10), Vector2(-1, 0), "x", -22.8, -1],
	"goc_dong_nam": [Vector2(20, 11.2), Vector2(1, 0), "x", 22.8, 1],
	"tuong_nam_tay": [Vector2(-10, 10), Vector2(0, 1), "z", 14.4, 1],
	"tuong_nam_dong": [Vector2(9, 10), Vector2(0, 1), "z", 14.4, 1],
	"cua_nam_tay": [Vector2(0, 15.6), Vector2(-1, 0), "x", -3, -1],
	"loi_da_dong": [Vector2(0, 17.4), Vector2(1, 0), "x", 3.1, 1],
}
const CHAN_THANG := {
	"ma_thang_tay": [Vector2(8, -13.4), Vector2(-1, 0), "x", 5, -1],
	"ma_thang_dong": [Vector2(8, -13.4), Vector2(1, 0), "x", 11, 1],
	"canh_thang": [Vector2(2.4, -9), Vector2(0, -1), "z", -12, -1],
}
const CHAN_BUC := {1: [Vector2(-14, -6.6), Vector2(0, -1), "z", -8, -1], 2: [Vector2(-11, -7), Vector2(0, -1), "z", -9.6, -1], 3: [Vector2(-6, -6.2), Vector2(0, -1), "z", -8, -1]}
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

func _mo(t: int) -> bool:
	change_scene_to_file(CANH % ("" if t == 1 else "_%d" % t))
	return await _cho_canh("ThapThietVe" + ("" if t == 1 else str(t)))

func _dat(p: Vector2) -> void:
	nv.position = Vector3(p.x, MatCao.cao_tai(p.x, p.y) + 0.1, p.y)
	await physics_frame

func _initialize() -> void:
	var phan: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() else "loi1"
	var t := int(phan.right(1)) if phan.right(1).is_valid_int() else 1
	if not await _mo(t): print("<<< SAI không mở được map"); quit(1); return
	if phan.begins_with("loi") or phan.begins_with("chan"):
		for n in current_scene.get_node("Cong").get_children(): n.free()       # bài thử đường đi không được sang map khác
	if phan.begins_with("loi"):
		var L: Dictionary = LOI3 if t == 3 else LOI
		for k in L:
			await _dat(L[k][0])
			var ok := true
			for d in L[k].slice(1):
				if not await _toi(d): ok = false; _kiem(k, false, "kẹt ở %s khi tới %s" % [_p(), d]); break
			if ok: _kiem(k, true, "cao %.2f" % nv.position.y)
	elif phan.begins_with("chan"):
		var L := CHAN.duplicate()
		if t < 3: L.merge(CHAN_THANG)
		L["buc"] = CHAN_BUC[t]
		for k in L:
			var q: Array = L[k]
			await _dat(q[0])
			for i in 150:
				_di(q[1])
				await physics_frame
			_di(Vector2.ZERO)
			var v: float = _p().x if q[2] == "x" else _p().y
			_kiem(k, (v - q[3]) * q[4] < 0.0 and _p().distance_to(q[0]) > 0.2, "dừng ở %s" % _p())
	elif phan == "nguoi":
		var so := 0
		var LT = load("res://ui/hoi_thoai/loi_thoai.gd")
		for tang in [1, 2, 3]:
			if tang > 1: await _mo(tang)
			for n in current_scene.get_children():
				if n.get_script() and String(n.get_script().resource_path).ends_with("nguoi_cho.gd"):
					so += 1
					var ten := String(n.name)
					if not LT.NGUOI.has(ten): _kiem("lời thoại", false, ten); continue
					if not ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % LT.NGUOI[ten].cd): _kiem("chân dung", false, ten)
					for d in LT.NGUOI[ten]:
						if d in ["ten", "cd"]: continue
						for c in LT.NGUOI[ten][d].chon:
							if c[2] != "" and not LT.NGUOI[ten].has(c[2]): _kiem("đoạn kế", false, "%s %s" % [ten, c[2]])
		_kiem("đủ 4 người, ai cũng có lời", so == 4 and loi == 0, str(so))
	elif phan == "cong":
		await _dat(Vector2(0, 15.6))
		await _ra(Vector2(0, 1))
		_kiem("Tháp -> Doanh Trại", await _cho_canh("DoanhTrai"))
		_kiem("đứng trước cửa tháp ở Doanh Trại", _p().distance_to(Vector2(40, -1.2)) < 1.8, str(_p()))
		_kiem("đi tiếp vào trại được", await _toi(Vector2(40, 2.6)) and await _toi(Vector2(28, 2.6)), str(_p()))
		_kiem("quay lại sân tháp được", await _toi(Vector2(40, 2.6)), str(_p()))
		await _ra(Vector2(0, -1))
		_kiem("Doanh Trại -> Tháp", await _cho_canh("ThapThietVe"))
		_kiem("đứng trong cửa nam", _p().distance_to(Vector2(0, 13.4)) < 1.2, str(_p()))
		for k in ["ThapThietVe2", "ThapThietVe3"]:
			await _toi(Vector2(0, 9)); await _toi(Vector2(8, -6.6))
			await _ra(Vector2(0, -1))
			_kiem("lên " + k, await _cho_canh(k))
			_kiem("đứng ở cửa nam", _p().distance_to(Vector2(0, 16)) < 1.8, str(_p()))
		for k in ["ThapThietVe2", "ThapThietVe"]:
			if k == "ThapThietVe": await _toi(Vector2(8, -6)); await _toi(Vector2(0, 9))
			await _ra(Vector2(0, 1))
			_kiem("xuống " + k, await _cho_canh(k))
			_kiem("đứng trên thang", _p().distance_to(Vector2(8, -12.9)) < 1.8, "%s cao %.2f" % [_p(), nv.position.y])
	print("XONG %s: %d lỗi" % [phan, loi])
	quit(1 if loi else 0)
