extends "res://chien_dau/chieu_quat_chung.gd"
## Một lần ra chiêu 1-5 của Thủy quạt nữ (Lam Tuyền), phái cận chiến. Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_quat_nu.py, tools/ghep_quat_nu.py);
## mặt gương, bóng soi, trời sao, vòng thái cực và hai con cá thì dựng ngay trong game để theo đúng chỗ quái thật đứng.
## 1 Soi Bóng Nước: vỗ từng con, bóng dưới nước đánh thêm từ dưới lên. 2 Vũ Y Nước: mặc áo nước 10 giây, đi lại tự do, J = chưởng nước từ xa, bấm 2 lần nữa thì cởi.
## 3 Bộ Bộ Sinh Liên: đi trên sen xuyên qua bầy, quái đứng sững rồi sen nở trên người. 4 Ngân Hà Vũ: ru cả bầy ngủ. 5 Song Ngư Thái Cực: cá trắng đỡ đòn, cá xanh trả đòn, thái cực cuốn cả bầy rồi ấn xuống.

const KHUNG := preload("res://chien_dau/thuy_quat_kn.gd").CHIEU
const HU := [preload("res://chien_dau/quat_nu_hu1.gd"), preload("res://chien_dau/quat_nu_hu2.gd"), preload("res://chien_dau/quat_nu_hu3.gd"),
	preload("res://chien_dau/quat_nu_hu4.gd"), preload("res://chien_dau/quat_nu_hu5.gd")]
const HU_CHUONG := preload("res://chien_dau/quat_nu_hu2w.gd")
const CHAM := [{"trai": 42, "xuong": 42, "len": 42}, {"trai": 28, "xuong": 28, "len": 28}, {"trai": 75, "xuong": 75, "len": 75},
	{"trai": 65, "xuong": 65, "len": 65}, {"trai": 81, "xuong": 81, "len": 81}]
const NGHI := [0.5, 99.0, 0.75, 2.2, 0.7]
const ANH_NUOC := Color(0.6, 0.85, 1.0)
const TAM_HU := {"kn_qu_cham": Vector2(7, 1), "kn_qu_toe": Vector2(8, 2), "kn_qu_no2": Vector2(7, 2), "kn_qu_no3": Vector2(7, 2), "kn_qu_mua": Vector2(4, 2),
	"kn_qu_canh": Vector2(19, 1), "kn_qu_saocham": Vector2(8, 1), "kn_qu_bui": Vector2(7, 2), "kn_qu_trung": Vector2(5, 2)}
const TAM := ["kn_qu1_0", "kn_qu2_0", "kn_qu2w_0", "kn_qu3_0", "kn_qu4_0", "kn_qu5_0", "kn_qu_guong", "kn_qu_dem", "kn_qu_dia", "kn_qu_ct", "kn_qu_cx",
	"kn_qu_cham", "kn_qu_toe", "kn_qu_no2", "kn_qu_no3", "kn_qu_mua", "kn_qu_canh", "kn_qu_saocham", "kn_qu_bui", "kn_qu_trung"]
const SHADER_DAT := preload("res://chien_dau/mat_dat.gdshader")
const DOC := 1.3            # đánh lên / xuống: ảnh động duyệt giãn chiều sâu ra bấy nhiêu

# chiêu 1: chỗ chân cô so với con bị vỗ (m tới, m ngang), chỗ đứng khi không có quái
const CHAN_VO := {"trai": [Vector2(-1.1, 0.5), Vector2(-1.15, 0.55), Vector2(-1.15, 0.65)], "doc": [Vector2(-1.0, 1.0), Vector2(-1.0, -0.8), Vector2(-1.05, 0.95)]}
const DUONG := {"trai": [Vector2(1.05, 0.0), Vector2(2.6, 0.5), Vector2(4.2, 0.45)], "doc": [Vector2(1.3, 0.25), Vector2(3.1, 0.2), Vector2(4.75, 0.2)]}
const CAO_HAT := [3.3, 2.6, 2.95, 3.6]
# chiêu 2
const LUOT_2 := [33, 40]
const LO_LUNG := [76, 88]
const DON_2 := [[44, 48, 51], [52, 56, 59], [60, 68, 75]]      # khung đầu, khung phóng, khung cuối
const GIAY_VU_Y := 10.0
const XA_CHUONG := 10.5
const TOC_CHUONG := 30.0
# chiêu 5
const GIUA_5 := 3.1
const VANH := 2.95          # địch bị cuốn quay trên vành này (m)

var kd := 1.0
var hy := 1.0
var bay: Array = []         # quái đang dính chiêu, mỗi chiêu một kiểu bảng
var dat := {}               # tên -> MeshInstance3D nằm trên đất
var no_ds: Array = []       # hiệu ứng chớp một lượt
var kho_ten := {}           # tấm -> các tên lớp đang rảnh
var so_ten := 0
var giua := Vector2.ZERO    # chiêu 4, 5: chỗ bầy địch (m tới, m ngang)
var keo := 0.0
var trong := 99.0

var muc: Array = []         # chiêu 1: ba con sẽ bị vỗ
var chan: Array = []        # chỗ chân cô từng chặng
var g_tam := Vector2.ZERO
var g_co := Vector2.ONE

var pha := 0                # chiêu 2: 0 đang dệt áo, 1 đang mặc, 2 cởi ra
var het_2 := 0.0
var t_k := 0.0
var don_2 := -1
var lao := 0.0
var huong_lao := Vector3.ZERO
var lui_2 := 0.0
var chuong: Array = []
var lop_c: Array = []
var t_truot := 0.0

var vet_g := PackedFloat32Array()     # chiêu 5: góc bơi theo giờ
var ca_v: Array = [[], []]            # vệt bơi của hai con cá
var luoi: MeshInstance3D
var vl_ca: Array = []
var vl_bong: Array = []
var nuot := 0               # đã nuốt mấy đòn
var t_nuot := -9.0
var t_cuon := -9.0


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_qu"
	trong_mo = true
	theo_sat = true
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 5.0]
	mau_sang = ANH_NUOC
	tam_hu = TAM_HU


func _vao(cach: float) -> void:
	super._vao(cach)
	kd = 1.0 if mat == "trai" else DOC
	hy = 1.0 if mat == "trai" else signf(huong.z)
	if so != 2:
		ke = 0.0
	trong = _trong_truoc(12.0)
	match so:
		2: _nham_sen(1.0)
		3, 4: _nham_giua(1.0)
	if so == 4:
		_tinh_goc()


# ---------------------------------------------------------------- đồ nghề

## Số đo trong ảnh động duyệt (m tới, m ngang) -> số đo trong cảnh.
func _g(v: Vector2) -> Vector2:
	return Vector2(v.x * kd, v.y * hy)


## (m tới, m ngang) trong cảnh -> điểm duyệt trên mặt đất.
func _dd(v: Vector2) -> Vector2:
	return Vector2(v.x * MX, v.y * MZ) if mat == "trai" else Vector2(v.y * MX, v.x * MZ * hy)


## Chân cô theo ảnh động duyệt lúc giây tt (điểm duyệt).
func _chan_goc(tt: float) -> Vector2:
	var f := clampf(tt / NHIP, 0.0, so_nhip - 1.0)
	var k := int(f)
	var k2 := mini(k + 1, so_nhip - 1)
	return Vector2(lerpf(p_nguoi[k * 3], p_nguoi[k2 * 3], f - k), lerpf(p_nguoi[k * 3 + 2], p_nguoi[k2 * 3 + 2], f - k))


