extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Phái Giáo (Kim), nam nữ chung (người dùng duyệt từng chiêu 31/12/2026; phác thảo ở gen_ai/phac_thao_hieu_ung/giao_1). Hiệu ứng thép trắng theo cây giáo cầm tay: ve_giao.gd; dáng người: tu_the_giao.gd.
## 1 Bách Thương: đâm liên hồi, lỗ thủng một nhịp sau mới bung · 2 Quét Ngang Nghìn Quân: hai vòng quét, đường chém treo giữa không rồi mới xé toạc
## 3 Thần Tốc (buff, than_toc.gd): đánh và chạy nhanh hơn · 4 Truy Phong: khom người cầm thương một tay, lao xuyên cả hàng, để lại tàn ảnh, tàn ảnh tắt tới đâu nổ tới đó
## 5 Thương Phá Giáp (mạnh nhất): hất cả bầy lên trời, nhảy theo vụt xuống đất; cây thương nhận sét (loi_thuong.gd), đòn thường ra sát thương chuẩn.

const TAM := ["nv_thien_cuong", "kim_giao_mot_tay", "kim_giao_mot_tay_khoi", "kim_giao_nu_mot_tay", "kim_giao_nu_mot_tay_khoi"]
const VG := preload("res://chien_dau/ve_giao.gd")
const TT := preload("res://chien_dau/than_toc.gd")
const LT := preload("res://chien_dau/loi_thuong.gd")
const THEP := Color(0.8, 0.88, 1.0)
var ve: Node3D
var nhip_gio := 0.0
var bay: Array = []
var goc4 := Vector3.ZERO      # chỗ bắt đầu lao / nhảy
var xa_b := 0.0


func _init() -> void:
	nghi = [0.66, 1.12, 0.22, 0.62, 0.45]
	dai_tong = [3.0, 3.0, 1.1, 1.7, 3.4]
	mau_vai = Color(0.55, 0.68, 0.95)


func _ready() -> void:
	ve = VG.dat(nguoi)
	super()


func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


## Lướt tới: vài sợi gió mực, không để lại bóng cát vàng.
func _bong_luot(delta: float, _n := 0.045, _g := 0.3, _s := false) -> void:
	nhip_gio -= delta
	if nhip_gio <= 0.0 and _trong_chieu():
		nhip_gio = 0.05
		ve.thoi(nguoi.position - huong * 0.6, huong, 0.5, 2, 0.22, 4.0)


func _tay() -> Vector3:
	return nguoi.position + Vector3(0, 0.98, 0)


func _truoc(cach: float) -> void:
	match so:
		0:
			_tinh_lao(cach, 2.3, 0.8)
		1:
			_tinh_lao(cach, 1.7, 0.6)
		2:
			ve.tu(_tay() + Vector3(0, 1.3, 0), Vector3.UP, tc * 0.9, 0.7)
		3:
			_lao_truoc()
		4:
			_hat_truoc()


func _lam(delta: float) -> void:
	match so:
		0, 1:
			_lao(delta)
		3:
			_dang_lao()
			if da_no and not xong4:
				_lao_xuyen(delta)
		4:
			_lam_hat(delta)


func _ngang() -> Vector3:
	return Vector3(-huong.z, 0, huong.x)


func _truoc_mat(rong: float, dai: float) -> Array:
	return _quai().filter(func(q: Node3D) -> bool:
		var w := _phang(q.position - nguoi.position)
		var doc := w.dot(huong)
		return doc > -0.3 and doc < dai and (w - huong * doc).length() < rong + float(q.so.get("than", 0.4)) - 0.4)


## Đâm dọc màn hình thì đường ngắn lại, lấy cây giáo ngắn hơn một cỡ để cán không lòi ra sau lưng.
func _co(o: int) -> int:
	return o if absf(huong.z) < 0.6 else [3, 0][o]


func _bui_vong(c: Vector3, r: float, so_: int, luc: float) -> void:
	for i in so_:
		var a := TAU * (i + randf()) / so_
		var ra := Vector3(cos(a), 0, sin(a))
		ve.khoi(c + ra * r + Vector3(0, 0.14, 0), ra * luc * randf_range(0.6, 1.2), randf_range(0.2, 0.38), randf_range(0.45, 0.75))


