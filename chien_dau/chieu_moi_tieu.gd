extends "res://chien_dau/chieu_moi.gd"
## Xích Viêm Giáo, phi tiêu (Hỏa), nam nữ chung: đánh xa cả bốn chiêu, một chiêu buff. Lối chơi riêng: HỒI TIÊU, theo truyện Dạ Ảnh và Nhật Sa
## (docs/truyen_nhan_vat/vung_hoa.md): phi tiêu ném ra thì cắm lại cháy trên đất, gọi về thì bay xuyên lưng địch (hoi_tieu.gd). Chiêu nào bấm lẻ cũng trọn một đòn; phi tiêu cắm sẵn chỉ là phần thưởng thêm.
## NHẶT TIÊU (người dùng chốt 31/12/2026): phi tiêu dưới đất về được tay thì mọi chiêu đau thêm 8% mỗi cái, tới 8 cái (_manh(), hoi_tieu.gd nhan_chieu()).
## 1 phi tiêu lớn ghim vào một con, khoan rồi nổ · 2 xoè năm phi tiêu ra rồi tự về, cứa cả bầy hai lượt · 3 (buff) gọi hết phi tiêu dưới đất về tay, rồi mỗi đòn J, K ném thêm phi tiêu tự quay về · 4 phi tiêu lớn lượn trọn hai vòng quanh bầy, để lại bốn phi tiêu bốn phía
## 5 (mạnh nhất) mọi phi tiêu bay lên vây thành vòng rồi cùng lao vào giữa
## Hai hướng để dành làm nhánh tiến hóa: Lửa Trong Bóng, Báo Trước Bốn Phía (docs/ky_nang/chieu_moi.md).

const TAM := ["tieu4_tran", "tieu4_nam_tran", "kn_dn_chay"]
const T_BUFF := 10.0
const T_KHOAN := 0.75       # chiêu 1: ghim trong người địch bấy lâu rồi nổ
const R_LUON := 2.6          # chiêu 4
const T_LUON := 1.5
const R_NO := 4.8            # chiêu 5
const MAY_ := Vector3(0, 0.5456, 0.838)      # hướng về máy quay

var banh: Sprite3D
var co_banh := Vector3.ONE
var khoan_tu := Vector3.ZERO
var khoan_p := Vector3.ZERO
var khoan_luc := -1.0
var khoan_nhip := 0
var luon_tam := Vector3.ZERO
var luon_luc := -1.0
var luon_nhip := 0.0
var luon_tu := Vector3.ZERO
var luon_goc := 0.0
var luon_lua := 0.0
var co_san := 0
var bam: Array = []          # lưỡi cưa mực và bóng đen bám theo phi tiêu lớn lúc khoan


func _init() -> void:
	mau_vai = DO
	# dáng người: tu_the_tieu.gd; bảng này chỉ dùng khi thiếu khung
	dong_tac = [[[J, -4, 4, 1.2]], [[JJ, -4, 6, 1.2]], [[HAT, -99, 99, 1.1]], [[K, -99, 99, 1.2]], [[JJJ, -99, 99, 1.0]]]
	nghi = [0.28, 0.25, 0.3, 0.3, 0.85]
	dai_tong = [2.4, 1.4, T_BUFF + 0.6, 3.2, 2.4]


func _ht() -> Node3D:
	return nguoi.hoi_tieu if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.hoi_tieu) else null


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	super()
	if so == 4:
		_nhin(Vector3.ZERO)
	if is_instance_valid(banh):
		banh.queue_free()
	for x: Variant in bam:
		if is_instance_valid(x) and x is Sprite3D:
			x.queue_free()


## Bộ vẽ mực và tia mài (ve_tieu.gd).
func _ve() -> Node3D:
	return _ht().ve if _ht() else null


## Nhặt được càng nhiều phi tiêu thì chiêu càng đau.
func _manh() -> float:
	return _ht().nhan_chieu() if _ht() else 1.0


## Có nhát cứa mực riêng rồi, tắt chớp chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan * _manh(), luc, nang, hat)
	tran.no_an = false
	if dinh and _ve():
		_ve().trung(q.position + Vector3(0, 0.95 + q.cao, 0.3))
	return dinh


