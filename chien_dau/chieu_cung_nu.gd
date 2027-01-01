extends "res://chien_dau/chieu_giao.gd"
## Một lần ra chiêu 1-5 của Mộc cung nữ. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_cung_nu.py); hình: tools/ghep_chieu.py.
## Toạ độ "điểm duyệt" = điểm ảnh của ảnh động duyệt tính từ chân người: x về phía trước (ngang) hay sang phải (xuống, lên); y xuống.

const KHUNG := preload("res://chien_dau/moc_cung_nu_kn.gd").CHIEU
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_cu_ten": Vector2i(4, 2), "kn_cu_bnho": Vector2i(8, 2), "kn_cu_hat": Vector2i(8, 3), "kn_cu_dat": Vector2i(4, 2), "kn_cu_lon": Vector2i(8, 5),
	"kn_cu_tla": Vector2i(4, 2), "kn_cu_tlon": Vector2i(4, 2), "kn_cu_la": Vector2i(8, 1), "kn_cu_anh": Vector2i(5, 3), "kn_cu_xoay": Vector2i(6, 3), "kn_cu_no": Vector2i(6, 6),
	"kn_cu_xi0": Vector2i(9, 6), "kn_cu_xi5": Vector2i(9, 6), "kn_cu_bui": Vector2i(4, 2), "kn_cu_b3": Vector2i(4, 3), "kn_cu_b5": Vector2i(4, 3),
	"kn_cu_du": Vector2i(1, 1), "kn_cu_dun": Vector2i(1, 1), "kn_cu_chum0": Vector2i(10, 4), "kn_cu_chum5": Vector2i(10, 4), "kn_cu_man0": Vector2i(8, 5), "kn_cu_man1": Vector2i(8, 5),
	"kn_cu_thoa": Vector2i(4, 2), "kn_cu_thoal": Vector2i(4, 2), "kn_cu_canh": Vector2i(8, 2),
	"kn_cu_cay": Vector2i(9, 5), "kn_cu_bao": Vector2i(7, 5), "kn_cu_tq": Vector2i(2, 4), "kn_cu_lq": Vector2i(8, 4),
}
# khung buông tên (chiêu 3: buông dây, chiêu 4: mũi lớn)
const CHAM := [{"trai": 12, "xuong": 13, "len": 12}, {"trai": 29, "xuong": 27, "len": 29}, {"trai": 20, "xuong": 20, "len": 20},
	{"trai": 26, "xuong": 26, "len": 26}, {"trai": 19, "xuong": 17, "len": 17}]
const NGHI := [1.35, 0.55, 0.55, 0.95, 1.65]        # sau khi buông bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [2.8, 2.1, 1.3, 2.1, 2.9]         # sau khi buông hiệu ứng còn chạy tối đa bao lâu
const NGOC := Color(0.80, 1.0, 0.86)                # ánh sáng trắng ngọc
const MX := 54.5            # một mét trên ảnh động duyệt: ngang, sâu, cao (một điểm ảnh của hình = 2)
const MZ := 29.7
const MY := 45.7
const GIO_DAY := 64.0       # dải gió cao bao nhiêu điểm ảnh

# chiêu 1: khung vẩy tay, gốc bông lớn (m), cỡ bông, 3 chỗ tên lượn qua, đường bay [x, y, cao] (điểm đầu ở cung)
const TH := {
	"trai": [28, 7.4, 0.8, [Vector2(212, 26), Vector2(330, -34), Vector2(506, 16)], [[92, -88, 88], [150, -76, 86], [212, -34, 60], [330, -94, 60], [506, -44, 60], [576, -116, 116], [510, -214, 214], [430, -176, 176], [403, -8, 8]]],
	"xuong": [27, 11.3, 0.6, [Vector2(80, 130), Vector2(-86, 205), Vector2(94, 270)], [[4, -44, 44], [52, 30, 50], [80, 75, 55], [-86, 150, 55], [94, 215, 55], [134, 150, 60], [66, 100, 120], [6, 190, 90], [0, 335, 0]]],
	"len": [31, 5.0, 0.6, [Vector2(-86, -170), Vector2(94, -235), Vector2(-98, -310)], [[0, -180, 140], [-50, -195, 90], [-86, -225, 55], [94, -290, 55], [-98, -365, 55], [-54, -446, 110], [42, -440, 160], [14, -330, 130], [0, -150, 0]]],
}
const BAY := 0.66
const MOC := 0.34
# chiêu 2: khung bắt đầu xoay, đầu mũi tên, tâm trận, 5 ảo ảnh [lệch khỏi tâm, góc nhìn (0 ngang, 1 xuống, 2 lên), lật]
const LC := {
	"trai": [8, Vector2(92, -88), Vector2(366, 0), [[-128, -96, 1, false], [128, -96, 1, false], [214, 4, 0, true], [120, 100, 2, false], [-120, 100, 2, false]]],
	"xuong": [8, Vector2(4, -46), Vector2(0, 270), [[-190, -46, 0, false], [190, -46, 0, true], [-128, 78, 2, false], [128, 78, 2, false], [0, 108, 2, false]]],
	"len": [8, Vector2(0, -180), Vector2(0, -236), [[-190, 18, 0, false], [190, 18, 0, true], [128, -74, 1, false], [-128, -74, 1, false], [0, -108, 1, false]]],
}
const DAU := [Vector2(88, -88), Vector2(2, -50), Vector2(0, -92)]      # chỗ tên rời ảo ảnh theo góc nhìn
const TACH := 0.34
const NHIP_BAN := 0.115
const DEN := 0.13
# chiêu 3: khung tên rời cung / bắt đầu kéo dây, đầu tên, chỗ cắm, lá [x, y gốc, cỡ, lật, loại] theo thứ tự mọc
const QD := {
	"trai": [6, 14, Vector2(70, -24), Vector2(104, 2), [[150, -26, 0.60, false, 0], [200, 46, 0.34, false, 5], [345, 34, 0.52, true, 0], [315, -34, 0.70, false, 0], [410, 54, 0.34, false, 5], [520, 36, 0.56, true, 0], [480, -36, 0.76, false, 0], [650, 34, 0.56, true, 0]]],
	"xuong": [6, 14, Vector2(0, -8), Vector2(0, 26), [[-128, 150, 0.40, false, 0], [128, 150, 0.40, true, 0], [-196, 205, 0.30, false, 5], [196, 205, 0.30, true, 5], [-150, 250, 0.54, false, 0], [150, 250, 0.54, true, 0], [-176, 350, 0.66, false, 0], [176, 350, 0.66, true, 0], [0, 385, 0.34, false, 5]]],
	"len": [6, 14, Vector2(0, -100), Vector2(0, -120), [[-150, -70, 0.56, false, 0], [150, -70, 0.56, true, 0], [-205, -130, 0.34, false, 5], [205, -130, 0.34, true, 5], [-150, -170, 0.52, false, 0], [150, -170, 0.52, true, 0], [-140, -270, 0.46, false, 0], [140, -270, 0.46, true, 0], [0, -310, 0.34, false, 5]]],
}
const CAM := 0.05
# chiêu 4: 3 chỗ tên cắm [x, y, cỡ chùm], tâm giàn hoa cuối [x, y, cỡ], đầu tên so với chân người
const DH := {
	"trai": [[[250, 30, 0.72], [365, -26, 0.80], [480, 34, 0.72]], [375, 12, 0.86], Vector2(78, -88)],
	"xuong": [[[-155, 190, 0.66], [155, 235, 0.70], [0, 345, 0.66]], [0, 345, 0.80], Vector2(2, -50)],
	"len": [[[-165, -235, 0.70], [165, -290, 0.68], [0, -365, 0.60]], [0, -340, 0.78], Vector2(0, -112)],
}
const DU_L := 340.0         # dây đu dài, góc đưa, ghế cao bao nhiêu ở điểm thấp
const DU_A := 0.40
const DU_H := 92.0
const TEN_H := 0.15
# chiêu 5: gốc cây [x, y, cỡ], đầu tên lúc buông, hướng bay lên, khung phất tay
const VD := {
	"trai": [[370, 16, 0.95], Vector2(62, -138), Vector2(0.62, -0.79), 34],
	"xuong": [[0, 368, 0.70], Vector2(54, -108), Vector2(0.45, -0.89), 31],
	"len": [[0, -305, 0.88], Vector2(0, -196), Vector2(0, -1), 28],
}
const SO_LA := 150
const ROI := 0.33           # tên buông bao lâu thì rơi xuống chỗ địch
const BAO := 0.78           # bão lá cuốn bao lâu

