extends "res://chien_dau/chieu_moi_giao_chung.gd"
## BẢN CẤT KHO (31/12/2026), bật lại bằng DAN_BAN2 trong kho_chieu_moi.gd. Thiên Âm Môn, đàn tranh (Thổ), nam nữ chung: đứng xa mà đỡ đòn; bốn chiêu xa, một chiêu buff. Lối chơi riêng: NỐI DÂY, theo truyện vùng Thổ
## (docs/truyen_nhan_vat/vung_tho.md: "Trạm này gảy, trạm kia nghe rồi gảy tiếp"; ngày thứ ba giữ tường, "cả dãy tường rung lên thành một cây đàn khổng lồ"):
## chiêu nào trúng cũng buộc dây đàn vào quái, đánh J, K một con thì cả chuỗi cùng đau (day_dan.gd).
## 1 lưỡi âm lớn đánh choáng một con, tiếng dội truyền tiếp qua ba con nữa · 2 phóng dây trói cả bầy, giật hết về một chỗ trước mặt rồi gảy đứt
## 3 (buff) khiên lớn, Long Quy gầm gọi cả bầy lại, ai đánh mình thì vòng âm hất ra · 4 dộng ba nhịp dưới chân địch, nhịp cuối đá trồi hất tung
## 5 (mạnh nhất) mặt đất trước mặt hoá thành cây đàn khổng lồ, bảy dây lần lượt rung, tiếng cuối cả đàn cùng bật
## Hai hướng để dành làm nhánh tiến hóa: Gảy Ngược Gió, Khúc Thứ Mười Ba (docs/ky_nang/chieu_moi.md).

const TAM := ["tho_dan_k_song", "tho_dan_k_song_len", "tho_dan_k_song_xuong", "tho_dan_gai", "kn_dan_nut_to", "kn_dan_gai", "kn_dan_vo", "kn_dan_long_quy", "kn_dan_da"]
const VONG_DAY := preload("res://chien_dau/vong_day.gdshader")
const MAT_DAN := preload("res://chien_dau/mat_dan.gdshader")
const DD := preload("res://chien_dau/day_dan.gd")
const T_BUFF := 10.0
const TAM_TRUYEN := 5.5      # chiêu 1: tiếng dội nhảy xa nhất
const TAM_TROI := 10.5       # chiêu 2
const TOI_DA_TROI := 7
const T_GIAT := 0.42
const R_NHIP := [2.0, 2.7, 3.5]      # chiêu 4: ba nhịp
const GIO_NHIP := [0.0, 0.3, 0.68]
const DAI_DAN := 11.5        # chiêu 5
const RONG_DAN := 2.7
const GAY_MOI := 0.095       # hai dây gảy cách nhau
const T_CUOI := 0.95

var troi: Array[Dictionary] = []      # chiêu 2: {q, tu, den, day}
var troi_luc := -1.0
var nhip_p := Vector3.ZERO
var nut: Sprite3D
var dan: MeshInstance3D
var dan_goc := Vector3.ZERO
var rung_day := PackedFloat32Array([0, 0, 0, 0, 0, 0, 0])
var vong_buff: MeshInstance3D
var doi_nghi := 0.0


func _init() -> void:
	mau_vai = DAT
	nghi = [0.3, 0.62, 0.4, 0.75, 1.12]      # khung người: tu_the_dan.gd
	dai_tong = [2.6, 2.2, T_BUFF + 0.9, 2.6, 2.7]


func _dd() -> Node3D:
	return nguoi.day_dan if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.day_dan) else null


func _noi(q: Node3D) -> void:
	if _dd():
		_dd().noi(q)


func _tay() -> Vector3:
	return _cho_nguoi() + huong * 0.55 + Vector3(0, 1.0, 0.12)


func _lam(delta: float) -> void:
	match so:
		1: _nhip_troi()
		2: _nhip_buff()
		4: _nhip_dan(delta)


func _exit_tree() -> void:
	super()
	for q: Dictionary in troi:
		if is_instance_valid(q.q):
			q.q.tha_ra()
		if is_instance_valid(q.day):
			q.day.queue_free()
	for x: Variant in [dan, nut, vong_buff]:
		if is_instance_valid(x):
			x.queue_free()


