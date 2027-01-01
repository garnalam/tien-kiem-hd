extends "res://chien_dau/chieu_quat_chung.gd"
## Một lần ra chiêu 1-5 của Thủy quạt nam (Tạ Lãng), phái cận chiến. Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_quat_nam.py, tools/ghep_quat_nam.py).
## Quái thật bị chiêu mang đi (quai.gd mang_di) theo đúng đường cóc đi trong ảnh động; chiêu chạy tới thì tự dời theo chỗ địch đứng, gặp tường thì đi ngắn lại.
## 1 Quạt Lăn Vai: mép quạt lướt qua con nào con đó trúng. 2 Quạt Của Bà Lão: kéo bầy từ xa về rồi thổi bay. 3 Say Sóng: lao tới vả, hích, đá, xoay; đang say thì không ai đánh trúng.
## 4 Cầu Gió: cú đầu đánh bật bầy ra xa, anh chạy theo đập tiếp. 5 Trận Trên Boong: thuyền nước chở cả anh lẫn bầy, cú cuối quét hết khỏi boong.

const KHUNG := preload("res://chien_dau/thuy_quat_nam_kn.gd").CHIEU
const HU := [preload("res://chien_dau/quat_nam_hu1.gd"), preload("res://chien_dau/quat_nam_hu2.gd"), preload("res://chien_dau/quat_nam_hu3.gd"),
	preload("res://chien_dau/quat_nam_hu4.gd"), preload("res://chien_dau/quat_nam_hu5.gd")]
# khung đòn chính: 1 gập quạt, 2 phẩy thứ ba, 3 xoay vả, 4 đập nổ cầu, 5 quạt nước quét boong
const CHAM := [{"trai": 42, "xuong": 42, "len": 42}, {"trai": 27, "xuong": 28, "len": 27}, {"trai": 30, "xuong": 30, "len": 30},
	{"trai": 33, "xuong": 33, "len": 33}, {"trai": 48, "xuong": 48, "len": 48}]
const NGHI := [0.4, 0.5, 0.45, 0.5, 0.75]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp (chiêu 5: đợi đáp xuống đất)
const ANH_NUOC := Color(0.6, 0.85, 1.0)
const TRUNG := "kn_qn_trung"
const TAM := ["kn_qn1_0", "kn_qn2_0", "kn_qn3_0", "kn_qn4_0", "kn_qn5_0", "kn_qn_trung"]      # giữ sẵn trong bộ nhớ

# chiêu 2: chỗ bầy chụm giữa trời (m tới, m cao, m ngang)
const GIUA_NGANG := [[2.0, 0.95, 0.0], [3.15, 1.1, 0.0], [2.2, 2.1, 0.0], [3.3, 2.25, 0.0]]
const GIUA_DOC := [[3.9, 0.8, -0.75], [4.4, 0.9, 0.72], [4.0, 1.9, -0.66], [4.5, 2.0, 0.82]]
# chiêu 3: sau cú hích bầy dồn trước mặt anh bao xa, lệch ngang bao nhiêu
const DON_XA := [1.8, 2.0, 2.45, 2.7]
const DON_NGANG := [-0.3, 0.42, -0.35, 0.35]
const SAT_NGUOI := [0.8, 1.05, 1.5, 1.8]
# chiêu 4: bầy giãn ra sau cú đập đầu
const GIAN := [0.0, 0.7, 1.5, 2.1]
const GIAN_NGANG := [-0.4, 0.48, -0.45, 0.4]
const NGANG_BOONG := [-0.34, 0.42, -0.4, 0.34]
const VANG_BOONG := [0.7, 1.1, 1.3, 1.45]

