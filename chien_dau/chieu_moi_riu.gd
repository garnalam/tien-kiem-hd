extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Phái Rìu (Thổ), nam nữ chung (người dùng duyệt từng chiêu 31/12/2026; phác thảo ở gen_ai/phac_thao_hieu_ung/riu_1). Đất đá bị rìu chẻ ra: ve_riu.gd. Đứng yên mà bổ, chỉ chiêu 1 bước tới cho vừa tầm.
## 1 Rẽ Sóng Đá (đơn): bóng rìu núi bổ xuống, đất đá rẽ sang hai bên, xô con đứng cạnh ra · 2 Thành Đá (bầy): vòng cột đá trồi quanh mình, khiên, khiêu khích, một nhịp sau bắn tung ra ngoài
## 3 Giáp Đá (buff): phiến đá ôm quanh người, chịu đòn nhẹ đi, ai đánh thì một phiến bật ra trả đòn, hết giờ cả giáp nổ tung
## 4 Vực Khép Núi Mọc (bầy, xa): đất toác thành vực nuốt quái, vực sập tới đâu núi mọc lên tới đó
## 5 Khai Thiên Phủ (mạnh nhất): trời tối lại, đất đá tụ thành cây rìu khổng lồ dựng thẳng lên trời, một nhát bổ xuống toác đôi mặt đất.

const TAM := []
const NGHI := [0.42, 0.4, 0.4, 0.45, 0.6]      # chạm xong bấy nhiêu giây thì bấm đi, bấm đòn khác được
const VR := preload("res://chien_dau/ve_riu.gd")
const T_GIAP := 10.0
const R_THANH := 2.35      # vòng thành đá rộng bao nhiêu
const XA_4 := 9.0        # vực dài
const KHEP_4 := 0.66      # vực bắt đầu sập
const QUET_4 := 0.42      # sập từ gần tới xa mất bấy nhiêu giây
var ve: Node3D
var nhip_gio := 0.0


func _init() -> void:
	nghi = NGHI.duplicate()
	dai_tong = [2.6, 1.4, T_GIAP + 2.0, 4.4, 4.2]
	doan_chinh = [2, 2, 2, 2, 2]
	mau_vai = Color(0.8, 0.7, 0.5)


## Khung người mượn của đòn thường; đoạn thứ hai là một khung giơ rìu đứng lại lấy đà.
func _ready() -> void:
	if nguoi.bo_hinh == "tho_riu":
		var nen_ := [[K, -5, -2, 0.9], [K, -1, -1, 1.0, 0.16], [K, 0, 6, 0.85]]      # vung quá đầu, nện xuống tận đất
		dong_tac = [
			[[JJJ, -8, -4, 1.1], [JJJ, -3, -3, 1.0, 0.2], [JJJ, -1, 8, 0.95]],
			nen_, nen_,
			[[K, -5, -2, 0.9], [K, -1, -1, 1.0, 0.16], [K, 0, 2, 0.85], [K, 3, 3, 1.0, 0.42], [K, 4, 6, 0.85]],      # ghì rìu dưới đất cho tới lúc núi mọc
			[[JJJ, -8, -4, 1.0], [JJJ, -3, -3, 1.0, 0.95], [JJJ, -1, 3, 0.95], [JJJ, 4, 4, 1.0, 0.75], [JJJ, 5, 8, 0.9]]]
	else:
		var nen_ := [[JJJ, -4, -2, 0.9], [JJJ, -1, -1, 1.0, 0.16], [JJJ, 0, 9, 0.9]]
		dong_tac = [
			[[K, -4, -2, 0.9], [K, -1, -1, 1.0, 0.2], [K, 0, 9, 0.9]],
			nen_, nen_,
			[[JJJ, -4, -2, 0.9], [JJJ, -1, -1, 1.0, 0.16], [JJJ, 0, 3, 0.9], [JJJ, 4, 4, 1.0, 0.38], [JJJ, 5, 9, 0.9]],
			[[JJJ, -4, -2, 0.8], [JJJ, -1, -1, 1.0, 0.95], [JJJ, 0, 3, 0.9], [JJJ, 4, 4, 1.0, 0.75], [JJJ, 5, 9, 0.9]]]
	ve = VR.dat(nguoi)
	super()
	nghi[so] = NGHI[so]      # các đoạn sau nhát bổ chỉ là dáng ghì rìu, không phải nhịp đánh nữa


