extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Bản Dựng Đá đầu, CẤT KHO (kho_chieu_moi.gd RIU_BAN2): chỉ khác chiêu 4 là tảng đá lăn.
## Thạch Sơn Phái, rìu (Thổ), nam nữ chung: đỡ đòn, khiêu khích, khiên; ba chiêu gần, một chiêu xa, một chiêu buff. Lối chơi riêng: DỰNG ĐÁ, theo truyện Nghiêm Thạch và Kiều Mãn
## (docs/truyen_nhan_vat/vung_tho.md): chiêu nào cũng để lại cột đá đứng che cho mình, bổ vỡ cột thì đá văng trúng địch và khiên dày thêm (dung_da.gd).
## 1 bổ dọc một nhát, đất nứt thành hàng gai đá, cuối hàng mọc cột · 2 giậm đất, năm cột trồi lên quanh mình, cả bầy bỏ hết mà lao vào mình
## 3 (buff) đứng cho vững: khiên lớn, ai đánh mình thì gai đá đâm ngược lên, hết giờ đất trả lại · 4 quét văng tảng đá lăn xô địch đi rồi vỡ
## 5 (mạnh nhất) nhảy lên bổ xuống, đất rung ba đợt, mọi cột đang đứng vỡ tung bay về chỗ bổ
## Hai hướng để dành làm nhánh tiến hóa: Mỗi Ngày Một Nhát, Bò Thắng Nhau Bằng Chân (docs/ky_nang/chieu_moi.md).

const TAM := ["cot_da", "da_lan", "tho_riu_k_coc", "tho_dan_gai", "kn_dan_nut", "kn_dan_da", "kn_dan_khien", "kn_rn_chem", "song"]
const SONG_DAT := preload("res://chien_dau/song_dat.gdshader")
const PG := preload("res://chien_dau/phep_gio.gd")
const T_BUFF := 9.0
const R_THANH := 2.5         # chiêu 2: cột đứng cách mình
const R_KHICH := 6.5
const TAM_LAN := 11.0        # chiêu 4
const TOC_LAN := 13.5
const R_DA := 0.95
const DOT := [[2.8, 2.5], [4.6, 1.1], [6.4, 1.1]]      # chiêu 5: ba đợt [lan tới, gấp mấy sức đánh]

var da_lan: Sprite3D
var lan_cho := Vector3.ZERO
var lan_di := 0.0
var lan_het := TAM_LAN
var lan_luc := -1.0
var xo: Array[Node3D] = []
var tra := 0.0               # buff: đòn đã chịu, tính theo sức đánh, lúc hết trả lại
var gai_cho := 0.0


func _init() -> void:
	mau_vai = DAT
	# Nghiêm Thạch dùng khung đòn J, JJ, JJJ, K, hất (rìu vẽ liền trong hình); Kiều Mãn: tu_the_riu.gd
	dong_tac = [[[JJJ, -7, 8, 1.0]], [[K, -6, 6, 0.95]], [[K, -4, 6, 0.8]], [[HAT, -7, 7, 0.9]], [[K, -7, -3, 0.7], [JJJ, -6, 9, 0.9]]]
	doan_chinh = [0, 0, 0, 0, 1]
	nghi = [0.28, 0.32, 0.35, 0.3, 0.6]
	dai_tong = [1.6, 1.4, T_BUFF + 0.9, 2.4, 2.2]


func _dd() -> Node3D:
	return nguoi.dung_da if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.dung_da) else null


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(minf(cach, 8.0), 1.7)
		1: _tinh_lao(minf(cach, 6.0), 1.2, 0.0)
		4:
			_tinh_lao(minf(cach, 7.0), 2.0, 0.0)
			_nhin(Vector3(0, 0, -1.0))


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	super()
	if so == 4:
		_nhin(Vector3.ZERO)
	if is_instance_valid(da_lan):
		da_lan.queue_free()