func _nt(x: float, xs: Array, ys: Array) -> float:
	if x <= xs[0]:
		return ys[0]
	for i in range(1, xs.size()):
		if x < xs[i]:
			return lerpf(ys[i - 1], ys[i], (x - xs[i - 1]) / (xs[i] - xs[i - 1]))
	return ys[-1]


func _xa(a: Node3D, p: Vector3) -> float:
	return Vector2(a.position.x - p.x, a.position.z - p.z).length()


func _danh(q, nhan: float, nang := false, luc := Vector3.ZERO, hat := 0.0) -> bool:
	return is_instance_valid(q) and q.con_song() and _trung(q, nhan, luc if luc != Vector3.ZERO else huong * 0.12, nang, hat)


## Hình nằm trên mặt đất, tâm tại p, rộng và sâu bao nhiêu m. o: phần của tấm hình (điểm ảnh).
func _nam(ten: String, anh: Texture2D, o: Rect2, p: Vector3, rong: float, sau: float, tang := 0.03, uu := -2) -> ShaderMaterial:
	var m: MeshInstance3D = dat.get(ten)
	if m == null:
		m = MeshInstance3D.new()
		var im := ImmediateMesh.new()
		im.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
		for c: Vector2 in [Vector2(0, 0), Vector2(1, 0), Vector2(0, 1), Vector2(1, 1)]:
			im.surface_set_uv(c)
			im.surface_add_vertex(Vector3(c.x - 0.5, 0, c.y - 0.5))
		im.surface_end()
		m.mesh = im
		var vm := ShaderMaterial.new()
		vm.shader = SHADER_DAT
		vm.render_priority = uu
		m.material_override = vm
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		m.top_level = true
		add_child(m)
		dat[ten] = m
	m.visible = absf(rong) > 0.05
	m.global_transform = Transform3D(Basis(Vector3(rong if absf(rong) > 0.05 else 0.05, 0, 0), Vector3.UP, Vector3(0, 0, maxf(sau, 0.05))), Vector3(p.x, goc.y + tang, p.z))
	var vl: ShaderMaterial = m.material_override
	var co := anh.get_size()
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("vung", Vector4(o.position.x / co.x, o.position.y / co.y, o.size.x / co.x, o.size.y / co.y))
	return vl


func _tat_nam(ten: String) -> void:
	if dat.has(ten):
		dat[ten].visible = false


## Một lớp hình đứng, phóng đều z lần, mờ bao nhiêu thì hòa màu bấy nhiêu.
func _dung(ten: String, anh: String, k: int, p: Vector3, z: float, mo := 1.0, lat := false) -> Sprite3D:
	var s := _lop(ten, anh, k, p, Vector2.RIGHT, z)
	s.global_transform.basis.y *= z
	s.flip_h = lat
	var sh: Shader = SHADER_MO if mo < 0.97 else DUNG_HINH.SHADER
	if s.material_override.shader != sh:
		s.material_override.shader = sh
	_mo(s, mo)
	s.visible = mo > 0.02
	return s


## Hiệu ứng chớp một lượt: từ khung k0 chạy so_k khung, toc khung mỗi giây. Sau mt giây thì mờ dần trong md giây. troi: bay lên bao nhiêu m mỗi giây; tre: đợi bao lâu mới hiện.
func _no(anh: String, k0: int, so_k: int, toc: float, p: Vector3, z: float, mt := 99.0, md := 0.15, lat := false, troi := 0.0, tre := 0.0) -> void:
	no_ds.append({"t": t + tre, "anh": anh, "k0": k0, "so": so_k, "toc": toc, "p": p, "z": z, "mt": mt, "md": md, "lat": lat, "troi": troi, "ten": ""})


func _ve_no() -> void:
	var con: Array = []
	for e: Dictionary in no_ds:
		var v: float = t - e.t
		if v < 0.0:
			con.append(e)
			continue
		var k := int(v * e.toc)
		var mo := 1.0 - _em((v - e.mt) / e.md)
		if k >= e.so or mo <= 0.02:
			if e.ten != "":
				_tat(e.ten)
				kho_ten[e.anh].append(e.ten)
			continue
		if e.ten == "":
			if not kho_ten.has(e.anh):
				kho_ten[e.anh] = []
			if kho_ten[e.anh].is_empty():
				so_ten += 1
				e.ten = "no%d" % so_ten
			else:
				e.ten = kho_ten[e.anh].pop_back()
		_dung(e.ten, e.anh, e.k0 + k, e.p + Vector3(0, e.troi * v, 0), e.z, mo, e.lat)
		con.append(e)
	no_ds = con


## Chỗ giữa thân con quái (kể cả đang ở trên không).
func _than(q: Node3D, len_ := 0.65) -> Vector3:
	return q.position + Vector3(0, q.cao + len_, 0.12)


# ---------------------------------------------------------------- dời chiêu theo địch

func _doi_nguoi() -> Vector2:
	match so:
		0: return (_dd(_chan_1(t)) if not chan.is_empty() else Vector2.ZERO) - _chan_goc(t)
		2: return _truc(_doi_sen(_di_goc(t)))
		3, 4: return _dd(_chan_giua(t)) - _chan_goc(t)
	return Vector2.ZERO


func _doi_cho(_dk: int, cx: float, cy: float) -> Vector2:
	match so:
		0: return _dd(g_tam) - _dd(_g(Vector2(2.9, -0.25) if mat == "trai" else Vector2(3.1, 0.0)))
		2: return _truc(_doi_sen(cx / MX if mat == "trai" else (cy + 27.0) / MZ * hy))
		3, 4: return _doi_nguoi()
	return Vector2.ZERO


func _giua_goc() -> float:
	return (3.95 if so == 3 else GIUA_5) * kd


## Chiêu 4, 5: cô đi tới giữa bầy.
func _chan_giua(tt: float) -> Vector2:
	return giua * (_di_goc(tt) / _giua_goc())


func _nham_giua(muot: float) -> void:
	var tong_ := Vector2.ZERO
	var n := 0
	var co_dich: bool = is_instance_valid(dich) and dich.con_song()
	var moc_ := _do(dich) if co_dich else Vector2.ZERO
	for q: Node3D in _quai():
		var p := _do(q)
		if p.x < -1.0 or p.x > 8.5 or absf(p.y) > 4.0 or (co_dich and (p - moc_).length() > 4.5):
			continue
		tong_ += p
		n += 1
	var c := moc_ if co_dich else tong_ / n if n > 0 else Vector2(_giua_goc(), 0.0)      # đang nhắm con nào thì đánh đúng vào con đó
	c.x = minf(clampf(c.x, 0.05, 9.5 if co_dich else _giua_goc() + 2.0), maxf(trong - 0.3, 0.3))
	c.y = clampf(c.y, -9.0 if co_dich else -2.8, 9.0 if co_dich else 2.8)
	giua = giua.lerp(c, muot)


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	if so == 1:
		_vu_y(delta)
	else:
		super._physics_process(delta)