func _tay() -> Vector3:
	return _cho_nguoi() + huong * 0.6 + Vector3(0, 1.0, 0.1)


func _lam(delta: float) -> void:
	match so:
		0: _khoan()
		3: _luon(delta)
		4:
			if t > tc + 1.15 and _mot_lan("thoi_nhin"):
				_nhin(Vector3.ZERO)


## Chỗ cắm sau lưng con đang nhắm, lệch `goc` radian.
func _sau_lung(goc: float, xa: float) -> Vector3:
	var h := huong
	var p := _cho_danh(5.0)
	var v := _phang(p - _cho_nguoi())
	if v.length() > 0.3:
		h = v.normalized()
	return p + h.rotated(Vector3.UP, goc) * xa


# ---------------- 1. Ghim Lửa: phi tiêu lớn ghim vào một con, xoáy khoan tại chỗ rồi nổ, tự bật về tay

func _tieu_lon(p: Vector3, co: float) -> Sprite3D:
	var s := DUNG_HINH.tao(nguoi._bo_tieu() + "_tran", 16, 1, false)
	s.material_override.set_shader_parameter("phat", 1.0)
	s.scale *= co
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = p
	DUNG_HINH.nen(s, _mat_san())
	tran.add_child(s)
	return s


## Phi tiêu lớn bay về tay, vẫn kéo đuôi mực.
func _ve_nhanh() -> void:
	var so_: int = banh.get_instance_id()
	var ve := _ve()
	_ve_tay(banh, banh.position, 0.32, func(p: Vector3) -> void:
		if is_instance_valid(ve):
			ve.theo(so_, p, 5.0, 0.14, 0.78), func() -> void:
		if is_instance_valid(ve) and is_instance_valid(nguoi):
			ve.bat(nguoi.position + Vector3(0, 1.0, 0.1)))
	banh = null


func _chieu_1() -> void:
	khoan_tu = _cho_nguoi() + huong * 0.6
	khoan_p = _cho_danh(6.0)
	khoan_luc = t
	khoan_nhip = 0
	banh = _tieu_lon(khoan_tu + Vector3(0, 1.0, 0.1), 0.78)
	if _ve():
		_ve().sao(_tay() + MAY_ * 0.4, 0.5)
	tran.rung(0.15)


func _khoan() -> void:
	if khoan_luc < 0.0 or not is_instance_valid(banh):
		return
	banh.frame = int(t * 41.0) % 16
	if _co_dich():
		khoan_p = dich.position
	var di := clampf(_phang(khoan_p - khoan_tu).length() / 28.0, 0.08, 0.35)
	var x := t - khoan_luc
	if x < di:
		banh.position = khoan_tu.lerp(khoan_p, x / di) + Vector3(0, 1.0, 0.1)
		if _ve():
			_ve().theo(banh.get_instance_id(), banh.position, 6.0, 0.12, 0.78, 1.6, 4)
		return
	var cao_: float = dich.cao if _co_dich() else 0.0
	# ghim vào người: rung bần bật, càng lúc càng to
	var u := clampf((x - di) / T_KHOAN, 0.0, 1.0)
	banh.position = khoan_p + Vector3(sin(t * 70.0) * 0.06, 0.95 + cao_, 0.35)
	if _mot_lan("ghim"):
		co_banh = banh.scale
		tran.rung(0.2)
		if _co_dich():
			_choang(dich, T_KHOAN + 0.15)
		_cua_muc()
	banh.scale = co_banh * lerpf(1.0, 1.28, u)
	_tia_mai(u)
	if khoan_nhip < 5 and x - di >= T_KHOAN * khoan_nhip / 5.0:
		khoan_nhip += 1
		if _ve():
			_ve().sao(_mep() + MAY_ * 0.3, 0.6, 4, 0.12)
		for q in _vung(khoan_p, 1.0, 0.34, 0.0):
			_dot(q)
	if u < 1.0:
		return
	khoan_luc = -1.0      # nổ, bật về tay; hai mảnh văng ra cắm sau lưng địch
	tran.rung(0.4)
	_dung_hinh(0.04)
	_den(khoan_p + Vector3(0, 1.4, 0.8), 3.5, 5.0, 0.5)
	if _ve():
		var g_ := khoan_p + Vector3(0, 0.95 + cao_, 0.35)
		_ve().no(g_ + MAY_ * 0.4)
		_ve().sao(g_ + MAY_ * 0.9, 1.15, 8, 0.15)
		_ve().toe(g_, 60, 5.0, 12.5, 0.07, 0.8)
		_ve().van_muc(g_, 16, 4.0, 9.0, 2.6, 4.6)
		_ve().vong(khoan_p, 2.1)
	for q in _vung(khoan_p, 1.9, 2.1, 5.0, true):
		_dot(q)
		_dot(q)
	if _ht():
		for g: float in [0.5, -0.5]:
			_ht().nem(null, _sau_lung(g, 2.0), 0.0, 1, khoan_p)
	banh.scale = co_banh
	_ve_nhanh()


