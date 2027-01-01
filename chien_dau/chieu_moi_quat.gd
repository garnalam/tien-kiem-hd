extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Băng Tâm Các (Thủy), nam nữ chung: đánh gần ba chiêu, một chiêu xa, một chiêu buff. Lối chơi riêng: MẮT XOÁY, theo truyện Lam Tuyền và Tạ Lãng (docs/truyen_nhan_vat/vung_thuy.md):
## người là tâm xoáy nước, quái bị quạt trúng thì bị cuốn quay vòng quanh người, va vào nhau, mỗi con đang quay hồi máu cho mình (mat_xoay.gd).
## 1 lướt qua một con, cuốn nó theo · 2 múa một vòng, hút cả bầy vào · 3 (buff) mắt bão: xoáy tự hút quái, đi đâu theo đó, hồi gấp đôi
## 4 văng một con đang quay ra xa (chưa có con nào thì phẩy một xoáy nhỏ đi bắt về) · 5 (mạnh nhất) lốc cuốn cả bầy lên trời rồi giáng xuống
## Hai hướng để dành làm nhánh tiến hóa: Có Vay Có Trả, Ném Ra Phải Về (docs/ky_nang/chieu_moi.md).

const TAM := ["kn_qu_trung", "kn_cn_vong", "kn_trnu_vo", "kn_rn_chem", "thuy_truong_jjj_no", "bt_bot", "song"]
const PN := preload("res://chien_dau/phep_nuoc.gd")
const XN := preload("res://chien_dau/xoay_nuoc.gd")
const VONG_NUOC := preload("res://chien_dau/vong_nuoc.gdshader")
const BUNG_NUOC := preload("res://chien_dau/bung_nuoc.gdshader")
const NUOC := Color(0.55, 0.88, 1.0)
const T_BUFF := 10.0
const R_HUT := 4.6              # chiêu 2
const TAM_XA := 11.0            # chiêu 4
const R_VO := 2.2
const R_LOC := 5.0              # chiêu 5
const T_LOC := 1.35

var nem: Node3D                 # chiêu 4: con bị văng đi
var nem_tu := Vector3.ZERO
var nem_toi := Vector3.ZERO
var nem_luc := -1.0
var nem_lau := 0.3
var xoay_nho: Node3D            # chiêu 4: xoáy nhỏ bay đi bắt
var bat_luc := -1.0
var loc: Node3D                 # chiêu 5
var loc_luc := -1.0


func _init() -> void:
	mau_vai = LAM
	# khung người: tu_the_quat.gd; dong_tac chỉ để phòng khi thiếu bảng ấy
	dong_tac = [[[DAM, -99, 99, 1.0]], [[JJ, -99, 99, 1.2]], [[J, -99, 99, 1.0]], [[JJ, -99, 99, 1.1]], [[K, -99, 99, 1.1]]]
	nghi = [0.2, 0.45, 0.25, 0.3, T_LOC + 0.18]
	dai_tong = [1.0, 1.2, 0.8, 2.6, T_LOC + 1.6]


func _mx() -> Node3D:
	return nguoi.mat_xoay if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.mat_xoay) else null


func _cuon(q: Variant, giay: float) -> void:
	if _mx() and _mang_duoc(q):
		_mx().cuon(q, giay)


func _hoi(phan: float) -> void:
	if _mx():
		_mx().hoi(phan)


func _dang_quay(q: Variant) -> bool:
	return _mx() != null and _mx().quay_quanh(q)


func _truoc(cach: float) -> void:
	var quay_ := _dang_quay(dich)      # nó đang quay quanh mình rồi thì đứng tại chỗ mà quạt
	match so:
		0: _tinh_lao(cach, -1.3, 3.0)
		1: _tinh_lao(minf(cach, 7.0), 1.6, 0.0)
		3:
			if _mx():
				nem = _mx().chon_nem(huong, tc, dich)
				_mx().them_gio(0.6)
		4:
			_tinh_lao(minf(cach, 7.0), 1.9, 0.0)
			_nhin(Vector3(0, 0, -1.2))
	if quay_:
		quang_lao = 0.0


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	super()
	if so == 4:
		_nhin(Vector3.ZERO)
		if loc_luc >= 0.0 and not da.has("giang") and is_instance_valid(nguoi) and is_instance_valid(nguoi.mat_xoay):
			nguoi.mat_xoay.het_loc()
	for x: Variant in [loc, xoay_nho]:
		if is_instance_valid(x):
			x.queue_free()