# ---------------------------------------------------------------- hình

## Vòng dây đàn lan trên đất từ `tu` tới r.
func _vong_day(p: Vector3, r: float, giay := 0.3, so_vong := 3.0, tu := 0.3) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	var d_ := PlaneMesh.new()
	d_.size = Vector2.ONE * (r * 2.0 + 0.8)
	d_.subdivide_width = 24
	d_.subdivide_depth = 24
	m.mesh = d_
	var vl := ShaderMaterial.new()
	vl.shader = VONG_DAY
	vl.set_shader_parameter("so_vong", so_vong)
	vl.set_shader_parameter("goc_y", MatCao.san(p).y + 0.03)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.position = MatCao.san(p) + Vector3(0, 0.03, 0)
	tran.add_child(m)
	if giay > 0.0:
		var tw := m.create_tween()
		tw.tween_method(DUNG_HINH.chinh.bind(vl, "lan"), tu, r, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
		tw.tween_method(DUNG_HINH.chinh.bind(vl, "tan"), 0.0, 1.0, 0.22)
		tw.tween_callback(m.queue_free)
	return m


## Sợi dây hiện ra giữa hai chỗ, tiếng đàn chạy từ a sang b rồi dây đứt.
func _day_tieng(a: Vector3, b: Vector3, giay: float) -> void:
	var m := DD.tao(tran)
	DD.dat(m, a, b, 0.05, 0.0)
	var tw := m.create_tween()
	tw.tween_method(func(u: float) -> void: DD.dat(m, a, b, 0.05, u), 0.0, 1.0, giay)
	tw.tween_method(func(u: float) -> void:
		DD.dat(m, a, b, 0.14 * (1.0 - u))
		m.material_override.set_shader_parameter("tan", maxf(u * 2.0 - 1.0, 0.0)), 0.0, 1.0, 0.35)
	tw.tween_callback(m.queue_free)


func _vo_da(p: Vector3, co := 1.0) -> void:
	tran.hinh_dong("kn_dan_vo", 7, 1, 7, 96, 96, Vector2(48, 48), p, 20.0, randf() < 0.5, co, 1.0)


func _gai(p: Vector3) -> void:
	tran.hieu_ung_dat("tho_dan_gai", 5, 4, 17, 65, 40, Vector2(32, 35), p, 20.0, randf() < 0.5, 0.95)


## Mỏm đá lớn chọc lên khỏi đất, đứng một lúc rồi lún xuống. k: 0 cao nhất, 2 thấp nhất.
func _mom_da(p: Vector3, k: int, lau := 0.75) -> void:
	var cho := MatCao.san(p)
	var s := DUNG_HINH.tao("kn_dan_gai", 3, 1, false)
	s.frame = k
	s.flip_h = randf() < 0.5
	s.offset.y = 70.0 - 36.0
	s.material_override.set_shader_parameter("phat", 0.95)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = cho + Vector3(0, 0.02, 0.05)
	tran.add_child(s)
	DUNG_HINH.nen(s, _mat_san())
	var y := s.scale.y
	var tw := s.create_tween()
	tw.tween_property(s, "scale:y", y * 1.15, 0.07).from(y * 0.15)
	tw.tween_property(s, "scale:y", y, 0.06)
	tw.tween_interval(lau)
	tw.tween_property(s, "scale:y", y * 0.1, 0.16)
	tw.tween_callback(s.queue_free)


# ---------------------------------------------------------------- 1. Trạm Này Gọi Trạm Kia: lưỡi âm lớn đánh choáng một con, tiếng dội truyền qua ba con nữa

func _chieu_1() -> void:
	var ten := "tho_dan_k_song"
	var co := [4, 3]
	if absf(huong.z) > 0.8:
		ten += "_xuong" if huong.z > 0.0 else "_len"
	_vong_day(_cho_nguoi() + huong * 0.5, 1.5, 0.22, 2.0)
	_den(_tay(), 3.0, 4.0, 0.2)
	tran.rung(0.15)
	_ban({"tam": [ten, co[0], co[1], 12, 18.0, 1.0, ten == "tho_dan_k_song"], "mau": DAT, "toc": 23.0, "ban_kinh": 1.0}, _trung_1)


func _trung_1(q: Node3D) -> void:
	tran.rung(0.35)
	_vong_day(q.position, 2.0, 0.26)
	_vo_da(q.position + Vector3(0, 0.9, 0.3))
	_dung_hinh(0.05)
	_danh(q, 3.1, 2.0, true)
	_choang(q, 1.3)
	_noi(q)
	_truyen(q, q, [q], 3)


## Con `tu` gảy tiếp sang con gần nhất chưa nghe; hết con thì tiếng dội về con đầu tiên.
func _truyen(tu: Node3D, dau: Node3D, nghe: Array, con_lai: int) -> void:
	if con_lai <= 0 or not is_instance_valid(tu):
		return
	var toi: Node3D = null
	var gan := TAM_TRUYEN
	for q: Node3D in _quai():
		if not q in nghe and _phang(q.position - tu.position).length() < gan:
			gan = _phang(q.position - tu.position).length()
			toi = q
	var ve_dau := toi == null
	if ve_dau:
		toi = dau
	if not is_instance_valid(toi) or not toi.con_song():
		return
	if toi != tu:
		_day_tieng(DD.nguc(tu), DD.nguc(toi), 0.11)
	var wt: Variant = weakref(toi)
	var wd: Variant = weakref(dau)
	_hen(0.15, func() -> void:
		var q: Variant = wt.get_ref()
		if q == null or not q.con_song():
			return
		tran.rung(0.12)
		_vong_day(q.position, 1.3, 0.2, 2.0)
		_danh(q, 0.6 if ve_dau else 1.6, 0.5, not ve_dau)
		if not ve_dau:
			_choang(q, 0.9)
		_noi(q)
		_truyen(q, wd.get_ref() if wd.get_ref() else q, nghe + [q], con_lai - 1))


# ---------------------------------------------------------------- 2. Bảy Dây Một Mối: phóng dây trói cả bầy, giật hết về trước mặt rồi gảy đứt

func _chieu_2() -> void:
	var p := _cho_nguoi()
	var chon: Array[Node3D] = []
	for q: Node3D in _quai():
		var v := _phang(q.position - p)
		if _cach(q, p) > TAM_TROI:
			continue
		if q == dich or v.length() < 1.6 or v.normalized().dot(huong) > 0.5 or _co_dich() and _phang(q.position - dich.position).length() < 3.2:
			chon.append(q)
	chon.sort_custom(func(a: Node3D, b: Node3D) -> bool: return (a.position - p).length() - (50.0 if a == dich else 0.0) < (b.position - p).length() - (50.0 if b == dich else 0.0))
	chon.resize(mini(chon.size(), TOI_DA_TROI))
	_vong_day(p + huong * 0.5, 1.6, 0.24, 2.0)
	_den(_tay(), 3.0, 4.5, 0.25)
	tran.rung(0.2)
	if chon.is_empty():      # không có ai: bảy dây vút ra rồi đứt
		for i in 5:
			_day_tieng(_tay(), p + huong.rotated(Vector3.UP, 0.16 * (i - 2)) * 7.0 + Vector3(0, 0.7, 0), 0.16)
		return
	var giua := p + huong * 2.5
	for i in chon.size():
		var q := chon[i]
		var g := TAU * i / chon.size() + 0.6
		var lech := Vector3(cos(g) * 0.75, 0, sin(g) * 0.6) if chon.size() > 1 else Vector3.ZERO
		_danh(q, 1.0, 0.0)
		_noi(q)
		troi.append({"q": q, "tu": q.position, "den": MatCao.san(giua + lech), "day": DD.tao(tran)})
	troi_luc = t


func _nhip_troi() -> void:
	if troi_luc < 0.0:
		return
	var v := t - troi_luc
	var u := smoothstep(0.0, 1.0, clampf((v - 0.13) / T_GIAT, 0.0, 1.0))
	for e: Dictionary in troi:
		if not is_instance_valid(e.q) or not e.q.con_song():
			e.day.visible = false
			continue
		e.q.mang_di(e.tu.lerp(e.den, u), sin(u * PI) * 0.35)
		DD.dat(e.day, _tay(), DD.nguc(e.q), 0.05 + 0.05 * (1.0 - u), clampf(v / 0.13, 0.0, 1.0) if v < 0.13 else 1.0 - u)
	if u >= 1.0:
		troi_luc = -1.0
		_gay_dut()


func _gay_dut() -> void:
	tran.rung(0.45)
	_dung_hinh(0.05)
	var giua := _cho_nguoi() + huong * 2.5
	_vong_day(giua, 2.6, 0.28, 4.0)
	_vo_da(MatCao.san(giua) + Vector3(0, 0.8, 0.4))
	for i in 5:
		var g := TAU * i / 5.0 + 0.3
		_gai(giua + Vector3(cos(g) * 1.5, 0, sin(g) * 1.1))
	for e: Dictionary in troi:
		var m: MeshInstance3D = e.day
		var tw := m.create_tween()
		tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "rung"), 0.22, 0.05, 0.22)
		tw.parallel().tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.22)
		tw.tween_callback(m.queue_free)
		if is_instance_valid(e.q) and e.q.con_song():
			e.q.tha_ra()
			if _danh(e.q, 2.1, 0.0, true) and e.q.con_song():
				_choang(e.q, 0.9)
				e.q.khieu_khich(3.0)
	troi.clear()


