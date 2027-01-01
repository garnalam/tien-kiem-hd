extends "res://chien_dau/chieu_dao_chung.gd"
## Một lần ra chiêu 1-5 của phi tiêu nam (Dạ Ảnh), theo ảnh động đã duyệt (tools/gif_chieu_tieu_nam.py n1..n5); hình và số liệu: tools/ghep_tieu_nam.py.
## Bộ ninja nhắm từng con quái thật nên mỗi nhịp tự đặt hình (hàm _v), không phát lại bảng ghi sẵn như các nhân vật Hỏa khác.
## 1 Ảnh Bộ Liên Trảm: lao chữ Z, cắt, đá, lộn trên không ném tiêu ghim con xa; đường vừa đi bốc thành rãnh lửa. 2 Yên Ẩn: bom khói biến mất, chớp ra sau lưng đâm ba nhát, búng tay cho dấu lửa đen bùng.
## 3 Tam Ba Hỏa Ấn: ba nhát chém thành ba dấu phẩy lửa, nhập thành ấn lớn lăn qua bầy. 4 Phân Thân: bốn người vây bốn phía cùng ném tiêu. 5 Khẩu Ký Triệu Hồi: gọi Hỏa Vực Hồ, tiêu và cầu lửa hợp một.

const KHUNG := preload("res://chien_dau/hoa_tieu4_nam_kn.gd").CHIEU
const BG := preload("res://chien_dau/tieu_nam_bang.gd")
const CHAM := [{"trai": 9, "xuong": 7, "len": 8}, {"trai": 6, "xuong": 5, "len": 5}, {"trai": 8, "xuong": 7, "len": 8}, {"trai": 6, "xuong": 8, "len": 3}, {"trai": 6, "xuong": 8, "len": 3}]
const TAM_HU := {"kn_dn_no": Vector2(8, 1), "kn_dn_chay": Vector2(3, 1)}
const TAM := ["kn_tn_0", "kn_dn_no", "kn_dn_chay"]
const LUA := Color(1.0, 0.55, 0.22)
const BONG := Color(0.36, 0.03, 0.07)      # tàn ảnh bóng đỏ sẫm
const HG3 := ["trai", "xuong", "len"]
const ZT := 0.72            # một cỡ phi tiêu cho mọi lúc
const BUOC := 0.02          # bước giờ của các bảng
const CO := 0.85            # cỡ người trong game so với ảnh động duyệt (nhan_vat.gd CO_NGUOI)
const GIAN := {"trai": 1.0, "xuong": 1.4, "len": 1.25}      # nhìn dọc thì chiều sâu bị nén: đứng cách xa hơn
const CHAY_LUA := 0.45      # rãnh lửa chạy hết đường trong bao lâu
const NHANH5 := 1.25

var n_lop := 0
var cd := Vector2.ZERO      # chân anh nhịp này (điểm duyệt so với chỗ ra chiêu)
var muc: Array = []         # các con đang nhắm
var cho_muc: Array = []     # chỗ của chúng (điểm duyệt)
var mot_dich := false       # đấu một người
var goc_di: Array = []      # các chỗ rẽ anh đã đi qua
var luu := {}               # số liệu giữ lại giữa các nhịp
var cot: Array = []         # cột lửa: [giờ, chỗ, cỡ]
var lich: Array = []        # chiêu 2
var moc2 := {}
var tam_tran := Vector2.ZERO
var hoang: Array = []       # quái đang ngó quanh tìm: [quái, chỗ đứng]
var dung_yen := 0           # đã đứng một chỗ mấy nhịp
var khung_cu := 0           # khung người đang hiện trên màn (nhan_vat.gd cập nhật chậm một nhịp)
var tha := 0.0              # trước giờ này mà anh gục thì cả chiêu tan
var ket := 99.0             # giờ hết chiêu
var sheet: Texture2D
var sheet_khoi: Texture2D


func _init() -> void:
	bang = KHUNG
	cham = CHAM
	tam_hu = TAM_HU
	mau_sang = LUA
	gan_sat = []


func _vao(_cach_dich: float) -> void:
	hy = 1.0 if mat == "trai" else signf(huong.z)
	nghi = [0.0, 0.0, 0.0, 0.0, 0.0]
	dai_tong = [0.0, 0.0, 0.0, 0.0, 0.0]
	tam = [load("res://chien_dau/kn_tn_0.png")]
	sheet = load("res://chien_dau/hoa_tieu4_nam_kn%d.png" % (so + 1))
	sheet_khoi = load("res://chien_dau/hoa_tieu4_nam_kn%d_khoi.png" % (so + 1))
	goc_di = [Vector2.ZERO]
	var rb := 0.0
	match so:
		0:
			_chon(3, 10.0, [_c(3.35 * GIAN[mat], -0.8), _c(5.35 * GIAN[mat], 0.8), _c(8.5 * GIAN[mat], -0.6)])
			tc = BG.T1[mat].S
			rb = BG.T1[mat].B
		1:
			_chon(3, 9.0, [_c(2.8 * GIAN[mat], -0.4), _c(4.3 * GIAN[mat], 0.6), _c(5.9 * GIAN[mat], -0.3)])
			_xep_lich()
			tc = moc2.bom
			rb = moc2.bung + 0.3
			tong = moc2.het
		2:
			var lech_ := _giua_bay(Vector2.ZERO, Vector2(-1.0, 13.0), 2.5)      # bầy còn ở xa: chém gió nhưng ấn vẫn lăn về phía bầy
			var ng := _toi_ngang(lech_).y
			_chon(3, 7.0, [_c(2.75, 0.4 + ng * 0.4), _c(3.9, -0.6 + ng * 0.7), _c(4.75, 0.4 * float(ng == 0.0) + ng)])
			tc = BG.T3[mat].c1
			rb = BG.T3[mat].bat
		3:
			tam_tran = _giua_bay(Vector2(BG.XA4[mat][0], BG.XA4[mat][1]), {"trai": Vector2(4.6, 8.0), "xuong": Vector2(5.7, 8.5), "len": Vector2(6.8, 9.5)}[mat], 2.0)
			tc = BG.T4.no
			rb = BG.T4.g
			tong = BG.T4.het
		4:
			tam_tran = Vector2(BG.XA5[mat][0], BG.XA5[mat][1])
			tc = BG.T5.ho / NHANH5
			rb = BG.T5.tay / NHANH5
			tong = BG.T5.het / NHANH5
	tha = [BG.T1[mat].F, moc2.get("bung", 0.0) + 0.08, BG.T3[mat].lan, BG.T4.gap, BG.T5.d / NHANH5][so]
	ket = tong
	nghi[so] = rb - tc
	dai_tong[so] = tong - tc + 1.0


# ---------------------------------------------------------------- chỗ đứng: điểm duyệt so với chỗ ra chiêu, x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình

func _c(d_: float, l: float) -> Vector2:      # tới d m, lệch ngang l m
	return Vector2(d_ * MX, l * MZ) if mat == "trai" else Vector2(l * MX, d_ * MZ * hy)


func _pd(p: Vector3) -> Vector2:
	return Vector2((p.x - goc.x) * MX * (ben if mat == "trai" else 1.0), (p.z - goc.z) * MZ)


func _w(v: Vector2, cao_ := 0.0) -> Vector3:
	return _the_gioi(v.x, v.y, cao_, false)


func _toi_ngang(v: Vector2) -> Vector2:       # điểm duyệt -> (tới bao nhiêu m, ngang bao nhiêu m)
	return Vector2(v.x / MX, v.y / MZ) if mat == "trai" else Vector2(v.y / MZ * hy, v.x / MX)


## Khoảng cách thật (m) giữa hai chỗ trên đất.
func _met(a: Vector2, b_: Vector2) -> float:
	return Vector2((a.x - b_.x) / MX, (a.y - b_.y) / MZ).length()


func _di_toi(v: Vector2, delta: float) -> void:
	var w := _w(v)
	w.x = clampf(w.x, nguoi.gioi_han_min.x, nguoi.gioi_han_max.x)
	w.z = clampf(w.z, nguoi.gioi_han_min.y, nguoi.gioi_han_max.y)
	dung_yen = dung_yen + 1 if w.is_equal_approx(dich_den) else 0
	cd = _pd(w)
	dich_den = w
	van = Vector3.ZERO
	if _trong_chieu() and dung_yen < 4:      # tới nơi rồi (hay bị tường, quái chặn) thì thôi đẩy, kẻo hết chiêu còn trượt dài
		van = (dich_den - _cho_nguoi()) / delta
		van.y = 0.0
		van = van.limit_length(70.0)
		goc2 = _cho_nguoi()


## Bàn tay của khung người hướng hg (điểm ảnh so với chân trong ảnh duyệt) -> điểm duyệt, khi chân ở v và người đang ở độ cao c (m).
func _tay(hg: String, kx: float, ky: float, v: Vector2, c: float, lat := false) -> Vector2:
	var l: Vector2 = KHUNG[so].lech[hg]
	return v + Vector2(2.0 * CO * (kx + l.x) * (-1.0 if lat else 1.0), 2.0 * CO * (ky + l.y) - (c + 0.083) * MY)


# ---------------------------------------------------------------- nhắm