func _process(_d: float) -> void:
	if _trong_chieu():      # bỏ vệt sáng của đòn thường
		nguoi.vet.visible = false


func _exit_tree() -> void:
	super()
	_sang_lai()
	if not riu_a.is_empty() and is_instance_valid(ve) and riu_a.vo == INF:      # chiêu 5 bị cắt giữa chừng: cây rìu vỡ vụn, không đứng lại
		riu_a.vo = ve.t
	for x: Array in dang_roi:
		_len_mep(x[0])


## Khựng lại một nhịp sau khi người đã đổi sang khung bổ xuống.
func _khung_hinh(giay: float) -> void:
	_hen(0.034, func() -> void: _dung_hinh(giay))


func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


func _bong_luot(delta: float, _n := 0.045, _g := 0.3, _s := false) -> void:
	nhip_gio -= delta
	if nhip_gio <= 0.0 and _trong_chieu():
		nhip_gio = 0.05
		ve.khoi(nguoi.position + Vector3(0, 0.1, 0), -huong * 1.2, 0.2, 0.35)


func _tay() -> Vector3:
	return nguoi.position + Vector3(0, 1.0, 0)


## Đang lơ lửng bị nện xuống: rơi nhanh nhưng không gọi vòng sóng xanh chung của game.
func _ep(q: Node3D) -> void:
	q.vy = maxf(q.vy, -5.0)


func _khien(phan: float, giay := 6.0) -> void:
	if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau:
		nguoi.them_khien(nguoi.mau_toi_da * phan, giay)


func _gan_may(ra: Vector3) -> float:      # đá phía gần máy quay thấp hơn cho khỏi che quái
	return lerpf(1.0, 0.6, smoothstep(0.2, 0.95, ra.z))


func _truoc(cach: float) -> void:
	match so:
		0:
			_tinh_lao(minf(cach, 8.0), 3.2, 0.5)
			_hen(maxf(tc - 0.13, 0.02), func() -> void: ve.bo_riu(_tay() + huong * 0.35, huong, 2.35, -0.2, 0.13, 0.07))
		1:
			_tinh_lao(minf(cach, 8.0), 1.7, 0.0)
		4:
			_gio_len()


func _lam(delta: float) -> void:
	match so:
		0, 1:
			_lao(delta)
		2:
			_con_buff()
		3:
			_nhip_vuc(delta)
		4:
			_nhip_troi(delta)


# ---------------------------------------------------------------- 1. Rẽ Sóng Đá

func _chieu_1() -> void:
	var q := _con_don(4.8)
	var p := MatCao.san(q.position if q else nguoi.position + huong * 3.2)
	tran.rung(0.7)
	ve.bui_vong(p, 1.5, 9, 3.0, 0.8)
	var a := MatCao.san(p - huong * 1.9)
	ve.loe(a, a + huong * 4.8)
	ve.re_song(a, huong, 4.8, 1.9)
	if q:
		_danh(q, 4.5, 0.0, true, 5.0)
		_choang(q, 1.0)
		_khung_hinh(0.09)
		_khien(0.04)
	da[["re", q]] = true
	var ng := Vector3(-huong.z, 0, huong.x)
	for b: float in [-1.0, 1.0]:      # con đứng bên nào bị xô sang bên ấy
		for i in 3:
			var c: Vector3 = p + ng * b * 0.9 + huong * (i - 1) * 1.2
			for q2: Node3D in _quai():
				if _cach(q2, c) > 1.2 or da.has(["re", q2]):
					continue
				da[["re", q2]] = true
				_trung(q2, 1.5, ng * b * 5.0, true, 4.0)


# ---------------------------------------------------------------- 2. Thành Đá

var tam2 := Vector3.ZERO
var thanh: Array = []        # các cột của thành


func _chieu_2() -> void:
	_hen(0.045, _dung_thanh)      # chờ lưỡi rìu chạm đất hẳn


