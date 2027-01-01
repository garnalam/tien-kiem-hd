extends "res://chien_dau/chieu_dao_chung.gd"
## Một lần ra chiêu 1-5 của Hỏa đao nam (Chu Dã). Hình hiệu ứng, đao trong tay, ngựa lửa phát lại y như ảnh động đã duyệt (tools/gif_chieu_dao_nam.py, tools/ghep_dao_nam.py);
## chỗ đánh thì dời theo bầy quái thật, quái trúng đòn do bảng bay giữ dáng.
## 1 Xích Lửa: đao buộc xích lửa quét hai vòng rồi dộng cán dựng tường lửa. 2 Múa Hoa Đao: múa đao xuyên qua bầy, đứng phắt lại thì vết chém mới hiện.
## 3 Đốt Máu: gầm lên bốc cháy 10 giây, J = ba nhát đao nung đỏ, ra chiêu khác thì dồn cả lửa vào chiêu đó. 4 Rồng Thức Giấc: ba lần lướt, ba con rồng.
## 5 Thiết Kỵ Lửa: huýt sáo, nhảy lên ngựa lửa chém liên hồi rồi chồm giậm vó.

const KHUNG := preload("res://chien_dau/hoa_dai_dao_kn.gd").CHIEU
const HU := [preload("res://chien_dau/dao_nam_hu1.gd"), preload("res://chien_dau/dao_nam_hu2.gd"), preload("res://chien_dau/dao_nam_hu3.gd"),
	preload("res://chien_dau/dao_nam_hu4.gd"), preload("res://chien_dau/dao_nam_hu5.gd")]
const HU_CHAY := preload("res://chien_dau/dao_nam_hu3r.gd")      # đao trong tay lúc chạy bốc lửa
const HU_NUT := preload("res://chien_dau/dao_nam_hu3w.gd")       # đất nứt của nhát ba
const CHAM := [{"trai": 81, "xuong": 81, "len": 81}, {"trai": 66, "xuong": 66, "len": 66}, {"trai": 15, "xuong": 15, "len": 15},
	{"trai": 45, "xuong": 45, "len": 45}, {"trai": 31, "xuong": 31, "len": 31}]
const NGHI := [0.35, 0.45, 99.0, 0.75, 0.35]
const LUA := Color(1.0, 0.62, 0.28)
const TAM_HU := {"kn_dn_trung": Vector2(8, 1), "kn_dn_no": Vector2(8, 1), "kn_dn_nhat": Vector2(7, 1), "kn_dn_chay": Vector2(3, 1), "kn_dn_chan": Vector2(5, 2)}
const TAM := ["kn_dn1_0", "kn_dn2_0", "kn_dn3_0", "kn_dn3r_0", "kn_dn3w_0", "kn_dn4_0", "kn_dn5_0", "kn_dn5_0_khoi", "kn_dn_trung", "kn_dn_no", "kn_dn_nhat", "kn_dn_chay", "kn_dn_chan"]

# trong ảnh động duyệt: anh tiến tới bao xa thì ở giữa bầy; được co giãn tới đâu; chỗ xa nhất anh tới (gặp tường thì co lại); tới lúc nào thì thôi nhắm lại
const GIUA := [1.7, 3.1, 1.0, 5.1, 5.3]
const CO := [Vector2(0.2, 1.5), Vector2(0.3, 1.35), Vector2(1.0, 1.0), Vector2(0.55, 1.1), Vector2(0.6, 1.15)]
const XA_NHAT := [1.7, 3.1, 1.0, 7.4, 10.6]
const NHAM_TOI := [0.4, 0.25, 0.0, 0.5, 0.7]

# chiêu 3
const GIAY_CHAY := 10.0
const NHANH := 1.2                                  # bốc cháy thì ra đòn nhanh hơn ảnh động duyệt
const DON_3 := [[45, 54], [54, 59], [59, 72]]       # khung đầu, khung hết
const LUOT_3 := [0.9, 0.7, 1.1]                     # mỗi nhát lướt tới bao xa (m)
const KHUNG_CHAY := 97
const GIO_CHAY := 0.06