## Mép phi tiêu đang mài vào người địch, phía người ném.
func _mep() -> Vector3:
	return banh.position - huong * 0.5 + Vector3(0, -0.42, 0.2)


## Lưỡi cưa mực quay quanh phi tiêu lúc khoan.
func _cua_muc() -> void:
	if not _ve():
		return
	var ve := _ve()
	var m: MeshInstance3D = ve.cung(banh.position + MAY_ * 0.1, 3, false, T_KHOAN, 1.0, func(k: float) -> Array: return [lerpf(0.78, 0.95, k), -k * T_KHOAN * 24.0, 1.55, 7.0])
	var bong_: Sprite3D = ve._bong_tieu(1.35)
	bong_.visible = true
	bong_.material_override.set_shader_parameter("tan", 0.2)
	DUNG_HINH.nen(bong_, MatCao.san(khoan_p).y)
	bam = [m, bong_]


## Tia mài phun ngược về phía người ném, mạnh theo từng nhát khoan.
func _tia_mai(u: float) -> void:
	for x: Variant in bam:
		if is_instance_valid(x):
			x.position = banh.position + MAY_ * (0.1 if x is MeshInstance3D else -0.12)
			if x is Sprite3D:
				x.frame = posmod(int(t * 41.0) - 3, 16)
				if u >= 1.0:
					x.queue_free()
	if not _ve() or u >= 1.0:
		return
	var manh := 1.0 if fposmod(u * 5.0, 1.0) < 0.35 else 0.62
	var p := _mep()
	for i in 3:
		var g := randf_range(2.02, 2.92) if randf() > 0.14 else randf_range(-0.5, 0.9)
		_ve().tia(p, (huong * cos(g) + Vector3(0, sin(g), 0)) * randf_range(5.0, 10.0) * manh + Vector3(randf_range(-0.5, 0.5), 0, randf_range(-1.4, 2.0)), randf_range(0.3, 0.64), randf())


# ---------------- 2. Năm Ngả Cùng Về: xoè năm phi tiêu thành hình quạt, tới nơi xoáy một nhịp rồi tự bay hết về tay

func _chieu_2() -> void:
	if not _ht():
		return
	var h := huong
	var xa := 7.0
	if _co_dich():
		var v := _phang(dich.position - _cho_nguoi())
		if v.length() > 0.3:
			h = v.normalized()
		xa = clampf(v.length() + 1.8, 5.5, 11.0)
	var k := _manh()
	_ht().goi_ve(0.7 * k)      # cái nào đang cắm sẵn ngoài kia thì cùng về
	_ht().xoe(h, xa, 5, 1.25, 1.1 * k, 0.9 * k)
	var ve := _ve()
	var g0 := atan2(h.z, h.x) - 0.85
	ve.cung(nguoi.position + Vector3(0, 0.95, 0), 1, true, 0.24, 2.1, func(u: float) -> Array: return [lerpf(1.0, 2.1, sqrt(u)), g0, 1.7, 9.0 * (1.0 - u * 0.8)], 0.3)
	ve.sao(_tay() + MAY_ * 0.4, 0.6, 8, 0.09)
	for i in 26:
		ve.tia(_tay(), (h.rotated(Vector3.UP, randf_range(-0.75, 0.75)) + Vector3(0, randf_range(-0.05, 0.4), 0)) * randf_range(4.0, 9.0), randf_range(0.25, 0.5), randf())
	_den(nguoi.position + Vector3(0, 1.4, 0.5), 2.5, 4.0, 0.4)
	tran.rung(0.25)