## Chọn tối đa n con phía trước, gần trước xa sau. Không có con nào thì dùng chỗ mặc định.
func _chon(n: int, xa_: float, mac_dinh: Array) -> void:
	var ds: Array = _quai().filter(func(q: Node3D) -> bool:
		var v := q.position - goc
		v.y = 0.0
		return v.length() < 1.6 or (v.length() < xa_ and v.normalized().dot(huong) > 0.5))
	ds.sort_custom(func(a: Node3D, b_: Node3D) -> bool: return _toi_ngang(_pd(a.position)).x < _toi_ngang(_pd(b_.position)).x)
	if ds.size() > n:      # đông quá: con gần nhất, con giữa, con xa nhất trong tầm
		ds = [ds[0], ds[ds.size() / 2], ds[ds.size() - 1]]
	mot_dich = ds.size() == 1
	for i in n:
		if ds.is_empty():
			muc.append(null)
			cho_muc.append(mac_dinh[i])
		else:
			var q: Node3D = ds[mini(i, ds.size() - 1)] if so != 1 else ds[i % ds.size()]
			muc.append(q)
			cho_muc.append(_pd(q.position))


## Chỗ con thứ i sẽ đứng (đang bị đẩy thì tính chỗ dừng).
func _cho_con(i: int) -> Vector2:
	var q = muc[i]
	if is_instance_valid(q) and q.con_song():
		var e := _muc(q)
		cho_muc[i] = _pd(e.b if not e.is_empty() else q.position)
	return cho_muc[i]


func _giua_bay(mac: Vector2, gh: Vector2, ngang: float) -> Vector2:
	if _co_dich():      # đang nhắm con nào thì tâm chiêu là con đó
		var v := _toi_ngang(_pd(dich.position))
		return _c(clampf(v.x, 0.05, maxf(gh.y, 9.5)), v.y)
	var tong_ := Vector2.ZERO
	var n := 0
	for q: Node3D in _quai():
		var x := _toi_ngang(_pd(q.position))
		if x.x > -1.0 and x.x < 13.0 and absf(x.y) < 5.0:
			tong_ += x
			n += 1
	if n == 0:
		return mac
	return _c(clampf(tong_.x / n, gh.x, gh.y), clampf(tong_.y / n, -ngang, ngang))


func _ds_quanh(v: Vector2, rong: float) -> Array:
	return _quai().filter(func(q: Node3D) -> bool: return _met(_pd(q.position), v) < rong)


func _huong_tu(v: Vector2, q: Node3D) -> Vector3:
	var w := q.position - _w(v)
	w.y = 0.0
	return w.normalized() if w.length() > 0.1 else nhin_truoc()


## Quái mất dấu: đứng nguyên chỗ, ngó trái ngó phải.
func _ngo(j: int, q: Node3D, cho_: Vector3, nhanh := 5.5) -> void:
	q.mang_di(cho_, 0.0, 0.0, false)
	q._nhin(1.0 if int(t * nhanh + 0.7 * j) % 2 == 0 else -1.0)


# ---------------------------------------------------------------- vẽ

func _lop_ke() -> Sprite3D:
	var s := _lop_moi(n_lop)
	n_lop += 1
	s.visible = true
	return s


func _chat(s: Sprite3D, tx: Texture2D, mo: float) -> ShaderMaterial:
	var vl: ShaderMaterial = s.material_override
	if s.texture != tx:
		s.texture = tx
		vl.set_shader_parameter("anh", tx)
	var sh: Shader = SHADER_MO if mo < 0.94 else DUNG_HINH.SHADER
	if vl.shader != sh:
		vl.shader = sh
	vl.set_shader_parameter("tan", 1.0 - mo if mo < 0.94 else 0.0)
	return vl


func _so(loat: String) -> int:
	return BG.DAY[loat][1]


## Một hình hiệu ứng: tâm p (điểm duyệt), đứng trên đất ở dk (INF: nổi trước mọi thứ), phóng zx, zy, xoay g độ (theo chiều kim đồng hồ), bep: bóp dẹt theo chiều đứng sau khi xoay.
## lat_x >= 0: chỉ lấy một lát rộng 16 điểm ảnh.
func _v(loat: String, k: int, p: Vector2, dk: float, zx: float, zy := -1.0, g := 0.0, mo := 1.0, lat := false, bep := 1.0, trang := 0.0, lat_x := -1) -> Sprite3D:
	if mo <= 0.02 or zx <= 0.01:
		return null
	if zy < 0.0:
		zy = zx
	var o: int = (int(BG.DAY[loat][0]) + clampi(k, 0, _so(loat) - 1)) * 9
	var a: Array = BG.ANH
	var guong := mat == "trai" and ben < 0.0
	var s := _lop_ke()
	var vl := _chat(s, tam[a[o]], mo)
	s.region_rect = Rect2(a[o + 1], a[o + 2], a[o + 3], a[o + 4]) if lat_x < 0 else Rect2(a[o + 1] + lat_x, a[o + 2], 16, a[o + 4])
	s.flip_h = lat != guong
	s.offset = Vector2(a[o + 5] * (-1.0 if s.flip_h else 1.0), -a[o + 6])
	vl.set_shader_parameter("phat", 1.0)
	vl.set_shader_parameter("bong", 0.0)
	vl.set_shader_parameter("trang", trang)
	if dk == INF:
		dk = maxf(p.y + a[o + 8] * zy, cd.y) + 14.0
	var r := deg_to_rad(-g if guong else g)
	s.global_transform = Transform3D(Basis(Vector3(cos(r) * 0.88 * zx, -sin(r) * 1.05 * zx * bep, 0), Vector3(sin(r) * 0.88 * zy, cos(r) * 1.05 * zy * bep, 0), Vector3.BACK),
		_the_gioi(p.x, dk, (dk - p.y) / MY, false))
	return s


## Hình dựng từ đất lên: đáy ảnh ở dưới chỗ p bấy nhiêu điểm duyệt.
func _dung_dat(loat: String, k: int, p: Vector2, day_: float, dk: float, zx: float, zy: float, mo := 1.0, lat_x := -1) -> void:
	var o: int = (int(BG.DAY[loat][0]) + clampi(k, 0, _so(loat) - 1)) * 9
	_v(loat, k, Vector2(p.x, p.y - BG.ANH[o + 8] * zy + day_), dk, zx, zy, 0.0, mo, false, 1.0, 0.0, lat_x)


func _tieu(k: int, p: Vector2, dk: float, mo := 1.0) -> Sprite3D:
	return _v("tieu", k % 16, p, dk, ZT, ZT, 0.0, mo)


## Phi tiêu cầm trong tay: đi theo người từng khung vẽ cho khỏi rung.
func _tieu_tay(p: Vector2, dk: float, k := 0) -> void:
	var s := _tieu(k, p, dk)
	if s and _trong_chieu():
		theo.append([s, s.global_position - dich_den])


func _duoi_tieu(p: Vector2, h: Vector2, dk: float) -> void:      # vệt lửa ngắn sau tiêu đang bay
	var k := int(t * 20.0) % 8
	var o: int = (int(BG.DAY["duoi"][0]) + k) * 9
	_v("duoi", k, p - h.normalized() * 50.0, dk, 50.0 / BG.ANH[o + 7], 1.0, rad_to_deg(h.angle()), 0.95)


## Một hình người lấy từ tấm khung của chiêu này: hướng khung hg, chân ở v, độ cao c (m).
func _hinh_nguoi(hg: String, k: int, v: Vector2, c: float, lat := false, mo := 1.0, trang := 0.0, bong_ := 0.0) -> Sprite3D:
	if mo <= 0.02:
		return null
	var kh: Dictionary = KHUNG[so]
	var s := _lop_ke()
	var vl := _chat(s, sheet, mo)
	var w := sheet.get_width() / 10
	s.region_rect = Rect2(k % 10 * w, (HG3.find(hg) * int(kh.mot) + k / 10) * int(kh.cao), w, kh.cao)
	var guong := mat == "trai" and ben < 0.0
	s.flip_h = (lat == guong) if hg == "trai" else (lat != guong)      # hình ngang trong tấm quay mặt sang trái
	s.offset = Vector2.ZERO
	vl.set_shader_parameter("khoi", sheet_khoi)
	vl.set_shader_parameter("lat", -1.0 if s.flip_h else 1.0)
	vl.set_shader_parameter("phat", 0.0 if mo >= 0.94 else 0.8)
	vl.set_shader_parameter("trang", trang)
	vl.set_shader_parameter("bong", bong_)
	vl.set_shader_parameter("bong_mau", BONG)
	s.global_transform = Transform3D(Basis.from_scale(Vector3(0.88 * CO, 1.05 * CO, 1.0)), _w(v, c + (0.0975 + (kh.chan - kh.cao * 0.5) * NY) * CO))
	return s


func _rung(v: float, tu: float, dai: float, r: float) -> void:
	if v >= tu and v < tu + dai:
		tran.rung(r * 0.05)


func _bong_do(delta: float, c := 0.36) -> void:
	t_bong -= delta
	if t_bong <= 0.0 and _trong_chieu():
		t_bong = 0.04
		nguoi._de_bong(0.2, c, BONG, 1.3 if mat == "len" else 1.0)