var pha := 0                # chiêu 3: 0 quỳ rồi bùng lửa, 1 đang cháy, 2 lửa tắt
var tt := 0.0               # giờ trên ảnh động duyệt
var che_do := "dung"        # dung, chay, don, ve
var het_3 := 0.0
var t_chay := 0.0
var don_3 := 0
var keo_3 := 1.0
var lao := 0.0
var huong_lao := Vector3.ZERO
var so_don := 0
var nut: Array = []         # đất nứt còn đang cháy
var don_lua := false        # dồn lửa vào chiêu kế


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_dn"
	trong_mo = true
	theo_sat = true
	cham = CHAM
	nghi = NGHI
	gan_sat = []
	dai_tong = [3.0, 3.0, 3.0, 3.0, 3.0]
	mau_sang = LUA
	giua_bay = GIUA
	co_duong = CO
	xa_nhat = XA_NHAT
	nham_toi = NHAM_TOI
	tam_hu = TAM_HU


func _vao(cach: float) -> void:
	super._vao(cach)
	hy = 1.0 if mat == "trai" else signf(huong.z)
	nay_ngua = so == 4
	if so == 2:
		tha_som = 1.0
		lua_lau = 1.4
	if so == 4:
		tam_khoi = load("res://chien_dau/kn_dn5_0_khoi.png")
	if so != 2:
		_nham(1.0)
	ke = 0.0


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	if so == 2:
		_dot_mau(delta)
	else:
		super._physics_process(delta)


func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	if t < NHAM_TOI[so]:
		_nham(1.0 - exp(-10.0 * delta))
	super._chay(delta)
	match so:
		0: _xich_lua(m)
		1: _mua_dao(m)
		3: _rong_thuc(m)
		4: _thiet_ky(m)
	_giu_quai()
	_ve_lua()
	_ve_no()
	t_cu = t
	_nhin(nhin_truoc() * (1.6 if so == 3 else 1.0 if so == 4 and t < m[3] else 0.4) if t < tong - 0.5 and _trong_chieu() else Vector3.ZERO)


# ---------------------------------------------------------------- 1. Xích Lửa

func _xich_lua(m: Array) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	if t >= m[0] - 0.05 and t_cu < m[2]:      # hai vòng quét: lưỡi đao tới con nào thì con đó trúng
		var g := _bang_so(m, 5, minf(t, m[2]))
		if goc_cu == INF:
			goc_cu = g
		var co_trung := false
		for q: Node3D in _quai():
			var gq := _goc_quai(q, p)
			if _cach(q, p) > 4.9 or not _qua(goc_cu, g, gq) or t - float(da.get(q, -9.0)) < 0.3:
				continue
			var tiep := _tiep(gq)
			if _chem(q, 0.6 if da.has(q) else 0.5, tiep * 0.5, 0.14, 0.34).is_empty():
				continue
			da[q] = t
			co_trung = true
			_no("kn_dn_trung", 0, 8, 26.0, _than(q) + tiep * 0.4, 0.85, _man(tiep).normalized())
			tran.rung(0.15)
		if co_trung:
			_dung_hinh(0.03)
		goc_cu = g
	if t >= m[3] and _mot_lan("dong"):      # dộng cán: tường lửa dựng lên, cả vòng khuỵu
		_den(p + Vector3(0, 1.2, 0.5), 5.0, 8.0, 0.5)
		for q: Node3D in _quai():
			var xa_ := _cach(q, p)
			if xa_ > 5.0:
				continue
			var e := _chem(q, 1.3, Vector3.ZERO, 0.14, 0.0, true)
			if not e.is_empty():
				e.lua = t
				_guc(e, t + 0.03 * xa_, 0.0, 1.2)
		_dung_hinh(0.07)
	elif t > m[3] + 0.3:
		_thu_het()


# ---------------------------------------------------------------- 2. Múa Hoa Đao

func _mua_dao(m: Array) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	if t >= m[0] and t_cu < m[1]:
		var g := _bang_so(m, 3, minf(t, m[1]))
		if goc_cu == INF:
			goc_cu = g
		for q: Node3D in _quai():
			var gq := _goc_quai(q, p)
			if _cach(q, p) > 2.6 or not _qua(goc_cu, g, gq) or t - float(da.get(q, -9.0)) < 0.28:
				continue
			var e := _chem(q, 0.3, _tiep(gq) * 0.15 + (q.position - p).normalized() * 0.1)
			if e.is_empty():
				continue
			da[q] = t
			q._nhin(1.0 if int(e.n + e.so) % 2 == 0 else -1.0)
			_no("kn_dn_trung", 0, 8, 30.0, _than(q), 0.5, _man(_tiep(gq)).normalized())
			tran.rung(0.08)
		goc_cu = g
	if t >= m[1] and _mot_lan("phat"):      # đứng phắt lại: một nhịp sau vết chém mới hiện trên từng con
		for q: Node3D in _quai():
			if _muc(q).is_empty() and _cach(q, p) < 2.9:
				_chem(q, 0.3, Vector3.ZERO)
		var j := 0
		for e: Dictionary in bay:
			if not e.xong and is_instance_valid(e.q):
				_guc(e, t + 0.16 + 0.07 * j)
				_no("kn_dn_nhat", 0, 3, 10.0, _than(e.q), 0.95, Vector2.RIGHT, j % 2 == 1, 0.14, 0.14, 0.11 + 0.07 * j)
				j += 1
	for e: Dictionary in bay:
		if e.guc >= 0.0 and t >= e.guc - 0.03 and not e.has("muon"):
			e.muon = true
			if _danh(e.q, 1.2, true):
				tran.rung(0.2)