func _lam(delta: float) -> void:
	match so:
		0, 1: _lao(delta)
		3: _bay(delta)
		4:
			_lao(delta)
			_loc_quay(delta)


func _no(p: Vector3, co: float) -> void:
	tran.hinh_dong("kn_qu_trung", 5, 2, 9, 132, 122, Vector2(66, 61), p + Vector3(0, 0.9, 0.3), 28.0, randf() < 0.5, co)


# ---------------- 1. Phẩy Quạt: lướt xuyên qua một con, cứa bằng mép quạt, dòng nước cuốn nó theo

func _chieu_1() -> void:
	var q := _con_don(4.0)
	var p: Vector3 = q.position if q else _cho_nguoi() - huong * 0.6
	_vet_chem(p + Vector3(0, 0.95, 0.25), 0.85, LAM, 0.35 * ben)
	PN.vong(tran, p + Vector3(0, 0.95, 0.1), huong, 0.2, 0.9, 0.3)
	for i in 6:
		PN.bot(tran, p + Vector3(randf_range(-0.5, 0.5), randf_range(0.3, 1.2), 0.3), randf_range(0.5, 1.1), randf_range(0.35, 0.6))
	tran.rung(0.22)
	if q:
		_no(p, 0.45)
		_danh(q, 1.9, 0.0)
		_dung_hinh(0.05)
		_hoi(0.03)
		_cuon(q, 2.8)
	if _mx():
		_mx().them_gio(0.5)


# ---------------- 2. Thuận Dòng: múa một vòng, cả bầy bị hút vào xoáy, mỗi vòng quạt xoáy quay nhanh thêm

func _chieu_2() -> void:
	var p := MatCao.san(nguoi.position)
	_vong_song(p, R_HUT, LAM, 0.35)
	tran.rung(0.3)
	for i in 8:      # nước từ ngoài bị kéo vào
		var g := TAU * i / 8.0 + randf() * 0.4
		var h := Vector3(cos(g), 0, sin(g))
		PN.vong(tran, p + h * R_HUT * 0.8 + Vector3(0, 0.6, 0), h, 0.55, 0.12, 0.3)
	if _mx():
		_mx().loe(R_HUT)
		_mx().them_gio(0.5)
	_hoi(0.02)
	for q: Node3D in _vung(p, R_HUT, 1.0, 0.0):
		_cuon(q, 3.6)
	for i in 2:
		_hen(0.24 * (i + 1), func() -> void:
			if not is_instance_valid(nguoi):
				return
			if _mx():
				_mx().them_gio(0.45)
			_vong_song(nguoi.position, 3.2, LAM, 0.25)
			for q: Node3D in _vung(nguoi.position, 3.4, 0.6, 0.0):
				_cuon(q, 3.2))


# ---------------- 3. Mắt Bão (buff)

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Mắt Bão", NUOC, 1.2)
	_vong_song(nguoi.position, 4.6, LAM, 0.45)
	tran.rung(0.25)
	_den(nguoi.position + Vector3(0, 1.3, 0.5), 3.0, 4.5, 0.8)
	_hoi(0.06)
	if _mx():
		_mx().loe(3.6)
		_mx().them_gio(0.8)
		_mx().bat_buff(T_BUFF)


# ---------------- 4. Buông Tay: văng một con đang quay ra xa như ném đá; chưa cuốn được con nào thì phẩy một xoáy nhỏ đi bắt con ở xa về

func _dich_nem() -> Node3D:
	if _co_dich() and dich != nem and not _dang_quay(dich) and _cach(dich, _cho_nguoi()) <= TAM_XA:
		return dich
	var tot: Node3D = null
	var it := TAM_XA
	for q: Node3D in _quai():
		var v := _phang(q.position - _cho_nguoi())
		if q != nem and not _dang_quay(q) and not q.so.has("hien") and v.length() < it and v.normalized().dot(huong) > 0.3:
			it = v.length()
			tot = q
	return tot


func _chieu_4() -> void:
	PN.vong(tran, _cho_nguoi() + huong * 0.8 + Vector3(0, 1.0, 0), huong, 0.2, 0.95, 0.3)
	var q := _dich_nem()
	if _mang_duoc(nem) and _dang_quay(nem):
		_mx().bo(nem, 3.0)
		nem_tu = nem.position
		nem_toi = MatCao.san(q.position if q else _cho_nguoi() + huong * 8.0)
		nem_lau = clampf(_phang(nem_toi - nem_tu).length() / 24.0, 0.16, 0.45)
		nem_luc = t
		tran.rung(0.25)
		return
	nem = q if q else (dich if _co_dich() else null)
	xoay_nho = XN.tao(0.5, 0.45, 1.3, 0.16, 3.0)
	tran.add_child(xoay_nho)
	xoay_nho.nen(_mat_san())
	nem_tu = MatCao.san(_cho_nguoi() + huong * 0.9)
	nem_toi = MatCao.san(nem.position if nem else nem_tu + huong * 7.0)
	nem_lau = clampf(_phang(nem_toi - nem_tu).length() / 22.0, 0.08, 0.5)
	bat_luc = t