# ---------------------------------------------------------------- 3. Khúc Giữ Thành (buff): khiên lớn, Long Quy gầm, vòng dây quanh mình hất ai dám đánh

func _chieu_3() -> void:
	nguoi.them_khien(nguoi.mau_toi_da * 0.28, T_BUFF, 0.6)
	_bat_buff("Khúc Giữ Thành", T_BUFF)
	if _dd():
		_dd().lan = 0.7
	var p := _cho_nguoi()
	_vong_day(p, 7.5, 0.5, 4.0)
	_den(p + Vector3(0, 1.2, 0.6), 4.0, 6.0, 0.4)
	tran.rung(0.4)
	_long_quy(p)
	for q: Node3D in _quai():
		var xa_ := _cach(q, p)
		if xa_ < 7.5:
			_noi(q)
			_hen(xa_ * 0.05, func() -> void:
				if is_instance_valid(q) and q.con_song():
					q.khieu_khich(4.0))
	vong_buff = _vong_day(p, 1.7, 0.0, 2.0)
	vong_buff.material_override.set_shader_parameter("lan", 1.45)
	vong_buff.material_override.set_shader_parameter("rung", 0.05)


## Long Quy (hình của chiêu cũ Long Quy Trấn Địa) trồi lên sau lưng, gầm một tiếng rồi chìm xuống đất.
func _long_quy(p: Vector3) -> void:
	var h := 0 if absf(huong.x) > 0.6 else 1 if huong.z > 0.0 else 2
	var day_: float = [254.0, 264.0, 256.0][h]
	var s := DUNG_HINH.tao("kn_dan_long_quy", 7, 3, false)
	s.frame = h * 7
	s.flip_h = huong.x < 0.0
	s.offset.y = day_ - 140.0
	s.material_override.set_shader_parameter("phat", 0.9)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = MatCao.san(p - Vector3(huong.x * 0.8, 0, 0)) + Vector3(0, 0.02, -1.1)
	tran.add_child(s)
	DUNG_HINH.nen(s, _mat_san())
	for i in 4:
		tran.bui(s.position + Vector3(-1.8 + 1.2 * i, 0, 0.3))
	var y := s.scale.y
	var tw := s.create_tween()
	tw.tween_property(s, "scale:y", y, 0.16).from(y * 0.1).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	tw.tween_method(func(x: float) -> void: s.frame = h * 7 + [0, 1, 2, 3, 3, 3, 3, 3, 2, 1, 0][int(x)], 0.0, 10.0, 0.85)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)