func _dung_thanh() -> void:
	var p := MatCao.san(nguoi.position)
	tam2 = p
	tran.rung(0.6)
	_dung_hinh(0.05)
	ve.tia_nut(p, 9, 0.5, R_THANH - 0.2, 0.13, 1.5, randf())
	ve.bui_vong(p, 0.8, 10, 3.2, 0.9)
	for i in 11:
		var g := TAU * i / 11.0 + 0.2
		var ra := Vector3(cos(g), 0, sin(g))
		var gan_ := smoothstep(0.2, 0.95, ra.z)      # phía gần máy quay thấp hơn cho khỏi che người
		var ti := lerpf(1.08, 0.62, gan_) * randf_range(0.85, 1.12)
		var x: Dictionary = ve.moc(p + ra * (R_THANH + randf_range(-0.12, 0.15)), ra, randf_range(0.26, 0.42), ti, 0.012 * (i * 5 % 11), 1.5)
		x["ra"] = ra
		thanh.append(x)
		for j in 2:
			var h := ra.rotated(Vector3.UP, randf_range(-0.28, 0.28))
			ve.moc(p + h * (R_THANH + randf_range(0.45, 0.75)), h, randf_range(0.4, 0.75), randf_range(0.6, 1.05) * lerpf(1.0, 0.8, gan_), 0.05 + 0.02 * j, 1.35 + randf() * 0.3, false, "canh")
	var dinh := _vung(p, R_THANH + 0.9, 1.1, 13.0, true, 5.5)
	for q in dinh:
		_ep(q)
	_khien(0.09 + 0.02 * mini(dinh.size(), 4))
	for q: Node3D in _quai():
		if _cach(q, p) < 6.5:
			q.khieu_khich(4.0)
	_hen(0.95, _no_thanh)


func _no_thanh() -> void:
	tran.rung(0.65)
	ve.bui_vong(tam2, R_THANH, 14, 3.4, 0.9)
	for x: Dictionary in thanh:
		ve.vo_cot(x, x.ra * randf_range(4.2, 6.0) + Vector3(0, randf_range(2.6, 4.0), 0), 1.0)
		for j in 2:
			ve.hon(tam2 + x.ra * R_THANH + Vector3(0, 0.9, 0), x.ra * randf_range(2.5, 6.5) + Vector3(0, randf_range(2.0, 4.5), 0), randf_range(5.0, 9.0), randf_range(0.8, 1.1))
	_hen(0.16, func() -> void:
		for q in _vung(tam2, R_THANH + 2.2, 1.2, 4.0, true, 4.0):
			_choang(q, 0.7)
			_ep(q))


# ---------------------------------------------------------------- 3. Giáp Đá

func _chieu_3() -> void:
	_hen(0.045, _mac_giap)


func _mac_giap() -> void:
	if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau:
		return
	_bat_buff("Giáp Đá", T_GIAP)
	_khien(0.28, T_GIAP)
	var p := MatCao.san(nguoi.position)
	tran.rung(0.45)
	ve.mac_giap()
	ve.tia_nut(p, 7, 0.4, 1.9, 0.12, 1.2, randf())
	ve.bui_vong(p, 0.7, 9, 2.4, 0.8)
	for i in 8:
		var g := TAU * i / 8.0
		ve.hon(p + Vector3(cos(g), 0.1, sin(g)) * 0.9, Vector3(cos(g) * 1.5, randf_range(3.0, 5.0), sin(g) * 1.5), randf_range(4.0, 8.0), 0.8)
	_vung(p, 2.0, 0.8, 6.0, true)
	for q: Node3D in _quai():
		if _cach(q, p) < 7.0:
			q.khieu_khich(5.0)


## Mặc giáp thì chịu đòn nhẹ đi (nhan_vat.gd gọi).
func do_nuoc(luong: float) -> float:
	return luong * 0.6


func bi_danh(ai: Node3D, _luong: float) -> void:
	if ai == null or not ai.con_song() or da.get("tra", 0.0) > t:
		return
	da["tra"] = t + 0.4
	var v := _phang(ai.position - nguoi.position)
	var cach := v.length()
	v = v.normalized() if cach > 0.1 else huong
	ve.bat_giap(v)
	_hen(clampf(cach / 9.0, 0.05, 0.3), func() -> void:
		if not is_instance_valid(ai) or not ai.con_song():
			return
		var p := MatCao.san(ai.position)
		tran.rung(0.25)
		ve.moc(p + v * 0.25, v, 0.35, 0.95, 0.0, 0.4, true, "goc", 0.09)
		for b: float in [-1.0, 1.0]:
			var ng := v.rotated(Vector3.UP, b * 1.1)
			ve.moc(p + ng * 0.45, ng, 0.55, 0.95, 0.03, 0.35, false, "canh")
		_trung(ai, 1.0, v * 5.0, true, 4.5)
		_ep(ai))