var keo := 0.0              # dời thêm bao nhiêu m cho đúng chỗ địch (3: chỗ dừng chân; 4: chỗ bầy lúc cú đầu)
var keo_anh := 0.0          # chiêu 4: anh chạy tới thêm / bớt bao nhiêu m
var keo_bay := 0.0          # chiêu 4: bầy sau cú đầu
var trong := 99.0           # phía trước trống bao nhiêu m
var bay: Array = []         # bầy đang bị mang: {q, d, l, pha}
var chop_ds: Array = []     # chớp trúng đòn: {t, q, p, hang, co}
var mep_cu := [0.0, 0.0]


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_qn"
	trong_mo = true
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 5.0]
	mau_sang = ANH_NUOC
	tam_hu = {TRUNG: Vector2(8, 3)}


func _vao(cach: float) -> void:
	super._vao(cach)
	if so == 4:      # thuyền chỉ chạy thẳng bốn hướng
		ke = 0.0
		huong = Vector3(signf(huong.x), 0, 0) if mat == "trai" else Vector3(0, 0, signf(huong.z))
	if so == 0:
		for i in 2:
			mep_cu[i] = hu.MEP[mat][i][1][0]
	if so >= 2:
		trong = _trong_truoc(13.0)
		_nham(1.0)


# ---------------------------------------------------------------- chỗ đứng

## Dời thêm bao nhiêu m ở giây tt.
func _doi_di(tt: float) -> float:
	var het := _di_goc(99.0)
	match so:
		2:
			var d1: float = hu.XA[mat][0]
			var bu := clampf(-keo * 0.5, 0.0, 2.0)      # địch đứng gần, chạy lấy đà ngắn: bù lại bằng hích và đá cuốn bầy đi xa hơn
			return keo * minf(1.0, _di_goc(tt) / d1) + bu * clampf((_di_goc(tt) - d1) / (het - d1), 0.0, 1.0) - maxf(0.0, het + keo + bu - trong) * _di_goc(tt) / het
		3:
			var x: Array = hu.XA[mat]
			return keo_anh * clampf((_di_goc(tt) - x[0]) / (x[1] - x[0]), 0.0, 1.0)
		4:
			var m: Array = hu.MOC[mat]
			return -maxf(0.0, het - trong) * smoothstep(m[0] + 0.3, m[6], tt)
	return 0.0


func _anh(tt: float) -> float:
	return _di_goc(tt) + _doi_di(tt)


func _doi_nguoi() -> Vector2:
	return _truc(_doi_di(t))


## Nhắm: địch đang ở đâu thì dời chiêu theo. muot: 1 = nhận ngay.
func _nham(muot: float) -> void:
	var co_dich: bool = is_instance_valid(dich) and dich.con_song()
	var x: Array = hu.XA[mat]
	if so == 2:
		if co_dich:
			keo = lerpf(keo, clampf(_do(dich).x - x[1] - x[0], -x[0] - x[1], 9.0 - x[0] - x[1]), muot)
	elif so == 3:
		var d_: float = x[3]
		if co_dich:
			d_ = clampf(_do(dich).x, 0.3, 9.0)
		keo = lerpf(keo, d_ - x[3], muot)
		var du := {"trai": 0.0, "xuong": 1.3, "len": 1.4}[mat] as float if co_dich else 0.0      # nhìn dọc: ảnh động để bầy xa cho khỏi che, trong game đứng sát hơn
		keo_anh = clampf(keo + du, x[0] - x[1], maxf(1.5, keo))
		keo_bay = keo_anh - du
		var thua := maxf(0.0, _di_goc(99.0) + keo_anh - trong)
		keo_anh = maxf(keo_anh - thua, x[0] - x[1])
		keo_bay -= thua