func _ve_cot() -> void:      # các cột lửa bùng dưới chân quái
	for e: Array in cot:
		var v: float = t - e[0]
		if v >= 0.0 and v < 0.75:
			_dung_dat("bung", int(v * 15.0), e[1], 6.0, e[1].y + 1.0, e[2], e[2] * minf(1.0, 0.25 + v / 0.08), 1.0 - _em((v - 0.55) / 0.18))


func _bung_cot(v: Vector2, z: float) -> void:
	cot.append([t, v, z])
	_den(_w(v, 0.9) + Vector3(0, 0, 0.3), 3.0 + 2.0 * z, 5.0, 0.4)
	tran.rung(0.3 if z >= 0.9 else 0.15)


# ---------------------------------------------------------------- mỗi nhịp

func _chay(delta: float) -> void:
	n_lop = 0
	theo.clear()
	if not _trong_chieu() and t < tha:
		_thu_het()
		visible = false
		queue_free()
		return
	match so:
		0: _lien_tram(delta)
		1: _yen_an(delta)
		2: _tam_ba(delta)
		3: _phan_than(delta)
		4: _khau_ky(delta)
	_ve_cot()
	for i in range(n_lop, lop.size()):
		lop[i].visible = false
	_giu_quai()
	_ve_no()
	t_cu = t
	khung_cu = khung
	if _trong_chieu() and t < ket - 0.4:
		_nhin(nhin_truoc() * [0.5, 0.5, 1.4, 1.0, 1.3][so])
	elif _mot_lan("thoi_nhin"):
		_nhin(Vector3.ZERO)


## Đi giữa hai chỗ trong khoảng giờ t0..t1.
func _qua_doan(a: Vector2, b_: Vector2, t0: float, t1: float, cham_dan: bool) -> Vector2:
	var u := clampf((t - t0) / (t1 - t0), 0.0, 1.0)
	return a.lerp(b_, 1.0 - (1.0 - u) * (1.0 - u) if cham_dan else u)


## Chỗ đứng để đánh con i: cách nó truoc m, chỉ tiến không lùi, mỗi quãng không quá xa_max m.
func _cho_danh(i: int, tu: Vector2, truoc: float, ngang: float, xa_max: float) -> Vector2:
	var e := _toi_ngang(_cho_con(i))
	var a := _toi_ngang(tu)
	return _c(clampf(e.x - truoc * GIAN[mat], a.x + 0.05, a.x + xa_max), a.y + clampf(e.y + ngang - a.y, -3.0, 3.0))


func _trung_hinh(co: bool, khung_: float, r: float) -> void:
	if co:
		_dung_hinh(khung_)
	tran.rung(r)


# ---------------------------------------------------------------- 1. Ảnh Bộ Liên Trảm

const RUT_1 := {"trai": 2, "xuong": 2, "len": 5}      # khung đầu tiên tiêu đã rời hông


func _lien_tram(delta: float) -> void:
	var m: Dictionary = BG.T1[mat]
	cao = 0.0
	var v := cd
	if t < m.d0:
		v = Vector2.ZERO
	elif t < m.d1:
		luu.c1 = _cho_danh(0, Vector2.ZERO, 0.95, -0.3 if mat == "trai" else -0.55, 5.5)
		v = _qua_doan(Vector2.ZERO, luu.c1, m.d0, m.d1, true)
	elif t < m.j0:
		v = luu.c1
	elif t < m.j1:
		luu.c2 = _cho_danh(1, luu.c1, 0.95, 0.35 if mat == "trai" else 0.55, 4.0)
		v = _qua_doan(luu.c1, luu.c2, m.j0, m.j1, false)
		cao = 0.55 * 4.0 * (t - m.j0) / (m.j1 - m.j0) * (1.0 - (t - m.j0) / (m.j1 - m.j0))
	elif t < m.c0:
		v = luu.c2
	elif t < m.c1:
		luu.c3 = _cho_danh(2, luu.c2, 1.4 if mot_dich else 1.9, 0.0, 2.8)
		v = _qua_doan(luu.c2, luu.c3, m.c0, m.c1, false)
		cao = 1.15 * 4.0 * (t - m.c0) / (m.c1 - m.c0) * (1.0 - (t - m.c0) / (m.c1 - m.c0))
	else:
		v = luu.c3
	_di_toi(v, delta)
	if van.length() > 5.0:
		_bong_do(delta)
	for e: Array in [["d1", "g1"], ["j1", "g2"], ["c1", "g3"]]:
		if t >= m[e[0]] + 0.02 and _mot_lan(e[1]):
			goc_di.append(_pd(_cho_nguoi() if _trong_chieu() else goc2))
	# ba nhát: cắt, đá, tiêu ghim
	if t >= m.S and _mot_lan("cat"):
		luu.p0 = _cho_con(0)
		var co := false
		for q: Node3D in _ds_quanh(luu.p0, 1.2):
			co = not _chem(q, 0.8, nhin_truoc() * 0.3, 0.06).is_empty() or co
		_trung_hinh(co, 0.03, 0.2)
	if t >= m.K and _mot_lan("da"):
		luu.p1 = _cho_con(1)
		var co := false
		for q: Node3D in _ds_quanh(luu.p1, 1.1):
			var e := _chem(q, 0.8, nhin_truoc() * (2.2 if mot_dich else 0.7) + (Vector3(0, 0, 0.2) if mat == "trai" else Vector3(0.3, 0, 0)), 0.05)
			if not e.is_empty():
				e.nghieng = 26.0 * (ben if mat == "trai" else 1.0)
				co = true
		_trung_hinh(co, 0.05, 0.3)
	var tay_: Array = BG.TAY1[mat]
	var k := mini(int(t / BUOC), tay_.size() / 2 - 1) * 2
	var ht := _tay(mat, tay_[k], tay_[k + 1], cd, cao)
	if t < m["T"] and khung_cu >= RUT_1[mat]:      # trước đó tiêu còn treo bên hông trong khung vẽ
		_tieu_tay(ht, cd.y + 3.0)
		luu.tay = ht
	elif t >= m["T"] and t < m.P:
		var den := _cho_con(2) + Vector2(0, -0.9 * MY)
		var u: float = (t - m["T"]) / (m.P - m["T"])
		var p: Vector2 = luu.tay.lerp(den, u)
		_duoi_tieu(p, den - luu.tay, INF)
		_tieu(int(t * 55.0), p, INF)
	if t >= m.P and _mot_lan("ghim"):
		luu.p2 = _cho_con(2)
		var co := false
		if is_instance_valid(muc[2]):
			co = not _chem(muc[2], 0.7, Vector3.ZERO, 99.0).is_empty()
		_trung_hinh(co, 0.03, 0.2)
	for e: Array in [["S", "p0", "cat", 0.62, 0.8], ["S", "p0", "va", 0.5, 0.8], ["K", "p1", "va", 0.5, 1.0], ["P", "p2", "va", 0.5, 0.9]]:
		var w: float = t - m[e[0]] + (0.02 if e[2] == "cat" else 0.0)
		if luu.has(e[1]) and w >= 0.0 and w < 0.22:
			_v(e[2], int(w * 40.0), luu[e[1]] + Vector2(0, -e[4] * MY), luu[e[1]].y + 4.0, e[3], -1.0, -90.0 * hy if e[2] == "cat" and mat != "trai" else 0.0)
	# rãnh lửa chạy theo đúng đường vừa đi, tới chỗ tiêu ghim
	if t >= m.F and _mot_lan("lua"):
		_xep_duong(m.F)
	if luu.has("dl"):
		var rg: int = BG.ANH[int(BG.DAY["ranh"][0]) * 9 + 3]
		for j in luu.dl.size():
			var w: float = t - luu.dl[j][1]
			if w < 0.0 or w > 0.95:
				continue
			var p: Vector2 = luu.dl[j][0]
			if luu.dl[j][2]:      # quãng chạy dọc màn hình: lát lửa chồng lên nhau thành cột vuông, nên dựng từng ngọn so le
				if j % 2 == 0:
					_dung_dat("bung", 4 + int(w * 9.0), p + Vector2([-9.0, 7.0, -3.0, 11.0, 2.0][j / 2 % 5], 0), 3.0, p.y, 0.34, 0.3 * minf(1.0, 0.3 + w / 0.07), 1.0 - _em((w - 0.7) / 0.2))
				continue
			_dung_dat("ranh", mini(6, 1 + int(w * 12.0)), p, 2.0, p.y - 0.5, 1.0, 1.6, minf(1.0, w / 0.04) * (1.0 - _em((w - 0.55) / 0.25)), posmod(roundi(p.x / 2.0), maxi(1, rg - 16)))
			if j % 4 == 1:
				_dung_dat("bung", 4 + int(w * 9.0), p, 3.0, p.y, 0.28, 0.28 * minf(1.0, 0.3 + w / 0.07), 1.0 - _em((w - 0.7) / 0.2))
		for e: Dictionary in luu.chay:
			if t < e.t or e.has("xong"):
				continue
			e.xong = true
			var p2: Vector2 = _pd(e.q.position) if is_instance_valid(e.q) else e.p
			_bung_cot(p2, (0.7 if mat == "len" else 1.0) if e.lon else 0.62)
			if e.lon:
				luu.tb = t
				luu.cam = p2 + Vector2(0, -0.9 * MY)
			if is_instance_valid(e.q):
				var d_ := _chem(e.q, 1.5 if e.lon else 1.2, Vector3.ZERO, 0.04, 0.0, true)
				_guc(d_, t + 0.02, 0.0, 1.1)
				if e.lon:
					_dung_hinh(0.05)
	# tiêu cắm rung trên con xa, rồi bật lên theo cột lửa, rơi về tay
	if t >= m.P and not luu.has("tb"):
		var p := _cho_con(2)
		_tieu(3, p + Vector2(-11 + 2 * (int(t * 40.0) % 2), -0.9 * MY), p.y + 3.0)
	elif luu.has("tb") and t < m.B:
		var u: float = (t - luu.tb) / maxf(0.05, m.B - luu.tb)
		var den := _tay(mat, BG.BAT1[mat][0], BG.BAT1[mat][1], cd, 0.0)
		_tieu(int(t * 50.0), luu.cam.lerp(den, u) + Vector2(0, -150.0 * 4.0 * u * (1.0 - u)), INF)
	if t > m.B + 0.05:
		_thu_het()