var xa_goc := 1.0           # vùng chính trong ảnh động duyệt cách người bao xa
var ti := 1.0               # địch đứng gần / xa thì cả thế đánh co giãn theo
var so_ngau: Array = []     # số ngẫu nhiên cho lá, hạt, cánh hoa bay
var day: MeshInstance3D     # các dải gió sau mũi tên
var day_anh := "res://chien_dau/kn_cu_gio.png"
var dg := {}                # tên -> đường bay đã tính


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG
	mau_sang = NGOC
	gan_sat = []


func _vao(cach: float) -> void:
	var b: Array = [TH, LC, QD, DH, VD][so][mat]
	match so:
		0: xa = b[1]
		1: xa = _doc(b[2])
		2: xa = _doc(Vector2(400, 260) if mat != "len" else Vector2(0, -190))
		3: xa = _doc(Vector2(b[1][0], b[1][1]))
		4: xa = _doc(Vector2(b[0][0], b[0][1]))
	if cach > 0.0:
		ti = minf(cach, 10.0) / xa      # vùng chính rơi đúng vào địch, đứng gần cỡ nào cũng vậy
	elif mat != "trai":      # không có địch: kéo gần lại cho lọt màn hình
		ti = 0.9
	xa_goc = xa
	xa *= ti
	var R := RandomNumberGenerator.new()
	R.seed = 5 + so
	for i in [54, 44, 0, 46, SO_LA][so]:
		so_ngau.append([R.randf(), R.randf(), R.randf(), R.randf(), R.randf(), R.randf()])


func _chay(_delta: float) -> void:
	for s: Sprite3D in hinh.values():
		s.visible = false
	if day:
		(day.mesh as ImmediateMesh).clear_surfaces()
		day.visible = false
	if _trong_chieu():
		goc2 = _cho_nguoi()
	match so:
		0: _truy_hon()
		1: _lien_chau()
		2: _quyen_diep()
		3: _dang_hoa(_delta)
		4: _van_diep()


# ---------------------------------------------------------------- đồ nghề riêng

func _ngam_lai() -> void:
	if _co_dich():
		xa = _nham_lai()
		ti = xa / xa_goc


func _doc(p: Vector2) -> float:      # điểm duyệt cách người bao xa dọc theo hướng đánh (m)
	return p.x / MX if mat == "trai" else absf(p.y) / MZ


## Điểm duyệt trên mặt đất -> chỗ trong cảnh; đánh chéo thì cả thế xoay theo.
func _dat(p: Vector2) -> Vector3:
	var x := (p.x + lech.x * 2.0) / MX
	if mat == "trai":
		return goc + huong * _dat_lai(x, xa_goc, xa) + _ngang() * (p.y / MZ)
	return goc + huong * (_dat_lai(absf(p.y) / MZ, xa_goc, xa) if p.y * huong.z > 0.0 else 0.0) + _ngang() * x


## Điểm duyệt đang ở trên không, cao bấy nhiêu điểm.
func _khong(p: Vector2, cao_: float) -> Vector3:
	return _dat(p + Vector2(0, cao_)) + Vector3(0, cao_ / MY, 0)