func _het_buff() -> void:
	if so != 2 or not is_instance_valid(ve):
		return
	if is_instance_valid(nguoi) and is_instance_valid(nguoi.buff_j):      # vừa mặc bộ giáp mới: đá trên người là của bộ mới
		return
	if not is_inside_tree() or not is_instance_valid(nguoi) or nguoi.mau <= 0.0 or nguoi.bo_hinh != bo_dau or t < tc + T_GIAP - 0.1:      # gục, đổi nhân vật: giáp rời ra lặng lẽ
		ve.bo_giap()
		return
	ve.no_giap()
	tran.rung(0.55)
	var p := MatCao.san(nguoi.position)
	ve.bui_vong(p, 0.8, 12, 3.4, 0.9)
	ve.tia_nut(p, 8, 0.4, 2.6, 0.14, 1.0, randf())
	for q in _vung(p, 3.0, 2.0, 6.0, true, 4.5):
		_ep(q)


# ---------------------------------------------------------------- 4. Vực Khép Núi Mọc

var goc4 := Vector3.ZERO
var dang_vang: Array = []        # con đang bị đá hất văng: [quái, từ, tới, lúc]
var dang_roi: Array = []        # con đang sụt trong vực: [quái, chỗ sụt]


func _chieu_4() -> void:
	_hen(0.045, func() -> void:
		goc4 = MatCao.san(nguoi.position + huong * 1.15)
		tran.rung(0.55)
		_dung_hinh(0.05)
		ve.bui_vong(goc4, 0.5, 8, 2.8, 0.8)
		_mo_vuc())


## Các con nằm dọc đường từ goc4, cách tim dưới r: [quái, quãng dọc đường, lệch ngang].
func _doc_khe(dai: float, r: float) -> Array:
	var ra: Array = []
	var ng := Vector3(-huong.z, 0, huong.x)
	for q: Node3D in _quai():
		var v := _phang(q.position - goc4)
		var d := v.dot(huong)
		if d > -0.8 and d < dai + 0.4 and _cach(q, goc4 + huong * clampf(d, 0.0, dai)) < r:
			ra.append([q, clampf(d, 0.0, dai), v.dot(ng)])
	return ra