# ---------------- 1. Bách Thương: mười nhát đâm liền tay, một nhịp sau nhát chốt làm mọi lỗ thủng cùng bung

const NHIP_A := 0.036


func _chieu_1() -> void:
	for i in 10:
		_hen(NHIP_A * i, _bach_dam.bind(i))
	_hen(NHIP_A * 10 + 0.2, _bach_no)


func _bach_dam(i: int) -> void:
	var chinh := _con_don(4.8)
	var ng := _ngang()
	var g: float = [0.0, 0.8, -0.7, 0.4, -0.35, 1.0, -0.95, 0.6, -0.5, 0.1][i]
	var ben := ng * absf(huong.z)
	var a := _tay() + Vector3(0, g * 0.16, 0) + ben * g * 0.25 + huong * 0.9
	var dich_: Vector3 = _tay() + huong * 4.8 + Vector3(0, g * 1.25 + 0.15, 0) + ben * g * 1.5
	ve.dam(a, dich_ - a, 3.9, _co(0), 0.03, 0.06, 5.0, 0.55 if i % 2 == 0 else -0.25)
	tran.rung(0.06)
	for q: Node3D in _truoc_mat(1.0, 4.8):
		var l := Vector3(randf_range(-0.25, 0.25), clampf(0.95 + g * 0.5, 0.35, 1.5), 0.3)
		if q == chinh or i % 3 == 0:
			ve.lo(q, l, g * 0.6, NHIP_A * (10 - i) + 0.2)
			for j in 3:
				ve.tia(q.position + l, huong * randf_range(3.0, 8.0) + Vector3(randf_range(-1, 1), randf_range(-1, 3), randf_range(-1, 1)), randf_range(0.2, 0.4), randf())
		if i % 3 == 0:
			_danh(q, 0.45 if q == chinh else 0.3, 0.4)
	if i == 9:
		ve.tu(_tay() + huong * 0.9, huong, 0.18, 0.7)


func _bach_no() -> void:
	tran.rung(0.34)
	ve.dam(_tay() + huong * 0.9, huong, 4.0, _co(1), 0.04, 0.14, 13.0, -0.3)
	ve.khi(_tay() + huong * 2.0, huong, 0.8, 0.28)
	var chinh := _con_don(5.5)
	for q: Node3D in _truoc_mat(1.3, 5.6):
		var p := q.position + Vector3(0, 0.95 + q.cao, 0.35)
		for i in (2 if q == chinh else 1):
			_hen(0.03 * i, func() -> void:
				ve.bung(p + Vector3(randf_range(-0.3, 0.3), [0.0, 0.45][i], 0), huong, 1.15 if i == 0 else 0.6, 9 if i == 0 else 4, 0.8))
		if q == chinh:
			ve.van(p + Vector3(0, 0, 0.3), 7, 1.7, 0.32, 0.0 if huong.x > 0 else PI, 1.0)
		_danh(q, 2.0 if q == chinh else 1.1, 7.0, true)


# ---------------- 2. Quét Ngang Nghìn Quân: quét một vòng gom lại, vặn người quét ngược một vòng lớn; đường chém treo giữa không rồi mới xé toạc

const NHIP2 := 0.46


func _chieu_2() -> void:
	var g := atan2(huong.z, huong.x)
	var c := nguoi.position + Vector3(0, 0.8, 0)
	tran.rung(0.24)
	ve.vung(c, g - 2.7, g + 2.3, 3.1, 0.13, 17.0, 0.1)
	for q: Node3D in _quai():
		if _cach(q, nguoi.position) <= 3.7:
			_quet_trung(q, 1.2, 0.15)
			bay.append(q)
	_hen(NHIP2, _quet_hai)


func _quet_trung(q: Node3D, nhan: float, g: float) -> void:
	var p := q.position + Vector3(0, 0.95 + q.cao, 0.35)
	ve.lo(q, Vector3(0, 0.95, 0.3), g, 0.22)
	ve.sao(p, 0.6, 6, 0.09)
	ve.toe(p, 7, 3.0, 9.0)
	_danh(q, nhan, 0.6)