# ---------------------------------------------------------------- 4. Rồng Thức Giấc

func _rong_thuc(m: Array) -> void:
	var p := _cho_nguoi() if _trong_chieu() else goc2
	var h := nhin_truoc()
	if t >= m[0] + 0.1 and _mot_lan("tinh"):      # rồng tỉnh: cả bầy giật mình
		for q: Node3D in _quai():
			if _cach(q, p) < 8.0:
				q.dang("cung", 0, 0.28)
	for i in 3 if t >= m[2] else 0:
		var r: Array = hu.RONG[mat][i]
		var k: int = int(t / NHIP) - int(r[0])
		var quet: bool = t >= m[2 + i * 2] and t < m[3 + i * 2] + 0.08      # chính lưỡi đao lúc đang lướt
		var co_rong: bool = k >= 0 and k < (r.size() - 1) / 3
		if not quet and not co_rong:
			continue
		var dau := Vector3(999, 0, 999)
		if co_rong and r[k * 3 + 3] < 2.3 * MY:
			var dj := _dd(_dich(_di_goc(minf(t, m[3 + i * 2]))))
			dau = _the_gioi(r[k * 3 + 1] + dj.x, r[k * 3 + 2] + dj.y, 0.0, false)
		for q: Node3D in _quai():
			if da.has([i, q]) or not (_cach(q, dau) < 1.9 or (quet and (_cach(q, p) < 2.2 or _cach(q, goc) < 1.8))):
				continue
			da[[i, q]] = true
			var ngang := (q.position - p) - h * (q.position - p).dot(h)
			ngang.y = 0.0
			var e := _chem(q, [0.9, 0.9, 1.5][i], (ngang.normalized() if ngang.length() > 0.1 else Vector3(h.z, 0, h.x)) * 0.45 + h * 0.35, 0.14, 0.34 if i < 2 else 0.14, i == 2)
			if e.is_empty():
				continue
			if e.lua < 0.0:
				e.lua = t + 0.08
			_toe(q, 0.6, h)
			tran.rung(0.2)
			if _mot_lan("khung%d" % i):
				_dung_hinh(0.03)
			if i == 2:
				_guc(e, t + 0.35, 0.0, 1.2)
	if t > m[7] + 0.95:
		_thu_het()


# ---------------------------------------------------------------- 5. Thiết Kỵ Lửa