func _xep_duong(tu: float) -> void:
	var p: Array = goc_di.duplicate()
	var cuoi := _cho_con(2)
	p.append(cuoi - _c(0.15, 0.0))
	var dl: Array = []
	var dai := 0.0
	for i in p.size() - 1:
		var l := _met(p[i], p[i + 1])
		var n := maxi(1, int(l / 0.17))
		var doc_: bool = absf(p[i + 1].x - p[i].x) < 1.4 * absf(p[i + 1].y - p[i].y)
		for k in range(0 if i == 0 else 1, n + 1):
			dl.append([p[i].lerp(p[i + 1], float(k) / n), dai + l * k / n, doc_])
		dai += l
	for e: Array in dl:
		e[1] = tu + CHAY_LUA * e[1] / maxf(dai, 0.1)
	luu.dl = dl
	luu.chay = []
	for q: Node3D in _quai():
		var gan := 9.0
		var g := 0.0
		for e: Array in dl:
			var c_ := _met(e[0], _pd(q.position))
			if c_ < gan:
				gan = c_
				g = e[1]
		if q != muc[2] and (gan < 1.15 or not _muc(q).is_empty()):
			luu.chay.append({"q": q, "p": _pd(q.position), "t": g + 0.03, "lon": false})
	luu.chay.append({"q": muc[2], "p": cuoi, "t": tu + CHAY_LUA + 0.03, "lon": true})


# ---------------------------------------------------------------- 2. Yên Ẩn

const NGUOC := {"trai": "trai", "xuong": "len", "len": "xuong"}


## Lịch: từng quãng [giờ đầu, giờ cuối, loại, hướng khung, [khung], chỗ thứ mấy (-1: chỗ cũ), giờ mỗi khung].
func _xep_lich() -> void:
	var g := [0.0]
	var them := func(loai: String, hg: String, ks: Array, j: int, dt: float) -> void:
		lich.append([g[0], g[0] + dt * ks.size(), loai, hg, ks, j, dt])
		g[0] += dt * ks.size()
	var lay := func(hg: String, d_: String, tu := 0, den := 99) -> Array:
		var x: Array = BG.DOAN["2"][hg][d_]
		return range(int(x[0]) + tu, int(x[0]) + mini(int(x[1]), den))
	var m := {"dam": [], "hien": [], "tan": [], "phia": []}
	them.call("nguoi", mat, lay.call(mat, "a"), -1, 0.045)
	m.bom = lich[-1][0] + 0.135
	them.call("mo", mat, [lay.call(mat, "a")[-1]], -1, 0.1)
	them.call("an", mat, [0], -1, 0.26)
	for j in 3:
		var phia := 1.0
		if muc[0] != null and ((mot_dich and j == 1) or (muc[2] == muc[0] and not mot_dich and j == 2)):
			phia = -1.0      # đâm lại con cũ thì đổi phía
		m.phia.append(phia)
		var hg: String = NGUOC[mat] if phia > 0.0 else mat
		var ks: Array = lay.call(hg, "b")
		m.hien.append(g[0])
		them.call("dam", hg, ks, j, 0.045)
		m.dam.append(lich[-1][0] + 0.045 * (ks.size() - 2))
		them.call("giu", hg, [ks[-1]], j, 0.07)
		if j < 2:
			m.tan.append(g[0])
			them.call("an", mat, [0], -1, 0.12)
	var hc: String = NGUOC[mat] if m.phia[2] > 0.0 else mat
	them.call("lon", hc, lay.call(hc, "c", 0, 5), 2, 0.045)
	m.tan.append(g[0])
	them.call("an", mat, [0], -1, 0.16)
	m.ve = g[0]
	them.call("nguoi", mat, lay.call(mat, "d"), -1, 0.05)
	them.call("nguoi", mat, lay.call(mat, "e", 0, 2), -1, 0.05)
	m.bung = g[0]
	them.call("nguoi", mat, lay.call(mat, "e", 2), -1, 0.05)
	them.call("nguoi", mat, [lay.call(mat, "e")[-1]], -1, 0.42)
	them.call("nguoi", mat, lay.call(mat, "f"), -1, 0.06)
	m.het = g[0] + 0.25
	moc2 = m


## Chỗ anh hiện ra để đâm con thứ j: sau lưng nó.
func _sau_lung(j: int) -> Vector2:
	return cho_muc[j] + _c(1.15 * GIAN[mat] * moc2.phia[j], 0.12 * (j - 1) if mat == "trai" else 0.45)


func _yen_an(delta: float) -> void:
	var m := moc2
	_di_toi(Vector2.ZERO, delta)
	mien = t >= m.bom and t < m.ve + 0.1
	var st: Array = lich[-1]
	for e: Array in lich:
		if t >= e[0] and t < e[1]:
			st = e
			break
	var i := clampi(int((t - st[0]) / st[6]), 0, st[4].size() - 1)
	var kh: int = st[4][i]
	if t >= lich[-1][1]:
		kh = int(BG.DOAN["2"][mat]["f"][0]) + int(BG.DOAN["2"][mat]["f"][1])      # về thế gốc, tiêu lại nằm bên hông
	an = st[2] in ["mo", "an", "dam", "giu", "lon"]
	if not an:
		khung = kh
	elif st[2] == "mo":
		_hinh_nguoi(mat, kh, cd, 0.0, false, 1.0 - (t - st[0]) / 0.1)
	elif st[2] != "an":
		var j: int = st[5]
		var p := _sau_lung(j)
		var c := 0.0
		if st[2] == "lon":
			var u: float = (t - st[0]) / (st[1] - st[0])
			p += _c(0.9 * m.phia[2] * u, 0.0)
			c = 0.9 * u
		var lat: bool = mat == "trai" and m.phia[j] > 0.0
		_hinh_nguoi(st[3], kh, p, c, lat)
		if st[2] != "lon":
			var b_: Array = BG.TAY2[st[3]]
			var kb: int = (i if st[2] == "dam" else b_.size() / 2 - 1) * 2
			_tieu(0, _tay(st[3], b_[kb], b_[kb + 1], p, 0.0, lat), p.y + 3.0)
	# khói bom, khói mỗi lần hiện và tan
	if t >= m.bom and _mot_lan("bom"):
		tran.rung(0.2)
		for q: Node3D in _ds_quanh(Vector2.ZERO, 10.0):
			hoang.append([q, q.position])
	for e: Array in [[0.0, 0.35, 1.0, 0.0], [-0.45, 0.2, 0.8, 0.03], [0.45, 0.25, 0.85, 0.05], [-0.2, 0.8, 0.75, 0.07], [0.25, 0.75, 0.7, 0.09]]:
		var v: float = t - m.bom - e[3]
		if v >= 0.0 and v < 0.5:
			_v("phut", int(v * 18.0), Vector2(e[0] * MX, -e[1] * MY), cd.y + 2.0 + e[3], e[2] * minf(1.0, 0.4 + v / 0.06), -1.0, 0.0, 1.0 - _em((v - 0.32) / 0.18))
	var kho: Array = [[m.ve - 0.03, Vector2.ZERO]]
	for j in 3:
		kho.append([m.hien[j] - 0.03, _sau_lung(j)])
		kho.append([m.tan[j], _sau_lung(j) + (_c(0.9 * m.phia[2], 0.0) if j == 2 else Vector2.ZERO)])
	for e: Array in kho:
		var v: float = t - e[0]
		if v >= 0.0 and v < 0.3:
			_v("phut", int(v * 30.0), e[1] + Vector2(0, -0.75 * MY), e[1].y + 4.0, 0.62, -1.0, 0.0, 1.0 - _em((v - 0.18) / 0.12))
	# quái mất dấu thì ngó quanh; bị đâm thì mỗi con một kiểu
	for j in hoang.size():
		var q = hoang[j][0]
		if t < m.bung and is_instance_valid(q) and q.con_song() and _muc(q).is_empty():
			_ngo(j, q, hoang[j][1])
	for j in 3:
		if t < m.dam[j]:
			if t < m.hien[j]:
				_cho_con(j)
			continue
		var q = muc[j]
		if _mot_lan("dam%d" % j):
			if is_instance_valid(q):
				var e := _chem(q, 0.9 if _muc(q).is_empty() else 0.6, nhin_truoc() * -0.12 * m.phia[j], [0.35, 0.05, 0.05][j])
				if not e.is_empty():
					e.nghieng = [0.0, 10.0, 16.0][j] * m.phia[j] * -(ben if mat == "trai" else 1.0)
					_dung_hinh(0.03)
			tran.rung(0.15)
		var v: float = t - m.dam[j]
		if v < 0.2:
			_v("va", int(v * 40.0), cho_muc[j] + Vector2(0, -0.85 * MY), cho_muc[j].y + 5.0, 0.45)
		var tb: float = m.bung + 0.1 + 0.09 * j
		if mot_dich:
			tb = m.bung + 0.28
		var co_dau: bool = j == 0 or (not mot_dich and not (j == 2 and q != null and muc[0] == q))      # mỗi con một dấu lửa
		if not co_dau:
			continue
		if t < tb:
			_v("den", 1 + int(t * 14.0) % 3, cho_muc[j] + Vector2(0, -0.75 * MY), cho_muc[j].y + 4.0, 0.15)
			continue
		var z := 0.62 if mot_dich else 0.46      # búng tay: lửa đen đỏ bùng ở từng dấu
		var w: float = t - tb
		if w < 0.8:
			_dung_dat("den", int(w * 15.0), cho_muc[j], 8.0, cho_muc[j].y + 1.0, z * 0.8, z * minf(1.0, 0.3 + w / 0.07), 1.0 - _em((w - 0.45) / 0.2))
		if _mot_lan("bung%d" % j):
			tran.rung(0.3)
			_den(_w(cho_muc[j], 1.0) + Vector3(0, 0, 0.3), 3.5, 5.0, 0.4)
			if is_instance_valid(q):
				var e := _chem(q, 1.8, Vector3.ZERO, 0.04, 0.3 if j == 1 else 0.0, true)
				_guc(e, t + (0.32 if j == 1 else 0.03), 0.0, 1.1)
	if t >= m.bung + 0.08 and _mot_lan("giat"):      # con đứng ngoài chỉ giật mình
		for e: Array in hoang:
			if is_instance_valid(e[0]) and e[0].con_song() and _muc(e[0]).is_empty():
				e[0].tha_ra()
				e[0].dang("cung", 1, 0.45)
	if t > m.bung + 0.75:
		_thu_het()