## Hình bay giữa anh và bầy (chiêu 4) thì dời dần từ chỗ anh sang chỗ bầy.
func _doi_cho(dk: int, cx: float, cy: float) -> Vector2:
	if so != 3:
		return _doi_nguoi() if so == 2 or so == 4 else Vector2.ZERO
	var m: Array = hu.MOC[mat]
	var x: Array = hu.XA[mat]
	if t < m[0]:
		return Vector2.ZERO
	var hk := p_nguoi[mini(int(t / NHIP), so_nhip - 1) * 3 + 2]
	var soi_cu: bool = t < m[1] + 0.3 and mat != "trai" and absi(dk - hk) <= 4 and absi(dk - hk) != 3 or t < m[1] + 0.3 and mat == "trai" and dk - hk == 11      # sợi gió còn lại của cú đầu
	var a := 0      # đang bay từ tay ở cú nào
	var dich_goc: float = x[4]
	var da_ := 0.0
	var db := keo
	if t >= m[1] and not soi_cu:
		a = 1
		da_ = keo_anh
		if t >= m[2]:
			dich_goc = x[5]
			db = keo_bay
		if t >= m[3]:
			a = 2
		if t >= m[4]:
			dich_goc = x[6]
	var h_ := signf(huong.z) if mat != "trai" else 1.0
	var tu: float = x[a] * MX + x[7 + a * 2] if mat == "trai" else h_ * x[a] * MZ + x[8 + a * 2]
	var den: float = dich_goc * MX if mat == "trai" else h_ * dich_goc * MZ - 0.5 * MY
	var f := clampf(((cx if mat == "trai" else cy) - tu) / (den - tu), 0.0, 1.0)
	var doi := lerpf(da_, db, f)
	var r := _truc(doi)
	if mat != "trai" and dk < 9000:      # đánh chéo: hình bay tới đâu lệch theo tới đó
		r.x = ke * MX * (lerpf(x[a] + da_, dich_goc + db, f) - (dk / MZ * h_ + doi))
	return r


# ---------------------------------------------------------------- từng chiêu

func _chay(delta: float) -> void:
	if so == 2 and t < hu.MOC[mat][0] - 0.12 or so == 3 and t < hu.MOC[mat][0] - 0.03:
		_nham(1.0 - exp(-10.0 * delta))
	super._chay(delta)
	var m: Array = hu.MOC[mat]
	match so:
		0: _lan_vai(m)
		1: _ba_lao(m)
		2: _say_song(m)
		3: _cau_gio(m)
		4: _boong(m)
	_ve_chop()
	if so > 0:
		var xa_ := [0.0, 3.0, 1.2, 2.4, 2.2][so] as float
		if so == 4 and mat != "trai":
			xa_ = 0.8 if mat == "xuong" else 3.0
		_nhin(huong * xa_ if t < tc + nghi[so] else Vector3.ZERO)


## Đánh một con, chớp ngay chỗ trúng. hang: 0 chớp, 1 nét sóng cứa, 2 gợn nước.
func _danh(q, nhan: float, nang := false, hang := 0, co_ := 0.45, luc := Vector3.ZERO, hat := 0.0) -> bool:
	if not is_instance_valid(q) or not q.con_song():
		return false
	if not _trung(q, nhan, luc if luc != Vector3.ZERO else huong * 1.0, nang, hat):
		return false
	chop_ds.append({"t": t, "p": q.position + Vector3(0, q.cao + q.so.cao * 0.4, 0.4), "hang": hang, "co": co_})
	return true


func _ve_chop() -> void:
	for i in chop_ds.size():
		var e: Dictionary = chop_ds[i]
		var k := int((t - e.t) * 26.0)
		if k < [5, 8, 6][e.hang]:
			var s := _lop("trung%d" % i, TRUNG, e.hang * 8 + k, e.p, Vector2.RIGHT, e.co)
			s.global_transform.basis.y *= e.co
		else:
			_tat("trung%d" % i)


## Bắt những con đứng trước mặt từ tu tới den m, lệch ngang dưới rong m; gần trước xa sau.
func _bat(tu: float, den: float, rong: float, pha := 1) -> Array:
	var moi: Array = []
	for q: Node3D in _quai():
		var p := _do(q)
		if p.x < tu and p.x > minf(-0.6, tu - 1.0) and absf(p.y) < 0.9:      # áp sát người: vẫn hất đi được
			p.x = tu + 0.01
		if p.x < tu or p.x > den or absf(p.y) > rong or bay.any(func(e: Dictionary) -> bool: return e.q == q):
			continue
		moi.append({"q": q, "d": p.x, "l": p.y, "pha": pha, "xong": false})
	moi.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return a.d < b.d)
	bay.append_array(moi)
	return moi