func _quet_hai() -> void:
	var g := atan2(huong.z, huong.x)
	var c := nguoi.position + Vector3(0, 0.95, 0)
	tran.rung(0.4)
	ve.vung(c, g + 3.0, g - 3.1, 4.0, 0.15, 26.0, 0.15)
	ve.ranh_cong(nguoi.position, 3.9, g + 2.5, g - 2.5)
	for i in 13:      # bụi cuộn lên theo mũi giáo
		_hen(0.011 * i, func() -> void:
			var a := lerpf(g + 2.5, g - 2.5, i / 12.0)
			var ra := Vector3(cos(a), 0, sin(a))
			ve.khoi(nguoi.position + ra * 3.8 + Vector3(0, 0.12, 0), ra * randf_range(2.0, 4.0) + Vector3(-ra.z, 0, ra.x) * -2.0, randf_range(0.16, 0.3), randf_range(0.4, 0.6))
			for j in 2:
				ve.manh(nguoi.position + ra * 3.8 + Vector3(0, 0.15, 0), ra * 0.6, 1, 0.8))
	bay = _quai().filter(func(q: Node3D) -> bool: return _cach(q, nguoi.position) <= 4.8)
	_chem_treo(g, c)


## Chém treo: mọi thứ khựng lại, đường chém mảnh treo ngang cả bầy; một nhịp sau mới xé toạc, vành thép bung ra.
func _chem_treo(g: float, c: Vector3) -> void:
	const CHO := 0.4
	ve.treo(c, 3.3, g + 3.1, g - 3.1, CHO)
	_hen(0.05, func() -> void:
		for i in bay.size():
			ve.chem(bay[i], CHO - 0.05 + 0.03 * i, [0.12, -0.2, 0.05, -0.1][i % 4])
			_choang(bay[i], 0.6)
			_danh(bay[i], 0.5, 0.0))
	_hen(CHO, func() -> void:
		tran.rung(0.55)
		ve.vanh_xoay(c, 3.0, 5.6, 0.36, 25.0)
		for i in 16:
			var a := TAU * (i + randf() * 0.6) / 16.0
			var ra := Vector3(cos(a), 0, sin(a))
			ve.khoi(nguoi.position + ra * 4.0 + Vector3(0, 0.15, 0), ra * randf_range(5.0, 9.0), randf_range(0.2, 0.38), randf_range(0.45, 0.7)))
	for i in 4:
		_hen(CHO + 0.03 * i, _xe.bind(i, 2.2))


func _xe(i: int, nhan: float) -> void:
	for j in bay.size():
		if j % 4 != i or not _mang_duoc(bay[j]):
			continue
		var q: Node3D = bay[j]
		var ra := _phang(q.position - nguoi.position).normalized()
		var p := q.position + Vector3(0, 0.95 + q.cao, 0.4)
		ve.sao(p, 0.95, 8, 0.1)
		ve.toe(p, 14, 4.0, 12.0)
		ve.manh(p, ra, 8, 1.3)
		for k in 3:
			ve.khoi(q.position + Vector3(randf_range(-0.4, 0.4), 0.15, 0.1), ra * randf_range(1.0, 4.0), randf_range(0.18, 0.3), 0.5)
		_danh(q, nhan, 5.5, true, 7.0)


# ---------------- 3. Thần Tốc

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Thần Tốc", THEP, 1.2)
	TT.bat(nguoi, TT.GIAY)
	tran.rung(0.35)
	var c := MatCao.san(nguoi.position)
	ve.sao(c + huong * 0.5 + Vector3(0, 0.3, 0.6), 0.8, 8, 0.1)
	ve.vanh_xoay(c + Vector3(0, 0.12, 0), 0.7, 2.8, 0.34, 15.0)
	for i in 12:
		var a := TAU * (i + randf() * 0.6) / 12.0
		var ra := Vector3(cos(a), 0, sin(a))
		ve.khoi(c + ra * 0.6 + Vector3(0, 0.12, 0), ra * randf_range(4.0, 7.0), randf_range(0.16, 0.3), randf_range(0.4, 0.65))
	for i in 6:
		var a := TAU * (i + randf() * 0.5) / 6.0
		ve.ranh(c + Vector3(cos(a), 0, sin(a)) * 0.5, Vector3(cos(a), 0, sin(a)), randf_range(0.8, 1.5), 2.0, 4.0)