# ---------------------------------------------------------------- 3. Tam Ba Hỏa Ấn

const CO_AN := {"trai": 0.8, "xuong": 0.58, "len": 0.58}
const XA_AN := {"trai": Vector2(3.9, 8.2), "xuong": Vector2(9.4, 14.8), "len": Vector2(7.8, 11.1)}      # ấn thành và ấn vỡ cách chỗ đáp bao xa (m)
const NHAT_3 := {"trai": [Vector2(0.75, 1.75), Vector2(0.85, 0.75), Vector2(0.5, 1.3)], "doc": [Vector2(0.9, 1.7), Vector2(1.1, 0.7), Vector2(0.2, 1.3)]}
const CAM_3 := {"trai": 2, "xuong": 2, "len": 5}
const SAU_3 := {"trai": [18], "xuong": [16, 23], "len": [9, 10, 11, 12, 13]}


func _goc_an(g: float, m: Dictionary) -> float:      # ấn đã quay bao nhiêu độ
	if g < m.lan:
		return -150.0 * (g - m.tu) - 400.0 * maxf(0.0, g - m.cam)
	return -150.0 * (m.lan - m.tu) - 64.0 - 620.0 * (g - m.lan)


func _xa_an(m: Dictionary) -> float:      # ấn đang ở xa bao nhiêu m
	return luu.d0 + (luu.d1 - luu.d0) * pow(clampf((t - m.lan) / (m.vo - m.lan), 0.0, 1.0), 1.35)


func _tam_ba(delta: float) -> void:
	var m: Dictionary = BG.T3[mat]
	var doc_ := mat != "trai"
	cao = 0.0
	var v := Vector2.ZERO
	var dat: float = m.d + 0.048
	if t >= m.z and t < m.c1:
		luu.c1 = _cho_danh(0, Vector2.ZERO, 0.85, 0.0, 4.0)
		v = _qua_doan(Vector2.ZERO, luu.c1, m.z, m.c1, true)
	elif t >= m.c1 and t < m.b:
		v = luu.c1
	elif t >= m.b and t < m.c2:
		luu.c2 = _cho_danh(1, luu.c1, 0.95, 0.0, 2.6)
		v = _qua_doan(luu.c1, luu.c2, m.b, m.c2, true)
	elif t >= m.c2 and t < m.c:
		v = luu.c2
	elif t >= m.c and t < dat:
		luu.c3 = _cho_danh(2, luu.c2, 1.05, 0.0, 2.2)
		v = _qua_doan(luu.c2, luu.c3, m.c, dat, false)
		cao = 1.2 * 4.0 * (t - m.c) / (dat - m.c) * (1.0 - (t - m.c) / (dat - m.c))
	elif t >= dat:
		v = luu.c3
	_di_toi(v, delta)
	if van.length() > 5.0:
		_bong_do(delta)
	# ba nhát chém
	var day_: Array = [1.0, 1.0, 1.6] if mot_dich else [0.15, 0.0, 0.35]
	for k in 3:
		var tk: float = m["c%d" % (k + 1)]
		if t >= tk and _mot_lan("chem%d" % k):
			luu["h%d" % k] = [cd, cao]
			luu["v%d" % k] = _cho_con(k)
			var co := false
			for q: Node3D in _ds_quanh(luu["v%d" % k], 1.3) + (_ds_quanh(cd, 1.9) if k > 0 else []):
				if da.has([k, q]):
					continue
				da[[k, q]] = true
				var e := _chem(q, 0.7, nhin_truoc() * day_[k], [0.05, 0.05, 99.0][k])
				if e.is_empty():
					continue
				co = true
				if k == 0:
					e.nghieng = 18.0 * (ben if mat == "trai" else 1.0)
				elif k == 1 and not mot_dich:
					e.quy = 1.4
			_trung_hinh(co, 0.04, 0.2)
		if luu.has("v%d" % k) and t < tk + 0.22:
			_v("va", int((t - tk) * 40.0), luu["v%d" % k] + Vector2(0, -0.9 * MY), luu["v%d" % k].y + 4.0, 0.55)
	# chỗ ấn thành, ấn vỡ
	if t >= dat and _mot_lan("an"):
		var dap := _toi_ngang(luu.c3)
		luu.d1 = minf(dap.x + XA_AN[mat].y, maxf(_trong_truoc(24.0) - 0.3, dap.x + 1.5))
		luu.d0 = minf(dap.x + XA_AN[mat].x, maxf(luu.d1 - 3.0, dap.x + 1.0))
		luu.ln = dap.y
		luu.x0 = dap.x      # từ chỗ anh đáp trở đi ai cũng dính, kể cả con lao vào sát người
	var ez: float = CO_AN[mat]
	var r_: float = 256.0 * ez
	var nang := Vector2(0, -r_ + 26.0 * ez)      # tâm ấn cao hơn mặt đất
	var g_an := _goc_an(t, m)
	for k in 3:      # ba dấu phẩy lửa: hiện theo lưỡi tiêu, treo lại, rồi đuổi nhau bay về quanh tâm ấn
		var w: float = t - m["c%d" % (k + 1)]
		if not luu.has("h%d" % k) or t > m.thanh + 0.1:
			continue
		var n0: Vector2 = NHAT_3["doc" if doc_ else "trai"][k]
		var p: Vector2 = luu["h%d" % k][0] + _c(n0.x, [0.75, -0.75, 0.3][k] if doc_ else 0.0) + Vector2(0, -(luu["h%d" % k][1] + n0.y) * MY)
		var u := clampf((t - m.tu - 0.02 * k) / (m.thanh - m.tu - 0.04), 0.0, 1.0) if luu.has("d0") else 0.0
		u = u * u * (3.0 - 2.0 * u)
		var z := 0.66 if doc_ else 0.8
		if u > 0.0:
			var gq := deg_to_rad(g_an - 120.0 * k + 90.0)
			p = p.lerp(_c(luu.d0, luu.ln) + nang + Vector2(cos(gq), -sin(gq)) * r_ * 0.5, u) + Vector2(0, -90.0 * sin(PI * u))
			z = lerpf(z, ez * 1.15, u)
		_v("phay_ra" if w < 0.09 else "phay", int((w + 0.03) / 0.02) if w < 0.09 else int(t * 18.0 + 3 * k) % 6, p, cd.y - 0.4, z, -1.0,
			-([0.0, 60.0, 15.0][k] + (g_an - 120.0 * k) * u - 40.0 * maxf(0.0, w)), 1.0 - _em((t - m.thanh) / 0.1), k == 0 and u <= 0.0)
	if not luu.has("d0"):
		_tieu_3(m, Vector2.ZERO)
		return
	var d_an := _xa_an(m)
	var dat_an := _c(d_an, luu.ln)
	var tam_an := dat_an + nang
	if t >= m.lan and not doc_:      # rãnh lửa sau ấn
		var rg: int = BG.ANH[int(BG.DAY["ranh"][0]) * 9 + 3]
		var dd: float = luu.d0 - 2.0
		while dd < d_an:
			var w: float = t - m.lan - (m.vo - m.lan) * pow(maxf(0.0, (dd - luu.d0) / (luu.d1 - luu.d0)), 1.0 / 1.35)
			if w >= 0.0 and w <= 0.45:
				_dung_dat("ranh", mini(6, 1 + int(w * 12.0)), _c(dd, luu.ln), 2.0, dat_an.y - 0.5, 1.2, 2.2, minf(1.0, w / 0.04) * (1.0 - _em((w - 0.22) / 0.2)), posmod(roundi(dd * MX / 2.4), maxi(1, rg - 16)))
			dd += 0.2
	if t >= m.thanh - 0.08 and t < m.vo:
		var zc: float = 1.0 + 0.1 * sin(clampf((t - m.cam) / 0.16, 0.0, 1.0) * PI)
		_v("an", int(t * 20.0) % 6, tam_an, dat_an.y + 0.2, ez * zc, -1.0, -g_an, _em((t - m.thanh + 0.08) / 0.1), false, 1.0, 0.45 if t >= m.cam and t < m.cam + 0.06 else 0.0)
	elif t >= m.vo:
		var w: float = t - m.vo
		var k := 1 + int(w * 26.0)
		if k < _so("an_vo"):
			_v("an_vo", k, tam_an, dat_an.y + 0.2, ez * (1.0 + 0.25 * _em(w / 0.4)), -1.0, -(_goc_an(m.vo, m) - 200.0 * w), 1.0 - _em((k - _so("an_vo") + 5) / 4.0))
	_tieu_3(m, tam_an)
	_rung(t, m.cam, 0.1, 5.0)
	_rung(t, m.lan, m.vo - m.lan, 3.0)
	_rung(t, m.vo, 0.1, 7.0)
	# ấn lăn: con đã trúng nhát chém thì bùng lửa trước, ấn tới con nào thì nghiền con đó
	if t >= m.lan:
		if _mot_lan("den_an"):
			_den(_w(dat_an, 2.0) + Vector3(0, 0, 0.4), 6.0, 9.0, 0.8)
		var j := 0
		for e: Dictionary in bay.duplicate():
			if not is_instance_valid(e.q) or not e.q.con_song() or da.has(["an", e.q]):
				continue
			if t >= m.lan + 0.02 + 0.05 * j:
				da[["an", e.q]] = true
				_bung_cot(_pd(e.q.position), (1.15 if mot_dich else 0.8) * (0.7 if doc_ else 1.0))
				var d_ := _chem(e.q, 1.7 if mot_dich else 1.2, nhin_truoc() * (1.0 if mot_dich else 0.0), 0.04, 0.0, true)
				_guc(d_, t + 0.02, 0.0, 1.1)
			j += 1
		for q: Node3D in _quai():
			var x := _toi_ngang(_pd(q.position))
			if da.has(["an", q]) or t > m.vo + 0.1 or absf(x.y - luu.ln) > 2.2 or x.x > d_an + 1.6 or x.x < luu.x0 - 0.6:
				continue
			da[["an", q]] = true
			_bung_cot(_pd(q.position), 1.15 * (0.7 if doc_ else 1.0))
			var d_ := _chem(q, 2.0, nhin_truoc() * 0.5, 0.05, 0.0, true)
			if not d_.is_empty():
				_guc(d_, t + (0.3 if int(d_.so) % 2 == 0 else 0.03), 0.0, 1.1)
	elif t >= m.cam:      # ấn bừng sáng: ai đứng trước mặt thì gồng người
		for q: Node3D in _ds_quanh(dat_an, 5.0):
			if _muc(q).is_empty():
				q.dang("cung", t * 14.0, 0.1, false, false, 0.05 * sin(t * 55.0 + q.position.x))
	if t > m.vo + 0.35:
		_thu_het()


