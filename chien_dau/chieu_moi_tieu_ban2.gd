extends "res://chien_dau/chieu_moi.gd"
## Xích Viêm Giáo, phi tiêu (Hỏa), nam nữ chung: đánh xa cả bốn chiêu, một chiêu buff. Lối chơi riêng: HỒI TIÊU, theo truyện Dạ Ảnh và Nhật Sa
## (docs/truyen_nhan_vat/vung_hoa.md): phi tiêu ném ra thì cắm lại cháy trên đất, gọi về thì bay xuyên lưng địch (hoi_tieu.gd). Đứng sao cho bầy quái nằm giữa mình và phi tiêu.
## 1 ba phi tiêu ghim xuyên một con, cắm sau lưng nó · 2 gọi hết về · 3 (buff) bắt được là ném lại · 4 phi tiêu lớn lượn trọn hai vòng quanh bầy, để lại bốn phi tiêu bốn phía
## 5 (mạnh nhất) mọi phi tiêu bay lên vây thành vòng rồi cùng lao vào giữa
## Hai hướng để dành làm nhánh tiến hóa: Lửa Trong Bóng, Báo Trước Bốn Phía (docs/ky_nang/chieu_moi.md).

const TAM := ["tieu4_xoay", "tieu4_nam_xoay", "tieu4_tran", "tieu4_nam_tran", "tieu4_banh", "tieu4_nam_banh", "tieu4_bung", "kn_dn_chay", "kn_dn_chan", "hoa_dai_dao_k_cot", "song"]
const T_BUFF := 10.0
const R_LUON := 2.6          # chiêu 4
const T_LUON := 1.5
const R_NO := 4.8            # chiêu 5

var banh: Sprite3D
var luon_tam := Vector3.ZERO
var luon_luc := -1.0
var luon_nhip := 0.0
var luon_tu := Vector3.ZERO
var luon_goc := 0.0
var luon_lua := 0.0
var co_san := 0


func _init() -> void:
	mau_vai = DO
	# dáng người: tu_the_tieu.gd; bảng này chỉ dùng khi thiếu khung
	dong_tac = [[[J, -4, 4, 1.2]], [[JJ, -4, 6, 1.2]], [[HAT, -99, 99, 1.1]], [[K, -99, 99, 1.2]], [[JJJ, -99, 99, 1.0]]]
	nghi = [0.28, 0.25, 0.3, 0.3, 0.85]
	dai_tong = [1.2, 1.4, T_BUFF + 0.6, 3.2, 2.4]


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


func _bung(p: Vector3, co: float) -> void:
	var s := DUNG_HINH.tao("tieu4_bung", 9, 1, false)
	s.material_override.set_shader_parameter("phat", 1.0)
	s.scale *= co
	s.position = p
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	DUNG_HINH.nen(s, _mat_san())
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 8, 0.4).from(0)
	tw.tween_callback(s.queue_free)


func _lam(delta: float) -> void:
	match so:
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


# ---------------- 1. Ghim Lửa: ba phi tiêu nối nhau xuyên qua một con, cắm lại sau lưng nó

func _chieu_1() -> void:
	for i in 3:
		_hen(0.085 * i, func() -> void:
			if not _ht():
				return
			var g: float = [0.0, 0.48, -0.48][i]
			_ht().nem(dich if _co_dich() else null, _sau_lung(g, 1.7 if i > 0 else 2.3), 0.85)
			_bung(_cho_nguoi() + huong * 0.8 + Vector3(0, 1.0, 0.1), 0.4)
			tran.rung(0.1))


# ---------------- 2. Gọi Về: phi tiêu đang cắm bay hết về tay, cứa xuyên lưng mọi con đứng giữa

func _chieu_2() -> void:
	if not _ht():
		return
	_vong_song(nguoi.position, 1.5, DO, 0.3)
	var thieu: int = 3 - _ht().so()
	if thieu > 0:      # chưa cắm đủ thì ném bù rồi mới gọi, không bao giờ gọi hụt
		for i in thieu:
			_ht().nem(dich if _co_dich() else null, _sau_lung([0.0, 0.48, -0.48][i], 1.7 if i > 0 else 2.3), 0.4)
		_hen(0.42, _goi)
	else:
		_goi()


func _goi() -> void:
	if _ht() and _ht().goi_ve(0.95) > 0:
		tran.rung(0.22)
		_den(nguoi.position + Vector3(0, 1.4, 0.5), 2.5, 4.0, 0.4)
		_hen(0.45, func() -> void: _bung(_cho_nguoi() + Vector3(0, 1.1, 0.15), 0.7))