func _thiet_ky(m: Array) -> void:
	mien = t >= m[0] and t < m[3]
	var p := _cho_nguoi() if _trong_chieu() else goc2
	var h := nhin_truoc()
	if t > 1.1 and t < m[2]:      # nghe tiếng vó: gồng người chờ, không đánh được
		for q: Node3D in _quai():
			var x := _do(q)
			if x.x > -1.5 and x.x < 13.0 and absf(x.y) < 3.2 and _muc(q).is_empty():
				q.dang("cung", t * 12.0 + absf(x.x), 0.1, false, false, 0.04 * sin(t * 50.0 + x.x))
	for i in range(5, m.size()):
		if t < m[i] or not _mot_lan("nhat%d" % i):
			continue
		var truoc := 0.5 if i < 13 else -0.5      # nhát thứ 9 trở đi: ngựa đã vòng lại
		var j := 0
		for q: Node3D in _quai():
			var w := (_ao(q) - p) * Vector3(1, 0, 1)
			var doc := w.dot(h)
			var ng := w - h * doc
			if absf(doc - truoc) > 2.7 or ng.length() > 2.7:
				continue
			var cu := _muc(q)
			var n: int = cu.n if not cu.is_empty() else 0
			var ben_ := ng.normalized() if ng.length() > 0.05 else Vector3(h.z, 0, h.x)
			var e := _chem(q, 0.28, ben_ * 0.34 if n == 0 else ben_ * [0.1, -0.12, 0.12, -0.08][n % 4] + h * [0.14, -0.1, 0.06, -0.14][(n + j) % 4], 0.1)
			if e.is_empty():
				continue
			q._nhin(1.0 if int(e.n + e.so) % 2 == 0 else -1.0)
			_no("kn_dn_nhat", 0, 7, 24.0, _than(q) + Vector3(0, 0, 0.35), 0.62, Vector2.from_angle(deg_to_rad([-20.0, 50.0, 15.0, -55.0, 80.0][(e.n * 2 + e.so) % 5])))
			if (e.n + e.so) % 4 == 0:
				_toe(q, 0.5, ben_)
			if e.n == 2:
				e.lua = t
			j += 1
		if j > 0:
			tran.rung(0.12)
			_dung_hinh(0.02)
	if t >= m[4] and t < m[2]:
		da["chom"] = true
	if t >= m[2] and da.has("chom"):      # vó giáng xuống: cả bầy nảy lên rồi rạp
		da.erase("chom")
		_den(p + Vector3(0, 1.0, 0.5), 5.0, 8.0, 0.5)
		for q: Node3D in _quai():
			var xa_ := _cach(q, p)
			if xa_ > (3.8 if _muc(q).is_empty() else 6.0):
				continue
			var e := _chem(q, 2.2, Vector3.ZERO, 0.1, 0.0, true)
			if not e.is_empty():
				if e.lua < 0.0:
					e.lua = t
				_guc(e, t + 0.03 + 0.035 * xa_, 0.55, 1.3)
		_dung_hinh(0.08)
	if t >= m[3]:
		_thu_het()
		if _trong_chieu() and _mot_lan("quay"):      # xuống ngựa thì anh đang quay lưng lại với chỗ ra chiêu
			nguoi._quay(Vector2(-h.x, -h.z))


# ---------------------------------------------------------------- 3. Đốt Máu

func _dot_mau(delta: float) -> void:
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang_ := _trong_chieu()
	if dang_ and nguoi.dung > 0.0:
		return
	t += delta
	if dang_:
		match pha:
			0: _bung_lua()
			1: _dang_chay(delta)
			2: _lua_tat(delta)
		if che_do != "chay":
			khung = 0
			while khung < KHUNG_CHAY - 1 and tt >= moc[khung + 1]:
				khung += 1
			var r: float = hu.RUNG[mat][clampi(int(tt / NHIP), 0, so_nhip - 1)]
			if r > 0.0:
				tran.rung(r * 0.05)
	elif don_lua and _mot_lan("don") and is_instance_valid(nguoi.chieu_nay) and nguoi.chieu_nay != self and nguoi.trang_thai == nguoi.KY_NANG:
		nguoi.chieu_nay.sat *= 1.35      # dồn cả lửa vào chiêu vừa ra
	_ve_3(delta)
	_giu_quai()
	_ve_lua()
	_ve_no()
	if not dang_ and no_ds.is_empty() and nut.is_empty() and bay.all(func(e: Dictionary) -> bool: return e.xong and t > e.t + 2.2):
		queue_free()


## Quỳ một gối, thở nặng, rồi bùng lửa và gầm: cả bầy quanh đó bị ép quỳ.
func _bung_lua() -> void:
	var m: Array = hu.MOC[mat]
	tt = t
	van = Vector3.ZERO
	if tt >= m[0] and _mot_lan("bung"):
		_den(_cho_nguoi() + Vector3(0, 1.0, 0.5), 4.0, 7.0, 0.6)
	if tt >= m[1] and _mot_lan("gam"):
		for q: Node3D in _quai():
			var w := q.position - _cho_nguoi()
			w.y = 0.0
			if w.length() > 5.2:
				continue
			var e := _chem(q, 0.25, w.normalized() * 0.7)
			if not e.is_empty():
				e.quy = 0.95 + 0.05 * e.so
	if tt >= moc[38]:
		pha = 1
		het_3 = t + GIAY_CHAY
		che_do = "dung"
		tt = moc[77]
		nguoi.cho_bam = ""


func _lua_tat(delta: float) -> void:
	van = van.move_toward(Vector3.ZERO, 40.0 * delta)
	tt += delta
	if tt >= moc[96]:
		xong = true