# ---------------- 3. Tay Không Bắt Tiêu (buff): gọi hết phi tiêu dưới đất về tay, ném một vòng ba cái, rồi 10 giây mỗi đòn J, K ném thêm phi tiêu tự quay về

func _chieu_3() -> void:
	tran.rung(0.3)
	_den(nguoi.position + Vector3(0, 1.4, 0.5), 3.0, 5.0, 0.6)
	if not _ht():
		return
	var k := _manh()
	_ht().goi_ve(0.6 * k)
	_ht().xoe(huong, 4.2, 3, TAU * 2.0 / 3.0, 0.9 * k, 0.7 * k)
	_ht().bat_buff(T_BUFF)
	var ve := _ve()
	var p: Vector3 = nguoi.position
	ve.cung(p + Vector3(0, 0.75, 0), 3, true, 0.42, 2.7, func(u: float) -> Array: return [lerpf(0.9, 2.7, sqrt(u)), -u * 5.5, 1.6, 9.0 * (1.0 - u * 0.85)])
	ve.vong(p, 3.8, 0.42)
	for i in 44:
		var g := randf() * TAU
		ve.tia(p + Vector3(cos(g) * 0.6, 1.1, sin(g) * 0.6), Vector3(cos(g - 0.7), randf_range(0.0, 0.5), sin(g - 0.7)) * randf_range(3.0, 7.5), randf_range(0.3, 0.6), randf(), false, 0.03)


# ---------------- 4. Trọn Một Vòng: phi tiêu lớn lượn quanh cả bầy, để lại bốn phi tiêu ở bốn phía

func _chieu_4() -> void:
	luon_tam = MatCao.san(_cho_danh(6.0))
	luon_tu = nguoi.position + huong * 0.6
	luon_luc = t
	var v := _phang(luon_tu - luon_tam)
	luon_goc = atan2(v.z, v.x)
	banh = _tieu_lon(luon_tu + Vector3(0, 1.0, 0.1), 0.95)
	if _ve():
		_ve().sao(_tay() + MAY_ * 0.4, 0.5)
	tran.rung(0.18)


func _luon(delta: float) -> void:
	if luon_luc < 0.0 or not is_instance_valid(banh):
		return
	var x := t - luon_luc
	var di := clampf(_phang(luon_tu - luon_tam).length() / 26.0, 0.1, 0.35)
	banh.frame = int(t * 34.0) % 16
	if _co_dich():      # vòng đi theo con đang nhắm, không bám quá gấp
		luon_tam = MatCao.san(luon_tam.move_toward(dich.position, 2.5 * delta))
	var u := clampf((x - di) / T_LUON, 0.0, 1.0)
	var g := luon_goc + ben * TAU * 2.0 * u
	if _ve() and x >= di and (u >= 0.5 and _mot_lan("vong0") or u >= 1.0 and _mot_lan("vong1")):
		_khep_vong()
	var tren := luon_tam + Vector3(cos(g), 0, sin(g)) * R_LUON
	if x < di:
		banh.position = luon_tu.lerp(tren, x / di) + Vector3(0, 0.95, 0.05)
		_keo_duoi()
		return
	if u < 1.0:
		banh.position = MatCao.san(tren) + Vector3(0, 0.95, 0.05)
		_keo_duoi()
		luon_lua -= delta
		if luon_lua <= 0.0 and u < 0.55:
			luon_lua = 0.075
			_lua_dat(tren, 1.6, 0.6)
		luon_nhip -= delta
		if luon_nhip <= 0.0:
			luon_nhip = 0.25
			for q: Node3D in _quai():
				if _cach(q, luon_tam) < R_LUON + 0.7:
					_danh(q, 0.42, 0.0)
					if int(x / 0.25) % 3 == 0:
						_dot(q)
					var vao := _phang(luon_tam - q.position)
					if vao.length() > 1.3:      # gom nhẹ vào giữa vòng
						_mang_nhe(q, vao.normalized() * 0.28)
		for i in 4:      # vòng thứ hai: rải phi tiêu ở bốn phía
			if u > 0.5 + 0.125 * i and _mot_lan("rai%d" % i) and _ht():
				_ht().nem(null, tren, 0.0, 1, tren)
		return
	luon_luc = -1.0
	_ve_nhanh()