func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	var mu := 1.0 - exp(-10.0 * delta)
	if so == 2 and t < 0.6:
		_nham_sen(mu)
	elif so == 3 and t < 0.6 or so == 4 and t < m[9]:
		_nham_giua(mu)
	if so == 0 and t >= m[0] and _mot_lan("chon"):
		_chon_1()
	super._chay(delta)
	match so:
		0: _soi_bong(m)
		2: _sinh_lien(m)
		3: _ngan_ha(m)
		4: _song_ngu(m)
	_ve_no()
	var nhin_: Vector2 = [g_tam, Vector2.ZERO, Vector2(_di_goc(t) + 1.5, 0.0), giua, giua][so]
	_nhin((_o(nhin_.x, nhin_.y) - _cho_nguoi()) * 0.5 if t < tong - 0.5 else Vector3.ZERO)


# ---------------------------------------------------------------- 1. Soi Bóng Nước

## Mặt nước trải ra: chọn ba con gần nhất trước mặt để vỗ, đặt đường lướt và mặt gương cho ôm hết cả bầy.
func _chon_1() -> void:
	var kieu := "trai" if mat == "trai" else "doc"
	var ds: Array = []
	for q: Node3D in _quai():
		var p := _do(q)
		if q == dich or p.x > -0.8 and p.x < 7.0 and absf(p.y) < 3.2:
			ds.append(q)
	if _co_dich() and ds.size() > 3:      # luôn có con đang nhắm và hai con gần nó nhất
		ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return _xa(a, dich.position) < _xa(b, dich.position))
		ds.resize(3)
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return _do(a).x < _do(b).x)
	if ds.size() == 1:
		muc = [ds[0], ds[0], ds[0]]
	elif ds.size() == 2:
		muc = [ds[0], ds[0], ds[1]]
	else:
		muc = ds.slice(0, 3)
	chan = [Vector2.ZERO]
	var hop := Rect2(Vector2.ZERO, Vector2.ZERO)
	for i in 3:
		var p := _g(DUONG[kieu][i])
		if i < muc.size():
			var le := _g(CHAN_VO[kieu][i])
			if mat == "trai" and i == 1 and muc[1] == muc[0]:      # vỗ mãi một con: lượn qua lại hai bên nó
				le = Vector2(-0.85, -0.6)
			p = _do(muc[i]) + le
			hop = hop.expand(_do(muc[i]))
		p.x = minf(p.x, trong)
		hop = hop.expand(p)
		chan.append(p)
	chan.append(Vector2(minf(chan[3].x + 0.25 * kd, maxf(trong, chan[3].x)), chan[3].y))
	g_tam = hop.get_center()
	g_co = Vector2(4.19, 4.28) if mat == "trai" else Vector2(3.73, 5.77)
	var dai := hop.size / 2.0 + Vector2(1.1, 1.1)      # (tới, ngang)
	if mat != "trai":
		dai = Vector2(dai.y, dai.x)
	g_co *= clampf(maxf(dai.x / g_co.x, dai.y / g_co.y), 1.0, 1.35)


func _chan_1(tt: float) -> Vector2:
	var m: Array = hu.MOC[mat]
	var mt := [m[5] - 0.06, m[1], m[2], m[3], m[4]]
	if tt <= mt[0]:
		return chan[0]
	for k in 4:
		if tt < mt[k + 1]:
			var u: float = (tt - mt[k]) / (mt[k + 1] - mt[k])
			return chan[k].lerp(chan[k + 1], 1.0 - pow(1.0 - u, 1.6) if k == 0 else 0.35 * u + 0.65 * _em(u))
	return chan[4]


func _trong_guong(q: Node3D) -> bool:
	var c := _o(g_tam.x, g_tam.y)
	return Vector2((q.position.x - c.x) / g_co.x, (q.position.z - c.z) / g_co.y).length() < 1.0


func _nay(q, cao_: float, dai: float, nam: bool) -> void:
	if not is_instance_valid(q):
		return
	bay = bay.filter(func(e: Dictionary) -> bool: return e.q != q)
	bay.append({"q": q, "p": q.position, "t": t, "cao": cao_, "dai": dai, "h0": q.cao, "nam": nam, "xong": false})


func _soi_bong(m: Array) -> void:
	if not da.has("chon"):
		return
	var u := _em((t - m[0]) / 0.42)
	var tat := 1.0 - _em((t - m[4] - 0.02) / 0.16)
	var c := _o(0.9 * kd, 0.0).lerp(_o(g_tam.x, g_tam.y), u)
	if tat <= 0.0:
		for k: String in dat:
			_tat_nam(k)
	else:
		var k := int(t * 10.0) % 12
		var vl := _nam("guong", load("res://chien_dau/kn_qu_guong.png"), Rect2(k % 4 * 248, k / 4 * 134, 248, 134), c, 2.0 * g_co.x * u, 2.0 * g_co.y * u)
		vl.set_shader_parameter("mo", 0.92 * tat)
	if t < m[4] + 0.3:      # quái đứng trên mặt gương thì dính chân
		for q: Node3D in _quai():
			if _trong_guong(q) or muc.has(q):
				q.troi_chan(0.1)
	for i in mini(3, muc.size()):
		if t >= m[1 + i] and _mot_lan("vo%d" % i) and _danh(muc[i], 0.45):
			var q: Node3D = muc[i]
			if q.cao <= 0.05:
				q.dang("cung", i, 0.17)
			_no("kn_qu_cham", 0, 7, 22.0, _than(q, 0.6) + (Vector3(-0.36 * ben, 0, 0.1) if mat == "trai" else Vector3(0, 0, 0.1)), 1.0, 0.16, 0.1, ben < 0.0)
			tran.rung(0.15)
			_dung_hinh(0.03)
		if t >= m[1 + i] + 0.16 and _mot_lan("bong%d" % i):
			_bong_danh(muc[i], i)
	if t >= m[1] + 0.34 and _mot_lan("bong_khac"):      # chuyến đầu bóng ghé đánh luôn những con khác trên mặt gương
		var j := 1
		for q: Node3D in _quai():
			if not muc.has(q) and _trong_guong(q):
				_bong_danh(q, j)
				j += 1
	if t >= m[4] + 0.05 and _mot_lan("hat"):      # cả mặt gương bật tung
		var j := 0
		for q: Node3D in _quai():
			if muc.has(q) or _trong_guong(q):
				_danh(q, 1.3, true)
				_nay(q, CAO_HAT[j % 4], 0.62, true)
				j += 1
		if j > 0:
			_dung_hinh(0.06)
	for e: Dictionary in bay:
		if e.xong or not is_instance_valid(e.q):
			continue
		var v: float = (t - e.t) / e.dai
		if v < 1.0:
			e.q.mang_di(e.p, e.cao * sin(PI * v) + e.h0 * (1.0 - v))
			continue
		e.q.mang_di(e.p, 0.0)
		e.q.tha_ra()
		if e.nam:      # rơi xuống nằm rạp một lúc rồi mới gượng dậy
			e.q.dang("guc", 1.0, 1.0, true)
			tran.bui(e.p)
		e.xong = true
	if tat > 0.0:
		_ve_bong(c, u, tat, m)


func _bong_danh(q, j: int) -> void:
	if not _danh(q, 0.5):
		return
	_nay(q, 1.36, 0.42, false)
	_no("kn_qu_toe", 8 * (j % 2), 8, 18.0, q.position + Vector3(0, 0.95, 0.05), 1.0, 0.3, 0.14)
	tran.rung(0.1)