func _doi_mat() -> void:
	ben = 1.0 if nguoi.huong != "trai" or nguoi.hinh.flip_h else -1.0
	hy = -1.0 if nguoi.huong == "len" else 1.0
	if mat == nguoi.huong:
		return
	mat = nguoi.huong
	lech = bang[so].lech[mat]
	p_buoc = PackedInt32Array(hu.BUOC[mat])
	p_ve = PackedInt32Array(hu.VE[mat])
	p_nguoi = PackedInt32Array(hu.NGUOI[mat])


## Chiêu khác ra được ngay không (đủ nội lực, đã hồi): được thì ra chiêu đó luôn, lửa dồn hết vào nó.
func _ra_duoc(bam: String) -> bool:
	if bam == "chieu":
		return nguoi.hoi_chieu <= 0.0 and nguoi.noi_luc >= nguoi.noi_luc_k
	if not bam.begins_with("kn") or bam == "kn2":
		return false
	var i := int(bam.right(1))
	return nguoi.hoi_kn[nguoi.bo_hinh][i] <= 0.0 and nguoi.noi_luc >= nguoi.KN.BO[nguoi.bo_hinh].chieu[i].noi_luc


## Đang bốc cháy: chạy nhanh, bấm (hoặc giữ) J là chém: quét ngang, xé ngược, quét lớn nứt đất. L: lướt né. Bấm 3: tắt lửa sớm.
func _dang_chay(delta: float) -> void:
	var d_: Vector2 = nguoi._doc_phim()
	var bam: String = nguoi.cho_bam
	var muon: bool = bam == "chem" or nguoi.giu_j > 0.0
	var ranh := che_do != "don" and lao <= 0.0
	if ranh and _ra_duoc(bam):
		roi = true      # nhân vật tự ra chiêu kia ở nhịp sau
		don_lua = bam != "chieu"
		return
	if bam == "luot" and nguoi.hoi_luot <= 0.0:
		nguoi.cho_bam = ""
		nguoi.hoi_luot = nguoi.cho_luot
		nguoi.bat_tu = maxf(nguoi.bat_tu, 0.28)
		lao = 0.24
		if d_ != Vector2.ZERO:
			nguoi._quay(d_)
		huong_lao = Vector3(d_.x, 0, d_.y).normalized() if d_ != Vector2.ZERO else nguoi.nhin()
		che_do = "chay"
		ranh = false
	if ranh and (t >= het_3 or bam == "kn2"):
		nguoi.cho_bam = ""
		pha = 2
		che_do = "dung"
		tt = moc[89]
		return
	if lao > 0.0:
		lao -= delta
		van = huong_lao * 14.0
		t_chay += delta * 1.5
		khung = KHUNG_CHAY + int(t_chay / GIO_CHAY) % 8
		_bong_luot(delta)
	elif che_do == "don":
		_chem_3(d_, muon, delta)
	elif muon:
		_vao_don(0, d_)
	else:
		van = van.move_toward(Vector3(d_.x, 0, d_.y) * nguoi.toc_do_chay * 1.15, (65.0 if d_ != Vector2.ZERO else 40.0) * delta)
		if d_ != Vector2.ZERO:
			nguoi._quay(d_)
		if van.length() > 1.2:
			che_do = "chay"
			t_chay += delta * 1.1
			khung = KHUNG_CHAY + int(t_chay / GIO_CHAY) % 8
		else:
			if che_do == "chay":
				che_do = "dung"
				tt = moc[77]
			tt += delta
			if tt >= moc[77]:
				che_do = "dung"
			if tt >= moc[89]:
				tt -= moc[89] - moc[77]
	_doi_mat()


func _vao_don(i: int, d_: Vector2) -> void:
	don_3 = i
	che_do = "don"
	so_don += 1
	tt = moc[DON_3[i][0]]
	nguoi.cho_bam = ""
	nguoi._ngam(d_, 6.0)
	huong = nguoi.ngam
	dich = nguoi.dich if is_instance_valid(nguoi.dich) else null
	keo_3 = 1.0
	if is_instance_valid(dich) and dich.con_song():      # lướt tới cho vừa tầm đao
		keo_3 = clampf((_cach(dich, _cho_nguoi()) - 1.5) / (LUOT_3[i] * ti), 0.15, 3.2)