# ---------------- 4. Truy Phong: khom người thủ thế, lao vụt đi, tàn ảnh đứng lại dọc đường; tàn ảnh tắt dần từ đầu, tắt tới con nào thì con đó nổ gọn

const LAO3 := 0.15
const TRUOT3 := 0.2
const NO3 := 0.5
const CACH3 := 1.75      # mét giữa hai tàn ảnh
var xong4 := false
var nam_: Array = []
var co_goc := Vector3.ZERO
var bong4: Array = []
var bong_cuoi := 0.0


func _doc(q: Node3D) -> float:
	return _phang(q.position - goc4).dot(huong)


func _ngoai(q: Node3D) -> float:
	var w := _phang(q.position - goc4)
	return (w - huong * w.dot(huong)).length() - float(q.so.get("than", 0.4)) + 0.4


## Đổi tấm hình sang bản cầm thương một tay: nam cùng lưới với kn2, nữ cùng lưới với kn5.
func _khoac_tam() -> void:
	if not nguoi.ten_dang.ends_with("_kn2" if nguoi.bo_hinh == "kim_giao" else "_kn5"):
		return
	var ten: String = nguoi.bo_hinh + "_mot_tay"
	var anh: Texture2D = load("res://chien_dau/%s.png" % ten)
	nguoi.ten_dang = ten
	nguoi.hinh_danh.texture = anh
	nguoi.vl_danh.set_shader_parameter("anh", anh)
	nguoi.vl_danh.set_shader_parameter("khoi", load("res://chien_dau/%s_khoi.png" % ten))
	preload("res://trang_bi/trang_bi.gd").to_ao(nguoi.vl_danh, ten, anh.get_size() / Vector2(nguoi.hinh_danh.hframes, nguoi.hinh_danh.vframes))      # ô rộng hơn tấm cũ: áo và vũ khí đang mặc phải theo tấm mới


func _lao_truoc() -> void:
	_khoac_tam()
	for i in 3:      # bụi bị hút về chân lúc dồn người
		_hen(tc * (0.25 + 0.2 * i), func() -> void:
			for j in 3:
				var a := randf() * TAU
				var ra := Vector3(cos(a), 0, sin(a))
				ve.khoi(nguoi.position + ra * randf_range(1.1, 1.7) + Vector3(0, 0.1, 0), -ra * randf_range(2.5, 4.0), randf_range(0.1, 0.18), 0.3))
	_hen(tc * 0.5, func() -> void:
		for i in 5:
			var a := TAU * (i + randf() * 0.5) / 5.0
			ve.ranh(nguoi.position + Vector3(cos(a), 0, sin(a)) * 0.25, Vector3(cos(a), 0, sin(a)), randf_range(0.5, 0.9), 2.0, 4.0))
	_hen(tc - 0.12, func() -> void:      # mũi thương phía sau lưng loé lên rồi mới phóng
		var ben := Vector3(-huong.x * 2.6, 0.95, 0.4) if absf(huong.x) > 0.5 else Vector3(2.2 if huong.z > 0.0 else -2.2, 0.75, 0.4)
		ve.sao(nguoi.position + ben, 0.8, 4, 0.1))


func _dang_lao() -> void:
	if not _trong_chieu():
		return
	_khoac_tam()
	if co_goc == Vector3.ZERO:
		co_goc = nguoi.hinh_danh.scale
	var u := t - tc
	var g := Vector2.ONE
	var ngang := absf(huong.x) > 0.5
	if u >= 0.0 and u < LAO3:
		g = Vector2(1.14, 0.95) if ngang else Vector2(0.95, 1.1)
	elif u >= 0.0 and u < LAO3 + TRUOT3:
		g = Vector2(1.06, 0.95).lerp(Vector2.ONE, smoothstep(0.0, 1.0, (u - LAO3) / TRUOT3))
	nguoi.hinh_danh.scale = co_goc * Vector3(g.x, g.y, 1.0)
	cao = nguoi.cao_kn * (g.y - 1.0) + (0.14 * sin(PI * clampf(u / LAO3, 0.0, 1.0)) if ngang else 0.0)