func _nhip_buff() -> void:
	if not _con_buff():
		return
	if is_instance_valid(vong_buff):
		var p := MatCao.san(nguoi.position)
		vong_buff.position = p + Vector3(0, 0.03, 0)
		var vl: ShaderMaterial = vong_buff.material_override
		vl.set_shader_parameter("goc_y", p.y + 0.03)
		vl.set_shader_parameter("rung", 0.05 + 0.2 * maxf(0.0, doi_nghi - t + 0.1))
		vl.set_shader_parameter("tan", clampf(1.0 - (float(da.buff) - t) / 0.6, 0.0, 1.0))


func _het_buff() -> void:
	if is_instance_valid(nguoi) and is_instance_valid(nguoi.day_dan):
		nguoi.day_dan.lan = DD.LAN
	if is_instance_valid(vong_buff):
		vong_buff.queue_free()


func trung_j(q: Node3D) -> void:
	_noi(q)


func bi_danh(_ai: Node3D, _luong: float) -> void:
	if t < doi_nghi:
		return
	doi_nghi = t + 0.6
	var p := nguoi.position
	_vong_day(p, 3.4, 0.24, 3.0, 1.2)
	tran.rung(0.2)
	for q in _vung(p, 3.2, 1.0, 9.0, true):
		_noi(q)