## Bóng soi dưới mặt nước: của từng con quái và của cô; cô vỗ xong thì bóng cô trượt tới dưới chân con đó.
func _ve_bong(c: Vector3, u: float, tat: float, m: Array) -> void:
	var bau := Vector4(c.x, c.z, maxf(g_co.x * u, 0.01), maxf(g_co.y * u, 0.01))
	var j := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if j > 11 or not _trong_guong(q):
			continue
		var s: Sprite3D = q.hinh
		_bong("bq%d" % j, s.texture, Vector2(96, 72), s.hframes, s.frame, s.flip_h, 64.0, q.position + Vector3(0, 0, q.cao * MY / MZ), 0.62 * tat, bau)
		j += 1
	while dat.has("bq%d" % j):
		_tat_nam("bq%d" % j)
		j += 1
	if not _trong_chieu():
		_tat_nam("bn")
		return
	var k: Dictionary = bang[0]
	var kh := khung
	var p := _cho_nguoi()
	var mo := 0.9
	for i in mini(3, muc.size()):
		var v: float = t - m[1 + i] - 0.04
		if v < 0.0 or v >= 0.3 or not is_instance_valid(muc[i]):
			continue
		var qua := _cho_nguoi()
		var q: Vector3 = muc[i].position - Vector3(0.62 * ben if mat == "trai" else 0.0, 0, 0)
		p = qua.lerp(q, _em(v / 0.12)) if v < 0.12 else q.lerp(qua, _em((v - 0.12) / 0.18))
		kh = [13, {"trai": 25, "xuong": 28, "len": 26}[mat], 34][i]
		mo = 1.0
	var tam_: Texture2D = nguoi.hinh_danh.texture
	_bong("bn", tam_, Vector2(tam_.get_width() / float(k.cot), k.cao), k.cot, nguoi.THE[mat] * int(k.mot) * int(k.cot) + kh, nguoi.hinh.flip_h, k.chan, p, mo * tat, bau)


func _bong(ten: String, anh: Texture2D, o: Vector2, cot: int, k: int, lat: bool, chan_: float, p: Vector3, mo: float, bau: Vector4) -> void:
	var r := Rect2(k % cot * o.x, k / cot * o.y, o.x, o.y)
	if lat:
		r = Rect2(r.position.x + o.x, r.position.y, -o.x, o.y)
	r = Rect2(r.position.x, r.position.y + o.y, r.size.x, -o.y)      # lật ngược
	var vl := _nam(ten, anh, r, p + Vector3(0, 0, (2.0 * chan_ - o.y) / MZ), o.x * 2.0 / MX, o.y * 2.0 / MZ, 0.05, -1)
	vl.set_shader_parameter("soi", 1.0)
	vl.set_shader_parameter("mo", mo)
	vl.set_shader_parameter("bau", bau)


# ---------------------------------------------------------------- 2. Vũ Y Nước

func _vu_y(delta: float) -> void:
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang := _trong_chieu()
	if dang and nguoi.dung > 0.0:
		return
	t += delta
	if not dang:      # đã rời chiêu: chưởng còn bay nốt
		_ve_nhip(-1)
		_chuong_bay()
		_ve_no()
		if chuong.is_empty() and no_ds.is_empty():
			queue_free()
		return
	match pha:
		0:
			while khung < 28 and t >= moc[khung + 1]:
				khung += 1
			super._chay(delta)
			if t >= moc[29]:
				pha = 1
				het_2 = t + GIAY_VU_Y
				khung = LO_LUNG[0]
				t_k = 0.0
				nguoi.cho_bam = ""
		1: _mac_ao(delta)
		2: _coi_ao(delta)
	_chuong_bay()
	_ve_no()


## Áo nước tan ra: chạy nốt khung 89-97, nước bung ra ở khung 91.
func _coi_ao(delta: float) -> void:
	van = van.move_toward(Vector3.ZERO, 30.0 * delta)
	t_k += delta
	while khung < 97 and t_k >= gio[khung]:
		t_k -= gio[khung]
		khung += 1
	cao = move_toward(cao, 0.0, 0.5 * delta)
	goc = _cho_nguoi()
	var k := int((moc[91] + t - het_2) / NHIP)
	_ve_nhip(k if t >= het_2 and k < so_nhip else -1)
	if khung >= 97:
		xong = true


func _doi_mat() -> void:
	ben = 1.0 if nguoi.huong != "trai" or nguoi.hinh.flip_h else -1.0
	if mat == nguoi.huong:
		return
	mat = nguoi.huong
	lech = bang[so].lech[mat]
	gio = bang[so].gio[mat]
	p_buoc = PackedInt32Array(hu.BUOC[mat])
	p_ve = PackedInt32Array(hu.VE[mat])
	p_nguoi = PackedInt32Array(hu.NGUOI[mat])


## Chiêu khác ra được ngay không (đủ nội lực, đã hồi): được thì cởi áo, ra chiêu đó luôn.
func _ra_duoc(bam: String) -> bool:
	if bam == "chieu":
		return nguoi.hoi_chieu <= 0.0 and nguoi.noi_luc >= nguoi.noi_luc_k
	if not bam.begins_with("kn") or bam == "kn1":
		return false
	var i := int(bam.right(1))
	return nguoi.hoi_kn[nguoi.bo_hinh][i] <= 0.0 and nguoi.noi_luc >= nguoi.KN.BO[nguoi.bo_hinh].chieu[i].noi_luc


## Đang mặc áo nước: đi lướt tự do, bấm (hoặc giữ) J là chưởng: nhẹ, nhẹ, nặng. L: lướt né. Bấm 2: cởi ra sớm.
func _mac_ao(delta: float) -> void:
	var d_: Vector2 = nguoi._doc_phim()
	var bam: String = nguoi.cho_bam
	var muon: bool = bam == "chem" or nguoi.giu_j > 0.0
	if don_2 < 0 and lao <= 0.0 and _ra_duoc(bam):
		roi = true      # nhân vật tự ra chiêu kia ở nhịp sau
		return
	if bam == "luot" and nguoi.hoi_luot <= 0.0:
		nguoi.cho_bam = ""
		nguoi.hoi_luot = nguoi.cho_luot
		nguoi.bat_tu = maxf(nguoi.bat_tu, 0.28)
		lao = 0.24
		don_2 = -1
		if d_ != Vector2.ZERO:
			nguoi._quay(d_)
		huong_lao = Vector3(d_.x, 0, d_.y).normalized() if d_ != Vector2.ZERO else nguoi.nhin()
		khung = 30
		t_k = 0.0
	if don_2 < 0 and lao <= 0.0 and (t >= het_2 or bam == "kn1"):
		nguoi.cho_bam = ""
		pha = 2
		het_2 = t + 0.11
		khung = 89
		t_k = 0.0
		return
	t_k += delta
	cao = 0.11 + 0.05 * sin(t * 4.0)
	goc = _cho_nguoi()
	var truot := false
	if lao > 0.0:
		lao -= delta
		van = huong_lao * 14.0
		truot = true
		_bong_luot(delta)
		while t_k >= 0.035:
			t_k -= 0.035
			khung = 30 + (khung - 29) % 11
	elif don_2 >= 0:
		_tung_chuong(d_, muon, delta)
	elif muon and t < het_2:
		_vao_don(0, d_)
	else:
		van = van.move_toward(Vector3(d_.x, 0, d_.y) * nguoi.toc_do_chay, (65.0 if d_ != Vector2.ZERO else 30.0) * delta)
		truot = van.length() > 1.2
		var kh: Array = LUOT_2 if truot else LO_LUNG
		if khung < kh[0] or khung > kh[1]:
			khung = kh[0]
			t_k = 0.0
		if d_ != Vector2.ZERO:
			nguoi._quay(d_)
		while t_k >= 0.055:
			t_k -= 0.055
			khung = khung + 1 if khung < kh[1] else int(kh[0])
	_doi_mat()
	# vệt nước dưới chân lúc lướt: lặp đoạn giữa của ảnh động duyệt
	t_truot = t_truot + delta if truot else 0.0
	var a: float = moc[30] + 0.12
	var dai: float = moc[43] - 0.22 - a
	_ve_nhip(int((a + fmod(t_truot, dai)) / NHIP) if truot else -1)