## Cách chỗ g bao nhiêu điểm trên màn hình, ở mặt phẳng sâu hơn z mét.
func _tu(g: Vector3, p: Vector2, z := 0.0) -> Vector3:
	return g + Vector3(p.x * ben / MX, (z * MZ - p.y) / MY, z)


## Lệch trên mặt đất.
func _be(g: Vector3, p: Vector2) -> Vector3:
	return g + Vector3(p.x * ben / MX, 0, p.y / MZ)


## Chỗ dính với người.
func _tay(p: Vector2, z: float) -> Vector3:
	return _tu(goc2 + Vector3(0, cao, 0), p + lech * 2.0, z)


## Trước mặt người (hướng lên thì ở sau lưng người, xa máy quay hơn).
func _sat() -> float:
	return -0.12 if mat == "len" else 0.12


func _giua(ten: String, tam: String, k: int, p: Vector3, kx := 1.0, ky := 1.0, lat := false) -> Sprite3D:
	var s := _lop(ten, tam, k, p, Vector2(-ben if lat else ben, 0), 1.0, 1.08)
	if kx != 1.0 or ky != 1.0:
		s.global_transform.basis = Basis(s.global_transform.basis.x * kx, s.global_transform.basis.y * ky, Vector3.BACK)
	return s


## Hình đứng trên đất: giữa mép dưới của ô đặt tại p.
func _dung(ten: String, tam: String, k: int, p: Vector3, kx := 1.0, ky := 1.0, lat := false) -> Sprite3D:
	var s := _giua(ten, tam, k, p, kx, ky, lat)
	s.offset.y = s.texture.get_height() / float(s.vframes) * 0.5
	return s


func _ten_o(ten: String, tam: String, k: int, p: Vector3, h: Vector2) -> Sprite3D:
	return _lop(ten, tam, k, p, h.normalized(), 1.0, 1.1)


## Đánh ngang, đánh xuống: vật ở p, cao / nửa rộng bấy nhiêu điểm mà sắp che quá thắt lưng người thì lùi ra sau lưng (hình trên màn giữ nguyên).
func _tranh(p: Vector3, cao_ := 16.0, rong := 16.0) -> Vector3:
	if mat == "len" or p.z < goc2.z - 0.14:
		return p
	var m := _man(p - goc2) * 2.0
	if absf(m.x) < rong + 50.0 and m.y + cao_ > 70.0:
		return _gan(p, goc2.z - 0.14 - p.z)
	return p


# đường bay: các điểm trong cảnh + độ dài dồn trên màn hình (điểm duyệt)
func _duong(diem: Array, cong := true) -> Dictionary:
	var v := PackedVector3Array()
	var n := diem.size()
	if cong:
		for i in n - 1:
			var b: Vector3 = diem[i]
			var e: Vector3 = diem[i + 1]
			var a: Vector3 = diem[i - 1] if i > 0 else b * 2.0 - e
			var f: Vector3 = diem[i + 2] if i + 2 < n else e * 2.0 - b
			for j in 24:
				v.append(b.cubic_interpolate(e, a, f, j / 24.0))
		v.append(diem[-1])
	else:
		v = PackedVector3Array(diem)
	var l := PackedFloat32Array([0.0])
	for i in range(1, v.size()):
		l.append(l[-1] + _man(v[i] - v[i - 1]).length() * 2.0)
	return {p = v, l = l, n = l[-1]}


func _tren(o: Dictionary, s: float) -> Vector3:
	var l: PackedFloat32Array = o.l
	s = clampf(s, 0.0, o.n)
	var i := clampi(l.bsearch(s, false) - 1, 0, l.size() - 2)
	return o.p[i].lerp(o.p[i + 1], (s - l[i]) / maxf(0.001, l[i + 1] - l[i]))


func _chieu_bay(o: Dictionary, s: float, rong := 8.0) -> Vector2:
	return _man(_tren(o, s + rong) - _tren(o, s - rong)).normalized()


## Dải gió mảnh uốn theo đường bay, từ quãng duoi tới dau; hình dài dai điểm, đầu dải luôn là đầu hình.
func _gio(o: Dictionary, duoi: float, dau: float, dai: float, day_: float) -> void:
	duoi = maxf(0.0, duoi)
	dau = minf(o.n, dau)
	if dau - duoi < 8.0:
		return
	if day == null:
		day = MeshInstance3D.new()
		day.mesh = ImmediateMesh.new()
		day.top_level = true
		day.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		day.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("anh", load(day_anh))
		vl.set_shader_parameter("phat", 1.1)
		day.material_override = vl
		add_child(day)
	day.visible = true
	var m: ImmediateMesh = day.mesh
	m.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	var n := maxi(2, int((dau - duoi) / 9.0))
	for i in n + 1:
		var s := lerpf(dau, duoi, i / float(n))
		var h := _chieu_bay(o, s, 18.0)
		var r := Vector3(-h.y * NX, h.x * NY, 0.0) * GIO_DAY * 0.5 * day_
		for b in 2:
			m.surface_set_uv(Vector2(clampf(1.0 - (dau - s) / dai, 0.002, 0.998), b))
			m.surface_add_vertex(_tren(o, s) + (r if b == 0 else -r) + Vector3(0, 0, -0.02))
	m.surface_end()


## Mũi tên bay thẳng a -> b trong T giây, kéo vệt gió; v: giây từ lúc buông. Tên giữ trọn trong đoạn đường.
func _ban(ten: String, tam: String, a: Vector3, b: Vector3, v: float, T: float, dai: float, day_: float, nua := 0.0) -> void:
	if v < 0.0 or v > T + 0.16:
		return
	if not dg.has(ten):
		dg[ten] = _duong([a, b], false)
	var o: Dictionary = dg[ten]
	var q: float = v / T * o.n
	_gio(o, q - dai, q, dai, day_)
	if v < T:
		var n: float = o.n
		_ten_o(ten, tam, int(t * 24.0) % 8, _tren(o, nua + maxf(0.0, n - 2.0 * nua) * v / T), _chieu_bay(o, n * 0.5))