func _tieu_3(m: Dictionary, tam_an: Vector2) -> void:
	var xo := int(t * 55.0)
	if t < m.nem:
		if khung_cu >= CAM_3[mat]:
			var a: Array = BG.TAY3[mat]
			var k := mini(khung, a.size() / 2 - 1) * 2
			luu.tay = _tay(mat, a[k], a[k + 1], cd, cao)
			_tieu_tay(luu.tay, cd.y + (-2.0 if khung in SAU_3[mat] else 2.0))
	elif t < m.cam:
		var u: float = (t - m.nem) / (m.cam - m.nem)
		var p: Vector2 = luu.tay.lerp(tam_an, u)
		_duoi_tieu(p, tam_an - luu.tay, INF)
		_tieu(xo, p, INF)
	elif t < m.vo:
		_tieu(xo, tam_an, _c(_xa_an(m), luu.ln).y + 1.5)
	elif t < m.bat:
		var u: float = (t - m.vo) / (m.bat - m.vo)
		_tieu(xo, tam_an.lerp(_tay(mat, BG.BAT3[mat][0], BG.BAT3[mat][1], cd, 0.0), u) + Vector2(0, -(130.0 if mat == "trai" else 40.0) * 4.0 * u * (1.0 - u)), INF)


# ---------------------------------------------------------------- 4. Phân Thân

const TAN_4 := [2.16, 2.27, 2.38]      # giờ từng phân thân tan
const RA_4 := 2.42
const KHOI_4 := [[-52.0, 6.0, 0.62, 0.0], [50.0, 8.0, 0.62, 0.03], [0.0, -26.0, 0.7, 0.02], [4.0, 18.0, 0.5, 0.05]]


## Một người trong thế trận lúc giây g: {hg, lat, k, p (so với tâm trận), c (m), tay (điểm duyệt so với tâm trận)}.
func _ai(i: int, g: float) -> Dictionary:
	var a: Array = BG.TRAN4[mat]
	var f := clampf(g / BUOC, 0.0, a.size() / 32 - 1.001)
	var o := int(f) * 32 + i * 8
	var o2 := o + 32
	var u := f - int(f)
	var hg: String = HG3[a[o]]
	var lat: bool = a[o + 1] == 1
	var p := Vector2(lerpf(a[o + 3], a[o2 + 3], u), lerpf(a[o + 4], a[o2 + 4], u))
	var c := lerpf(a[o + 5], a[o2 + 5], u) / MY
	return {"hg": hg, "lat": lat, "k": int(a[o + 2]), "p": p, "c": c, "tay": _tay(hg, a[o + 6], a[o + 7], p, c, lat)}