func _vao_don(i: int, d_: Vector2) -> void:
	don_2 = i
	khung = DON_2[i][0]
	t_k = 0.0
	nguoi.cho_bam = ""
	nguoi._ngam(d_, XA_CHUONG + 1.0)
	huong = nguoi.ngam


func _tung_chuong(d_: Vector2, muon: bool, delta: float) -> void:
	var dn: Array = DON_2[don_2]
	lui_2 = move_toward(lui_2, 0.0, 14.0 * delta)
	van = van.move_toward(Vector3(d_.x, 0, d_.y) * 2.0, 50.0 * delta) if lui_2 <= 0.0 else -huong * lui_2
	while t_k >= gio[khung]:
		t_k -= gio[khung]
		if khung >= dn[2] or (don_2 == 2 and khung >= 71 and (muon or d_ != Vector2.ZERO)):
			if muon and t < het_2:
				_vao_don((don_2 + 1) % 3, d_)
			else:
				don_2 = -1
			return
		khung += 1
		if khung == dn[1]:
			var to := don_2 == 2
			chuong.append({"loai": "to" if to else "nho", "p": _cho_nguoi(), "h": huong, "t": t, "da": {}})
			lui_2 = 3.6 if to else 0.9
			tran.rung(0.5 if to else 0.2)
			_den(_cho_nguoi() + huong + Vector3(0, 1.0, 0.3), 2.5 if to else 1.2, 4.0, 0.2)


## Chưởng nước bay thẳng 30 m mỗi giây, xuyên cả hàng địch; chưởng thứ ba to, cuốn văng.
func _chuong_bay() -> void:
	var n := 0
	for e: Dictionary in chuong:
		var v: float = t - e.t
		var to: bool = e.loai == "to"
		var k := int(v / NHIP)
		var b: Array = HU_CHUONG.BUOC[e.loai]
		var w: Array = HU_CHUONG.VE[e.loai]
		var a: Array = HU_CHUONG.ANH
		var h: Vector3 = e.h
		var truc := _man(h).normalized()
		var dai := lerpf(1.0, 0.72, absf(h.z))
		var dung_ := Vector2(-truc.y, truc.x) if truc.x > -0.0001 else Vector2(truc.y, -truc.x)
		for j in range(b[k], b[k + 1]) if k < b.size() - 1 else []:
			var id: int = w[j * 6]
			var s := _lop_c(n)
			n += 1
			s.region_rect = Rect2(a[id * 5 + 1], a[id * 5 + 2], a[id * 5 + 3], a[id * 5 + 4])
			s.global_transform = Transform3D(Basis(Vector3(truc.x * 0.88 * dai, truc.y * 1.05 * dai, 0), Vector3(dung_.x * 0.88, dung_.y * 1.05, 0), Vector3.BACK),
				e.p + h * (w[j * 6 + 1] / MX) + Vector3(0, -w[j * 6 + 2] / MY + 0.1, 0.0))
			s.material_override.set_shader_parameter("lui", 1.0 if h.z < -0.5 else 0.9)
			var mo: float = w[j * 6 + 4] / 100.0
			s.material_override.shader = SHADER_MO if mo < 0.97 else DUNG_HINH.SHADER
			_mo(s, mo)
			s.visible = true
		var toi := minf(0.75 + TOC_CHUONG * v, XA_CHUONG)
		for q: Node3D in _quai():
			var x: Vector3 = q.position - e.p
			x.y = 0.0
			var doc := x.dot(h)
			if e.da.has(q) or doc < -0.3 or doc > toi + 0.2 or (x - h * doc).length() > (1.6 if to else 1.1):
				continue
			e.da[q] = true
			if _danh(q, 1.7 if to else 0.8, to, h * (13.0 if to else 3.5), 8.0 if to else 0.0):
				_no("kn_qu_no2", 1, 11, 26.0, _than(q, 0.8), 0.56 if to else 0.4, 0.26, 0.18)
				tran.rung(0.2 if to else 0.1)
	chuong = chuong.filter(func(e: Dictionary) -> bool: return t - e.t < 0.55)
	for i in range(n, lop_c.size()):
		lop_c[i].visible = false


func _lop_c(i: int) -> Sprite3D:
	while lop_c.size() <= i:
		var s := Sprite3D.new()
		s.texture = load("res://chien_dau/kn_qu2w_0.png")
		s.region_enabled = true
		s.pixel_size = 0.0416667
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.top_level = true
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("phat", 1.0)
		vl.set_shader_parameter("anh", s.texture)
		s.material_override = vl
		add_child(s)
		hinh["w%d" % lop_c.size()] = s
		lop_c.append(s)
	return lop_c[i]


# ---------------------------------------------------------------- 3. Bộ Bộ Sinh Liên

## Chỗ cách chỗ ra chiêu s m thì dời thêm bao nhiêu: bước dài ra / ngắn lại cho cái xoay đầu rơi đúng giữa bầy, gặp tường thì co cả đường.
func _doi_sen(s: float) -> float:
	var d1 := _di_goc(hu.MOC[mat][0])
	var het := _di_goc(99.0)
	s = maxf(s, 0.0)
	return keo * minf(1.0, s / d1) - maxf(0.0, het + keo - trong) * minf(1.0, s / het)


func _nham_sen(muot: float) -> void:
	if is_instance_valid(dich) and dich.con_song():
		keo = lerpf(keo, clampf(_do(dich).x, 0.05, 9.0) - _di_goc(hu.MOC[mat][0]), muot)