# ---------------------------------------------------------------- 4. Dộng Nhịp: ba nhịp dội lên từ dưới chân địch, nhịp cuối đá trồi hất tung

func _chieu_4() -> void:
	nhip_p = MatCao.san(_cho_danh(6.0))
	nut = DUNG_HINH.tao("kn_dan_nut_to", 4, 1, false)
	nut.material_override.set_shader_parameter("phat", 0.95)
	nut.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	nut.position = nhip_p + Vector3(0, 0.03, -0.2)
	nut.visible = false
	tran.add_child(nut)
	DUNG_HINH.nen(nut, _mat_san())
	for i in 3:
		_hen(GIO_NHIP[i], _nhip.bind(i))


func _nhip(i: int) -> void:
	if i > 0 and _co_dich() and _phang(dich.position - nhip_p).length() < 1.5:
		nhip_p = MatCao.san(dich.position)
		nut.position = nhip_p + Vector3(0, 0.03, -0.2)
	nut.visible = true
	nut.frame = i
	_vong_day(nhip_p, R_NHIP[i], 0.24, 2.0 + i)
	tran.rung([0.2, 0.3, 0.6][i])
	tran.bui(nhip_p + Vector3(randf_range(-0.8, 0.8), 0, 0.4))
	for q in _vung(nhip_p, R_NHIP[i], [0.8, 0.8, 2.2][i], 0.5, i == 2, 8.0 if i == 2 else 0.0):
		_noi(q)
		if i < 2:
			_choang(q, 0.5)
	var n: int = [3, 5, 8][i]
	for k in n:
		var g := TAU * k / n + i * 0.5
		var cho: Vector3 = nhip_p + Vector3(cos(g), 0, sin(g) * 0.85) * (float(R_NHIP[i]) - 0.75)
		if i == 2:
			_mom_da(cho, k % 3)
		else:
			_gai(cho)
	if i == 2:
		_dung_hinh(0.06)
		_mom_da(nhip_p + Vector3(0.1, 0, -0.3), 0, 0.9)
		_vo_da(nhip_p + Vector3(0, 1.2, 0.5))
		_den(nhip_p + Vector3(0, 1.0, 0.6), 4.0, 6.0, 0.3)
		var tw := nut.create_tween()
		tw.tween_interval(0.85)
		tw.tween_method(DUNG_HINH.chinh.bind(nut.material_override, "tan"), 0.0, 1.0, 0.35)
		tw.tween_callback(nut.queue_free)


# ---------------------------------------------------------------- 5. Cả Dãy Tường Thành Đàn: mặt đất hoá cây đàn khổng lồ, bảy dây lần lượt rung, tiếng cuối cả đàn cùng bật

