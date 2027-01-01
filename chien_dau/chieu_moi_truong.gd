extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Bích Thủy Cung (Thủy), nam nữ chung: đánh xa cả bốn chiêu, hồi máu. Lối chơi riêng: MỘT HƠI THỞ, theo truyện Giang Trạm và Nguyệt Triều (docs/truyen_nhan_vat/vung_thuy.md):
## quái dính nước thì có ba bọt khí trên đầu, mỗi đòn vỡ một bọt, bọt trôi về hồi máu cho mình, hết bọt thì sặc nước (hoi_tho.gd).
## 1 tia nước thẳng, vỡ hai bọt · 2 khối nước dìm cả bầy, bọt vỡ dần · 3 (buff) nín thở: màn nước che thân, bọt hồi gấp đôi
## 4 nhốt một con vào bong bóng, nhấc lên, bóng vỡ thì mất sạch hơi · 5 (mạnh nhất) cả vùng ngập nước, trăng soi, nước rút cuốn theo mọi hơi thở
## Hai hướng để dành làm nhánh tiến hóa: Hai Chiều Con Nước, Long Vương Huyệt (docs/ky_nang/chieu_moi.md).

const TAM := ["bt_bot", "kn_cn_vong", "kn_trnu_vo", "thuy_truong_jj_cau", "thuy_truong_k_vo", "thuy_truong_jjj_no", "thuy_quat_nu_sen", "vet_dam", "song"]
const PN := preload("res://chien_dau/phep_nuoc.gd")
const HT := preload("res://chien_dau/hoi_tho.gd")
const KHOI := preload("res://chien_dau/khoi_nuoc.gd")
const NUOC := Color(0.55, 0.88, 1.0)
const BONG := preload("res://chien_dau/bong_nuoc.gd")
const TAM_XA := 11.0
const R_DIM := 3.0              # chiêu 2
const T_DIM := 2.9
const T_BUFF := 10.0
const T_BONG := 1.7             # chiêu 4
const R_VO := 2.6
const R_BIEN := 4.8             # chiêu 5
const T_RUT := 1.25

var tam_ := Vector3.ZERO
var khoi: MeshInstance3D
var ngap: Array = []            # chiêu 5: {q, tu, pha}
var bat := -1.0
var bong: MeshInstance3D        # chiêu 4
var r_bong := 1.3
var bi_nhot: Node3D
var nhot_tu := Vector3.ZERO


func _init() -> void:
	mau_vai = LAM
	# khung người: tu_the_truong.gd; dong_tac chỉ để phòng khi thiếu bảng ấy
	dong_tac = [[[J, -99, 99, 1.25]], [[JJJ, -99, 99, 1.15]], [[HAT, -99, 99, 1.3]], [[K, -99, 99, 1.1]], [[JJJ, -99, 99, 1.1]]]
	nghi = [0.22, 0.25, 0.25, 0.35, 0.9]
	dai_tong = [1.5, 3.6, 1.0, 3.0, 2.6]


func _ht() -> Node3D:
	return nguoi.hoi_tho if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.hoi_tho) else null


func _vo_bot(q: Node3D, n := 1, giu := false) -> void:
	if _ht() and _mang_duoc(q):
		_ht().vo(q, n, giu)


func _sac(q: Variant) -> void:
	if _ht() and _mang_duoc(q):
		_ht().sac(q)


func _tay() -> Vector3:
	return nguoi.position + huong * 0.7 + Vector3(0, 1.0, 0.05)


func _truoc(_cach: float) -> void:
	PN.tu(tran, _tay() + Vector3(0, 0.9 if so in [1, 4] else 0.0, 0), huong, tc, [1.0, 1.1, 1.2, 1.0, 1.6][so])
	if so == 4:
		_nhin(huong * (1.4 if mat == "trai" else 2.0))


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	super()
	if so == 4:
		_nhin(Vector3.ZERO)
	if is_instance_valid(bong):
		bong.queue_free()
	if is_instance_valid(khoi) and khoi.is_inside_tree():
		khoi.rut(0.2)


func _lam(_delta: float) -> void:
	match so:
		3: _giu_bong()
		4: _noi()