func _lam(delta: float) -> void:
	match so:
		0, 1: _lao(delta)
		2:
			if da.has("buff"):
				if not _con_buff():
					pass
				elif t >= float(da.buff) - 0.05:
					_dat_tra()
		3: _nhip_lan(delta)
		4:
			_lao(delta)
			if t < tc:
				cao = (1.7 if nguoi.tu_the().is_empty() else 0.9) * sin(PI * clampf((t / tc - 0.4) / 0.6, 0.0, 1.0))
			else:
				cao = 0.0
				if t > tc + 0.8 and _mot_lan("thoi_nhin"):
					_nhin(Vector3.ZERO)


# ---------------- hình chung

func _gai(p: Vector3, co := 1.0) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("tho_dan_gai", 5, 4, 20, 65, 40, Vector2(32, 34), p, 26.0, randf() < 0.5, 1.0)
	s.scale *= co
	DUNG_HINH.nen(s, _mat_san())


## Vòng đất dồn ra tới r mét.
func _song_dat(p: Vector3, r: float, giay := 0.32) -> void:
	var m := MeshInstance3D.new()
	var d_ := PlaneMesh.new()
	d_.size = Vector2.ONE * (r * 2.0 + 0.8)
	d_.subdivide_width = 24
	d_.subdivide_depth = 24
	m.mesh = d_
	var vl := ShaderMaterial.new()
	vl.shader = SONG_DAT
	vl.set_shader_parameter("het", r)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.position = MatCao.san(p) + Vector3(0, 0.03, 0)
	tran.add_child(m)
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "lan"), 0.2, r, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(m.queue_free)


## Đá văng tung toé, kèm bụi.
func _vang_da(p: Vector3, n: int, xa: float) -> void:
	tran.bui(MatCao.san(p))
	if _dd():
		_dd()._manh(MatCao.san(p) + Vector3(0, 0.8, 0.25), n, xa)


func _khien(phan: float, giay := 6.0) -> void:
	nguoi.them_khien(nguoi.mau_toi_da * phan, giay)


# ---------------- 1. Khai Sơn: một nhát bổ dọc, đất nứt chạy thẳng tới thành hàng gai đá, cuối hàng một cột đá trồi lên

func _chieu_1() -> void:
	var q := _con_don(3.2)
	var p := MatCao.san(q.position if q else _cho_nguoi() + huong * 1.8)
	_nut(p, 1.0)
	tran._coc_da(p, 1.05, randf() < 0.5)
	tran.rung(0.5)
	_vang_da(p, 8, 1.6)
	if q:
		_danh(q, 3.1, 0.0, true)
		_choang(q, 1.0)
		_dung_hinh(0.07)
	for q2 in _vung(p, 1.4, 1.5, 3.0, true, 0.0, "hang"):
		if q2 != q:
			_choang(q2, 0.6)
	if q:
		da[["hang", q]] = true
	for i in 4:
		_hen(0.05 * (i + 1), func() -> void:
			var g := MatCao.san(p + huong * (0.95 * (i + 1)))
			_gai(g, 1.15 + 0.08 * i)
			_vung(g, 1.0, 1.5, 3.0, true, 5.0, "hang"))
	if _dd():
		_dd().dung(p + huong * 4.6, 0.25)
	_khien(0.04)


# ---------------- 2. Giậm Đất Dựng Thành: năm cột đá trồi lên quanh mình, hất cả bầy, con nào cũng quay sang đánh mình

func _chieu_2() -> void:
	var p := MatCao.san(goc2)
	_nut(p, 1.25)
	_song_dat(p, R_THANH + 1.3)
	tran.rung(0.5)
	var g0 := atan2(huong.z, huong.x) + PI / 5.0      # chừa trống phía trước cho dễ đánh
	for i in 5:
		var h := Vector3(cos(g0 + TAU * i / 5.0), 0, sin(g0 + TAU * i / 5.0))
		if _dd():
			_dd().dung(p + h * R_THANH, 0.03 * i)
		_hen(0.03 * i, func() -> void: _gai(p + h * (R_THANH + 0.75), 1.0))
	var n := 0
	for q in _vung(p, R_THANH + 1.2, 2.1, 1.5, true, 6.5):
		n += 1
	for q: Node3D in _quai():
		if _cach(q, p) < R_KHICH:
			q.khieu_khich(4.0)
	_khien(0.09 + 0.02 * mini(n, 4))