func _mo_vuc() -> void:
	const CHAY := 0.3
	var ng := Vector3(-huong.z, 0, huong.x)
	var rong := lerpf(0.58, 0.85, absf(huong.x))
	var ds: Array = ve._tim(goc4 - huong * 0.3, huong, XA_4, 14, randf() * 50.0, 0.6)
	ve.vuc(ds, huong, rong, CHAY, KHEP_4, 0.1, QUET_4)
	for i in range(1, 14):      # đá vỡ hai bên mép vực
		var s := i / 14.0
		for b: float in [-1.0, 1.0]:
			var ra: Vector3 = (ng * b + huong * randf_range(-0.3, 0.3)).normalized()
			var to := i % 2 == int(b > 0.0)
			var x: Dictionary = ve.moc(ds[i] + ng * b * (rong + (0.34 if to else 0.2)), ra, randf_range(0.35, 0.6), randf_range(0.62, 0.95) * _gan_may(ra) * (0.8 if to else 1.0), s * CHAY + 0.02, KHEP_4 + s * (QUET_4 - CHAY) + 0.35 + randf() * 0.3, false, "goc" if to else "canh", 0.1)
			_hen(KHEP_4 + s * QUET_4, func() -> void: x.xo = -ng * b * rong * 0.5)
		_hen(s * CHAY, func() -> void:
			ve.khoi(ds[i] + Vector3(0, 0.2, 0), Vector3(0, 1.4, 0), 0.25, 0.45)
			if i % 3 == 0:
				tran.rung(0.3)
				ve.hon(ds[i] + Vector3(0, 0.2, 0), Vector3(randf_range(-1.5, 1.5), randf_range(3.5, 6.0), randf_range(-0.6, 1.0)), randf_range(4.0, 8.0), 0.8))
	for x: Array in _doc_khe(XA_4, 1.75):
		var q: Node3D = x[0]
		var s: float = clampf((x[1] + 0.3) / XA_4, 0.0, 1.0)
		var cho: Vector3 = ds[clampi(roundi(s * 14.0), 0, 14)]
		var ben := Vector3(0, 0, 1) if absf(huong.x) > 0.6 else ng * (1.0 if x[2] >= 0.0 else -1.0)      # văng ra phía nhìn thấy, không rơi lấp sau dãy đá
		_hen(s * CHAY + 0.04, func() -> void:
			if _mang_duoc(q):
				_danh(q, 1.3, 0.0, true)
				dang_roi.append([q, cho]))
		_hen(KHEP_4 + s * QUET_4 + 0.05, func() -> void:      # vực sập tới chân: bị đá đội lên
			dang_roi = dang_roi.filter(func(y: Array) -> bool: return is_instance_valid(y[0]) and y[0] != q)
			_len_mep(q)
			if _mang_duoc(q):
				_danh(q, 2.7, 0.0, true)
				dang_vang.append([q, q.position, MatCao.san(cho + ben * 1.75 + huong * 0.3), t])
				_choang(q, 1.0))
	const N := 10
	for i in N:      # núi mọc từ gần tới xa, ngọn cuối lớn nhất
		var s := (i + 0.6) / (N - 0.4)
		var cuoi := i == N - 1
		var p: Vector3 = ds[clampi(roundi(s * 14.0), 0, 14)] + ng * randf_range(-0.12, 0.12)
		var ti := 1.8 if cuoi else lerpf(0.55, 1.22, s) * randf_range(0.93, 1.07)
		var tre := KHEP_4 + s * QUET_4 + 0.03
		var x: Dictionary = ve.moc(p, (huong + ng * randf_range(-0.3, 0.3)).normalized(), 0.12 if cuoi else 0.3, ti, tre, 9.0, i >= 3, "goc", 0.1)
		for b: float in [-1.0, 1.0]:      # đá vụn xô ra hai bên chân cột
			for j in (3 if cuoi else 1):
				var r2 := (ng * b + huong * 0.4).normalized().rotated(Vector3.UP, (j - 1) * 0.8 if cuoi else 0.0)
				ve.moc(p + r2 * (0.42 + 0.42 * ti), r2, randf_range(0.45, 0.7), ti * randf_range(0.7, 0.95) * _gan_may(r2), tre + 0.04, 1.0 + 0.3 * s, false, "canh", 0.1)
		_hen(tre, func() -> void:
			tran.rung(0.9 if cuoi else 0.35)
			ve.bui_vong(p, 0.4 + 0.3 * ti, 10 if cuoi else 4, 2.3, 0.7 + 0.25 * s)
			for j in (10 if cuoi else 2):
				ve.hon(p + Vector3(0, 0.5, 0), Vector3(randf_range(-2.2, 2.2), randf_range(3.0, 7.0), randf_range(-0.8, 1.6)), randf_range(4.0, 10.0), 0.9)
			if cuoi:
				_dung_hinh(0.05)
				ve.tia_nut(p, 8, 0.6, 2.8, 0.14, 1.4, randf())
				for q in _vung(p, 2.3, 1.4, 3.0, true, 7.0):
					_choang(q, 1.0)
					_ep(q))
		_hen(KHEP_4 + QUET_4 + 0.5 + 0.26 * s, func() -> void:      # cả dãy đổ theo hướng đánh, từ gần tới xa
			ve.vo_cot(x, huong * randf_range(1.8, 3.0) + ng * randf_range(-1.0, 1.0) + Vector3(0, randf_range(1.2, 2.2), 0), 0.8)
			x.lun = 0.7
			if cuoi:
				tran.rung(0.6)
				ve.bui_vong(p, 0.9, 10, 2.6, 1.0)
				for j in 6:
					ve.hon(p + Vector3(0, 1.8, 0), Vector3(randf_range(-2.6, 2.6), randf_range(1.0, 3.0), randf_range(-0.8, 1.6)), randf_range(5.0, 10.0), 0.9))


## Đang sụt dưới vực thì kéo lên lại mặt đất.
func _len_mep(q: Variant) -> void:
	if is_instance_valid(q) and q.do_bay < 0.0:
		q.do_bay = 0.0