func _chieu_4() -> void:
	goc4 = nguoi.position
	var chinh := _con_don(9.0)
	xa_b = clampf((_doc(chinh) if chinh else 4.0) + 2.8, 5.5, 10.5)
	for q: Node3D in _quai():
		if _ngoai(q) < 1.3 and _doc(q) > 0.0 and _doc(q) < 9.0:
			xa_b = clampf(maxf(xa_b, _doc(q) + 2.6 + 1.0 * absf(huong.z)), 5.5, 11.5)
	tran.rung(0.3)
	ve.vong(goc4, 1.6, 0.28)
	for i in 9:
		ve.khoi(goc4 + _ngang() * randf_range(-0.4, 0.4) + Vector3(0, 0.12, 0), -huong * randf_range(2.5, 6.5) + _ngang() * randf_range(-2.4, 2.4), randf_range(0.18, 0.34), randf_range(0.4, 0.6))
	for i in 3:      # vài sợi gió mảnh, vụt một cái là hết, không che tàn ảnh
		ve.kim(goc4 + Vector3(0, [0.45, 1.75, 1.1][i], -0.1) + huong * xa_b * [0.35, 0.5, 0.62][i], huong, 0.0, xa_b * [0.5, 0.42, 0.36][i], 2.5, 0.03 * i, 0.05)
	_tan_anh(goc4, 0)
	_hen(LAO3, func() -> void: tran.lam_cham())
	_hen(NO3, _no4)


func _quang4(u: float) -> float:
	if u < LAO3:
		return xa_b * 0.88 * (u / LAO3)
	var k := clampf((u - LAO3) / TRUOT3, 0.0, 1.0)
	return xa_b * (0.88 + 0.12 * (1.0 - (1.0 - k) * (1.0 - k)))


func _lao_xuyen(delta: float) -> void:
	var u := t - tc
	var moi := _quang4(u)
	var cu := _quang4(maxf(u - delta, 0.0))
	if moi > cu:
		_di(moi, cu, delta)
	var buoc := CACH3 if absf(huong.x) > 0.5 else 1.5
	while moi - bong_cuoi > buoc + 0.6 and bong_cuoi + buoc < xa_b - 2.0:
		bong_cuoi += buoc
		_tan_anh(goc4 + huong * bong_cuoi, bong4.size())
	if u > LAO3 and u < LAO3 + TRUOT3:
		ve.khoi(nguoi.position + _ngang() * randf_range(-0.25, 0.25) + Vector3(0, 0.1, 0), huong * randf_range(1.0, 3.0) + _ngang() * randf_range(-1.4, 1.4), randf_range(0.14, 0.24), randf_range(0.35, 0.5))
	for q: Node3D in _quai():
		if not nam_.has(q) and _doc(q) > 0.0 and _doc(q) < moi + 0.6 and _ngoai(q) < 1.3:
			ve.kim(q.position + Vector3(0, 0.95, 0.5), huong, [0.1, -0.16, 0.05, -0.1][nam_.size() % 4], 1.5, 2.5, 0.0, NO3 - u)      # vết đâm mảnh treo trên người chờ nổ
			nam_.append(q)
			_choang(q, 0.8)
			ve.toe(q.position + Vector3(0, 0.95, 0.4), 6, 3.0, 8.0)
			_danh(q, 0.5, 0.0)