# ---------------- 3. Tay Không Bắt Tiêu (buff): phi tiêu cứ về tới tay là tự bay ra lại

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Tay Không Bắt Tiêu", DO.lightened(0.3), 1.2)
	tran.rung(0.25)
	_vong_song(nguoi.position, 2.2, DO, 0.35)
	_bung(_cho_nguoi() + Vector3(0, 1.2, 0.15), 1.1)
	_den(nguoi.position + Vector3(0, 1.4, 0.5), 3.0, 5.0, 0.6)
	if _ht():
		_ht().bat_buff(T_BUFF)


# ---------------- 4. Trọn Một Vòng: phi tiêu lớn lượn quanh cả bầy, để lại bốn phi tiêu ở bốn phía

func _chieu_4() -> void:
	luon_tam = MatCao.san(_cho_danh(6.0))
	luon_tu = nguoi.position + huong * 0.6
	luon_luc = t
	var v := _phang(luon_tu - luon_tam)
	luon_goc = atan2(v.z, v.x)
	banh = DUNG_HINH.tao(nguoi._bo_tieu() + "_banh", 16, 1, false)
	banh.material_override.set_shader_parameter("phat", 1.0)
	banh.scale *= 0.62
	banh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	banh.position = luon_tu + Vector3(0, 1.0, 0.1)
	DUNG_HINH.nen(banh, luon_tam.y)
	tran.add_child(banh)
	_bung(banh.position, 0.7)
	tran.rung(0.18)


func _luon(delta: float) -> void:
	if luon_luc < 0.0 or not is_instance_valid(banh):
		return
	var x := t - luon_luc
	var di := clampf(_phang(luon_tu - luon_tam).length() / 26.0, 0.1, 0.35)
	banh.frame = int(t * 26.0) % 16
	if _co_dich():      # vòng đi theo con đang nhắm, không bám quá gấp
		luon_tam = MatCao.san(luon_tam.move_toward(dich.position, 2.5 * delta))
	var u := clampf((x - di) / T_LUON, 0.0, 1.0)
	var g := luon_goc + ben * TAU * 2.0 * u
	var tren := luon_tam + Vector3(cos(g), 0, sin(g)) * R_LUON
	if x < di:
		banh.position = luon_tu.lerp(tren, x / di) + Vector3(0, 0.95, 0.05)
		return
	if u < 1.0:
		banh.position = MatCao.san(tren) + Vector3(0, 0.95, 0.05)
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
	_ve_tay(banh, banh.position, 0.32, Callable(), func() -> void: pass)
	banh = null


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
	tran.vong_phep(p, R_NO * 1.7, 0.75, DO)
	tran.rung(0.2)
	if _ht():
		var toi: Callable = _no_tam.bind(p)
		co_san = _ht().quy_tam(p, toi)


func _no_tam(p: Vector3) -> void:
	tran.rung(0.75)
	_dung_hinh(0.06)
	_den(p + Vector3(0, 2.0, 1.2), 5.0, 9.0, 0.8)
	_bung(p + Vector3(0, 1.3, 0.25), 1.0)
	var s := DUNG_HINH.tao(nguoi._bo_tieu() + "_banh", 16, 1, false)      # mọi phi tiêu nhập làm một mặt trời lửa xoay tít rồi tan
	s.material_override.set_shader_parameter("phat", 1.0)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = p + Vector3(0, 1.5, 0.3)
	DUNG_HINH.nen(s, p.y)
	tran.add_child(s)
	var co_goc := s.scale
	var tw := s.create_tween()
	tw.tween_method(func(u: float) -> void:
		s.frame = int(u * 26.0) % 16
		s.scale = co_goc * lerpf(0.7, 1.3, 1.0 - (1.0 - u) * (1.0 - u))
		s.material_override.set_shader_parameter("tan", clampf((u - 0.6) / 0.4, 0.0, 1.0)), 0.0, 1.0, 0.6)
	tw.tween_callback(s.queue_free)
	var chan: Sprite3D = tran.hieu_ung_dat("kn_dn_chan", 5, 2, 10, 126, 56, Vector2(63, 28), p, 16.0, false, 1.3)
	chan.scale *= 2.5
	_vong_song(p, R_NO + 0.4, DO, 0.4)
	tran._cot_lua(p + Vector3(0, 0, -0.2), 2.1, false)
	for i in 6:
		var g := TAU * i / 6.0 + 0.2
		var cho := p + Vector3(cos(g), 0, sin(g)) * 2.6
		_hen(0.06 + 0.02 * i, func() -> void: tran._cot_lua(cho, 0.95, false))
	for q in _vung(p, R_NO, 4.4 + 0.4 * mini(co_san, 8), 4.0, true, 6.0):
		_dot(q)
		_dot(q)
		_dot(q)