func _sinh_lien(m: Array) -> void:
	for i in 2:
		if t >= m[i] + 0.04 and _mot_lan("vong%d" % i):
			var trung := false
			for q: Node3D in _quai():
				if _xa(q, _cho_nguoi()) > 2.6 or not _danh(q, 0.6):
					continue
				trung = true
				_no("kn_qu_no3", 1, 5, 20.0, _than(q), 0.3, 0.06, 0.14)
				if not bay.any(func(e: Dictionary) -> bool: return e.q == q):
					bay.append({"q": q, "t": t, "n": -1.0, "xong": false})
			if trung:
				_dung_hinh(0.04)
	var so_canh := 9 if bay.size() <= 4 else 5
	for j in bay.size():
		var e: Dictionary = bay[j]
		if not is_instance_valid(e.q):
			for i in 9:
				_tat("canh%d_%d" % [j, i])
			continue
		var q: Node3D = e.q
		var w: float = t - e.t
		if e.n < 0.0:      # luồng cánh sen lướt ngược về tới con nào thì sen nở trên con đó
			var xa_q := _do(q).x
			var cd := (xa_q - _doi_sen(xa_q)) / kd
			if t >= m[2] + 0.08 + 0.5 * clampf((6.5 - cd) / 5.4, 0.0, 1.0):
				e.n = t
				var p := _than(q, 0.96)
				var z: float = [0.66, 0.72, 0.72, 0.66][j % 4]
				_no("kn_qu_no3", 0, 12, 17.0, p + Vector3(0, 0, -0.2), z)
				_no("kn_qu_no3", 0, 12, 17.0, p + Vector3(0, 0, 0.1), z, 0.12, 0.28)
				_no("kn_qu_mua", 0, 8, 9.0, p + Vector3(0, 0.5, 0.15), 0.78, 0.55, 0.3, j % 2 == 0, -1.0, 0.3)
				_danh(q, 2.2, true)
				_dung_hinh(0.03)
				tran.rung(0.25)
			elif w < 0.14:
				q.dang("cung", w * 16.0, 0.1, false, false, 0.09 * sin(w * 70.0))
			else:
				q.dang("sung", t * 4.0 + j, 0.1, false, false, 0.02 * sin(t * 46.0 + j))
		var n: float = t - e.n if e.n >= 0.0 else -1.0
		if n >= 0.0 and not e.xong:
			e.xong = n >= 0.5
			q.dang("guc", minf(n / 0.5, 1.0), 1.4 if e.xong else 0.1, e.xong)
		var mo := _em((w - 0.05) / 0.15) * (1.0 - _em(n / 0.1) if n > 0.0 else 1.0)
		for i in so_canh:      # cánh sen bay quấn quanh người con đã trúng
			if mo <= 0.02:
				_tat("canh%d_%d" % [j, i])
				continue
			var g := t * 3.4 + i * TAU / so_canh + j
			_dung("canh%d_%d" % [j, i], "kn_qu_canh", (i + j) % 19, q.position + Vector3(0.92 * cos(g), q.cao + (26.0 + 15.0 * sin(i * 2.4 + t * 1.7)) / MY, 0.44 * sin(g)), [0.5, 0.62, 0.42][i % 3], mo)


# ---------------------------------------------------------------- 4. Ngân Hà Vũ
# mốc: 0-3 bốn vòng quét, 4 hạ quạt, 5 bắt đầu ru, 6 ru xong, 7 sao bắt đầu nở trên đất, 8-9 trời tối

func _ngan_ha(m: Array) -> void:
	var te: float = m[6]
	var tr: float = m[5]
	var nhip := (te - tr) / 4.0
	var tat := 1.0 - _em((t - te - 0.25) / 0.45)
	_toi_troi((0.3 * _em((t - m[8]) / 0.6) + 0.3 * _em((t - m[9]) / 1.6)) * tat)
	# trời sao rơi xuống đất, nở rộng thêm sau mỗi vòng quét, sáng bừng theo từng nhịp quạt ru
	var u := _nt(t, [m[7], m[0] + 0.25, m[1], m[1] + 0.3, m[2], m[2] + 0.3, m[3], m[3] + 0.4], [0.0, 0.34, 0.4, 0.58, 0.62, 0.8, 0.84, 1.0])
	if u > 0.0 and tat > 0.0:
		var nay := 0.0
		for i in 4:
			var v := t - tr - i * nhip - 0.1
			if v > 0.0:
				nay = maxf(nay, _em(v / 0.1) * (1.0 - _em((v - 0.1) / 0.4)))
		var c := _chan_giua(minf(t, m[3])).lerp(giua, _em((u - 0.4) / 0.6))
		var k := int(t * 10.0) % 12
		var vl := _nam("dem", load("res://chien_dau/kn_qu_dem.png"), Rect2(k % 4 * 232, k / 4 * 144, 232, 144), _o(c.x, c.y), (8.34 if mat == "trai" else 7.66) * u, (8.34 if mat == "trai" else 10.86) * u)
		vl.set_shader_parameter("mo", minf(1.0, u * 3.0) * tat)
		vl.set_shader_parameter("nhan", 1.0 + 0.6 * nay + (0.8 * (1.0 - _em((t - m[3] - 0.1) / 0.4)) if t > m[3] else 0.0))
	else:
		_tat_nam("dem")
	for i in 4:
		if t >= m[i] + 0.05 and _mot_lan("quet%d" % i):
			for q: Node3D in _quai():
				if _xa(q, _cho_nguoi()) <= [2.5, 2.6, 2.6, 3.8][i] and _danh(q, 0.35):
					_no("kn_qu_saocham", 0, 8, 24.0, _than(q), 0.4, 0.2, 0.13)
					_dinh_ngu(q)
	if t >= m[4] and _mot_lan("ru"):      # dải sao tan xuống đất: ai đứng trong trời sao cũng buồn ngủ theo
		var c := _o(giua.x, giua.y)
		for q: Node3D in _quai():
			if Vector2((q.position.x - c.x) / 4.1, (q.position.z - c.z) / (4.1 if mat == "trai" else 5.3)).length() < 1.0:
				_dinh_ngu(q)
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong or not is_instance_valid(e.q) or not e.q.con_song():
			continue
		var q: Node3D = e.q
		var gan: float = t - e.t
		var lac := 0.16 * sin((t - e.t0) * 5.2 + j)
		var nn: float = t - maxf(m[4], e.t0) - 0.1 - 0.13 * (j % 5)
		if nn >= 0.0:
			q.dang("ngu", nn / 0.75, 0.1, false, false, lac * (1.0 - _em(nn / 0.5)))
		elif gan < 0.13:
			q.dang("cung", gan * 16.0, 0.1, false, false, 0.09 * sin(gan * 70.0))
		else:      # lảo đảo, mắt díp lại
			q.dang("lim", [0, 1, 2, 1][int(t * 2.6 + j) % 4], 0.1, false, false, lac * _em((gan - 0.12) / 0.3))
		for i in 5:      # mỗi nhịp quạt ru, sao bay lên khỏi người đang ngủ (mất máu)
			if t >= (tr - 0.5 if i == 0 else tr + (i - 1) * nhip + 0.1) + 0.07 * (j % 5) and not e.ru.has(i):
				e.ru[i] = true
				_no("kn_qu_bui", 0, 14, 12.0, _than(q, 0.75), [0.52, 0.6, 0.56, 0.62, 0.8][i], 0.75, 0.4, (i + j) % 2 == 0, 0.75)
				if i > 0:
					_danh(q, 0.6, i == 4)
		if t >= te:      # cô về thủ: chúng còn ngủ thêm một lúc, trúng đòn mới tỉnh
			q.dang("ngu", 1.0, 2.6, true, true)
			e.xong = true


func _dinh_ngu(q: Node3D) -> void:
	for e: Dictionary in bay:
		if e.q == q:
			e.t = t
			return
	bay.append({"q": q, "t": t, "t0": t, "ru": {}, "xong": false})


# ---------------------------------------------------------------- 5. Song Ngư Thái Cực
# mốc: 0 cá trồi lên, 1 đón đòn, 2 đẩy quạt, 3-4 xoay vòng, 5 ôm cầu, 6 thái cực quay, 7 ấn xuống, 8 về thủ, 9-10 cá xanh lấy đà