## Tàn ảnh giữ màu áo giáp; càng gần người càng rõ, tắt lần lượt từ chỗ xuất phát.
func _tan_anh(p: Vector3, i: int) -> void:
	var goc_: Sprite3D = nguoi.hinh_danh
	var b := Sprite3D.new()
	b.texture = goc_.texture
	b.hframes = goc_.hframes
	b.vframes = goc_.vframes
	b.pixel_size = goc_.pixel_size
	b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://chien_dau/tan_anh_thep.gdshader")
	vl.set_shader_parameter("anh", goc_.texture)
	vl.set_shader_parameter("am", clampf(0.6 - 0.09 * i, 0.15, 0.6))
	vl.set_shader_parameter("tan", clampf(0.34 - 0.05 * i, 0.08, 0.34))
	vl.set_shader_parameter("lui", 1.06 if huong.z > -0.5 else 1.2)
	b.material_override = vl
	var kh: int = goc_.frame
	if i == 0:      # bóng đầu tiên còn nguyên thế thủ khom
		kh = goc_.frame - o_khung().y + {"kim_giao": 33 if huong.z > -0.5 else 42, "kim_giao_nu": 7}[nguoi.bo_hinh]
	b.frame = kh
	b.flip_h = goc_.flip_h
	b.scale = co_goc
	tran.add_child(b)
	b.position = p + Vector3(0, goc_.position.y, goc_.position.z - 0.06 - 0.01 * (12 - i))
	bong4.append(b)
	var tw := b.create_tween()
	tw.tween_interval(0.34 + 0.055 * i)
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "tan"), vl.get_shader_parameter("tan"), 1.0, 0.2)
	tw.tween_callback(b.queue_free)


func _no4() -> void:
	xong4 = true
	tran.het_cham()
	tran.rung(0.3)
	for j in nam_.size():
		_hen(0.045 * j, func() -> void:
			var q: Variant = nam_[j]
			if not _mang_duoc(q):
				return
			var p: Vector3 = q.position + Vector3(0, 0.95 + q.cao, 0.5)
			for i in 3:      # ba nhát ngắn xuyên người, gọn trong thân quái
				ve.kim(p + Vector3(randf_range(-0.08, 0.08), randf_range(-0.12, 0.12), 0), huong, [0.1, 0.85, -0.7][i], [1.9, 1.3, 1.3][i], [5.5, 4.0, 4.0][i], 0.025 * i, 0.1)
			ve.sao(p, 0.55, 6, 0.09)
			ve.toe(p, 6, 3.0, 8.0)
			for b: float in [-1.0, 1.0]:
				ve.khoi(q.position + Vector3(0, 0.12, 0), _ngang() * b * randf_range(1.5, 2.6), randf_range(0.14, 0.22), 0.4)
			_danh(q, 2.7, 1.0, true, 6.0))


# ---------------- 5. Thương Phá Giáp

const VUT := 0.64         # bao lâu sau cú hất thì vụt xuống
const CHAM := 0.72        # chạm đất
const CAO := 3.7
var tam5 := Vector3.ZERO
var nhac := 0.0           # đang nhấc cả bầy lên cao mấy mét
var tha5 := false
var qua5 := 0.0


func _hat_truoc() -> void:
	var q := _con_don(9.0)
	tam5 = MatCao.san(q.position if q else nguoi.position + huong * 3.6)
	for i in 4:      # rê mũi giáo sát đất lấy đà
		_hen(tc * (0.2 + 0.2 * i), func() -> void:
			ve.toe(nguoi.position + huong * 1.3 + Vector3(0, 0.15, 0.3), 5, 2.0, 6.0)
			for j in 3:
				var a := randf() * TAU
				var ra := Vector3(cos(a), 0, sin(a))
				ve.khoi(nguoi.position + ra * randf_range(1.2, 1.9) + Vector3(0, 0.1, 0), -ra * randf_range(2.5, 4.0), randf_range(0.1, 0.18), 0.32))
	_hen(tc - 0.1, func() -> void: ve.sao(nguoi.position + huong * 1.5 + Vector3(0, 0.3, 0.5), 0.8, 6, 0.1))


