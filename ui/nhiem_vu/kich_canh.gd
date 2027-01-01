extends "res://ui/nhiem_vu/kich_goc.gd"
## Cảnh dựng sẵn viết bằng danh sách; giữ Enter để tua nhanh. so.vai: {tên: [hình, chỗ so với so.cho, nhìn phải]}: hình "nv_..." = người biết đánh (con_roi.gd), còn lại = người trong chợ, "@bộ" = nhân vật chơi được.
## so.dung: chỗ mình đứng xem. so.dien: từng việc lần lượt:
##   ["cho", giây] ["noi", ai, chữ, giây] ["lam", ai, dáng] ["quay", ai, phải?] ["di", ai, chỗ, giây] ["hien", ai, có?]
##   ["nhat", ai, trúng ai, trúng thật?, nặng?] ["no", ai, màu, cỡ] ["vong", ai, màu, rộng] ["rung", mạnh] ["nuoc", ai] ["bui", ai]
##   ["ngo", chỗ so với so.cho] (máy quay nhìn sang) ["ho", [chữ, ...]] khán đài reo ["san", chữ, [tên nút]] người có sẵn trong bản đồ nói ["bao", chữ, giây]
##   ["bam", phím, tên phím, chữ hiện lúc bấm] đợi bấm phím ["toi", 0..1] màn tối/sáng ["trang"] chớp trắng ["chu", chỗ, chữ] chữ nổi

const ROI := preload("res://ui/nhiem_vu/con_roi.gd")
const NHANH := 4.0

var vai := {}
var cho_phim := ""
var chu: Label3D
var da_toi := false
signal khong_bao_gio      # đổi bản đồ giữa chừng thì cảnh đang diễn dừng luôn ở đó, đợi cái không bao giờ tới


func _ready() -> void:
	for t: String in so.vai:
		var v: Array = so.vai[t]
		var p: Vector3 = so.cho + v[1]
		var x: Node3D
		if str(v[0]).begins_with("nv_"):
			x = ROI.tao(v[0], p, v[2])
			add_child(x)
		else:
			x = nguoi_dien(v[0], p, "trai")
			x.phai = v[2]
		vai[t] = x
	chu = tao_chu(48)
	chu.visible = false
	khoa(true)
	if so.has("dung"):
		nv().global_position = dat(so.dung)
		nv().reset_physics_interpolation()
		nv()._quay(Vector2(signf(so.cho.x - so.dung.x) if absf(so.cho.x - so.dung.x) > 1.0 else 0.0, -1.0 if so.cho.z < so.dung.z and absf(so.cho.x - so.dung.x) <= 1.0 else 0.0))
	_ngo(so.cho)
	ChuyenCanh.bao(so.get("nhac", "(Giữ Enter để tua nhanh)"), 4.0)
	_dien()


func _exit_tree() -> void:
	super()
	if da_toi and not ChuyenCanh.dang:      # bỏ dở lúc màn đang tối thì trả lại màn sáng
		ChuyenCanh._man_toi(0.0)
	var cam := get_viewport().get_camera_3d() if is_inside_tree() else null
	if cam and "ngo_chieu" in cam:
		cam.ngo_chieu = Vector3.ZERO


func _process(delta: float) -> void:
	for t in vai:
		var x: Node3D = vai[t]
		if x and "tu_lai" in x and not x.get_meta("di", false):
			HL.buoc(x, Vector3.ZERO, 0.0, delta, false)


func _ngo(p: Vector3) -> void:
	var cam := get_viewport().get_camera_3d() if is_inside_tree() else null
	if cam and "ngo_chieu" in cam:
		cam.ngo_chieu = (p - nv().global_position) * Vector3(1, 0, 1)


func _khung() -> void:
	if is_inside_tree():
		await get_tree().process_frame
	if not is_inside_tree():
		await khong_bao_gio


func _nhip() -> float:
	return get_process_delta_time() * (NHANH if Input.is_physical_key_pressed(KEY_ENTER) else 1.0)


func _doi(giay: float) -> void:
	var t := 0.0
	while t < giay:
		await _khung()
		if may.dang_noi():
			continue
		t += _nhip()


func _lam(x: Node3D, dang: String) -> void:
	if x.has_method("lam"):
		x.lam(dang)
	elif dang == "nam":
		x.hinh.rotation.z = PI * 0.48
		x.hinh.position.y = 0.5
	elif dang == "dung":
		x.hinh.rotation.z = 0.0


func _quay(x: Node3D, phai: bool) -> void:
	if x.has_method("quay"):
		x.quay(phai)
	else:
		x.huong = "trai"
		x.phai = phai


func _den(x: Node3D, p: Vector3, giay: float) -> void:
	var tu := x.global_position
	var d := dat(p)
	if absf(d.x - tu.x) > 0.2:
		_quay(x, d.x > tu.x)
	_lam(x, "di")
	x.set_meta("di", true)
	var t := 0.0
	while t < giay:
		await _khung()
		var b := _nhip()
		t += b
		if x.has_method("lam"):
			x.global_position = dat(tu.lerp(d, minf(t / giay, 1.0)))
		else:
			HL.buoc(x, d - x.global_position, tu.distance_to(d) / giay, b)
	x.set_meta("di", false)
	_lam(x, "dung")