func _bay(delta: float) -> void:
	if nem_luc >= 0.0 and not da.has("roi"):      # con quái đang bay
		var u := clampf((t - nem_luc) / nem_lau, 0.0, 1.0)
		var p := nem_tu.lerp(nem_toi, u)
		if _mang_duoc(nem):
			nem.mang_di(p, 0.5 + 1.1 * sin(u * PI), 900.0 * u * signf(huong.x + 0.01))
			if _mot_lan("vet%d" % int((t - nem_luc) / 0.04)):
				PN.vong(tran, p + Vector3(0, 1.0 + 1.1 * sin(u * PI), 0), nem_toi - nem_tu, 0.35, 0.7, 0.25)
		for q: Node3D in _quai():
			if q != nem and not _dang_quay(q) and _cach(q, p) < 1.0 and _mot_lan("quet%d" % q.get_instance_id()):
				_no(q.position, 0.36)
				_danh(q, 1.8, 4.0, true, 5.0)
		if u >= 1.0 and _mot_lan("roi"):
			_roi_dat(nem_toi)
	if bat_luc < 0.0 or not is_instance_valid(xoay_nho):
		return
	xoay_nho.quay(delta * 14.0)
	var u := t - bat_luc
	if u < nem_lau:
		if _mang_duoc(nem):
			nem_toi = nem.position
		xoay_nho.position = MatCao.san(nem_tu.lerp(nem_toi, u / nem_lau))
		return
	if _mot_lan("bat"):
		if not _mang_duoc(nem):
			xoay_nho.tan(0.25)
			bat_luc = -1.0
			return
		nem_tu = nem.position
		_no(nem_tu, 0.42)
		_danh(nem, 2.0, 0.0)
		tran.rung(0.2)
	var w := u - nem_lau
	if not _mang_duoc(nem):
		xoay_nho.tan(0.25)
		bat_luc = -1.0
		return
	xoay_nho.co(0.5 + 0.35 * minf(w * 6.0, 1.0), 1.3 + 0.7 * minf(w * 4.0, 1.0))
	xoay_nho.position = nem.position
	if w < 0.42:
		if not (nem.so.has("trum") or nem.so.has("neo")):
			nem.mang_di(nem_tu, 0.9 * sin(minf(w / 0.42, 1.0) * PI * 0.6), 16.0 * sin(w * 30.0))
		return
	_danh(nem, 1.2, 0.0)
	_hoi(0.03)
	_cuon(nem, 2.8)      # lôi về, nhập vào xoáy quanh mình
	xoay_nho.tan(0.3)
	bat_luc = -1.0


func _roi_dat(p: Vector3) -> void:
	tran.rung(0.45)
	tran.no_nuoc(p, 1.0)
	_vong_song(p, R_VO + 0.4, LAM, 0.3)
	if _mang_duoc(nem):
		nem.tha_ra()
		_danh(nem, 3.4, 0.0, true)
		_choang(nem, 1.2)
	for q: Node3D in _quai():
		if q != nem and not _dang_quay(q) and _cach(q, p) <= R_VO:
			_danh(q, 2.6 if q == dich else 1.8, 2.0, true, 6.0)
	_hoi(0.03)


# ---------------- 5. Lốc Vân Đảo: đứng giữa mắt bão, lốc nước cuốn cả bầy lên quay tít rồi cùng giáng xuống