## Trúng quanh chỗ đánh và cả những con đứng giữa đường từ người tới đó; mỗi đợt một con chỉ trúng một lần.
func _quet(rong: float, nhan: float, hat: float, dot: String) -> bool:
	var a := _vung(cho, rong, nhan, hat, dot)
	return _vung_dai(0.0, xa, 1.7, nhan, hat, dot) or a


## Mỗi đợt một con chỉ trúng một lần, quanh đoạn đường từ người tới chỗ xa nhất.
func _vung_dai(tu_: float, den: float, rong: float, nhan: float, hat: float, dot: String) -> bool:
	var trung := false
	if so == 2:
		_ghi_tam(goc + huong * xa, rong, nhan)
	for q: Node3D in _quai():
		if da.has([dot, q]) or not _tren_duong(q, tu_, den, rong):
			continue
		da[[dot, q]] = true
		if _trung(q, nhan, huong * (5.0 if hat > 0.0 else 0.3), hat > 0.0, hat):
			trung = true
	return trung


func _nhin(v: Vector3) -> void:      # máy quay ngó theo chỗ đánh
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)


# ---------------------------------------------------------------- 1. Truy Hồn Tiễn: mũi tên bồ công anh lượn vòng qua đám địch, cắm xuống mọc bông khổng lồ, vẩy tay thì gió thổi bung hạt

func _truy_hon() -> void:
	van = Vector3.ZERO
	var b: Array = TH[mat]
	var u := t - tc
	var w: float = t - moc[b[0]]
	var z: float = b[2]
	mien = u > -0.35 and u < 0.2
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.15)
		goc = goc2
		_ngam_lai()
		cho = _dat(Vector2(b[1] * MX, 0) if mat == "trai" else Vector2(0, b[1] * MZ * signf(huong.z)))
		var d_ := [_tay(Vector2(b[4][0][0], b[4][0][1]), _sat())]
		for i in range(1, b[4].size()):
			var q: Array = b[4][i]
			d_.append(_khong(Vector2(q[0], q[1]), q[2]))
		d_[-1] = cho + Vector3(0, 6.0 / MY, 0.03)
		dg["bay"] = _duong(d_)
	var o: Dictionary = dg["bay"]
	var di: float = (1.0 - pow(1.0 - minf(1.0, u / BAY), 1.25)) * o.n
	if u < BAY + 0.2:
		_gio(o, di - 340.0 if u < BAY else o.n - 340.0 * (1.0 - (u - BAY) / 0.22), di, 340.0, 0.62)
	if u < BAY:
		_ten_o("ten", "kn_cu_ten", int(t * 24.0) % 8, _tren(o, di), _chieu_bay(o, di))
	for i in 3:      # bông nhỏ bật lên chỗ tên lượn qua, gió thổi thì bung hạt
		var qua: float = BAY * (1.0 - pow(1.0 - o.l[(i + 2) * 24] / o.n, 0.8))
		var v := u - qua - 0.03
		if v < 0.0:
			continue
		var p := _dat(b[3][i] + Vector2(0, 8))
		if _mot_lan("qua%d" % i):
			tran.rung(0.12)
			_vung(p, 1.5, 0.5, 0.0)
		var g := w - 0.05 - 0.03 * i
		var k := mini(8, int(v * 34.0)) if g < 0.0 else 9 + int(g * 15.0)
		if k < 16:
			_dung("nho%d" % i, "kn_cu_bnho", k, _tranh(p, 120.0, 60.0))
	var v := u - BAY
	if v < 0.0:
		return
	if _mot_lan("cam"):
		tran.rung(0.25)
		tran.bui(cho)
		_quet(2.2, 0.7, 0.0, "cam")
	var k := int(v * 22.0)
	if k < 8:
		_giua("dat", "kn_cu_dat", k, cho, z / 0.7, z / 0.7).material_override.set_shader_parameter("lui", 1.5)
	if w < 0.0:
		k = int(v / MOC * 16.0) if v < MOC else 16 + int((v - MOC) * 14.0) % 12
	else:
		k = 28 + int(w * 15.0)
	if k < 40:
		_dung("lon", "kn_cu_lon", k, _tranh(cho + Vector3(0, -4.0 / MY, 0), 500.0 * z, 170.0 * z), z / 0.7, z / 0.7)
	if w < 0.0:
		return
	if _mot_lan("vay"):
		tran.rung(0.5)
		_den(cho + Vector3(0, 2.4, 0.8), 4.0, 8.0, 0.6)
		if _quet(3.3, 1.8, 5.0, "vay"):
			_dung_hinh(0.04)
	if w > 0.45 and _mot_lan("hat"):
		_vung(cho + huong * 1.0, 3.8, 0.4, 0.0, "hat")
	for i in so_ngau.size():      # hạt bồ công anh bay theo gió
		var s: Array = so_ngau[i]
		var x: float = w - 0.02 - 0.20 * s[2]
		var dai: float = 0.75 + 0.55 * s[3]
		if x < 0.0 or x >= dai:
			continue
		var g: float = s[0] * TAU
		var p := Vector2(0, -352.0 * z) + 150.0 * z * sqrt(s[1]) * Vector2(cos(g), sin(g))
		var e := 1.0 - exp(-x * 2.6)
		if mat == "trai":
			p += Vector2((190.0 + 210.0 * s[4]) * e, (90.0 - 190.0 * s[5]) * e + 14.0 * sin(x * 5.0 + i))
		else:
			p += Vector2((2.0 * s[4] - 1.0) * 230.0 * e + 14.0 * sin(x * 5.0 + i), ((60.0 + 190.0 * s[5]) if mat == "xuong" else (110.0 - 190.0 * s[5])) * e)
		_mo(_giua("hat%d" % i, "kn_cu_hat", (i % 3) * 8 + int(x * 12.0 + i) % 8, _tranh(_tu(cho, p, 0.06))), (dai - x) / 0.22)