func _tinh_goc() -> void:
	var m: Array = hu.MOC[mat]
	var tm := [0.0, m[1], m[3], m[4], m[5], m[6], m[7], m[7] + 2.0]
	var vt := [4.6, 5.0, 8.5, 9.5, 4.2, 3.2, 5.2, 7.5]
	var g := 0.0
	for i in 600:
		vet_g.append(g)
		g += _nt(i * 0.02, tm, vt) * 0.02


func _goc_tho(v: float) -> float:
	var f := clampf(v / 0.02, 0.0, 598.0)
	return lerpf(vet_g[int(f)], vet_g[int(f) + 1], f - int(f))


func _goc_ca(v: float) -> float:
	return {"trai": 0.0, "xuong": PI / 2, "len": -PI / 2}[mat] + _goc_tho(v) - _goc_tho(hu.MOC[mat][1])


## Mõm con cá j (0 trắng, 1 xanh thẳm) lúc giây v: x, y trên màn và chỗ trên đất (điểm duyệt).
func _mom(v: float, j: int, m: Array) -> Vector3:
	var g := _goc_ca(v) + PI * j
	var r := _nt(v, [m[0], m[0] + 0.4, m[2] + 0.25, m[3] + 0.12, m[4], m[5], m[6], m[7] - 0.15, m[7] + 0.12, m[7] + 0.7], [0.35, 1.3, 1.3, 2.35, 2.45, 2.15, 2.15, 2.25, 1.5, 1.15])
	var c := (0.95 + 0.42 * sin(g + 0.8 + j * 2.4)) * _em((v - m[0]) / 0.45) * (1.0 - 0.6 * _em((v - m[3]) / 0.2)) * (1.0 - _em((v - m[4]) / (m[5] - m[4]))) + 4.6 * pow(maxf(0.0, (v - m[7] - 0.12) / 0.95), 1.4)
	var ky := MZ * lerpf(1.0, kd, clampf((v - m[4]) / (m[5] - m[4]), 0.0, 1.0))
	var p := _dd(_chan_giua(v)) + Vector2(r * cos(g) * MX, r * sin(g) * ky)
	if j == 1:      # cá xanh lao theo tay quạt xuyên hàng địch rồi vòng về
		var w := _em((v - m[9]) / (m[2] - m[9])) * (1.0 - _em((v - m[2] - 0.2) / 0.3))
		if w > 0.0:
			var u: float = (v - m[10]) / (m[2] + 0.28 - m[10])
			var h := giua.normalized() if giua.length() > 0.3 else Vector2(1, 0)
			var q := _dd(h * (0.4 + maxf(4.9 * kd, giua.length() + 2.2) * _em(u)) + h.orthogonal() * (-0.35 + 0.5 * sin(u * 3.0)))
			p = p.lerp(q, w)
			c = lerpf(c, 0.5, w)
	return Vector3(p.x, p.y - c * MY, p.y)


## Đòn rơi vào lúc cá đang canh: cá trắng nuốt lấy, lát nữa cá xanh trả lại.
func do_don(ai: Node3D) -> void:
	if so != 4 or t - t_nuot < 0.3:
		return
	t_nuot = t
	nuot += 1
	tran.hien_so(nguoi.position, "Hóa giải", ANH_NUOC, 0.9)
	var v := (ai.position - nguoi.position).normalized() if is_instance_valid(ai) else huong
	_no("kn_qu_trung", 0, 9, 26.0, nguoi.position + v * 0.8 + Vector3(0, 1.0, 0.1), 0.36)


func _song_ngu(m: Array) -> void:
	mien = t > m[0] and t < m[7] + 0.5
	var ta: float = m[7]
	var ngang_ := ben if mat == "trai" else 1.0
	_ve_thai_cuc(m)
	_ve_ca(m)
	if t > m[10] and t < m[4] + 0.1:
		var mom: Array = []
		for j in 2:
			var p := _mom(t, j, m)
			mom.append(_the_gioi(p.x, p.z, 0.0, false))
		for q: Node3D in _quai():
			if t < m[2] + 0.3 and _xa(q, mom[1]) < 1.15 and not da.has([1, q]):      # cá xanh lao xuyên hàng địch, trả luôn các đòn vừa nuốt
				da[[1, q]] = true
				_quat_trung(q, 0.8 + 0.6 * mini(nuot, 2))
			for j in 2 if t > m[3] else 0:      # hai cá quật trọn vòng
				if _xa(q, mom[j]) < 1.2 and not da.has([2 + j, q]):
					da[[2 + j, q]] = true
					_quat_trung(q, 0.5)
	var c := _o(giua.x, giua.y)
	if t >= m[4] + 0.15 and t < ta and t - t_cuon > 0.1:      # ai đứng trong vòng thái cực (kể cả mới chen vào) bị dòng nước cuốn đi
		t_cuon = t
		for q: Node3D in _quai():
			if _xa(q, c) < 4.6 and not bay.any(func(e: Dictionary) -> bool: return e.q == q):
				var w := Vector2((q.position.x - c.x) * ngang_, (q.position.z - c.z) / kd)
				bay.append({"q": q, "t": t, "r": w.length(), "a": w.angle(), "tick": 0, "ngam": -1.0, "xong": false})
		_xep_vanh()
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong or not is_instance_valid(e.q):
			continue
		var q: Node3D = e.q
		if e.ngam >= 0.0:      # thái cực khép: khuỵu rạp tại chỗ
			var n: float = t - e.ngam
			e.xong = n >= 0.4
			q.dang("guc", minf(n / 0.4, 1.0), 1.6 if e.xong else 0.1, e.xong)
			continue
		var w := _em((t - e.t) / 0.75)
		var g: float = e.a + e.them * w + (_goc_tho(minf(t, ta + 0.1)) - _goc_tho(e.t)) * 0.8
		var r := lerpf(e.r, VANH if j < 8 else 2.0, w)
		q.mang_di(c + Vector3(r * cos(g) * ngang_, 0, r * sin(g) * kd), 0.0)
		if t < ta + 0.05 + 0.04 * (j % 5):
			q.dang("cung", t * 9.0 + j, 0.1, false, false, 0.08 * sin(t * 8.0 + j))
			q._nhin(-sin(g) * ngang_)      # xoay người theo dòng nước
			if e.tick < 3 and t >= m[6] + 0.4 + 0.5 * e.tick + 0.05 * (j % 5):
				e.tick += 1
				_danh(q, 0.3)
		else:
			q.tha_ra()
			e.ngam = t
			q.dang("guc", 0.0)
			_danh(q, 2.6, true)
			_no("kn_qu_trung", 0, 9, 28.0, _than(q), 0.4)
	if t >= ta and _mot_lan("an"):
		_dung_hinh(0.08)
		_den(c + Vector3(0, 1.2, 0.5), 3.0, 7.0, 0.5)


func _quat_trung(q: Node3D, nhan: float) -> void:
	if _danh(q, nhan):
		q.dang("sung", t * 14.0, 0.4)
		_no("kn_qu_trung", 0, 9, 28.0, _than(q), 0.34)
		tran.rung(0.15)


## Chia đều chỗ trên vành cho khỏi chồng lên nhau, ai gần góc nào thì về góc đó.
func _xep_vanh() -> void:
	var ds := bay.slice(0, 8)
	ds.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return fposmod(a.a, TAU) < fposmod(b.a, TAU))
	for i in ds.size():
		if not ds[i].has("them"):
			ds[i].them = wrapf(ds[0].a + i * TAU / ds.size() - ds[i].a, -PI, PI)
	for e: Dictionary in bay:
		if not e.has("them"):
			e.them = 0.0