func _phan_than(delta: float) -> void:
	var m: Dictionary = BG.T4
	var goc0 := Vector2(BG.XA4[mat][0], BG.XA4[mat][1])
	var ct: Vector2 = goc0 + (tam_tran - goc0) * _em((t - m.no) / (m.d - m.no))      # tâm trận
	var that := _ai(0, t)
	mien = t >= m.no and t < m.gap
	an = t >= m.b and t < m.g
	if not an:
		khung = that.k
	_di_toi(ct + that.p, delta)
	var con: Array = [_trong_chieu()]
	for i in 3:
		con.append(t >= m.no and t < TAN_4[i] + 0.14)
	for i in 4:
		if not con[i] or (i == 0 and not an):
			continue
		var e: Dictionary = that if i == 0 else _ai(i, t)
		var w: float = t - TAN_4[i - 1] if i > 0 else -1.0
		var mo: float = 1.0 if i == 0 else minf(1.0, (t - m.no) / 0.06) * (1.0 - _em(w / 0.14) if w > 0.0 else 1.0)
		var tr: float = 0.0 if i == 0 else 0.55 * (1.0 - _em((t - m.no) / 0.14)) + (0.6 * _em(w / 0.1) if w > 0.0 else 0.0)
		var s := _hinh_nguoi(e.hg, e.k, ct + e.p, e.c, e.lat, mo, tr)
		if i == 0 and s and _trong_chieu():
			theo.append([s, s.global_position - dich_den])
		if t > m.b + 0.1 and t < m.nem:
			for q in [2, 1]:      # tàn ảnh bóng đỏ
				var x := _ai(i, t - 0.04 * q)
				if (x.p - e.p).length() + absf(x.c - e.c) * MY > 10.0:
					_hinh_nguoi(x.hg, x.k, ct + x.p + Vector2(0, -1.5), x.c, x.lat, 0.42 - 0.13 * q, 0.0, 1.0)
	# tiêu: tung lên đầu treo xoay, tách bốn, vào tay, chạy theo tay, ném vào giữa, bay tiếp sang tay người đối diện
	var xo := int(t * 55.0)
	var dung_ := _ai(0, 0.0)
	var tren: Vector2 = dung_.p + Vector2(0, -205.0)
	if t >= m.a + 0.017 and t < m.no:
		var u := minf(1.0, (t - m.a) / 0.24)
		u = 1.0 - (1.0 - u) * (1.0 - u)
		_tieu(xo, ct + Vector2(dung_.p.x + {"trai": 16.0, "xuong": -30.0, "len": 34.0}[mat] * (1.0 - u), dung_.p.y - 60.0 + (tren.y - dung_.p.y + 60.0) * u), INF)
	for i in 4:
		if not con[i]:
			continue
		if t >= m.no and t < m.no + 0.16:
			var u: float = (t - m.no) / 0.16
			var q: Vector2 = _ai(i, m.no + 0.16).tay
			_tieu(xo, ct + Vector2(lerpf(tren.x, q.x, u), lerpf(tren.y, q.y, pow(u, 1.5)) - 30.0 * sin(PI * u)), INF)
		elif (t >= m.no + 0.16 and t < m.nem) or (t >= m.bat and t < m.g):
			var e := _ai(i, t)
			var mo: float = 1.0 if i == 0 or t < TAN_4[i - 1] else 1.0 - (t - TAN_4[i - 1]) / 0.14
			var s := _tieu(0, ct + e.tay, ct.y + e.p.y + 0.8, mo)
			if i == 0 and s and _trong_chieu():
				theo.append([s, s.global_position - dich_den])
		elif t >= m.nem and t < m.bat:
			var di: bool = t < m.gap
			var u: float = (t - m.nem) / (m.gap - m.nem) if di else (t - m.gap) / (m.bat - m.gap)
			var a: Vector2 = _ai(i, m.nem).tay if di else Vector2(0, -44)
			var b_: Vector2 = Vector2(0, -44) if di else _ai(int(BG.AI4[mat][i]), m.bat).tay
			var p := a.lerp(b_, u) + Vector2(0, 0.0 if di else -46.0 * 4.0 * u * (1.0 - u))
			var zv := 0.5 * (minf(1.0, u / 0.35) if di else 1.0 - _em((u - 0.1) / 0.7))
			var h := (b_ - a).normalized()
			if zv > 0.08:
				_v("vet", int(t * 40.0 + 3 * i) % 9, ct + p - h * 200.0 * zv, ct.y + 60.0, zv, -1.0, rad_to_deg(h.angle()))
			_tieu(xo, ct + p, ct.y + 64.0)
	# khói và chớp lúc tách, phân thân tan thành lửa cuộn
	var v: float = t - m.no + 0.02
	for e: Array in KHOI_4:
		if v >= e[3] and v < 0.4:
			_v("phut", int((v - e[3]) * 24.0), dung_.p + ct + Vector2(e[0], e[1] - 112.0 * e[2] * 0.55), dung_.p.y + ct.y - 40.0, e[2], -1.0, 0.0, 0.95 * (1.0 - _em((v - 0.2) / 0.2)))
	if t >= m.no and t < m.no + 0.08:
		_v("sao", 0, ct + tren, INF, 0.34)
	for i in 3:
		var w: float = t - TAN_4[i] + 0.02
		if w >= 0.0 and w < 0.42:
			var p: Vector2 = ct + _ai(i + 1, t).p
			_dung_dat("cuon", mini(8, int(w * 21.0)), p + Vector2(0, -60.0 * maxf(0.0, w - 0.12)), 8.0, p.y + 1.0, 1.0, minf(1.0, 0.4 + w / 0.1), 1.0 - _em((w - 0.16) / 0.24))
	# nút lửa bốn luồng
	v = t - m.gap
	if v >= 0.0 and t < RA_4 + 0.32:
		var z := 0.86 * (0.35 + 0.65 * _em(v / 0.1)) * (1.0 + 0.1 * sin(PI * minf(1.0, v / 0.22)))
		if t < RA_4:
			_v("giao", int(v * 19.0), ct + Vector2(0, -36), ct.y - 1.5, z, -1.0, 45.0 + 34.0 * v, 1.0, false, 0.74)
		else:
			_v("giao_ra", int((t - RA_4) * 13.0), ct + Vector2(0, -36), ct.y - 1.5, z, -1.0, 45.0 + 34.0 * v, 1.0 - _em((t - RA_4 - 0.12) / 0.2), false, 0.74)
	if v >= 0.0 and v < 0.09:
		_v("sao", 0, ct + Vector2(0, -44), ct.y + 62.0, 0.62 + 4.0 * v, -1.0, 220.0 * v, 1.0, false, 0.74)
	_rung(v, 0.0, 0.16, 6.0)
	# quái: ngó quanh tìm người thật; bốn tiêu gặp nhau thì cả bầy trong nút lửa cháy, mỗi con gục một lúc
	if t >= m.no and t < m.gap + 0.02:
		if _mot_lan("hoang"):
			for q: Node3D in _ds_quanh(tam_tran, 7.0):
				hoang.append([q, q.position])
		for j in hoang.size():
			if is_instance_valid(hoang[j][0]) and hoang[j][0].con_song():
				_ngo(j, hoang[j][0], hoang[j][1], 7.0)
	if t >= m.gap + 0.02 and _mot_lan("no"):
		_den(_w(ct, 1.4) + Vector3(0, 0, 0.5), 8.0, 11.0, 0.9)
		for q: Node3D in _quai():
			var co_ := Vector2(4.7 * MX, 5.4 * MZ)
			if ((_pd(q.position) - ct) / co_).length() > 1.0 and ((_pd(_ao(q)) - ct) / co_).length() > 1.0:
				continue
			var e := _chem(q, 1.6, Vector3.ZERO, 99.0 if bay.size() % 2 == 1 else 0.05)
			if not e.is_empty():
				e.gu = m.gap + 0.02 + [0.62, 0.4, 0.78, 0.5, 0.3][int(e.so) % 5]
		_dung_hinh(0.07)
	for e: Dictionary in bay:
		if e.xong or e.guc >= 0.0:
			continue
		if t >= e.gu:
			_danh(e.q, 1.5, true)
			_guc(e, t, 0.0, 1.2)
		elif t >= e.t + 0.2 and t_cu < e.t + 0.2:
			_danh(e.q, 0.3)
	if t > m.gap + 0.95:
		_thu_het()


# ---------------------------------------------------------------- 5. Khẩu Ký Triệu Hồi

const PHONG_5 := {"xuong": [Vector2(-250, 60), Vector2(270, -90)], "len": [Vector2(230, -240), Vector2(-210, -330)]}


## Tiêu (a) và cầu lửa (b) lúc phóng: chéo qua nhau rồi chém vào nhau ở cho_va.
func _phong_5(g: float, a: Vector2, b_: Vector2, cho_va: Vector2) -> Array:
	var u := pow(clampf((g - BG.T5.d) / (BG.T5.va - BG.T5.d), 0.0, 1.0), 1.15)
	if mat == "trai":
		var tb := (a + b_) / 2.0
		var k := cos(1.5 * PI * u) * (1.0 - 0.45 * u)
		return [tb.lerp(cho_va, u) + (a - b_) / 2.0 * k, tb.lerp(cho_va, u) - (a - b_) / 2.0 * k]
	var r := []
	for i in 2:
		var p: Vector2 = [a, b_][i]
		r.append((1.0 - u) * (1.0 - u) * p + 2.0 * u * (1.0 - u) * PHONG_5[mat][i] + u * u * cho_va)
	return r