func _danh_bay(nhan: float, nang := false, co_ := 0.45, toi_da := 99) -> void:
	var n := 0
	for e: Dictionary in bay:
		if n < toi_da and _danh(e.q, nhan, nang, 0, co_):
			n += 1
	if n > 0:
		_dung_hinh(0.07 if nang else 0.025)


func _mang(e: Dictionary, p: Vector3, cao_: float, goc_: float, dau_ := true) -> void:
	if is_instance_valid(e.q):
		e.q.mang_di(p, cao_, goc_ * ben, dau_)


func _tha(e: Dictionary) -> void:
	if not e.xong and is_instance_valid(e.q):
		e.q.tha_ra()
	e.xong = true


## 1. Mép quạt lướt tới góc nào thì con đứng góc đó trúng; gập quạt thì cả vòng ngã ra.
func _lan_vai(m: Array) -> void:
	for i in 2:
		var b: Array = hu.MEP[mat][i]
		if t < b[0][0] or da.has("mep%d" % i):
			continue
		var j := 0
		while j < b[0].size() - 2 and t >= b[0][j + 1]:
			j += 1
		var g := lerpf(b[1][j], b[1][j + 1], clampf((t - b[0][j]) / (b[0][j + 1] - b[0][j]), 0.0, 1.0))
		for q: Node3D in _quai():
			var w := q.position - goc
			w.y = 0.0
			if w.length() > [2.4, 2.8][i] or da.has([i, q]):
				continue
			var gq := rad_to_deg(atan2(w.z, w.x * ben))
			if floorf((g - gq) / 360.0) != floorf((mep_cu[i] - gq) / 360.0):
				da[[i, q]] = true
				_danh(q, [0.4, 0.7][i], false, 1, 0.55, w.normalized() * 0.4)
				tran.rung(0.12)
		mep_cu[i] = g
		if t >= b[0][-1]:
			da["mep%d" % i] = true
	if t >= m[2] and _mot_lan("gap"):
		var co_trung := false
		for q: Node3D in _quai():
			var w := q.position - goc
			w.y = 0.0
			if w.length() < 3.1 and _danh(q, 1.3, true, 2, 0.9, (w.normalized() if w.length() > 0.2 else huong) * 9.0, 2.8):
				co_trung = true
		if co_trung:
			_dung_hinh(0.08)