# ---------------- 1. Không Thừa Một Ly: một tia nước mảnh, thẳng, nhanh; vỡ liền hai bọt

func _chieu_1() -> void:
	var q := _con_don(TAM_XA)
	var a := _tay()
	var b := q.position + Vector3(0, 0.85 + q.cao, 0.1) if q else a + huong * 9.0
	var h := (b - a).normalized()
	var giay := clampf(a.distance_to(b) / 42.0, 0.05, 0.24)
	PN.vong(tran, a, h, 0.15, 0.62, 0.3)
	tran.rung(0.12)
	var s := _tam_hinh("thuy_truong_jj_cau", 4, 2, 0, 1.25)
	_dat_ngang(s, a, h, 1.0)
	s.scale *= Vector3(1.9, 0.8, 1.0)
	var tw := s.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_property(s, "position", b, giay)
	tw.parallel().tween_property(s, "frame", 7, giay)
	tw.tween_callback(s.queue_free)
	_hen(giay, _tia_toi.bind(weakref(q) if q else null, a, b, h))


func _tia_toi(w: WeakRef, a: Vector3, b: Vector3, h: Vector3) -> void:
	PN.tia(tran, a, b, 0.62, 0.3)
	var dai := a.distance_to(b)
	for i in 3:      # vòng nước bung dọc đường, như dưới đáy hồ
		PN.vong(tran, a.lerp(b, 0.3 + 0.28 * i), h, 0.1, 0.42 + 0.08 * i, 0.3 + 0.05 * i)
	for i in int(dai * 1.6):
		PN.bot(tran, a.lerp(b, randf()) + Vector3(0, randf_range(-0.1, 0.1), 0.05), randf_range(0.4, 1.0), randf_range(0.4, 0.8))
	var q: Variant = w.get_ref() if w else null
	if not _mang_duoc(q):
		return
	PN.no(tran, b, 1.25)
	PN.vong(tran, b, h, 0.2, 0.95, 0.32)
	_danh(q, 2.6, 2.5, true)
	_dung_hinh(0.05)
	tran.rung(0.22)
	_vo_bot(q, 2)


# ---------------- 2. Dìm Xuống Đáy: khối nước chụp cả bầy, chậm như dưới đáy hồ, hơi vỡ dần rồi sặc

func _chieu_2() -> void:
	tam_ = MatCao.san(_cho_danh(5.5))
	khoi = KHOI.dat(tran, tam_, R_DIM, 1.55)
	khoi.dang(0.32)
	tran.no_nuoc(tam_, 1.0)
	tran.rung(0.32)
	_vong_song(tam_, R_DIM + 0.8, LAM, 0.35)
	for q: Node3D in _vung(tam_, R_DIM, 1.4, 0.0, true):
		if _ht():
			_ht().dinh(q)
	_dat_khu([tam_], R_DIM, T_DIM, 0.45, func(q: Node3D) -> void:
		q.lam_cham(0.6)
		_ngam_mau(q, 0.32, LAM))
	for i in 3:      # cứ gần một giây mất một hơi
		_hen(0.75 + 0.85 * i, func() -> void:
			for q: Node3D in _quai():
				if _cach(q, tam_) <= R_DIM:
					_vo_bot(q))
	_hen(T_DIM, func() -> void:
		if is_instance_valid(khoi):
			khoi.rut(0.3)
		_vong_song(tam_, R_DIM, LAM, 0.4))


# ---------------- 3. Nín Thở (buff)

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Nín Thở", NUOC, 1.2)
	var p := MatCao.san(nguoi.position)
	var s: Sprite3D = tran.hieu_ung_dat("thuy_quat_nu_sen", 6, 4, 22, 192, 160, Vector2(95, 122), p - Vector3(0, 0, 0.35), 26.0, false, 1.0)
	s.scale *= 0.8
	_vong_song(p, 2.6, LAM, 0.35)
	for i in 14:
		var g := TAU * i / 14.0
		PN.bot(tran, p + Vector3(cos(g) * 1.2, 0.2, sin(g) * 0.8), randf_range(1.0, 2.2), randf_range(0.5, 1.0), 1.0)
	nguoi.hoi_mau(nguoi.mau_toi_da * 0.08)
	if _ht():
		_ht().bat_buff(T_BUFF)