# ---------------- 3. Đứng Cho Vững (buff)

func _chieu_3() -> void:
	_bat_buff("Đứng Cho Vững", T_BUFF)
	_khien(0.28, T_BUFF)
	var p := MatCao.san(nguoi.position)
	_nut(p, 1.15)
	_song_dat(p, 3.4)
	_den(p + Vector3(0, 1.4, 0.6), 3.0, 5.0, 0.6)
	tran.rung(0.4)
	_vung(p, 3.2, 1.0, 7.0, true)
	if _dd():
		for i in 2:
			_dd().dung(p + Vector3(1.5 * (1 if i == 0 else -1), 0, -0.5), 0.05 * i)
	for q: Node3D in _quai():
		if _cach(q, p) < R_KHICH + 1.0:
			q.khieu_khich(5.0)


func do_nuoc(luong: float) -> float:
	return luong * 0.65


func bi_danh(ai: Node3D, luong: float) -> void:
	tra = minf(tra + luong / maxf(sat, 1.0) * 0.6, 2.5)
	if t < gai_cho:
		return
	gai_cho = t + 0.25
	tran.bui(nguoi.position)
	if ai == null or not ai.con_song() or _cach(ai, nguoi.position) > 9.0:
		return
	var p := MatCao.san(ai.position)
	_gai(p, 1.3)
	tran.rung(0.15)
	_trung(ai, 1.0, _phang(ai.position - nguoi.position).normalized() * 3.0, true, 4.0)


## Hết giờ: bao nhiêu đòn đã chịu, đất trả lại.
func _dat_tra() -> void:
	var p := MatCao.san(nguoi.position)
	for i in 7:
		var g := TAU * i / 7.0
		_gai(p + Vector3(cos(g), 0, sin(g)) * 2.0, 1.35)
	_nut(p, 1.3)
	_song_dat(p, 4.0)
	tran.rung(0.45)
	_vung(p, 3.8, 1.8 + tra, 9.0, true, 5.0)
	_tat_buff()


# ---------------- 4. Đá Lăn Dốc: tảng đá trồi lên, quét rìu cho lăn đi, xô địch theo rồi vỡ, chỗ vỡ còn lại một cột đá

func _chieu_4() -> void:
	lan_cho = MatCao.san(_cho_nguoi() + huong * 1.1)
	lan_luc = t
	lan_di = 0.0
	lan_het = TAM_LAN
	if _co_dich() and _cach(dich, _cho_nguoi()) < TAM_LAN + 1.0:
		lan_het = clampf(_phang(dich.position - lan_cho).length() + 2.2, 4.0, TAM_LAN + 1.5)
	_nut(lan_cho, 0.7)
	_vang_da(lan_cho, 7, 1.3)
	tran.rung(0.35)
	da_lan = PG.hinh(tran, "da_lan", 12, 1, lan_cho + Vector3(0, R_DA, 0), 1.05, 0.95)
	DUNG_HINH.nen(da_lan, _mat_san())


func _nhip_lan(delta: float) -> void:
	if lan_luc < 0.0 or not is_instance_valid(da_lan):
		return
	var truoc_ := lan_cho
	var buoc := TOC_LAN * delta
	lan_cho = MatCao.san(lan_cho + huong * buoc)
	lan_di += buoc
	da_lan.position = lan_cho + Vector3(0, R_DA + absf(sin(lan_di * 1.5)) * 0.18, 0.05)
	da_lan.frame = posmod(int(-lan_di / R_DA / TAU * 12.0 * (1.0 if huong.x >= 0.0 else -1.0)), 12)
	if da.get("bui_lan", 0.0) < lan_di:
		da["bui_lan"] = lan_di + 0.9
		tran.bui(lan_cho)
	for q: Node3D in _quai():
		if not q in xo and _cach(q, lan_cho) < 1.25:
			xo.append(q)
			_vang_da(q.position, 4, 1.1)
			tran.rung(0.25)
			_danh(q, 2.2, 0.0, true)
	for i in xo.size():
		var q: Variant = xo[i]
		if is_instance_valid(q) and q.con_song():
			var ngang := Vector3(-huong.z, 0, huong.x) * (0.0 if i == 0 else 0.45 * (1 if i % 2 == 0 else -1))
			q.mang_di(MatCao.san(lan_cho + huong * 0.95 + ngang), 0.15)
	if lan_di >= lan_het or absf(lan_cho.y - truoc_.y) > 0.9:      # hết đà, hay đâm vào vách
		_da_vo()