# ---------------------------------------------------------------- 2. Liên Châu Tiễn: năm ảo ảnh vây quanh bắn dồn, cả sáu cùng buông, chong chóng lá liễu bung ra

func _lien_chau() -> void:
	van = Vector3.ZERO
	var b: Array = LC[mat]
	var u := t - tc
	var t0: float = moc[b[0]]
	mien = t > t0 and u < 0.1
	if t < t0:
		return
	if _mot_lan("tach"):
		goc = goc2
		_ngam_lai()
		cho = _dat(b[2])
		tran.rung(0.12)
	var giua_ := cho + Vector3(0, 46.0 / MY, 0)
	for i in 5:
		_ao_anh(i, b[3][i], u, t - t0 - 0.02 * i, giua_, t0 + TACH + 0.04 + NHIP_BAN * i)
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.3)
	_ban("lon", "kn_cu_tlon", _tay(b[1], _sat()), giua_, u, DEN, 220.0, 0.5)
	var v := u - DEN
	if v < 0.0:
		return
	if _mot_lan("no"):
		tran.rung(0.6)
		_den(cho + Vector3(0, 2.0, 0.8), 4.5, 8.0, 0.5)
		if _quet(3.4, 2.3, 5.0, "no"):
			_dung_hinh(0.05)
	var k := int(v * 40.0)
	if k >= 12:
		k = 12 + int((v - 0.3) * 24.0) % 12 if v < 0.52 else 24 + int((v - 0.52) * 18.0)
	if k < 33:
		_giua("no", "kn_cu_no", k, _tranh(cho + Vector3(0, 30.0 / MY, 0.02), 160.0, 220.0))
	for i in so_ngau.size():      # lá liễu tung theo vòng xoáy rồi lả tả rơi
		var s: Array = so_ngau[i]
		var w: float = v - 0.10 - 0.12 * s[2]
		var dai: float = 0.65 + 0.5 * s[3]
		if w < 0.0 or w >= dai:
			continue
		var q := 1.0 - exp(-w * 3.2)
		var g: float = s[0] * TAU + 1.5 * q
		var r: float = 40.0 + (150.0 + 130.0 * s[1]) * q
		_mo(_giua("la%d" % i, "kn_cu_la", int(w * 13.0 + i) % 8, _tranh(_tu(cho, Vector2(r * cos(g), -30.0 + 0.66 * r * sin(g) - 70.0 * q * s[4] + 60.0 * w * w), 0.08))), (dai - w) / 0.2)


func _ao_anh(i: int, c: Array, u: float, w: float, giua_: Vector3, ban: float) -> void:
	if w < 0.0:
		return
	var p := _be(cho, Vector2(c[0], c[1]))
	var k := int((w - TACH + 0.12) * 30.0)
	if k >= 0 and k < 9:
		_giua("xoay%d" % i, "kn_cu_xoay", k, p).material_override.set_shader_parameter("lui", 1.5)
	var v := t - ban
	var dau_: Vector2 = DAU[c[2]]
	var tu_ := _tu(p, Vector2(-dau_.x if c[3] else dau_.x, dau_.y), 0.06)
	var bien := tu_ + (giua_ - tu_) * (1.0 + 110.0 / maxf(60.0, _man(giua_ - tu_).length() * 2.0))
	if v >= 0.0 and _mot_lan("ban%d" % i):
		tran.rung(0.08)
	if v > 0.09 and _mot_lan("dinh%d" % i):
		_quet(2.4, 0.36, 0.0, "a%d" % i)
	_ban("ten%d" % i, "kn_cu_tla", tu_, bien, v, 0.15, 170.0, 0.3)
	_ban("chum%d" % i, "kn_cu_tla", tu_, giua_, u, DEN, 130.0, 0.3)
	if u > 0.5:
		return
	var f := 0
	if u >= 0.0:
		f = mini(3, 1 + int(u * 14.0))
	elif v >= 0.0 and v <= 0.34:
		f = mini(3, 1 + int(v * 16.0))
	f += int(c[2]) * 5
	var q := 1.0 - pow(1.0 - minf(1.0, w / TACH), 2.2)
	if q < 1.0:
		_bong("a%d" % i, i, f, p, maxf(0.0, q - 0.22), 0.25, c[3])
		_bong("b%d" % i, i, f, p, maxf(0.0, q - 0.11), 0.45, c[3])
	_bong("c%d" % i, i, f, p, q, minf(1.0, 0.3 + w * 4.0) if u < 0.22 else 1.0 - (u - 0.22) / 0.2, c[3])
	k = int((u - 0.22) * 30.0)
	if u >= 0.22 and k < 9:
		_giua("xoay%d" % i, "kn_cu_xoay", 9 + k, p).material_override.set_shader_parameter("lui", 1.5)


func _bong(ten: String, i: int, f: int, p: Vector3, q: float, con: float, lat: bool) -> void:
	if con <= 0.0:
		return
	var g := goc.lerp(p, q)
	if mat == "trai":
		g.y += 40.0 * sin(q * PI) / MY
	else:
		g.x += 60.0 * sin(q * PI) * (1.0 if i % 2 else -1.0) / MX
	var s := _neo(ten, "kn_cu_anh", f, _tranh(g, 170.0, 40.0), Vector2(88, 144))
	if lat:
		s.global_transform.basis.x = -s.global_transform.basis.x
	_mo(s, con)


# ---------------------------------------------------------------- 3. Quyển Diệp Tiễn: dương xỉ cuộn mọc thành hành lang, kéo dây cung tới đâu lá cuộn tới đó, buông dây thì bật tung