func _chieu_5() -> void:
	goc4 = nguoi.position
	bay = _quai().filter(func(q: Node3D) -> bool: return _cach(q, tam5) <= 3.3)
	if bay.size() > 0:
		var s := Vector3.ZERO
		for q: Node3D in bay:
			s += q.position
		tam5 = MatCao.san(s / bay.size())
	xa_b = maxf(_phang(tam5 - goc4).dot(huong) - 1.9, 0.0)      # nhảy theo tới sát cạnh bầy quái
	var giua := goc4 + huong * 1.2 + Vector3(0, 1.2, 0.3)
	tran.rung(0.55)
	ve.vot(giua, huong, -1.25, 2.0, 3.3, 0.12, 30.0)
	ve.vong(goc4, 1.8, 0.3)
	ve.ranh(goc4 + huong * 0.6, huong, _phang(tam5 - goc4).length(), 2.2, 8.0)
	_bui_vong(goc4 + huong * 0.6, 0.4, 10, 5.0)
	_hen(0.05, _hat_len)
	for i in 3:      # sét tụ về cây giáo trong lúc treo trên không
		_hen(0.3 + 0.08 * i, func() -> void:
			var g: float = [2.3, 0.7, 1.5][i]
			var mui := _mui_giao()
			ve.loi(mui + Vector3(cos(g) * 1.5, 0, 0) + ve.TREN * sin(g) * 1.5, mui, 3.0, 0.16))
	_hen(0.36, func() -> void: tran.lam_cham())
	_hen(VUT - 0.12, func() -> void:      # sét trời đánh thẳng vào mũi giáo đang giơ
		var mui := _mui_giao()
		ve.loi(mui + ve.TREN * 7.0 + Vector3(0.8, 0, 0), mui, 7.0, 0.16)
		ve.sao(mui + Vector3(0, 0, 0.4), 1.3, 8, 0.1))
	_hen(VUT, _vut_xuong)
	_hen(CHAM, _cham_dat)


## Cú hất: đất vọt lên thành cột, cả bầy bay thẳng lên trời.
func _hat_len() -> void:
	tran.rung(0.6)
	nhac = CAO
	ve.vong(tam5, 2.6, 0.32)
	for i in 6:
		var g := TAU * (i + randf() * 0.6) / 6.0
		ve.ranh(tam5 + Vector3(cos(g), 0, sin(g)) * 0.2, Vector3(cos(g), 0, sin(g)), randf_range(0.8, 1.6), 1.6, 5.0)
	_bui_vong(tam5, 0.5, 16, 7.0)
	for i in 7:
		var a := TAU * i / 7.0 + 0.4
		ve.kim(tam5 + Vector3(cos(a), 0, sin(a)) * (0.5 + 0.7 * absf(sin(i * 2.3))) + ve.TREN * randf_range(1.7, 2.6), Vector3.RIGHT, PI * 0.5 - cos(a) * 0.1, randf_range(3.0, 4.6), randf_range(5.0, 9.0), 0.015 * i, 0.1)
	for q in bay:
		if _mang_duoc(q):
			ve.toe(q.position + Vector3(0, 0.9, 0.5), 9, 5.0, 12.0)
			ve.sao(q.position + Vector3(0, 0.9, 0.7), 0.8, 8, 0.09)
			_danh(q, 1.6, 0.0)


func _vut_xuong() -> void:
	tran.rung(0.4)
	ve.vot(nguoi.position + huong * 0.9 + Vector3(0, 2.4, 0.4), huong, 2.3, -0.95, 4.3, 0.1, 44.0)
	for i in bay.size():
		if _mang_duoc(bay[i]):
			var p: Vector3 = bay[i].position + Vector3(0, 0.9 + bay[i].cao, 0.7)
			ve.sao(p, 1.1, 8, 0.1)
			ve.kim(p - ve.TREN * 1.6, Vector3.RIGHT, -PI * 0.5, 4.2, 9.0, 0.02, 0.06)      # vệt rơi