## 2. Phẩy một kéo về nửa đường, phẩy hai chụm giữa trời trước mặt, phẩy ba thổi bay tít.
func _ba_lao(m: Array) -> void:
	var ngang := mat == "trai"
	var kd := 1.0 if ngang else 1.25
	if t >= m[0] and _mot_lan("keo1"):
		_bat(0.2, 10.5, 2.8)
		_danh_bay(0.3, false, 0.35)
	if t >= m[1] and _mot_lan("keo2"):
		_danh_bay(0.4, false, 0.35)
	if t >= m[2] and _mot_lan("thoi"):
		_danh_bay(1.8, true, 0.6)
		for q: Node3D in _quai():      # con mới chen vào, không bị kéo: gió vẫn thổi trúng
			var p := _do(q)
			if p.x > 0.0 and p.x < 6.0 and absf(p.y) < 1.8 and not bay.any(func(e: Dictionary) -> bool: return e.q == q):
				_danh(q, 1.4, true, 0, 0.5, huong * 14.0, 3.0)
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong:
			continue
		var g: Array = (GIUA_NGANG if ngang else GIUA_DOC)[j % 4]
		var them := floorf(j / 4.0)
		var gd: float = g[0] + 0.35 * them
		var gc: float = g[1] + 0.45 * them
		var gl: float = g[2] + (0.25 if j % 2 else -0.25) * them
		var tre := 0.05 * (j % 4)
		var q1 := _em((t - m[0] - tre) / 0.62)
		var q2 := _em((t - m[1] - tre * 0.6) / 0.55)
		var d0: float = e.d / kd
		var md := d0 * 0.5 + gd * 0.5
		var d_ := d0 + (md - d0) * q1 + (gd - md) * q2
		var c := gc * 0.42 * q1 + gc * 0.58 * q2
		var le := j % 2
		var go := (12.0 - 34.0 * le) * q1 + (16.0 + 18.0 * le) * q2
		var l0: float = e.l / kd
		var l := l0 + (gl - l0) * q2
		if t > m[0] + 0.3:
			c += 0.07 * sin(t * 7.0 + j * 1.9)
			go += 5.0 * sin(t * 5.0 + j)
		var v: float = t - m[2] - 0.02 * (j % 4)
		if v > 0.0:
			var u := minf(1.0, v / 0.75)
			d_ += (7.6 + 0.5 * (j % 4)) * (1.0 - pow(1.0 - u, 1.8)) * (1.0 if ngang else 0.85)
			c = gc * (1.0 - u * u) + (0.7 if mat == "xuong" else 1.3) * sin(PI * u) * (1.0 + 0.2 * le)
			go -= 540.0 * u
			l = gl + (l0 * (1.0 if ngang else 1.6) - gl) * u
			if u >= 1.0:
				c = 0.35 * sin(PI * minf(1.0, (v - 0.75) / 0.2))
				go = 0.0
		_mang(e, _o(d_ * kd, l * kd), c, go if ngang or l < 0.0 else -go)
		if v > 0.95:
			_tha(e)


## 3. Lao loạng choạng tới vả quạt, hích hông cuốn cả bầy đi, đá hất lên, xoay vả một vòng.
func _say_song(m: Array) -> void:
	mien = t < m[3] + 0.3      # đang say: lảo đảo né hết
	var ngang := mat == "trai"
	var them := {"trai": 0.12, "xuong": 0.9, "len": 0.7}[mat] as float
	if t >= m[0] and _mot_lan("va"):
		_bat(_anh(m[0]) - 0.4, _anh(m[0]) + 3.2 + them, 1.7)
		_danh_bay(0.5, false, 0.42, 2)
	if t >= m[1] and _mot_lan("hich"):
		_bat(_anh(m[1]) - 0.4, _anh(m[1]) + 3.0 + them, 1.7, 2)
		_danh_bay(0.6, false, 0.42)
	if t >= m[2] and _mot_lan("da"):
		_danh_bay(0.8, false, 0.42)
	if t >= m[3] and _mot_lan("xoay"):
		_danh_bay(1.7, true, 0.5)
		for q: Node3D in _quai():      # kể cả con đánh lén sau lưng
			var w := q.position - _o(_anh(m[3]), 0.0)
			w.y = 0.0
			if w.length() < 3.1 and not bay.any(func(e: Dictionary) -> bool: return e.q == q):
				_danh(q, 1.5, true, 0, 0.5, (w.normalized() if w.length() > 0.2 else huong) * 12.0, 3.4)
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong:
			continue
		var i := j % 4
		var d_: float = e.d
		var l: float = e.l
		var c := 0.0
		var go := 0.0
		var w1: float = t - m[0] - 0.02 * i
		var w2: float = t - m[1] - 0.03 * i
		var w3: float = t - m[2] - 0.025 * i
		var d1: float = _anh(m[1]) + them + DON_XA[i] + 0.4 * floorf(j / 4.0)
		if w1 > 0.0 and e.pha == 1 and j < 2:
			d_ += 0.6 * _em(w1 / 0.18)
			go = -14.0 * sin(PI * minf(1.0, w1 / 0.22))
		if w2 > 0.0:
			var k := _em(w2 / 0.3)
			d_ += (d1 - d_) * k
			l += (DON_NGANG[i] * (1.0 if ngang else 1.5) - l) * k
			c = 0.32 * sin(PI * minf(1.0, w2 / 0.22))
			go = -18.0 * sin(PI * minf(1.0, w2 / 0.22))
		d_ = maxf(d_, _anh(minf(t, m[2])) + them + SAT_NGUOI[i])      # anh đi tới đâu, bầy bị cuốn tới đó
		if w3 > 0.0:
			var k := 1.0 - pow(1.0 - minf(1.0, w3 / 0.34), 2.0)
			c = (1.45 + 0.3 * (j % 2)) * (0.62 if mat == "xuong" else 1.0) * k + 0.05 * sin(t * 9.0 + j)
			d_ += 0.9 * k
			go = (28.0 + 14.0 * i) * (1.0 if j % 2 else -1.0) * k
		var w4: float = t - m[3] - [0.02, 0.05, 0.03, 0.06][i]
		if w4 > 0.0:
			var u := minf(1.0, w4 / 0.62)
			var k := 1.0 - pow(1.0 - u, 1.8)
			var ra := Vector2(d_ - _anh(m[3]) - 0.1, l)
			ra = ra.normalized() if ra.length() > 0.1 else Vector2(1, 0)
			d_ += ra.x * (3.4 if ngang else 2.6) * k
			l += (ra.y * 1.2 + 0.5 * signf(l)) * k * 1.2
			c = c * (1.0 - u * u) + 0.9 * sin(PI * u)
			go += 430.0 * u * (1.0 if ra.x < 0.0 else -1.0)
			if u >= 1.0:
				c = 0.28 * sin(PI * minf(1.0, (w4 - 0.62) / 0.18))
				go = 0.0
		_mang(e, _o(d_, l), c, go)
		if w4 > 0.8:
			_tha(e)