func _quyen_diep() -> void:
	van = Vector3.ZERO
	var b: Array = QD[mat]
	var t0: float = moc[b[0]]
	var t1: float = moc[b[1]]
	var u := t - tc
	mien = u > -0.1 and u < 0.2
	if t < t0:
		return
	if _mot_lan("ban"):
		goc = goc2
		tran.rung(0.12)
		_ngam_lai()
		# chỗ cắm ngay trước chân, không co giãn theo địch (địch đứng sát hơn thì cắm ngay chân nó)
		dg["cam"] = goc + huong * minf((b[3].x + lech.x * 2.0) / MX, maxf(xa, 0.5)) if mat == "trai" else goc + huong * minf(absf(b[3].y) / MZ, maxf(xa, 0.5)) + _ngang() * lech.x * 2.0 / MX
	var v := t - t0
	var dat: Vector3 = dg["cam"]
	if v < CAM + 0.02:
		var tu_ := _tay(b[2], _sat())
		_ten_o("ten", "kn_cu_tla", 0, tu_.lerp(dat, minf(1.0, v / CAM)), _man(dat - tu_))
	v -= CAM
	if v >= 0.0:
		if _mot_lan("cam_dat"):
			tran.bui(dat)
			tran.rung(0.2)
		var k := int(v * 26.0)
		if k < 12:
			_dung("nut", "kn_cu_b5", k, dat + Vector3(0, -8.0 / MY, 0), 0.48, 0.48)
		k = mini(7, int(v * 24.0)) if u < 0.0 else 7 - int(u * 20.0)
		if k >= 0 and mat != "len":
			_dung("bui", "kn_cu_bui", k, dat + Vector3(0, -6.0 / MY, 0))
	for i in b[4].size():
		_la_xi(i, b[4][i], u, t0, t1)
	var den := xa + 5.7      # hành lang lá dài như cũ, giữa hành lang là con quái
	var tu_day := minf(1.0, xa - 5.0)
	for j in 2:      # lá mọc, lá cuộn giữ địch
		if t > (t0 + 0.28 if j == 0 else t1 + 0.45) and _mot_lan("giu%d" % j):
			_vung_dai(tu_day, den, 3.0, 0.45, 0.0, "g%d" % j)
			tran.rung(0.15)
	if u >= 0.03 and _mot_lan("bung"):
		tran.rung(0.65)
		_den(goc + huong * xa + Vector3(0, 2.0, 0.8), 4.5, 9.0, 0.5)
		if _vung_dai(tu_day - 0.4, den, 3.3, 2.3, 5.0, "bung"):
			_dung_hinh(0.05)


func _la_xi(i: int, c: Array, u: float, t0: float, t1: float) -> void:
	var m := t0 + CAM + 0.04 + 0.04 * i
	var w := t - m
	if w < 0.0:
		return
	var v := u - 0.022 * i
	var to: bool = c[4] == 0
	var sau := 11.0 if to else 13.0
	var k := 0      # tấm: 0-11 mọc, 12-28 cuộn dần, 29-40 đung đưa, 41-53 rã
	if v < 0.0:
		var a := int(w * 64.0)
		if a < 12:
			k = a
		elif a < 29:
			k = 12 + 16 - int((1.0 - pow(1.0 - (a - 12) / 17.0, 1.6)) * 17.0)
		else:
			k = 29 + int((w - m) * 14.0 + i * 3) % 12
		var c0 := maxf(t1, m + 29.0 / 64.0)
		var p := (t - c0) / maxf(0.1, tc - 0.05 - c0)
		if p > 0.0:
			k = 12 + int(pow(minf(1.0, p), 1.2) * sau)
	elif v < 0.07:
		k = 12 + int(sau * (1.0 - v / 0.07))
	elif v < 0.2:
		k = 29 + int(v * 40.0) % 12
	else:
		k = 41 + int((v - 0.2) * 19.0)
	var g := _dat(Vector2(c[0], c[1]))
	var co: float = c[2] / (0.58 if to else 0.34)
	var q := _tranh(g, 250.0 * c[2] / 0.6, 90.0)
	if k < 54:
		var rung := 2.0 / MX if v < 0.0 and t > tc - 0.12 and int(t * 60.0) % 2 else 0.0
		_dung("xi%d" % i, "kn_cu_xi0" if to else "kn_cu_xi5", maxi(0, k), q + Vector3(rung, 0, 0), co, co, c[3])
	if not to:
		return
	k = int(w * 30.0)
	if k < 12:
		_dung("mam%d" % i, "kn_cu_b5", k, q + Vector3(0, 0, 0.03), c[2] * 0.8, c[2] * 0.8)
	k = int((v - 0.03) * 22.0)
	if v >= 0.03 and k < 12:
		_dung("bung%d" % i, "kn_cu_b3" if i % 2 else "kn_cu_b5", k, q + Vector3(0, -14.0 / MY, 0.04), c[2] * 1.7, c[2] * 1.7)


# ---------------------------------------------------------------- 4. Đằng Hoa Tiễn: ngồi xích đu hoa tử đằng bắn ba mũi, mỗi chỗ buông một chùm hoa; mũi cuối đổ cả giàn hoa rồi rã thành mưa cánh

## [góc đu, phần đã lên ghế 0..1, dây đã thả 0..1]
func _du(x: float) -> Array:
	var a: float = moc[7]
	var e: float = moc[34]
	var m := [[0.0, -0.2], [a, -1.0], [a + 0.46, 1.0], [a + 0.88, -0.9], [tc + 0.10, 1.1], [e + 0.05, -0.1], [99.0, -0.1]]
	var g := 0.0
	for i in 6:
		if x < m[i + 1][0]:
			g = lerpf(m[i][1], m[i + 1][1], 0.5 - 0.5 * cos((x - m[i][0]) / (m[i + 1][0] - m[i][0]) * PI))
			break
	var n := smoothstep(0.08, a, x) * (1.0 - smoothstep(e, e + 0.22, x))
	return [g * DU_A, n, minf(1.0, x / 0.24) if x < e else maxf(0.0, 1.0 - (x - e) / 0.3)]