func _cham_dat() -> void:
	tran.het_cham()
	tran.rung(1.0)
	tha5 = true
	loai = "chuan"
	ve.sao(tam5 + Vector3(0, 0.5, 1.0), 2.6, 10, 0.13)
	ve.bung(tam5 + Vector3(0, 0.5, 0.5), Vector3.UP, 1.7, 13, 1.35, 0.34)
	for i in 3:
		ve.vong(tam5, [2.3, 3.7, 5.2][i], [0.28, 0.4, 0.54][i])
	for i in 8:      # mặt đất rạn thành từng khúc cong quanh chỗ nện, không khép vòng
		var g := TAU * i * 0.382 + randf_range(-0.3, 0.3)
		ve.ranh_cong(tam5, 0.9 + 0.27 * i, g, g + randf_range(0.6, 1.2), 3.0, 10.0 - 0.8 * i, 0.08)
	for i in 8:      # ánh thép toé ngang mặt đất theo các vết nứt
		var g := TAU * i / 8.0 + 0.2
		ve.kim(tam5 + Vector3(cos(g), 0, sin(g)) * 2.4 + Vector3(0, 0.15, 0), Vector3(cos(g), 0, sin(g)), 0.0, randf_range(2.6, 4.2), 9.0, 0.01 * (i % 3), 0.14)
	ve.toa(tam5 + Vector3(0, 0.15, 0), 3.0, 18, 0.42)
	for i in 11:
		var a := TAU * (i + randf() * 0.7) / 11.0
		var ra := Vector3(cos(a), 0, sin(a))
		ve.ranh(tam5 + ra * 0.4, ra, randf_range(2.6, 4.4), 3.2, randf_range(7.0, 12.0))
	_bui_vong(tam5, 1.4, 26, 11.0)
	for i in 26:
		ve.tia(tam5 + Vector3(0, 0.2, 0), Vector3(randf_range(-7, 7), randf_range(4, 12), randf_range(-3, 3)), randf_range(0.4, 0.8), randf())
	for q in bay:
		if _mang_duoc(q):
			q.mang_di(q.position, 0.0)
			q.tha_ra()
			_danh(q, 6.0, 0.0, true)
			q.dang("guc", 0.55, 1.5, true)
			_choang(q, 1.5)
			ve.nut(q, 0.5)
	for i in 7:      # sét chạy lan theo các vết nứt rồi giật ngược về cây thương
		var g := TAU * i / 7.0 + 0.35
		var xa := tam5 + Vector3(cos(g), 0, sin(g)) * randf_range(2.2, 3.4) + Vector3(0, 0.12, 0)
		ve.loi(tam5 + Vector3(0, 0.15, 0), xa, 3.4, 0.24, 0.02 * (i % 3))
		if i % 2 == 0:
			_hen(0.16 + 0.03 * i, func() -> void: ve.loi(xa, _mui_giao(), 2.6, 0.14, 0.0, false))
	_hen(0.3, func() -> void:
		LT.bat(nguoi)
		tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Lôi Thương", LT.MAU, 1.15)
		ve.vanh_xoay(nguoi.position + Vector3(0, 0.5, 0), 0.5, 2.0, 0.3, 11.0, 2))


## Mũi cây giáo của khung hình lúc này ở đâu trong cảnh.
func _mui_giao() -> Vector3:
	return LT.mui(nguoi)


func _lam_hat(delta: float) -> void:
	if not da_no:
		return
	var u := t - tc
	if _trong_chieu():
		var len_ := 1.0 - pow(1.0 - clampf((u - 0.03) / 0.33, 0.0, 1.0), 2.0)
		cao = CAO * 0.88 * len_ * (1.0 - pow(clampf((u - VUT) / (CHAM - VUT), 0.0, 1.0), 1.5))
		var moi := xa_b * smoothstep(0.0, 1.0, clampf((u - 0.03) / 0.4, 0.0, 1.0))
		if moi > qua5:
			_di(moi, qua5, delta)
			qua5 = moi
	if nhac > 0.0 and not tha5:
		var h := CAO * (1.0 - pow(1.0 - clampf((u - 0.05) / 0.24, 0.0, 1.0), 2.5)) + 0.12 * sin(u * 9.0)
		var xuong := pow(clampf((u - VUT - 0.02) / (CHAM - VUT - 0.02), 0.0, 1.0), 1.5)
		for i in bay.size():
			if _mang_duoc(bay[i]):
				var a := i * 2.4
				var c := tam5 + Vector3(cos(a), 0, sin(a) * 0.7) * 0.66 * sqrt(float(i))
				bay[i].mang_di(bay[i].position.lerp(c, 0.1), maxf(h * (0.86 + 0.14 * (i % 3)) * (1.0 - xuong), 0.0), (18.0 if i % 2 else -18.0) * (1.0 - xuong))


func _exit_tree() -> void:
	super()
	for b: Variant in bong4:
		if is_instance_valid(b):
			b.queue_free()