## 4. Cầu gió: cú đầu đánh bật bầy ra xa, anh chạy theo hất cú hai, nhảy lên đập cú ba nổ tung.
func _cau_gio(m: Array) -> void:
	var ngang := mat == "trai"
	var x: Array = hu.XA[mat]
	var kd := 1.0 if ngang else 1.2
	var dau_bay: float = x[3] + 0.55 * kd + keo_bay      # con đầu đứng đâu sau cú một
	if t >= m[1] and _mot_lan("trung1"):
		_bat(x[4] + keo - 1.6, x[4] + keo + 2.8, 2.0)
		_danh_bay(0.7, false, 0.5)
	if t >= m[3] and _mot_lan("trung2"):
		_bat(x[5] + keo_bay - 2.6, x[5] + keo_bay + 2.6, 2.2, 2)
		_danh_bay(0.9, false, 0.5)
	if t >= m[5] and _mot_lan("no"):
		_bat(x[6] + keo_bay - 2.8, x[6] + keo_bay + 3.2, 2.8, 3)
		_danh_bay(2.1, true, 0.6)
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong:
			continue
		var i := j % 4
		var d_: float = e.d
		var l: float = e.l
		var c := 0.0
		var go := 0.0
		var dau_ := false
		var w1: float = t - m[1] - 0.03 * i
		var w2: float = t - m[3] - 0.02 * absi(i - 1)
		var w3: float = t - m[5] - 0.02 * i
		if e.pha == 1 and w1 > 0.0:
			var den := maxf(e.d + 0.1, dau_bay + GIAN[i] * kd + 0.4 * floorf(j / 4.0))
			var lau: float = 0.2 + 0.05 * (den - e.d)
			var u := minf(1.0, w1 / lau)
			d_ = lerpf(e.d, den, 1.0 - pow(1.0 - u, 1.7))
			l = lerpf(e.l, GIAN_NGANG[i] * (1.0 if ngang else 1.35), _em(u))
			c = (0.3 + 0.16 * (den - e.d)) * sin(PI * u)
			go = -24.0 * sin(PI * u)
			dau_ = w1 < 0.6
		if w2 > 0.0 and e.pha < 3:
			d_ += 0.35 * kd * _em(w2 / 0.2)
			c = maxf(c, 0.55 * sin(PI * minf(1.0, w2 / 0.3)))
			go = -26.0 * sin(PI * minf(1.0, w2 / 0.3))
			dau_ = true
		if w3 > 0.0:
			var ra := Vector2(d_ - x[6] - keo_bay + (-0.2 if i == 0 else 0.9), l)
			ra = ra.normalized() if ra.length() > 0.1 else Vector2(1, 0)
			var u := minf(1.0, w3 / 0.7)
			var k := 1.0 - pow(1.0 - u, 1.8)
			d_ += maxf(0.55, ra.x) * (2.6 if mat == "len" else 3.5) * kd * k
			l += ra.y * 1.6 * k
			c = {"trai": 1.9, "xuong": 0.9, "len": 1.5}[mat] * sin(PI * u) * (1.0 + 0.2 * (j % 2))
			go = -500.0 * u
			dau_ = true
			if u >= 1.0:
				c = 0.3 * sin(PI * minf(1.0, (w3 - 0.7) / 0.18))
				go = 0.0
		_mang(e, _o(d_, l), c, go, dau_)
		if w3 > 0.88:
			_tha(e)