func _dang_hoa(delta: float) -> void:
	var b: Array = DH[mat]
	var u := t - tc
	if _mot_lan("vao"):
		tran.bui(goc)
		for i in 3:
			dg[["cum", i]] = _dat(Vector2(b[0][i][0], b[0][i][1]))
		cho = _dat(Vector2(b[1][0], b[1][1]))
	var s := _du(t)
	var day_: float = s[2]
	if day_ > 0.0:
		_toi(DU_L * sin(s[0]) * s[1] / MX, delta, 16.0)
	else:
		van = Vector3.ZERO
	cao = (DU_H + DU_L * (1.0 - cos(s[0]))) * s[1] / MY if _trong_chieu() else 0.0
	mien = t > 0.1 and s[1] > 0.02
	_nhin(huong * (1.6 if mat == "trai" else 2.2) if u < 1.0 else Vector3.ZERO)
	if day_ > 0.0:      # xích đu ở sau lưng người
		var ghe := _tay(Vector2(-2, -2.0 * (20.0 if u < 0.06 else 16.0) - (0.0 if cao > 0.09 else 10.0) - pow(1.0 - day_, 2.0) * 620.0), -0.14)
		if mat == "trai":
			var h := _lop("du", "kn_cu_dun", 0, ghe, Vector2(cos(s[0]) * ben, sin(s[0])), 1.0, 1.08)
			h.offset = Vector2(0, 523.0 * 0.5 - 7.0)
		else:
			_dung("du", "kn_cu_du", 0, ghe + Vector3(0, -22.0 / MY, 0), 1.0, 1.0 + 0.55 * sin(s[0]) * (1.0 if mat == "xuong" else -1.0))
	if t > moc[34] + 0.18 and _mot_lan("dap"):
		tran.bui(goc2)
	for i in 3:
		var v: float = t - moc[8 + 6 * i]
		var p: Vector3 = dg[["cum", i]]
		if v < 0.0:
			continue
		if _mot_lan("ban%d" % i):
			dg[["tu", i]] = _tay(b[2], _sat())
			tran.rung(0.08)
		_ban("ten%d" % i, "kn_cu_thoa", dg[["tu", i]], p + Vector3(0, 46.0 / MY if mat == "len" else 0.0, 0.04), v, TEN_H, 150.0, 0.3, 62.0)
		if v > TEN_H and _mot_lan("cham%d" % i):
			tran.rung(0.15)
			_vung(p, 1.8, 0.55, 0.0)
		_hoa("chum%d" % i, "kn_cu_chum5" if i == 1 else "kn_cu_chum0", p, b[0][i][2] / 0.72, v - TEN_H, u - 0.16 - 0.12 - 0.03 * i, 300.0, 60.0)
	if u < 0.0:
		return
	if _mot_lan("buong"):
		if _co_dich():      # giàn hoa cuối đổ xuống ngay con quái, nó đã nhích đi thì theo nó
			cho = MatCao.san(dich.position)
		dg["tu"] = _tay(b[2], _sat())
		tran.rung(0.25)
	_ban("lon", "kn_cu_thoal", dg["tu"], cho + Vector3(0, 46.0 / MY if mat == "len" else 0.0, 0.05), u, 0.16, 150.0, 0.5, 92.0)
	var w := u - 0.16
	var z: float = b[1][2] / 0.82
	_hoa("man0", "kn_cu_man0", _be(cho, Vector2(-14, -24)), z, w, w - 0.40, 330.0, 190.0)
	_hoa("man1", "kn_cu_man1", _be(cho, Vector2(14, 24)), z, w - 0.05, w - 0.46, 330.0, 190.0)
	if w > 0.24 and _mot_lan("do"):
		tran.rung(0.6)
		_den(cho + Vector3(0, 2.4, 0.9), 4.5, 9.0, 0.6)
		if _quet(3.8, 2.4, 5.0, "do"):
			_dung_hinh(0.05)
	if w > 0.70 and _mot_lan("mua"):
		_quet(4.0, 0.5, 0.0, "mua")
	for i in so_ngau.size():      # hoa nhỏ tung lên rồi lả tả rơi
		var r: Array = so_ngau[i]
		var v: float = w - 0.22 - 0.16 * r[2]
		var dai: float = 0.6 + 0.45 * r[3]
		if v < 0.0 or v >= dai:
			continue
		var k := 1.0 - exp(-v * 3.5)
		var g: float = r[0] * TAU
		var p := _be(cho, Vector2(cos(g) * (60.0 + 210.0 * r[1]) * k, 0.5 * sin(g) * (60.0 + 170.0 * r[1]) * k))
		p.y = goc.y + maxf(0.02, ((60.0 + 130.0 * r[4]) * k - 150.0 * v * v) / MY)
		_mo(_giua("canh%d" % i, "kn_cu_canh", (8 if i % 3 == 1 else 0) + int(v * 14.0 + i) % 8, _tranh(p)), (dai - v) / 0.18)


## Chùm hoa buông từ trên xuống; v: giây từ lúc buông, vo: giây từ lúc vỡ. cao_, rong: để né mặt người.
func _hoa(ten: String, tam: String, p: Vector3, z: float, v: float, vo: float, cao_: float, rong: float) -> void:
	if v < 0.0:
		return
	var k := mini(11, int(v * 40.0))
	if vo >= 0.0:
		k = 24 + int(vo * 22.0)
	elif v >= 0.3:
		k = 12 + int((v - 0.3) * 13.0) % 12
	if k < 38:
		_dung(ten, tam, k, _tranh(p, cao_ * z, rong * z), z, z)


# ---------------------------------------------------------------- 5. Vạn Diệp Triều Phong: bắn lên trời, tên rơi xuống mọc cây bạch quả khổng lồ, phất tay thì vạn lá lìa cành cuốn thành bão