func _chieu_5() -> void:
	dan_goc = MatCao.san(_cho_nguoi() + huong * 0.2)
	dan = MeshInstance3D.new()
	var d_ := PlaneMesh.new()
	d_.size = Vector2(DAI_DAN + 0.6, RONG_DAN * 2.0 + 0.6)
	d_.subdivide_width = 40
	d_.subdivide_depth = 16
	dan.mesh = d_
	var vl := ShaderMaterial.new()
	vl.shader = MAT_DAN
	vl.set_shader_parameter("goc_xz", Vector2(dan_goc.x, dan_goc.z))
	vl.set_shader_parameter("huong_xz", Vector2(huong.x, huong.z).normalized())
	vl.set_shader_parameter("dai", DAI_DAN)
	vl.set_shader_parameter("rong", RONG_DAN)
	vl.set_shader_parameter("goc_y", dan_goc.y + 0.03)
	dan.material_override = vl
	dan.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	dan.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	dan.position = dan_goc + huong * (DAI_DAN * 0.5) + Vector3(0, 0.03, 0)
	dan.rotation.y = atan2(-huong.z, huong.x)
	tran.add_child(dan)
	dan.create_tween().tween_method(DUNG_HINH.chinh.bind(vl, "hien"), 0.0, 1.0, 0.2)
	nguoi.them_khien(nguoi.mau_toi_da * 0.15, 6.0)
	tran.rung(0.35)
	_vong_day(_cho_nguoi(), 2.2, 0.26)
	_den(_tay(), 4.0, 5.0, 0.3)
	for j in 7:
		_hen(0.16 + GAY_MOI * j, _gay_day.bind(j))
	_hen(T_CUOI, _bat_ca_dan)


func _ngang() -> Vector3:
	return Vector3(-huong.z, 0, huong.x)


func _tren_dan(q: Node3D) -> bool:
	var v := _phang(q.position - dan_goc)
	var x := v.dot(huong)
	return x > -0.9 and x < DAI_DAN + 0.4 and absf(v.dot(_ngang())) < RONG_DAN + 0.3


func _gay_day(j: int) -> void:
	rung_day[j] = 1.0
	tran.rung(0.14)
	var y := RONG_DAN * 0.68 * (j - 3) / 3.0
	for k in 2:      # bụi đất nảy khỏi sợi dây vừa gảy
		tran.bui(MatCao.san(dan_goc + huong * randf_range(1.5, DAI_DAN - 1.0) + _ngang() * y))
	if j % 2 == 0:
		for q: Node3D in _quai():
			if _tren_dan(q):
				_danh(q, 0.85, 0.3)
				_noi(q)
				if q.con_song():
					_choang(q, 0.4)


func _bat_ca_dan() -> void:
	if not is_instance_valid(dan):
		return
	rung_day.fill(1.0)
	tran.rung(0.8)
	_dung_hinh(0.07)
	var vl: ShaderMaterial = dan.material_override
	var tw := dan.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "sang"), 1.0, 0.0, 0.4)
	tw.tween_interval(0.25)
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "tan"), 0.0, 1.0, 0.35)
	tw.tween_callback(dan.queue_free)
	_den(dan_goc + huong * 5.0 + Vector3(0, 1.5, 0.6), 5.0, 9.0, 0.35)
	for i in 6:      # tiếng cuối chạy từ người ra tới cuối đàn, đá trồi hai bên theo nó
		var x := 1.3 + 1.85 * i
		_hen(0.035 * i, func() -> void:
			for b: float in [-1.0, 1.0]:
				_mom_da(dan_goc + huong * x + _ngang() * b * (RONG_DAN - 0.35 - 0.06 * x), (i + int(b > 0.0)) % 3, 0.5)
			if i % 2 == 0:
				_vong_day(dan_goc + huong * x, 2.0, 0.24, 2.0))
	for q: Node3D in _quai():
		if _tren_dan(q):
			_noi(q)
			_vo_da(q.position + Vector3(0, 0.9, 0.3))
			_danh(q, 3.1, 2.0, true, 8.5)


func _nhip_dan(delta: float) -> void:
	if not is_instance_valid(dan):
		return
	for j in 7:
		rung_day[j] = maxf(rung_day[j] - delta * 1.7, 0.0)
	dan.material_override.set_shader_parameter("gay", rung_day)