func _keo_duoi() -> void:
	if _ve():
		_ve().theo(banh.get_instance_id(), banh.position, 9.0, 0.34, 0.95, 1.0)


## Khép trọn một vòng: cả vành mực loé lên rồi đứt ra.
func _khep_vong() -> void:
	var c := ben
	var g0 := luon_goc
	_ve().cung(luon_tam + Vector3(0, 0.12, 0), 4, true, 0.26, 3.3, func(k: float) -> Array: return [2.6 + 0.7 * k, g0 + c * k * 0.9, c * 1.5, 7.0 * (1.0 - k * 0.8)])
	_ve().vong(luon_tam, R_LUON + 0.4, 0.3)
	for i in 36:
		var g := TAU * i / 36.0
		var h := Vector3(cos(g), 0, sin(g))
		_ve().tia(luon_tam + h * R_LUON + Vector3(0, 0.2, 0), h * 1.5 + Vector3(-h.z, 0, h.x) * c * 2.5 + Vector3(0, randf_range(1.0, 4.0), 0), randf_range(0.2, 0.45))


func _dot(q: Variant) -> void:
	if is_instance_valid(q) and q.con_song():
		q.bi_chay(1, sat * 0.1)


## Đẩy nhẹ một bước; trùm và con cắm rễ thì không.
func _mang_nhe(q: Node3D, v: Vector3) -> void:
	if not (q.so.has("trum") or q.so.has("nang") or q.so.has("neo")):
		q.position += v


# ---------------- 5. Vạn Tiêu Quy Tâm: phi tiêu ngoài kia bay lên vây thành vòng, cùng lao vào giữa; nổ xong lại cắm quanh đó

func _chieu_5() -> void:
	var p := MatCao.san(_cho_danh(5.5))
	_nhin(_phang(p - nguoi.position).limit_length(3.0) * 0.4 + Vector3(0, 0, -0.8))
	if _ve():      # báo trước vùng nổ: ba lưỡi mực trên đất xiết dần vào giữa
		_ve().cung(p + Vector3(0, 0.08, 0), 3, true, 0.72, R_NO, func(k: float) -> Array: return [lerpf(R_NO, 1.5, k * k), 5.0 * k * k, 1.5, lerpf(3.0, 9.0, k)])
		for i in 60:
			var k := i / 60.0
			var g := 5.0 * k * k + TAU * (i % 3) / 3.0 + 1.5
			_ve().tia(p + Vector3(cos(g), 0, sin(g)) * lerpf(R_NO, 1.5, k * k) + Vector3(0, 0.15, 0), Vector3(sin(g) * 3.0, randf_range(0.8, 3.0), -cos(g) * 3.0), randf_range(0.25, 0.45), 0.5, false, 0.72 * k)
	tran.rung(0.2)
	if _ht():
		var toi: Callable = _no_tam.bind(p)
		co_san = _ht().quy_tam(p, toi)


func _no_tam(p: Vector3) -> void:
	tran.rung(0.75)
	_dung_hinh(0.06)
	_den(p + Vector3(0, 2.0, 1.2), 5.0, 9.0, 0.8)
	if _ve():
		var g_ := p + Vector3(0, 1.35, 0.3)
		_ve().no(g_ + MAY_ * 0.8, 1.75, 1.6)
		_ve().sao(g_ + MAY_ * 1.6, 2.5, 8, 0.2)
		_ve().cung(p + Vector3(0, 0.08, 0), 5, true, 0.4, 5.0, func(k: float) -> Array: return [lerpf(1.6, 5.0, sqrt(k)), -k * 2.0, 1.05, 11.0 * (1.0 - k * 0.85)])
		_ve().vong(p, 5.2, 0.5)
		_ve().toe(g_, 130, 6.0, 16.0, 0.05)
		_ve().toe(g_, 50, 4.0, 10.0, 0.16)
		_ve().van_muc(g_, 34, 5.0, 12.0, 3.0, 6.0)
	for q in _vung(p, R_NO, 4.4, 4.0, true, 6.0):
		_dot(q)
		_dot(q)
		_dot(q)