func _chieu_5() -> void:
	loc_luc = t
	var p := MatCao.san(nguoi.position)
	loc = XN.tao(2.6, 1.0, 0.3, 0.3, 6.0, false)
	for m: MeshInstance3D in loc.vach:
		m.material_override.set_shader_parameter("thua", 0.15)
	tran.add_child(loc)
	loc.position = p
	loc.nen(_mat_san())
	loc.create_tween().tween_method(func(u: float) -> void: loc.co(lerpf(2.8, 1.9, u), 5.4 * u), 0.0, 1.0, 0.5).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	tran.rung(0.4)
	if _mx():
		_mx().loe(R_LOC)
		_mx().bat_loc()
	for q: Node3D in _vung(p, R_LOC, 1.0, 0.0):
		_cuon(q, 9.0)
	for i in 4:
		_hen(0.3 * (i + 1), func() -> void:
			tran.rung(0.12)
			if _mx():
				for q: Node3D in _quai():
					if _mx().co(q):
						_ngam_mau(q, 0.3, LAM)
				for q: Node3D in _quai():      # con mới chạy tới cũng bị cuốn
					if not _mx().co(q) and _cach(q, nguoi.position) <= R_LOC * 0.8:
						_cuon(q, 9.0))
	_hen(T_LOC, _giang)


func _loc_quay(delta: float) -> void:
	if loc_luc < 0.0:
		return
	if is_instance_valid(loc):
		loc.quay(delta * 9.0)
		loc.position = MatCao.san(nguoi.position)
	if not da.has("giang"):
		cao = 0.45 * smoothstep(0.0, 0.5, t - loc_luc)
	else:
		cao = maxf(cao - 6.0 * delta, 0.0)
		if t > tc + T_LOC + 0.5 and _mot_lan("thoi_nhin"):
			_nhin(Vector3.ZERO)


func _giang() -> void:
	da["giang"] = true
	var ds: Array = nguoi.mat_xoay.het_loc() if is_instance_valid(nguoi.mat_xoay) else []
	if is_instance_valid(loc):
		var l := loc
		loc = null
		l.create_tween().tween_method(func(u: float) -> void: l.co(lerpf(1.9, 4.6, u), lerpf(5.4, 0.4, u)), 0.0, 1.0, 0.2)
		l.tan(0.32)
	for q: Node3D in ds:
		if not (q.so.has("trum") or q.so.has("neo")):
			_buong(q, -16.0)
	_hen(0.14, _cham_dat.bind(ds.map(func(q: Node3D) -> WeakRef: return weakref(q))))


func _cham_dat(ds: Array) -> void:
	var p := MatCao.san(nguoi.position)
	tran.rung(0.7)
	_den(p + Vector3(0, 2.5, 2.0), 3.0, 9.0, 0.6)
	var con: Array[Node3D] = []
	for w: WeakRef in ds:
		if _mang_duoc(w.get_ref()):
			con.append(w.get_ref())
	for q: Node3D in _quai():
		if q not in con and _cach(q, p) <= R_LOC:
			con.append(q)
	var he := 1.0 + 0.12 * mini(con.size() - 1, 8)
	for q in con:
		_danh(q, 5.2 * he, 0.0, true)
		if _mang_duoc(q):
			q.day = _phang(q.position - p).normalized() * 5.0
			_choang(q, 1.3)
	_hoi(0.02 * mini(con.size(), 5))
	_vong_nuoc(p, 4.4, 0.6)
	_hen(0.12, func() -> void: _vong_nuoc(p, 3.2, 0.55))
	_bung_nuoc(p + Vector3(0.3, 1.35, 1.6), 1.6, 0.34, 0)
	_bung_nuoc(p + Vector3(0, 1.2, 1.2), 3.0, 0.9, 1)


## Vòng sóng nước nét mảnh loang trên đất tới bán kính r.
func _vong_nuoc(p: Vector3, r: float, giay: float) -> void:
	var tam := PlaneMesh.new()
	tam.size = Vector2.ONE * r * 2.15
	tam.subdivide_width = 24      # uốn theo đất dốc
	tam.subdivide_depth = 24
	_to_nuoc(tam, VONG_NUOC, MatCao.san(p) + Vector3(0, 0.05, 0), r, giay)


## kieu 0: chớp sao · 1: giọt nước toé ra.
func _bung_nuoc(p: Vector3, r: float, giay: float, kieu: int) -> void:
	var tam := QuadMesh.new()
	tam.size = Vector2.ONE * r * 2.4
	var m := _to_nuoc(tam, BUNG_NUOC, p, r, giay)
	m.scale.y = 1.192      # bù góc nhìn chếch của máy quay
	m.material_override.set_shader_parameter("kieu", kieu)


func _to_nuoc(tam: Mesh, to: Shader, p: Vector3, r: float, giay: float) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = tam
	var vl := ShaderMaterial.new()
	vl.shader = to
	vl.set_shader_parameter("r", r)
	vl.set_shader_parameter("k", 0.0)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.position = p
	tran.add_child(m)
	_bao_san(m)
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "k"), 0.0, 1.0, giay)
	tw.tween_callback(m.queue_free)
	return m