func _nhip_vuc(delta: float) -> void:
	const BAY_ := 0.5
	for x: Array in dang_vang:
		if _mang_duoc(x[0]):
			var u := clampf((t - x[3]) / BAY_, 0.0, 1.0)
			x[0].mang_di(x[1].lerp(x[2], u), 2.3 * sin(PI * u), 0.0)
	dang_vang = dang_vang.filter(func(x: Array) -> bool: return t - x[3] < BAY_)
	for x: Array in dang_roi:
		if _mang_duoc(x[0]):
			x[0].mang_di(x[0].position.lerp(x[1], 0.3), 0.0)
			x[0].do_bay = maxf(x[0].do_bay - 8.0 * delta, -0.8)      # chân lún dưới mép vực


# ---------------------------------------------------------------- 5. Khai Thiên Phủ

var riu_a: Dictionary = {}
var toi_ := 0.0        # trời đang tối bấy nhiêu (0 tới 1)
var toi_den := 0.0
var loe_sang := 0.0      # chớp sáng lúc rìu chạm đất
var ngua_nay := 0.0        # máy quay ngước lên bấy nhiêu mét khi rìu dựng trên cao
var ngua_den := 0.0
var ngo_den := 0.0


## Giờ bắt đầu đoạn động tác thứ i.
func _moc_doan(i: int) -> float:
	var dem := 0
	for j in i:
		var e: Array = dong_tac[so][j]
		var dn: Dictionary = nguoi.cb.DON[_hang(e[0])]
		dem += clampi(dn.trung + e[2], 0, dn.gio.size() - 1) - clampi(dn.trung + e[1], 0, dn.gio.size() - 1) + 1
	return moc[mini(dem, moc.size() - 1)]


func _gio_len() -> void:
	toi_den = 1.0
	ngo_den = 2.6
	_lui_may(1.24)
	_hen(maxf(_moc_doan(1) - 0.12, 0.02), _dung_riu)


## Mặt phẳng bổ: đánh ngang thì bổ thẳng đứng, đánh dọc màn hình thì hơi chéo cho thấy mặt lưỡi rìu.
func _mat_bo() -> Vector3:
	var ng := Vector3(-huong.z, 0, huong.x)
	var g := 0.0 if absf(huong.x) > 0.6 else 0.32
	return (Vector3.UP * cos(g) + ng * sin(g)).normalized()


func _dung_riu() -> void:
	const DUNG_ := 1.72      # góc cây rìu dựng lên, quá thẳng đứng một chút
	const TO := VR.CO_RIU
	var len_ := _mat_bo()
	riu_a = ve.riu_lon(nguoi.position + Vector3(0, 1.0, -0.45) - huong * 0.4, huong, len_, DUNG_, TO, 0.62)
	riu_a.run = 1.0
	if absf(huong.x) <= 0.6:      # đánh dọc màn hình: lúc dựng thì quay mặt lưỡi về phía mình, bổ xuống mới lật cạnh
		riu_a.xo0 = 1.2
		riu_a.xo1 = 0.34
	ngua_den = 3.6
	_lui_may(1.36)
	var p := MatCao.san(nguoi.position)
	tran.rung(0.4)
	ve.tia_nut(p, 9, 0.5, 3.4, 0.13, 2.0, randf())
	ve.bui_vong(p, 1.0, 12, 2.4, 1.0)
	for i in 34:      # đất đá bay lên tụ thành rìu
		var g := randf() * TAU
		var r := randf_range(1.5, 5.0)
		var f := i / 34.0
		_hen(0.017 * i, func() -> void: ve.boc(MatCao.san(nguoi.position + Vector3(cos(g) * r, 0, sin(g) * r)), 0.26, Vector3(0, 1.0, 0) + ve._truc(riu_a, DUNG_) * TO * minf(8.0 * f + 0.8, 6.0) + len_.cross(huong) * randf_range(-0.3, 0.3) + huong * randf_range(-1.6, 1.6) * f, randf_range(1.0, 2.2)))
	for q: Node3D in _quai():
		if _phang(q.position - nguoi.position).length() < 11.0:
			_choang(q, 1.4)
	_hen(0.4, func() -> void: tran.rung(0.35))
	_hen(maxf(tc - t - 0.14, 0.05), func() -> void:
		riu_a.run = 0.0
		ve.bo_cay(riu_a, 0.1, 0.2))


func _chieu_5() -> void:
	_hen(0.06, _khai_thien)