func _ve_thai_cuc(m: Array) -> void:
	var u := _em((t - m[4] - 0.12) / (m[6] - m[4]))
	var tat := 1.0 - _em((t - m[7] - 0.45) / 0.5)
	if u <= 0.01 or tat <= 0.0:
		_tat_nam("dia")
		return
	var vl := _nam("dia", load("res://chien_dau/kn_qu_dia.png"), Rect2(0, 0, 256, 256), _o(giua.x, giua.y), 7.4 * u * (ben if mat == "trai" else 1.0), 7.4 * u * kd)
	vl.set_shader_parameter("mem", 0.1)
	vl.set_shader_parameter("goc", _goc_tho(t) - _goc_tho(m[1]) + 0.6)
	vl.set_shader_parameter("sang", 0.75 * maxf(0.0, 1.0 - absf(t - m[7] - 0.04) / 0.16))
	vl.set_shader_parameter("mo", minf(1.0, u * 2.0) * 0.93 * tat)


func _tao_luoi() -> void:
	luoi = MeshInstance3D.new()
	luoi.mesh = ImmediateMesh.new()
	luoi.top_level = true
	luoi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	luoi.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	luoi.custom_aabb = AABB(Vector3(-500, -50, -500), Vector3(1000, 100, 1000))
	add_child(luoi)
	for ten: String in ["kn_qu_ct", "kn_qu_cx"]:
		var tx: Texture2D = load("res://chien_dau/%s.png" % ten)
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("anh", tx)
		vl.set_shader_parameter("phat", 1.0)
		vl_ca.append(vl)
		var vb := ShaderMaterial.new()
		vb.shader = SHADER_DAT
		vb.set_shader_parameter("anh", tx)
		vb.set_shader_parameter("toi", 1.0)
		vb.render_priority = -1
		vl_bong.append(vb)


## Hai con cá: dải lưới uốn theo vệt bơi, đầu cá ở mõm; lúc lặn thì nằm bẹt trên mặt nước.
func _ve_ca(m: Array) -> void:
	if luoi == null:
		_tao_luoi()
	var tan := 1.0 - _em((t - m[7] - 1.0) / 0.35)
	var mesh: ImmediateMesh = luoi.mesh
	mesh.clear_surfaces()
	luoi.visible = t > m[0] and tan > 0.0
	if not luoi.visible:
		return
	var zc := _nt(t, [m[0], m[2], m[3] + 0.1, m[4], m[5], m[7], m[7] + 0.9], [0.46, 0.48, 0.54, 0.6, 0.88, 0.88, 0.56])
	var bet: bool = t >= m[5] - 0.12 and t < m[7] + 0.2
	for j in 2:
		var v: Array = ca_v[j]
		v.append(_mom(t, j, m))
		if v.size() > 110:
			v.pop_front()
		if v.size() < 4:
			continue
		var sang := 0.55 * maxf(0.0, 1.0 - absf(t - m[2] + 0.08) / 0.12)
		if j == 0:
			sang = 0.7 * maxf(maxf(0.0, 1.0 - absf(t - m[1] - 0.06) / 0.14), 1.0 - absf(t - t_nuot - 0.05) / 0.16)
		sang = maxf(sang, 0.8 * maxf(0.0, 1.0 - absf(t - m[7] - 0.04) / 0.14))
		var mo: float = tan * minf(1.0, (t - m[0]) / 0.12)
		var vl: ShaderMaterial = vl_ca[j]
		vl.shader = SHADER_MO if mo < 0.97 else DUNG_HINH.SHADER
		vl.set_shader_parameter("tan", 1.0 - mo)
		vl.set_shader_parameter("trang", sang)
		var k := int(t * 13.0 + j * 4.0) % 8
		var o := Rect2(k % 2 * 0.5, k / 2 * 0.25, 0.5, 0.25)
		if not bet:
			vl_bong[j].set_shader_parameter("mo", 0.26 * mo)
			_dai_ca(mesh, v, zc, o, vl_bong[j], 1)
		_dai_ca(mesh, v, zc, o, vl, 2 if bet else 0)


## kieu: 0 bơi trên không, 1 bóng đổ, 2 nằm bẹt trên đất.
func _dai_ca(mesh: ImmediateMesh, v: Array, zc: float, o: Rect2, vl: ShaderMaterial, kieu: int) -> void:
	const DET := 0.66
	const DOT := 40
	var iy := 2 if kieu == 1 else 1
	# đo dọc vệt từ mõm ngược về đuôi, chia thành các đốt đều nhau
	var dai := 256.0 * zc
	var buoc := dai / DOT
	var cho_: Array = [v[-1]]
	var con := 0.0
	var i := v.size() - 1
	while i > 0 and cho_.size() <= DOT:
		var a: Vector3 = v[i]
		var b: Vector3 = v[i - 1]
		var l := Vector2(a.x - b.x, (a[iy] - b[iy]) / DET).length() / 2.0
		while con + l >= buoc and l > 0.0001 and cho_.size() <= DOT:
			var f := (buoc - con) / l
			a = a.lerp(b, f)
			cho_.append(a)
			l *= 1.0 - f
			con = 0.0
		con += l
		i -= 1
	if cho_.size() < 3:
		return
	var mep: Array = [[], []]
	for j in cho_.size():
		var a: Vector3 = cho_[maxi(j - 3, 0)]
		var b: Vector3 = cho_[mini(j + 3, cho_.size() - 1)]
		var h := Vector2(a.x - b.x, (a[iy] - b[iy]) / DET)
		h = h.normalized() if h.length() > 0.001 else Vector2(1, 0)
		var ng := Vector2(-h.y, h.x * DET) * 104.0 * zc
		var c: Vector3 = cho_[j]
		for s in 2:
			var x := c.x + ng.x * (s * 2 - 1)
			var y: float = c[iy] + ng.y * (s * 2 - 1)
			mep[s].append(_the_gioi(x, c.z, (c.z - y) / MY, false) if kieu == 0 else _the_gioi(x, y, 0.07 if kieu == 2 else 0.035, false))
	mesh.surface_begin(Mesh.PRIMITIVE_TRIANGLES, vl)
	var v0 := o.position.y + 0.001
	var v1 := o.end.y - 0.001
	for j in cho_.size() - 1:
		var u0 := o.position.x + o.size.x * clampf(1.0 - j * buoc / dai, 0.002, 0.998)
		var u1 := o.position.x + o.size.x * clampf(1.0 - (j + 1) * buoc / dai, 0.002, 0.998)
		for e: Array in [[mep[0][j], u0, v0], [mep[1][j], u0, v1], [mep[0][j + 1], u1, v0], [mep[0][j + 1], u1, v0], [mep[1][j], u0, v1], [mep[1][j + 1], u1, v1]]:
			mesh.surface_set_uv(Vector2(e[1], e[2]))
			mesh.surface_add_vertex(e[0])
	mesh.surface_end()


func _exit_tree() -> void:
	if is_instance_valid(tran):
		_toi_troi(0.0)
		_nhin(Vector3.ZERO)
	for e: Dictionary in bay:
		if not e.xong and is_instance_valid(e.q):
			e.q.tha_ra()