# ---------------- 4. Bong Bóng Giam: bóng bay tới trùm lấy một con, nhấc lên, hơi thở thoát dần, bóng vỡ là sặc; nước văng sang mấy con bên cạnh

func _chieu_4() -> void:
	var q := _con_don(TAM_XA)
	r_bong = clampf(float(q.so.cao) * 0.5 + 0.2, 1.1, 2.4) if q else 1.2
	bong = BONG.tao(r_bong * 1.15)
	bong.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(bong)
	DUNG_HINH.nen(bong, _mat_san())
	var a := _tay()
	var b := _giua(q) if q else a + huong * 7.0
	bong.position = a
	var giay := clampf(a.distance_to(b) / 24.0, 0.1, 0.4)
	PN.vong(tran, a, huong, 0.15, 0.7, 0.3)
	var tw := bong.create_tween().set_process_mode(Tween.TWEEN_PROCESS_PHYSICS)
	tw.tween_property(bong, "position", b, giay)
	tw.parallel().tween_method(bong.co, 0.25, r_bong * 0.6, giay)
	var w: WeakRef = weakref(q) if q else null
	_hen(giay, _trum.bind(w))


## Giữa thân con quái.
func _giua(q: Node3D) -> Vector3:
	return q.position + Vector3(0, float(q.so.cao) * 0.42 + q.cao, 0.1)


func _trum(w: WeakRef) -> void:
	var q: Variant = w.get_ref() if w else null
	if not _mang_duoc(q):
		_vo_bong(bong.position if is_instance_valid(bong) else tam_)
		return
	bi_nhot = q
	nhot_tu = q.position
	bat = t
	_danh(q, 0.8, 0.0)
	if is_instance_valid(bong):
		bong.create_tween().tween_method(bong.co, r_bong * 0.6, r_bong, 0.25).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	for i in 3:
		_hen(0.35 + 0.42 * i, func() -> void:
			if _mang_duoc(bi_nhot):
				_ngam_mau(bi_nhot, 0.35, LAM)
				_vo_bot(bi_nhot, 1, true)
				for k in 3:
					PN.bot(tran, bi_nhot.position + Vector3(randf_range(-0.4, 0.4), bi_nhot.cao + 0.9, 0.35), 1.2, 0.6))
	_hen(T_BONG, _bung)


func _giu_bong() -> void:
	if bat < 0.0 or da.has("bung"):
		return
	if not _mang_duoc(bi_nhot):
		_bung()
		return
	var u := t - bat
	var len_ := 1.25 * smoothstep(0.0, 0.55, u) + 0.1 * sin(u * 4.0)
	bi_nhot.mang_di(nhot_tu + Vector3(0.12 * sin(u * 3.0), 0, 0), maxf(len_, 0.0), 9.0 * sin(u * 5.0))
	if u > 0.3:
		bi_nhot.dang("sung", u * 10.0, 0.1)
	if is_instance_valid(bong):
		bong.position = bong.position.lerp(_giua(bi_nhot), 0.45)


func _bung() -> void:
	if not _mot_lan("bung"):
		return
	var p: Vector3 = bong.position if is_instance_valid(bong) else nhot_tu + Vector3(0, 1.8, 0)
	_vo_bong(p)
	tran.rung(0.35)
	if _mang_duoc(bi_nhot):
		p = bi_nhot.position
		_danh(bi_nhot, 2.4, 0.0, true)
		if _mang_duoc(bi_nhot):
			bi_nhot.tha_ra()
			_sac(bi_nhot)
	else:
		p = nhot_tu
	tran.no_nuoc(p, 0.75)
	_vong_song(p, R_VO, LAM, 0.3)
	for q: Node3D in _quai():
		if q != bi_nhot and _cach(q, p) <= R_VO:
			_danh(q, 1.0, 1.0)
			_vo_bot(q)