func _nhat(a: Node3D, b: Node3D, trung: bool, nang: bool) -> void:
	var tran: Node3D = nv().tran
	var h := signf(b.global_position.x - a.global_position.x)
	_quay(a, h > 0.0)
	if absf(b.global_position.x - a.global_position.x) > 1.9 or absf(b.global_position.z - a.global_position.z) > 0.8:
		await _den(a, b.global_position - Vector3(h * 1.7, 0, 0), 0.35)
		_quay(a, h > 0.0)
	_lam(a, "da")
	await _doi(0.45 if nang else 0.3)
	_lam(a, "danh")
	tran.no((a.global_position + b.global_position) * 0.5 + Vector3(h * 0.3, 1.4, 0.3), 1.3 if trung else 0.8, Color(1.0, 0.5, 0.25) if trung else Color(1.0, 0.9, 0.6))
	tran.rung(0.32 if nang else 0.18 if trung else 0.1)
	_lam(b, "dau" if trung else "da")
	if trung and b.has_method("chop"):
		b.chop(Color(1.4, 1.4, 1.4))
	var toi := b.global_position + Vector3(h * (1.5 if nang else 0.8 if trung else 0.35), 0, 0)
	if absf(toi.x - so.cho.x) < float(so.get("rong", 5.0)):
		create_tween().tween_property(b, "global_position", dat(toi), 0.22).set_ease(Tween.EASE_OUT)
	await _doi(0.5)
	_lam(a, "dung")
	_lam(b, "dung")
	await _doi(0.12)


func _dien() -> void:
	var tran: Node3D = nv().tran
	await _doi(0.6)
	for v: Array in so.dien:
		var x: Node3D = vai.get(v[1]) if v.size() > 1 and v[1] is String else null
		match v[0]:
			"cho": await _doi(v[1])
			"noi":
				HL.im(vai.values())
				HL.keu(x if x else nv(), v[2], v[3]) if x else tran.hien_so(nv().global_position + Vector3(0, 0.9, 0), v[2], KEM, 1.4)
				await _doi(v[3])
			"lam": _lam(x, v[2])
			"quay": _quay(x, v[2])
			"di": await _den(x, so.cho + v[2], v[3])
			"hien": x.visible = v[2]
			"nhat": await _nhat(x, vai[v[2]], v[3], v.size() > 4 and v[4])
			"no": tran.no(x.global_position + Vector3(0, 1.3, 0.2), v[3], v[2])
			"vong": tran.vong_phep(x.global_position, v[3], 1.6, v[2])
			"rung": tran.rung(v[1])
			"nuoc": tran.no_nuoc(x.global_position, 1.5)
			"bui": tran.bui(x.global_position)
			"ngo":
				_ngo(so.cho + v[1])
				await _doi(0.7)
			"ho":
				for i in v[1].size():
					var p: Vector3 = dat(so.cho + [Vector3(-5.6, 0, -3.6), Vector3(5.2, 0, -4.0), Vector3(-1.0, 0, -5.0)][i])
					tran.hien_so(p + Vector3(0, 1.0, 0), v[1][i], Color(1.0, 0.88, 0.7), 1.3)
			"san":
				for t: String in v[2]:
					var n := get_tree().current_scene.get_node_or_null(t)
					if n and n.visible:
						HL.keu(n, v[1], 1.8)
				await _doi(1.8)
			"bao":
				ChuyenCanh.bao(v[1], v[2])
				await _doi(v[2] * 0.7)
			"chu": tran.hien_so(dat(so.cho + v[1]) + Vector3(0, 1.0, 0), v[2], KEM, 1.4)
			"toi":
				da_toi = v[1] > 0.0
				await ChuyenCanh._man_toi(v[1])
			"trang":
				tran.rung(0.6)
				tran.song_dat(so.cho, 1.8)
				tran.no(so.cho + Vector3(0, 1.2, 0), 2.6, Color(0.9, 0.95, 1.0))
			"bam":
				cho_phim = v[2]
				chu.visible = true
				chu.text = "Bấm " + str(v[2])
				chu.global_position = nv().global_position + Vector3(0, 5.4, 0.3)
				bam(v[1])
				while true:
					chu.visible = ChuyenCanh.man.color.a <= 0.3
					if not chu.visible:      # màn đang tối che mất chữ trên đầu: nhắc bằng dòng chữ nằm trên màn tối
						ChuyenCanh.bao(chu.text, 0.6)
					await _khung()
					if bam(v[1]):
						break
				chu.visible = false
				cho_phim = ""
				tran.hien_so(nv().global_position + Vector3(0, 0.9, 0), v[3], KEM, 1.4)
				await _doi(1.3)
	khoa(false)
	if is_inside_tree():
		_ngo(nv().global_position)
	xong(0.2)


func dong() -> String:
	return "Bấm " + cho_phim if cho_phim != "" else str(so.hud)