func _chem_3(d_: Vector2, muon: bool, delta: float) -> void:
	var m: Array = hu.MOC[mat]
	var cu := tt
	tt += delta * NHANH
	van = huong * absf(_di_goc(tt) - _di_goc(cu)) / delta * keo_3
	if don_3 == 0 and cu < moc[51] and tt >= moc[51]:
		_no("kn_dn_chan", 0, 9, 22.0, _cho_nguoi() + Vector3(0, 0.1, -0.05), 0.8)
	if tt >= m[2 + don_3] and _mot_lan("chem%d" % so_don):
		var trung := false
		for q: Node3D in _quai():
			var w := q.position - _cho_nguoi()
			w.y = 0.0
			if w.length() > [3.3, 3.0, 4.0][don_3] or (w.length() > 0.8 and w.normalized().dot(huong) < [-1.1, 0.36, -0.74][don_3]):
				continue
			var e := _chem(q, [1.1, 0.9, 1.6][don_3], huong * [0.3, 0.25, 0.5][don_3] + w.normalized() * 0.15, 0.14, 0.0, don_3 == 2)
			if e.is_empty():
				continue
			trung = true
			if e.lua < 0.0:
				e.lua = t
			_toe(q, 0.85 if don_3 == 2 else 0.62, huong)
			if don_3 == 2:
				_guc(e, t + 0.12 + 0.04 * (e.so % 8), 0.0, 0.8)
		if trung:
			_dung_hinh(0.07 if don_3 == 2 else 0.04)
			tran.rung(0.4 if don_3 == 2 else 0.2)
		if don_3 == 2:
			_den(_cho_nguoi() + huong * 1.5 + Vector3(0, 0.6, 0.4), 4.0, 6.0, 0.4)
	if don_3 == 2 and tt >= m[5] and _mot_lan("nut%d" % so_don):
		nut.append({"t": t, "goc": _cho_nguoi(), "mat": mat, "ben": ben, "hy": hy})
	if tt >= moc[DON_3[don_3][1]] or (don_3 == 2 and tt >= moc[68] and (muon or d_ != Vector2.ZERO)):
		if muon and t < het_3:
			_vao_don((don_3 + 1) % 3, d_)
		elif d_ != Vector2.ZERO:
			che_do = "dung"
			tt = moc[77]
		else:
			che_do = "ve"
			tt = moc[72]


## Hình của chiêu 3: đao và lửa theo người (đứng, chém: bảng chính; chạy: bảng riêng), đất nứt nằm lại chỗ cũ.
func _ve_3(delta: float) -> void:
	theo.clear()
	var n := 0
	if _trong_chieu():
		dich_den = _cho_nguoi() + van * delta
		if che_do == "chay":
			goc = dich_den
			var k := mini(int(fmod(t_chay, GIO_CHAY * 8.0) / NHIP), 15)
			n = _dat_hinh(PackedInt32Array(HU_CHAY.BUOC[mat]), PackedInt32Array(HU_CHAY.VE[mat]), PackedInt32Array(HU_CHAY.ANH), load("res://chien_dau/kn_dn3r_0.png"), k, n, Vector2.ZERO)
		else:
			var k := clampi(int(tt / NHIP), 0, so_nhip - 1)
			goc = dich_den - Vector3(p_nguoi[k * 3] / MX * (ben if mat == "trai" else 1.0), 0, p_nguoi[k * 3 + 2] / MZ)
			n = _dat_hinh(p_buoc, p_ve, p_anh, tam[0], k, n, Vector2.ZERO)
	var giu := [goc, mat, ben, hy, lech]
	var so_theo := theo.size()
	nut = nut.filter(func(e: Dictionary) -> bool: return int((t - e.t) / NHIP) < HU_NUT.BUOC[e.mat].size() - 1)
	for e: Dictionary in nut:
		goc = e.goc
		mat = e.mat
		ben = e.ben
		hy = e.hy
		lech = bang[so].lech[mat]
		n = _dat_hinh(PackedInt32Array(HU_NUT.BUOC[mat]), PackedInt32Array(HU_NUT.VE[mat]), PackedInt32Array(HU_NUT.ANH), load("res://chien_dau/kn_dn3w_0.png"), int((t - e.t) / NHIP), n, Vector2.ZERO)
	theo.resize(so_theo)      # đất nứt đứng yên, không theo người
	goc = giu[0]
	mat = giu[1]
	ben = giu[2]
	hy = giu[3]
	lech = giu[4]
	for i in range(n, lop.size()):
		lop[i].visible = false