func _khau_ky(delta: float) -> void:
	var m: Dictionary = BG.T5
	var g := t * NHANH5      # giờ trên bảng
	var i50 := int(g / BUOC)
	_di_toi(Vector2.ZERO, delta)
	khung = int(BG.KHUNG5[mat][mini(i50, BG.KHUNG5[mat].size() - 1)])
	var l2: Vector2 = KHUNG[4].lech[mat] * 2.0      # cả khối cáo dời theo chỗ đứng thật của anh
	var ho: Array = BG.HO5[mat]
	var tam_ho := Vector2(ho[0], ho[1]) + l2
	var zh: float = ho[2]
	var sau_ho := -1.0 if mat == "len" else -75.0
	# cáo lửa trồi lên: cả bầy khựng lại run sợ, không dám tới gần
	if g >= m.ho + 0.2 and _mot_lan("so"):
		tam_tran = _giua_bay(tam_tran, {"trai": Vector2(5.5, 11.0), "xuong": Vector2(6.5, 9.2), "len": Vector2(7.5, 12.5)}[mat], 2.6)
		var x := _toi_ngang(tam_tran)
		tam_tran = _c(minf(x.x, maxf(_trong_truoc(14.0), minf(x.x, 3.0))), x.y)
		for q: Node3D in _ds_quanh(Vector2.ZERO, 14.0):
			hoang.append([q, q.position])
	var sk := _toi_ngang(tam_tran).x / _toi_ngang(Vector2(BG.XA5[mat][0], BG.XA5[mat][1])).x
	var cho_va := Vector2(BG.VA5[mat][0] * sk, BG.VA5[mat][1] + tam_tran.y * 0.5) if mat == "trai" else Vector2(tam_tran.x * 0.4, BG.VA5[mat][1] * sk)
	var ic := int(BG.CAO5[mat][mini(i50, BG.CAO5[mat].size() - 1)])
	if ic >= 0:
		_v("cao_" + mat, ic, tam_ho, sau_ho, zh, -1.0, 0.0, 1.0 - _em((g - m.ht - 0.46) / 0.16))
	if g >= m.ho and _mot_lan("den_ho"):
		_den(_w(Vector2(tam_ho.x, sau_ho), 2.0), 5.0, 10.0, 1.6)
	# tiêu: tung lên, rơi xuống lòng bàn tay, xoay tít, theo bàn tay lúc xoay người
	var long := _tay(mat, BG.LONG5[mat][0], BG.LONG5[mat][1], Vector2.ZERO, 0.0)
	var tren := Vector2(long.x, -300.0 if mat == "len" else -330.0)
	if g >= m.a + 0.021 and g < m.roi:
		var p := tren
		if g < m.b + 0.1:
			var u: float = 1.0 - pow(1.0 - (g - m.a) / (m.b + 0.1 - m.a), 2.0)
			p = Vector2({"trai": 16.0, "xuong": -30.0, "len": 34.0}[mat] * (1.0 - u) + long.x * u, -56.0 + (tren.y + 56.0) * u)
		elif g < m.roi - 0.16:
			p.y += 6.0 * sin(g * 9.0)
		else:
			var u: float = (g - m.roi + 0.16) / 0.16
			p = Vector2(long.x, tren.y + (long.y - tren.y) * u * u)
		_tieu(int(g * 50.0), p, INF)
	elif g >= m.roi and g < m.d:
		var a: Array = BG.TAY5[mat]
		var k := clampi(int((g - m.w) / BUOC), 0, a.size() / 2 - 1) * 2
		var p := long if g < m.w else _tay(mat, a[k], a[k + 1], Vector2.ZERO, 0.0)
		p.y += 10.0 * maxf(0.0, 1.0 - (g - m.roi) / 0.1)
		if g < m.w:
			var u: float = (g - m.roi) / (m.w - m.roi)
			_v("tu", 0, p, 1.0, 0.34 + 0.3 * _em(u), -1.0, g * 700.0, minf(0.9, u * 3.0))
		_tieu(int(g * 50.0), p, 3.0)
	# cầu lửa tụ trong mồm cáo
	var lao := _em((g - m.d + 0.04) / 0.04)
	var mom := tam_ho + Vector2(2.0 * zh * ho[3] + 2.0 * ho[5] + ho[7] * lao, 2.0 * zh * ho[4] + 2.0 * ho[6] + ho[8] * lao)
	if g >= m.tu and g < m.d:
		var u: float = (g - m.tu) / (m.d - m.tu)
		var zc := 0.14 + 0.32 * pow(u, 0.8) + 0.03 * sin(g * 40.0)
		for j in 2:      # tia lửa từ ngoài cuốn vào cầu
			var w := fposmod(g * 2.6 + j * 0.5, 1.0)
			_v("tu", 0, mom, sau_ho + (0.7 if mat != "len" else -1.5), (zc + 0.5) * (1.0 - w) + 0.15, -1.0, g * 500.0 + 120.0 * j, 0.75 * sin(PI * w))
		_v("cau", int(g * 24.0) % 8, mom, sau_ho + (1.4 if mat != "len" else -1.0), zc)
	# phóng: hai bên chéo nhau rồi chém vào nhau
	var truoc := maxf(0.0, tam_tran.y) + 60.0
	var tay_ := _tay(mat, BG.THA5[mat][0], BG.THA5[mat][1], Vector2.ZERO, 0.0)
	if g >= m.d and g < m.va:
		var p := _phong_5(g, tay_, mom, cho_va)
		var p2 := _phong_5(g + 0.015, tay_, mom, cho_va)
		for i: int in [1, 0]:
			var h: Vector2 = (p2[i] - p[i]).normalized()
			var zv: float = [0.56, 0.8][i] * minf(1.0, (g - m.d) / 0.2 + 0.15)
			_v("vet", int(g * 40.0 + 3 * (1 - i)) % 9, p[i] - h * 200.0 * zv, truoc + (1.0 - i), zv, -1.0, rad_to_deg(h.angle()))
		_v("cau", int(g * 24.0) % 8, p[1], truoc + 2.0, 0.46 + 0.2 * minf(1.0, (g - m.d) / 0.2))
		_tieu(int(g * 55.0), p[0], truoc + 3.0)
		var w: float = g - m.d - (m.va - m.d) * pow(1.0 / 3.0, 1.0 / 1.15)
		if mat == "trai" and w >= 0.0 and w < 0.1:
			_v("chem", int(w * 40.0), (p[0] + p[1]) / 2.0, truoc + 4.0, 0.42, -1.0, 20.0)
	# hợp nhất, bay, nghiền
	var v: float = g - m.va
	var dich_ := tam_tran + Vector2(0, -56)
	if v >= 0.0 and g < m.no:
		var p := cho_va
		if g >= m.den:
			p = dich_ + Vector2(3.0 * sin(g * 90.0), 2.0 * cos(g * 70.0))
			tran.rung(0.15)
		elif g >= m.bay:
			var u: float = (g - m.bay) / (m.den - m.bay)
			p = cho_va.lerp(dich_, u * u * (3.0 - 2.0 * u))
		var z: float = 0.3 + 0.36 * _em(v / 0.16) + (0.1 * _em((g - m.den) / (m.no - m.den)) if g >= m.den else 0.0)
		_v("hop", 0, p, truoc, z, -1.0, g * 900.0, 1.0, false, 0.86 if g >= m.den - 0.02 else 1.0)
		_tieu(int(g * 60.0), p, truoc + 2.0)
	if v >= 0.0 and v < 0.15:
		_v("chem", int(v * 27.0), cho_va, truoc + 4.0, (0.62 + 0.5 * _em(v / 0.1)) if mat == "trai" else (0.46 + 0.3 * _em(v / 0.1)), -1.0, 0.0 if mat == "trai" else 45.0, 1.0 - _em((v - 0.09) / 0.06))
		tran.rung(0.3)
	v = g - m.no
	if v >= 0.0 and v < 0.52:
		if v < 0.1:
			_v("no", mini(2, int(v * 30.0)), dich_ + Vector2(0, 6), truoc, 0.8 + 3.5 * v, -1.0, 0.0, 1.0, false, 0.8)
		else:
			_v("no", 3 + mini(4, int((v - 0.1) * 13.0)), dich_ + Vector2(0, 6), truoc, 1.15 + 0.25 * (v - 0.1), -1.0, 0.0, 1.0 - _em((v - 0.28) / 0.22), false, 0.8)
	_rung(v, 0.0, 0.1, 10.0)
	_rung(v, 0.1, 0.14, 5.0)
	if g >= m.no and g < m.tay:      # tiêu bật về tay
		var u: float = maxf(0.0, (g - m.no - 0.08) / (m.tay - m.no - 0.08))
		u = u * (2.0 - u)
		var ve := _tay(mat, BG.BAT5[mat][0], BG.BAT5[mat][1], Vector2.ZERO, 0.0)
		_tieu(int(g * 50.0), dich_.lerp(ve, u) + Vector2({"trai": 0.0, "xuong": -66.0, "len": 66.0}[mat], -120.0 if mat == "trai" else 0.0) * 4.0 * u * (1.0 - u), INF)
	_quai_5(m, g)


func _quai_5(m: Dictionary, g: float) -> void:
	if g >= m.ho + 0.2 and g < m.no:
		for j in hoang.size():
			var q = hoang[j][0]
			if is_instance_valid(q) and q.con_song() and _muc(q).is_empty():
				q.mang_di(hoang[j][1], 0.0)
				q.dang("cung", t * 9.0 + j, 0.12, false, false, 0.05 * sin(t * 50.0 + j))
	if g >= m.d and _mot_lan("gam"):      # cáo gầm: con nào đứng sát thì bị thổi lùi về chỗ cầu lửa sẽ giáng
		var x0 := _toi_ngang(tam_tran)
		for j in hoang.size():
			var q = hoang[j][0]
			if not is_instance_valid(q) or not q.con_song():
				continue
			var x := _toi_ngang(_pd(q.position))
			if x.x > -2.0 and x.x < x0.x - 1.6 and absf(x.y) < 4.5:
				var d_ := _chem(q, 0.2, _w(_c(x0.x - 1.4 + 0.25 * (j % 5), x.y * 0.6 + x0.y * 0.4)) - q.position, 99.0)
				if not d_.is_empty():
					d_.nghieng = 14.0 * (ben if mat == "trai" else 1.0)
		tran.rung(0.4)
	for k in 3:      # quả cầu lửa phi tiêu nghiền tại chỗ
		if g >= m.den - 0.04 + 0.14 * k and _mot_lan("nghien%d" % k):
			for q: Node3D in _ds_quanh(tam_tran, 3.6):
				if k == 0:
					_chem(q, 0.35, Vector3.ZERO, 99.0 if bay.size() % 2 == 1 else 0.05)
				else:
					_danh(q, 0.25)
	if g >= m.no + 0.03 and _mot_lan("no"):
		_den(_w(tam_tran, 1.6) + Vector3(0, 0, 0.6), 10.0, 14.0, 0.9)
		for q: Node3D in _ds_quanh(tam_tran, 4.7):
			var e := _chem(q, 3.3, _huong_tu(tam_tran, q) * 1.06, 0.06, 0.0, true)
			if not e.is_empty():
				_guc(e, t + 0.02 + 0.025 * (int(e.so) % 5), 0.0, 1.4)
		for e: Array in hoang:
			if is_instance_valid(e[0]) and _muc(e[0]).is_empty():
				e[0].tha_ra()
		_dung_hinh(0.08)
	if g > m.no + 0.5:
		_thu_het()


func _exit_tree() -> void:
	super._exit_tree()
	for e: Array in hoang:
		if is_instance_valid(e[0]):
			e[0].tha_ra()