func _da_vo() -> void:
	lan_luc = -1.0
	da_lan.queue_free()
	var p := lan_cho
	for q: Variant in xo:
		if is_instance_valid(q) and q.con_song():
			q.tha_ra()
	tran._coc_da(p, 1.1, randf() < 0.5)
	_nut(p, 1.0)
	_song_dat(p, 2.5, 0.25)
	_vang_da(p, 14, 2.1)
	tran.rung(0.45)
	for q in _vung(p, 2.3, 1.6, 3.0, true, 5.5):
		_choang(q, 0.9)
	if _dd():
		_dd().dung(p, 0.15)


# ---------------- 5. Cả Mặt Đất Lên Tiếng: bổ xuống một nhát, đất rung ba đợt lan ra, cột nào đang đứng cũng vỡ tung bay về chỗ bổ

func _chieu_5() -> void:
	var p := MatCao.san(dich.position if _co_dich() and _cach(dich, _cho_nguoi()) < 3.4 else _cho_nguoi() + huong * 1.8)
	tran.rung(0.8)
	_dung_hinh(0.08)
	_den(p + Vector3(0, 2.0, 1.5), 4.0, 9.0, 0.8)
	_nut(p, 1.35)
	tran._coc_da(p, 1.7, false)
	for k in 3:
		_hen(0.17 * k, _dot_rung.bind(p, k))
	if _dd():
		var i := 0
		for c: Dictionary in _dd().gan(p, 13.0):
			_hen(0.1 + 0.05 * i, _cot_bay.bind(c, p))
			i += 1


func _dot_rung(p: Vector3, k: int) -> void:
	var r: float = DOT[k][0]
	_song_dat(p, r, 0.3)
	if k > 0:
		tran.rung(0.5)
		var n := 7 + k * 4
		for i in n:
			var g := TAU * (i + 0.5 * k) / n
			var cho := p + Vector3(cos(g), 0, sin(g)) * (r - 0.8)
			if i % 3 == 0:
				tran._coc_da(cho, 0.95 + 0.1 * k, i % 2 == 0)
			else:
				_gai(cho, 1.45)
	var n2 := _vung(p, r, DOT[k][1], 1.0, true, 5.5 if k < 2 else 7.0).size()
	if k == 0:
		_khien(0.06 + 0.02 * mini(n2, 5))


## Một cột vỡ ra, cả tảng bay về chỗ bổ rồi nổ.
func _cot_bay(c: Dictionary, p: Vector3) -> void:
	if not _dd() or not c in _dd().cot:
		return
	var tu: Vector3 = _dd().lay(c) + Vector3(0, 1.0, 0.1)
	_khien(0.035)
	var s := PG.hinh(tran, "da_lan", 12, 1, tu, 0.6, 0.95)
	DUNG_HINH.nen(s, _mat_san())
	var toi := p + Vector3(randf_range(-0.7, 0.7), 0.5, randf_range(-0.4, 0.4))
	var goi : Variant = weakref(self)
	var tw := s.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_method(func(u: float) -> void:
		s.position = tu.lerp(toi, u) + Vector3(0, 2.4 * sin(PI * u), 0)
		s.frame = int(u * 20.0) % 12, 0.0, 1.0, 0.32)
	tw.tween_callback(func() -> void:
		var m: Variant = goi.get_ref()
		if m != null and is_instance_valid(m.nguoi):
			m._vang_da(toi, 6, 1.4)
			m.tran.rung(0.25)
			m._vung(p, 2.8, 0.3, 0.0, true))
	tw.tween_callback(s.queue_free)