## Boong lúc này: chỗ neo (m tới), cao (m), độ dốc.
func _boong_nay() -> Vector3:
	var f := clampf(t / NHIP, 0.0, so_nhip - 1.0)
	var k := int(f)
	var k2 := mini(k + 1, so_nhip - 1)
	var b: Array = hu.BOONG[mat]
	var o := 0 if mat == "trai" else 1
	var neo := lerpf(b[k * 4 + o], b[k2 * 4 + o], f - k)
	neo = neo / MX if mat == "trai" else neo / MZ * signf(huong.z)
	return Vector3(neo + _doi_di(t), lerpf(b[k * 4 + 2], b[k2 * 4 + 2], f - k) / MY, lerpf(b[k * 4 + 3], b[k2 * 4 + 3], f - k) * 0.001)


## Đường từng con trên boong (m tính từ chỗ neo): thuyền nghiêng thì trượt về phía anh, trúng đòn thì bật ra.
func _duong_boong(j: int, m: Array) -> float:
	var b := [[0.0, 3.2], [m[0] + 0.5, 3.2], [m[1], 3.1], [m[1] + 0.08, 3.6], [m[2], 3.55], [m[2] + 0.08, 4.0], [m[3], 3.95], [m[3] + 0.1, 4.5], [m[4], 4.4], [m[5], 6.0], [m[5] + 0.2, 6.9]]
	match j:
		1: b = [[0.0, 4.2], [m[0] + 0.5, 4.2], [m[2], 3.8], [m[2] + 0.08, 4.25], [m[3], 4.15], [m[3] + 0.1, 4.8], [m[4], 4.7], [m[5], 6.2], [m[5] + 0.2, 7.3]]
		2: b = [[0.0, 5.2], [m[0] + 0.5, 5.2], [m[3], 4.6], [m[3] + 0.1, 5.1], [m[4], 4.9], [m[5], 6.2], [m[5] + 0.22, 7.2]]
		3: b = [[0.0, 6.2], [m[0] + 0.5, 6.2], [m[4], 5.3], [m[5], 6.5], [m[5] + 0.2, 7.7]]
	var i := 0
	while i < b.size() - 2 and t >= b[i + 1][0]:
		i += 1
	return lerpf(b[i][1], b[i + 1][1], clampf((t - b[i][0]) / (b[i + 1][0] - b[i][0]), 0.0, 1.0))