func _khai_thien() -> void:
	var dau := MatCao.san(nguoi.position + huong * (5.4 * VR.CO_RIU - 0.4))
	toi_den = 0.35
	loe_sang = 1.0
	ngua_den = 0.0
	_lui_may(1.24)
	tran.rung(1.0)
	_dung_hinh(0.13)
	ve.bui_vong(dau, 1.6, 20, 5.2, 1.35)
	ve.bui_vong(dau, 3.2, 14, 3.2, 1.0)
	ve.tia_nut(dau, 11, 1.2, 6.2, 0.2, 2.0, randf())
	ve.loe(dau - huong * 6.0, dau + huong * 7.0)
	ve.toac(MatCao.san(nguoi.position + huong * 1.6), huong, 12.5, lerpf(0.62, 0.95, absf(huong.x)), 0.16, 1.5, 1.05)
	_khien(0.12)
	var ng := Vector3(-huong.z, 0, huong.x)
	_ghi_tam(dau, 3.4, 7.0)
	for q: Node3D in _quai():      # trúng dọc theo cả cây rìu và đường đất toác
		var v := _phang(q.position - nguoi.position)
		var doc := v.dot(huong)
		var lech_ := v.dot(ng)
		if doc > -0.6 and doc < 14.5 and absf(lech_) < 3.4 + float(q.so.get("than", 0.4)):
			_trung(q, 7.0, ng * (1.0 if lech_ >= 0.0 else -1.0) * 7.0, true, 7.0)
			_choang(q, 1.6)
	_hen(1.05, func() -> void:
		tran.rung(0.5)
		_nguoi_dan()
		riu_a.vo = ve.t)


## Trời sáng lại, máy quay về chỗ cũ.
func _nguoi_dan() -> void:
	da["dan"] = true
	toi_den = 0.0
	ngo_den = 0.0
	ngua_den = 0.0
	_lui_may(1.0)


func _lui_may(lan: float) -> void:
	if tran.may_quay and "xa_chieu" in tran.may_quay:
		tran.may_quay.xa_chieu = lan


func _nhip_troi(delta: float) -> void:
	if da.has("sang"):
		return
	ngua_nay = lerpf(ngua_nay, ngua_den, 1.0 - exp(-(5.0 if ngua_den > 0.0 else 12.0) * delta))
	toi_ = move_toward(toi_, toi_den, delta * (2.4 if toi_den > toi_ else 1.6))
	loe_sang = move_toward(loe_sang, 0.0, delta * 7.0)
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = huong * ngo_den + Vector3(0, 0, -ngua_nay * (1.0 + 0.75 * maxf(huong.z, 0.0)))
	_to_troi()
	if da.has("dan") and toi_ == 0.0 and loe_sang == 0.0:
		da["sang"] = true
		_sang_lai()


## Nắng và sáng nền theo toi_, loe_sang. Mức nắng gốc nằm ở sổ chung trên tran (chieu_truong_chung.gd cũng dùng): nhiều chiêu cùng làm tối thì chiêu xong cuối cùng mới trả lại nắng.
func _to_troi() -> void:
	var so_toi: Dictionary = tran.get_meta("so_toi", {})
	if so_toi.is_empty():
		var nang: Array = []
		for d_: DirectionalLight3D in tran.get_parent().find_children("*", "DirectionalLight3D", true, false):
			nang.append([d_, d_.light_energy])
		tran.set_meta("nang_goc", [tran.moi_truong.ambient_light_energy if tran.moi_truong else 0.0, nang])
	so_toi[get_instance_id()] = 0.7 * toi_
	tran.set_meta("so_toi", so_toi)
	_dat_nang(lerpf(1.0, 0.3, toi_) + loe_sang * 0.9, lerpf(1.0, 0.62, toi_))


func _dat_nang(nang: float, nen_: float) -> void:
	var goc_: Array = tran.get_meta("nang_goc")
	if tran.moi_truong:
		tran.moi_truong.ambient_light_energy = goc_[0] * nen_
	for e: Array in goc_[1]:
		if is_instance_valid(e[0]):
			e[0].light_energy = e[1] * nang


func _sang_lai() -> void:
	if so != 4 or not is_instance_valid(tran):
		return
	_lui_may(1.0)
	if is_instance_valid(tran.may_quay) and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = Vector3.ZERO
	var so_toi: Dictionary = tran.get_meta("so_toi", {})
	if not so_toi.erase(get_instance_id()):
		return
	tran.set_meta("so_toi", so_toi)
	if so_toi.is_empty():
		_dat_nang(1.0, 1.0)