func _vo_bong(p: Vector3) -> void:
	if is_instance_valid(bong):
		bong.queue_free()
	var s := _tam_hinh("thuy_truong_k_vo", 4, 3, 0, 1.2)
	s.position = p + Vector3(0, 0, 0.1)
	s.scale *= r_bong / 1.3
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 11, 0.36).from(5)
	tw.tween_callback(s.queue_free)
	for i in 10:
		var g := randf() * TAU
		PN.bot(tran, p + Vector3(cos(g) * 0.8, sin(g) * 0.7, 0.2), randf_range(0.5, 1.4), randf_range(0.4, 0.9), 1.0)


# ---------------- 5. Đáy Hồ Dâng Lên: cả vùng ngập, quái nổi lềnh bềnh mất dần hơi, trăng soi mặt nước, rồi nước rút mạnh cuốn hết

func _chieu_5() -> void:
	tam_ = MatCao.san(_cho_danh(5.5))
	bat = t
	khoi = KHOI.dat(tran, tam_, R_BIEN, 2.3)
	khoi.dang(0.5)
	tran.rung(0.3)
	_vong_song(tam_, R_BIEN + 1.0, LAM, 0.45)
	for i in 5:
		var g := TAU * i / 5.0 + 0.4
		tran.no_nuoc(MatCao.san(tam_ + Vector3(cos(g), 0, sin(g)) * R_BIEN * 0.75), 0.6)
	for q: Node3D in _quai():
		if _cach(q, tam_) <= R_BIEN:
			_danh(q, 1.0, 0.0)
			if q.con_song():
				ngap.append({"q": q, "tu": q.position, "pha": ngap.size() * 1.7})
				if _ht():
					_ht().dinh(q)
	_hen(0.35, func() -> void:
		if is_instance_valid(khoi):
			khoi.soi_trang(0.45))
	for i in 3:
		_hen(0.4 + 0.3 * i, func() -> void:
			tran.rung(0.08)
			for e: Dictionary in ngap:
				if _mang_duoc(e.q):
					_ngam_mau(e.q, 0.3, LAM)
					_vo_bot(e.q, 1, true))
	_hen(T_RUT, _nuoc_rut)


func _noi() -> void:
	if bat < 0.0 or da.has("rut"):
		if da.has("rut") and t > tc + T_RUT + 0.5 and _mot_lan("thoi_nhin"):
			_nhin(Vector3.ZERO)
		return
	var u := t - bat
	for e: Dictionary in ngap:
		if _mang_duoc(e.q):
			var v: Vector3 = e.tu - tam_
			var len_: float = 0.75 * smoothstep(0.05, 0.6, u) + 0.12 * sin(u * 4.0 + e.pha) * smoothstep(0.3, 0.6, u)
			e.q.mang_di(tam_ + v.rotated(Vector3.UP, 0.35 * u) * (1.0 - 0.1 * u), maxf(len_, 0.0), 12.0 * sin(u * 3.0 + e.pha))
	if randf() < 0.5:
		var g := randf() * TAU
		PN.bot(tran, tam_ + Vector3(cos(g), 0, sin(g)) * R_BIEN * sqrt(randf()) * 0.9 + Vector3(0, 0.4, 0.4), 1.4, 0.7, 1.0)


func _nuoc_rut() -> void:
	da["rut"] = true
	if is_instance_valid(khoi):
		khoi.rut(0.2)
		khoi = null
	tran.rung(0.6)
	_den(tam_ + Vector3(0, 2.5, 2.0), 3.0, 9.0, 0.6)
	var ds: Array[Node3D] = []
	for q: Node3D in _quai():
		if _cach(q, tam_) <= R_BIEN + 0.4:
			ds.append(q)
	var he := 1.0 + 0.1 * mini(ds.size() - 1, 8)
	for q in ds:
		q.tha_ra()
		_danh(q, 4.0 * he, 0.0, true)
		_sac(q)
	_hen(0.08, func() -> void:
		tran.no_nuoc(tam_, 1.9)
		for i in 7:
			var g := TAU * i / 7.0
			tran.no_nuoc(MatCao.san(tam_ + Vector3(cos(g), 0, sin(g)) * R_BIEN * 0.62), 0.85)
		_vong_song(tam_, R_BIEN + 1.5, LAM, 0.45))
	_hen(0.28, func() -> void: _vong_song(tam_, R_BIEN + 0.4, NUOC, 0.5))