## 5. Thuyền nước trồi lên chở cả anh lẫn bầy: ba nhát đâm, quét chân, đá bay, quạt nước quét sạch boong.
func _boong(m: Array) -> void:
	mien = t > m[0] and t < m[6] + 0.5
	var ngang := mat == "trai"
	var b := _boong_nay()
	var sau := 0.0 if ngang else 58.0 if mat == "xuong" else 86.0
	if t >= m[0] + 0.14 and _mot_lan("len_boong"):
		for e: Dictionary in _bat(0.3, 9.5, 3.4):
			e.d = e.d - b.x if ngang else (e.d * MZ - b.x * MZ - sau) / 18.0      # đổi sang chỗ trên boong
	for i in 3:
		if t >= m[1 + i] and _mot_lan("dam%d" % i):
			_danh_bay(0.4, false, 0.42 + 0.08 * i, i + 1)
	if t >= m[4] and _mot_lan("quet_chan"):
		_danh_bay(0.5, false, 0.55)
	if t >= m[5] and _mot_lan("da_bay"):
		_danh_bay(0.8, false, 0.7)
	if t >= m[6] and _mot_lan("quet_boong"):
		_danh_bay(2.4, true, 0.8)
	for j in bay.size():
		var e: Dictionary = bay[j]
		if e.xong:
			continue
		var i := j % 4
		var len_ := _em((t - m[0] - 0.14) / 0.45)
		var l0: float = e.l / (1.0 if ngang else 1.25)
		var d_ := lerpf(e.d, _duong_boong(i, m) + 0.35 * floorf(j / 4.0), len_)
		var l := lerpf(l0, NGANG_BOONG[i] * (1.0 if ngang else 1.35) * (1.0 + 0.5 * floorf(j / 4.0)), len_)
		var c := 0.0
		var go := 0.0
		var dau_ := false
		var w: float = t - m[0] - 0.2 - 0.03 * i
		if w > 0.0 and w < 0.34:
			c = 0.5 * sin(PI * w / 0.34)
			dau_ = true
		for k in 3:
			w = t - m[1 + k]
			if j <= k and w >= 0.0 and w < 0.2:
				dau_ = true
				go = -14.0 * sin(PI * w / 0.2)
		if t > m[4]:
			var q := minf(1.0, (t - m[4]) / (m[5] - m[4]))
			var dinh := 1.15 * sin(PI * 0.62) * (1.0 - 0.12 * i)
			c = 1.15 * sin(PI * 0.62 * q) * (1.0 - 0.12 * i)
			go = -70.0 * q
			dau_ = true
			if t > m[5]:
				q = minf(1.0, (t - m[5]) / 0.2)
				c = dinh * (1.0 - q * q)
				go = -70.0 - 290.0 * q
			if t > m[5] + 0.2:
				c = 0.22 * sin(PI * minf(1.0, (t - m[5] - 0.2) / 0.16))
				go = 0.0
		w = t - m[6] - 0.03 * i
		if w > 0.0:
			var q := minf(1.0, w / 0.72)
			var k := 1.0 - pow(1.0 - q, 1.7)
			d_ += (2.9 * VANG_BOONG[i] if ngang else 5.0 * (1.0 - 0.1 * i)) * k
			l += (0.9 if ngang else 1.25) * (1.0 if l > 0.0 else -1.0) * k * (1.0 if i < 2 else 0.45)
			c = {"trai": 2.0, "xuong": 1.2, "len": 1.7}[mat] * sin(PI * q) * (1.0 + 0.15 * (j % 2))
			go = -540.0 * q
			if q >= 1.0:
				c = 0.25 * sin(PI * minf(1.0, (w - 0.72) / 0.16))
				go = 0.0
		if ngang:
			_mang(e, _o(b.x + d_, l), maxf(0.0, b.y + d_ * MX * b.z / MY) + c, go, dau_)
		else:
			_mang(e, _o(b.x + (d_ * 18.0 + sau) / MZ, l * 1.25), b.y + c, go, dau_)
		if w > 0.88:
			_tha(e)


func _exit_tree() -> void:
	for e: Dictionary in bay:
		_tha(e)
	if so > 0 and is_instance_valid(tran):
		_nhin(Vector3.ZERO)