func _van_diep() -> void:
	van = Vector3.ZERO
	var b: Array = VD[mat]
	var z: float = b[0][2]
	var u := t - tc
	var tp: float = moc[b[3]] + 0.10
	var w := t - tp
	var v := u - ROI
	mien = u > -0.5 and w < BAO
	if _mot_lan("vao"):
		cho = _dat(Vector2(b[0][0], b[0][1]))
	_nhin(huong * (2.0 if mat == "trai" else 2.8) if u > -0.3 and w < BAO + 0.3 else Vector3.ZERO)
	var dau_ := _tay(b[1], _sat())
	var hl: Vector2 = b[2]
	for i in 14:      # lá tụ về đầu cung thành mũi tên
		var s: Array = so_ngau[i]
		var x: float = (u + 0.46 - 0.16 * s[2]) / 0.30
		if x < 0.0 or x >= 1.0:
			continue
		var k := pow(1.0 - x, 1.6)
		var g: float = hl.angle() + (s[0] - 0.5) * 2.6 + k * 0.9
		var p: Vector3 = dau_ + Vector3(cos(g) * ben / MX, -sin(g) / MY, 0) * (50.0 + 70.0 * s[1]) * k
		_mo(_la_bay("tu%d" % i, 24, i, p, i * 0.8 + t * 7.0), x * 4.0)
	if u < 0.0:
		return
	if _mot_lan("buong"):
		goc = goc2
		if _co_dich():
			_ngam_lai()
			cho = MatCao.san(dich.position)
		tran.rung(0.2)
		dg["tu"] = dau_
		_den(dau_, 2.5, 5.0, 0.3)
	_ban("len", "kn_cu_tq", dg["tu"], dg["tu"] + Vector3(hl.x * ben / MX, -hl.y / MY, 0) * 900.0, u, 0.26, 230.0, 0.45, 60.0)
	_ban("roi", "kn_cu_tq", cho + (Vector3(430.0 / MX, 600.0 / MY, 0) if mat == "xuong" else Vector3(0, 620.0 / MY, 0)), cho + Vector3(0, 0.1, 0), v + 0.13, 0.13, 230.0, 0.5, 60.0)
	if v < 0.0:
		return
	if _mot_lan("cam"):
		tran.rung(0.5)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.0, 0.8), 4.5, 8.0, 0.5)
		_quet(2.4, 1.0, 0.0, "cam")
	if v > 0.35 and _mot_lan("moc"):
		tran.rung(0.3)
		_quet(3.2, 0.7, 0.0, "moc")
	for j in 5:
		if w > 0.06 + 0.15 * j and _mot_lan("bao%d" % j):
			tran.rung(0.2)
			_quet(4.2, 0.45, 0.0, "b%d" % j)
	if w >= BAO and _mot_lan("tan"):
		tran.rung(0.9)
		_den(cho + Vector3(0, 2.5, 0.9), 6.0, 11.0, 0.8)
		if _quet(4.6, 2.9, 5.0, "tan"):
			_dung_hinh(0.07)
	# vòng bão lá dưới đất
	var kx := z * (1.18 if w < 0.0 else 1.18 + 0.30 * minf(1.0, w / 0.4)) / 1.1
	var k := int(v * 30.0)
	if w >= BAO:
		k = 24 + int((w - BAO) * 24.0)
	elif v >= 0.4:
		k = 12 + int((v - 0.4) * 20.0) % 12
	if k < 35:
		_giua("vong", "kn_cu_bao", k, cho, kx, kx).material_override.set_shader_parameter("lui", 1.5)
	# cây bạch quả
	var c := v - 0.05
	if c >= 0.0 and w < 0.79:
		k = int(c * 42.0) if c < 0.45 else 19 + int((c - 0.45) * 12.0) % 16
		if w >= 0.0:
			k = 35 + mini(9, int(w * 17.0))
		var s := _dung("cay", "kn_cu_cay", k, _tranh(cho + Vector3(0, -14.0 * z / MY, 0), 490.0 * z, 230.0 * z), z / 0.85, z / 0.85)
		_mo(s, 1.0 - (w - 0.59) / 0.20 if w > 0.59 else 1.0)
	if w < 0.0:
		return
	for i in SO_LA:      # lá lìa cành cuốn vòng quanh thân cây, rồi văng ra
		var s: Array = so_ngau[i]
		var x: float = w - 0.30 * s[2]
		var vo: float = maxf(0.0, w - BAO - 0.10 * s[3])
		var dai: float = 0.40 + 0.25 * s[4]
		if x < 0.0 or vo >= dai:
			continue
		var g: float = s[0] * TAU + x * (4.6 + 1.6 * s[5])
		var vao := smoothstep(0.0, 0.35, x)
		var r: float = z * (70.0 + 190.0 * s[1]) * (0.45 + 0.55 * vao) + (60.0 + 130.0 * s[4]) * z * (1.0 - pow(1.0 - vo / dai, 2.0))
		var cao_: float = z * ((330.0 - 130.0 * s[1]) * (1.0 - vao) + vao * (20.0 + 270.0 * pow(s[3], 1.3) * (1.0 - 0.35 * s[1]))) * (1.0 - 0.55 * vo / dai)
		var p := _be(cho, Vector2(cos(g) * r, 0.5 * sin(g) * r)) + Vector3(0, cao_ / MY, 0)
		_mo(_la_bay("la%d" % i, (i % 4) * 8, i, _tranh(p), s[5] * TAU + t * (2.4 + 3.9 * s[2]) * (1.0 if i % 2 else -1.0)), minf(x / 0.08, (dai - vo) / 0.15))


func _la_bay(ten: String, dau_: int, i: int, p: Vector3, g: float) -> Sprite3D:
	g = snappedf(g, PI / 8.0)
	return _lop(ten, "kn_cu_lq", dau_ + int(t * 15.0 + i) % 8, p, Vector2(cos(g), sin(g)), 1.0, 1.08)
