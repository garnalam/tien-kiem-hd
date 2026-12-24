extends "res://chien_dau/chieu_giao.gd"
## Một lần ra chiêu 1-5 của Kim giáo nam. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_giao_nam.py); hình: tools/ghep_chieu.py.

const KHUNG := preload("res://chien_dau/kim_giao_kn.gd").CHIEU
const RONG := preload("res://chien_dau/kim_long_duong.gd").DUONG
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_gn_vn": Vector2i(6, 3), "kn_gn_vd": Vector2i(4, 4), "kn_gn_mui": Vector2i(6, 3),
	"kn_gn_ta": Vector2i(9, 3), "kn_gn_tb": Vector2i(9, 3), "kn_gn_tc": Vector2i(9, 3), "kn_gn_nut": Vector2i(5, 3),
	"kn_gn_lao": Vector2i(1, 1), "kn_gn_xoay": Vector2i(3, 3), "kn_gn_gio": Vector2i(6, 5), "kn_gn_vet": Vector2i(6, 3),
	"kn_gn_sao": Vector2i(6, 2), "kn_gn_vong": Vector2i(5, 4), "kn_gn_no": Vector2i(5, 4),
	"kn_gn_may": Vector2i(8, 4), "kn_gn_bung": Vector2i(5, 3), "kn_gn_vay": Vector2i(6, 3),
}
# khung đòn chạm: phóng người / dộng cán / bắt lại giáo / cắm giáo / chĩa giáo
const CHAM := [{"trai": 10, "xuong": 11, "len": 10}, {"trai": 7, "xuong": 9, "len": 8}, {"trai": 19, "xuong": 20, "len": 19},
	{"trai": 15, "xuong": 15, "len": 15}, {"trai": 13, "xuong": 15, "len": 12}]
const NGHI := [0.40, 0.62, 0.12, 0.45, 0.75]        # sau khi chạm bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [0.95, 1.75, 0.4, 1.1, 2.15]      # sau khi chạm hiệu ứng còn chạy tối đa bao lâu

# chiêu 1: quãng lướt (m), giây lướt, mũi giáo lúc phóng (trước mặt / phải, xuống), ba vòng mây (cách bao xa, cao, m), lúc mũi giáo tới từng vòng
const LUOT_XA := 5.0
const LUOT := 0.20
const MUI := {"trai": Vector2(94, -17), "xuong": Vector2(-2, 40), "len": Vector2(-1, -114)}
const VONG := {"trai": [4.1, 6.3, 8.5, 1.84], "xuong": [5.9, 8.5, 11.0, 1.75], "len": [5.65, 8.15, 10.6, 1.75]}
const TOI := [0.02, 0.095, 0.23]
# chiêu 2: chỗ cán chạm đất; các chùm giáo: hình, độ cao còn chìm, tới trước (m), lệch bên (m), đợt
const CAN := {"trai": Vector2(37, 0), "xuong": Vector2(-17, 1), "len": Vector2(-21, -4)}
const CHUM := {
	"trai": [["a", 4, 2.5, 0.0, 0], ["a", 3, 3.8, -1.1, 1], ["b", 3, 4.3, 1.1, 1], ["b", 0, 5.2, -2.0, 2], ["c", 0, 7.0, -0.1, 2], ["a", 0, 5.7, 2.3, 2]],
	"xuong": [["a", 4, 2.9, 0.0, 0], ["b", 3, 4.6, -1.2, 1], ["a", 3, 4.8, 1.2, 1], ["a", 0, 6.4, -2.2, 2], ["b", 0, 6.5, 2.2, 2], ["c", 0, 7.4, 0.0, 2]],
	"len": [["a", 4, 2.4, 0.0, 0], ["a", 3, 4.1, -1.2, 1], ["b", 3, 3.9, 1.2, 1], ["c", 0, 6.6, 0.0, 2], ["b", 0, 5.6, -2.2, 2], ["a", 0, 5.5, 2.2, 2]],
}
const DOT := [0.10, 0.26, 0.46]
# chiêu 3: khung buông giáo; tâm giáo lúc buông (cách chân bao xa m, sang phải điểm ảnh, cao điểm ảnh), lúc bắt (trước mặt / phải, xuống); độ vồng đường về (m)
const BUONG := {"trai": 7, "xuong": 8, "len": 9}
const TU := {"trai": Vector3(2.42, 0, 36), "xuong": Vector3(3.4, 16, 20), "len": Vector3(2.3, -10, 50)}
const VE := {"trai": Vector2(17, -58), "xuong": Vector2(-16, -47), "len": Vector2(8, -68)}
const VONG_VE := {"trai": 2.6, "xuong": -3.2, "len": 3.2}
const BAY := 0.26
const XOAY := 0.50
# chiêu 4: nhảy xa bao nhiêu nếu không có địch; mũi giáo lúc cắm, tâm vòng nổ (điểm ảnh từ chân)
const NHAY_XA := {"trai": 5.0, "xuong": 5.6, "len": 5.6}
const CAM := {"trai": Vector2(38, 2), "xuong": Vector2(0, 25), "len": Vector2(-12, -6)}
const TAM_NO := {"trai": Vector2(17, 0), "xuong": Vector2(0, 8), "len": Vector2(0, -4)}
const TROI := 16.6          # bay cao bao nhiêu thì khuất màn hình (m)
const VUT := 0.17           # giây vút lên
# chiêu 5: khung giơ giáo gọi rồng; rồng dài (điểm ảnh), trục thân ở hàng nào của ảnh
const GOI := 5
const RONG_DAI := 390.0
const RONG_TRUC := 46.0

var p_rong: PackedVector3Array      # đường bay của rồng, quãng đường trên màn hình tới từng điểm
var dai: PackedFloat32Array
var lung: Array
var day: MeshInstance3D
var vl_rong: Array = []
var w_huc := 0.0            # sau khi chĩa giáo bao lâu thì rồng húc trúng


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG


func _vao(cach: float) -> void:
	match so:
		0: xa = LUOT_XA
		2: xa = clampf(cach, 4.2, 8.5) if cach > 0.0 else 7.0
		3:
			xa = clampf(cach - 1.0, 3.0, 8.0) if cach > 0.0 else float(NHAY_XA[mat])
			cho = goc + huong * xa
		4:
			xa = clampf(cach, 5.0, 8.6) if cach > 0.0 else 7.2
			cho = goc + huong * xa


func _chay(delta: float) -> void:
	match so:
		0: _xuyen_van(delta)
		1: _thuong_anh()
		2: _hoi_thuong()
		3: _thien_truy(delta)
		4: _kim_long()


# ---------------------------------------------------------------- 1. Long Thương Xuyên Vân: lao cả người lẫn giáo xuyên qua ba vòng mây

func _quang_1(v: float) -> float:
	return xa * (1.0 - pow(1.0 - clampf((v - tc) / LUOT, 0.0, 1.0), 1.5))


func _xuyen_van(delta: float) -> void:
	var u := t - tc
	if u > 0.0 and u < LUOT + 0.05:
		_toi(_quang_1(t), delta)
	else:
		van = Vector3.ZERO
	mien = u > -0.05 and u < LUOT + 0.15
	if u < 0.0:
		goc = _cho_nguoi()
	elif _mot_lan("phong"):
		tran.bui(goc)
		tran.rung(0.25)
	if u > 0.0 and u < LUOT + 0.1:
		_bong_luot(delta, 0.04, 0.28, true)
	# vòng mây: nở ra báo đường đâm, mũi giáo tới thì bung thành cuộn mây; luôn ở sau người
	var tam := "kn_gn_vn" if mat == "trai" else "kn_gn_vd"
	for i in 3:
		var ten := "vong%d" % i
		var v := u + 0.50 - i * 0.12
		var w: float = u - TOI[i]
		var k := mini(7, int(v * 28.0)) if w < 0.0 else 8 + int(w * 17.0)
		if v < 0.0 or k > (16 if mat == "trai" else 15):
			_tat(ten)
			continue
		var p: Vector3 = goc + huong * VONG[mat][i] + Vector3(lech.x * ben * NX, VONG[mat][3], -0.12)
		var s := _lop(ten, tam, k, p, Vector2(ben, 0), 1.0, 1.12)
		if mat == "xuong":
			s.material_override.set_shader_parameter("lui", 1.5)
		if w >= 0.0 and _mot_lan(ten):
			tran.rung(0.18)
			if _vung(goc + huong * VONG[mat][i], 1.7, 0.6, 0.0, ten):
				_dung_hinh(0.02)
	if u < 0.0:
		return
	# mũi giáo xuyên tới đâu trúng tới đó
	if u < LUOT + 0.06:
		var l := _quang_1(t) + 3.0
		for q: Node3D in _quai():
			var v := q.position - goc
			v.y = 0.0
			var doc := v.dot(huong)
			if not da.has(q) and doc > -0.3 and doc < l and (v - huong * doc).length() < 1.2:
				da[q] = true
				if _trung(q, 1.9, huong * 7.0, true, 4.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.6)
					_dung_hinh(0.03)
	# gió rít quanh mũi giáo: theo giáo lúc lướt, lướt xong thì phóng tiếp ra trước rồi tan
	if _trong_chieu():
		goc2 = _cho_nguoi()
	var w := u - LUOT - 0.04
	var k := int(u * 24.0) % 8 if w < 0.0 else 8 + int(w * 22.0)
	if u < 0.02 or k > 17:
		_tat("mui")
		return
	var them := 0.0 if w < 0.0 else 1.6 * (1.0 - pow(1.0 - minf(1.0, w / 0.4), 2.0))
	var p := _diem(goc2, MUI[mat], -0.07, true) + huong * them
	var s := _lop("mui", "kn_gn_mui", k, p, d, 1.0, 1.15, 104.0 - 200.0)
	if w < 0.0:      # đuôi gió dài dần, mép so le
		_cat(s, p, -(60.0 + _quang_1(t) * _man(huong).length()))
		s.material_override.set_shader_parameter("rang", Vector2(45, 0))
	else:
		s.material_override.set_shader_parameter("cat", Vector4.ZERO)


# ---------------------------------------------------------------- 2. Bách Điểm Thương Ảnh: dộng cán giáo, bóng giáo mọc từ đất lên ba đợt

func _thuong_anh() -> void:
	van = Vector3.ZERO
	if _trong_chieu() and t < tc:
		goc2 = _cho_nguoi()
	var u := t - tc
	mien = u > -0.05 and u < 0.5
	if u < 0.0:
		return
	_vet_nut("nut", _diem(goc2, CAN[mat], 0.0), u, 3)
	if _mot_lan("dong"):
		tran.rung(0.4)
		tran.bui(goc2)
		_vung(goc2 + huong * 1.0, 2.2, 0.5, 0.0, "dong")
	var ds: Array = CHUM[mat]
	for i in ds.size():
		var c: Array = ds[i]
		var dot: int = c[4]
		var p: Vector3 = goc2 + huong * c[2] + _ngang() * c[3] + Vector3(lech.x * ben * NX, 0, 0)
		_vet_nut("nut%d" % i, p, u - DOT[dot] + 0.05, 1 if c[0] == "c" else maxi(3, c[1]))
		var v: float = u - DOT[dot] - (c[3] + 2.0) * 0.012
		var ch: int = c[1]
		var k := 8 - int(v * 42.0)
		if k <= ch:
			k = ch
			if ch == 0 and v >= 0.28:
				k = 9 + int((v - 0.28) * 20.0) + 1
			elif ch > 0 and v >= 0.40:
				k = ch + int((v - 0.40) * 24.0)
				if k > 8:
					k = 99
		var ten := "chum%d" % i
		if v < 0.0 or k > 25:
			_tat(ten)
			continue
		_neo(ten, "kn_gn_t" + c[0], k, p, Vector2(72, 144))
		if v > 0.05 and _mot_lan(ten):
			var cuoi := dot == 2
			if _vung(p, 1.9 if cuoi else 1.6, [0.8, 0.9, 1.7][dot], 7.0 if cuoi else 0.0, "dot%d" % dot, 3.0):
				_dung_hinh(0.03)
	for dot in 3:
		if u >= DOT[dot] + 0.04 and _mot_lan("rung%d" % dot):
			tran.rung([0.2, 0.28, 0.5][dot])
			_den(goc2 + huong * [2.5, 4.2, 6.2][dot] + Vector3(0, 1.4, 0.5), [2.5, 3.5, 5.0][dot], 6.0, 0.35)


## Vết nứt sáng dán trên đất; to: nứt rộng tới khung nào (1 rộng nhất).
func _vet_nut(ten: String, p: Vector3, v: float, to: int) -> void:
	var k := 8 - int(v * 34.0)
	if k <= to:
		k = to
		if v >= 0.42:
			if to < 2:
				k = 9 + int((v - 0.42) * 14.0)
			else:
				k = to + int((v - 0.42) * 16.0)
				if k > 8:
					k = 99
	if v < 0.0 or k > 13:
		_tat(ten)
	else:
		_neo(ten, "kn_gn_nut", k, p, Vector2(72, 38), true)


# ---------------------------------------------------------------- 3. Phi Long Hồi Thương: ném giáo, giáo xoay trong xoáy gió rồi lượn vòng về tay

func _hoi_thuong() -> void:
	van = Vector3.ZERO
	var t0: float = moc[BUONG[mat]]
	var u := t - t0
	if u < 0.0:
		goc = _cho_nguoi()
		return
	var tb := tc - t0
	var tren := Vector3(0, 30.0 * NY, 0)
	var dat := goc + huong * xa + Vector3(lech.x * ben * NX, 0, 0)
	var m: Vector3 = TU[mat]
	var dau := goc + huong * m.x + Vector3((m.y + lech.x * ben) * NX, m.z * NY, 0)
	if _mot_lan("nem"):
		tran.rung(0.2)
	# xoáy gió dẹt trên đất ở cuối đường bay
	var v := u - BAY + 0.10
	var n := int(v * 26.0)
	var k := n if n < 8 else 8 + (n - 8) % 12
	if v >= XOAY + 0.14:
		k = 20 + int((v - XOAY - 0.14) * 22.0)
	if v < 0.0 or k > 29:
		_tat("gio")
	else:
		_neo("gio", "kn_gn_gio", k, dat, Vector2(96, 64), true)
	if t >= tc:
		for ten: String in ["lao", "xoay", "xoay1", "xoay2", "vet"]:
			_tat(ten)
		if _mot_lan("bat"):
			tran.rung(0.15)
		return
	var p := _giao(u, tb, dau, dat + tren)
	# vệt gió sau giáo, chỉ dài tới chỗ buông tay
	var kv := int(u * 30.0) % 8 if u < BAY else 8 + int((u - BAY) * 30.0)
	if kv > 17:
		_tat("vet")
	else:
		var s := _lop("vet", "kn_gn_vet", kv, p + Vector3(0, 0, -0.03), d, 1.0, 1.15, -50.0)
		_cat(s, dau, 0.0)
	if u < BAY:
		_lop("lao", "kn_gn_lao", 0, p, d, 1.0, 1.0)
		for q: Node3D in _quai():
			var w := q.position - goc
			w.y = 0.0
			var doc := w.dot(huong)
			if not da.has(["di", q]) and doc > 0.0 and doc < (p - goc).dot(huong) + 1.2 and (w - huong * doc).length() < 1.1:
				da[["di", q]] = true
				if _trung(q, 1.1, huong * 2.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.5)
		return
	_tat("lao")
	for i in 3:
		var ten: String = ["xoay", "xoay1", "xoay2"][i]
		var w := u - i * 0.045
		if i > 0 and w <= BAY + XOAY:
			_tat(ten)
			continue
		var s := _neo(ten, "kn_gn_xoay", posmod(3 + int((w - tb) * 34.0), 9), _giao(w, tb, dau, dat + tren) + Vector3(0, 0, -0.04 * i), Vector2(88, 88))
		if i > 0:
			s.material_override.set_shader_parameter("bong", 1.0)
			s.material_override.set_shader_parameter("bong_mau", VANG)
			_mo(s, 0.5 - i * 0.14)
	if u < BAY + XOAY:
		var nhip := int((u - BAY) / 0.15)
		if _mot_lan("xoay%d" % nhip):
			tran.rung(0.12)
			if _vung(dat, 2.1, 0.5, 0.0):
				_den(dat + Vector3(0, 1.4, 0.5), 2.0, 4.0, 0.15)
			for q: Node3D in _quai():      # xoáy gió giữ chân
				if Vector2(q.position.x - dat.x, q.position.z - dat.z).length() < 2.1:
					q.troi_chan(0.3)
	else:
		for q: Node3D in _quai():
			if not da.has(["ve", q]) and Vector2(q.position.x - p.x, q.position.z - p.z).length() < 1.3:
				da[["ve", q]] = true
				if _trung(q, 1.2, -huong * 4.0, true, 4.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.5)


## Tâm cây giáo sau khi buông v giây.
func _giao(v: float, tb: float, dau: Vector3, cuoi: Vector3) -> Vector3:
	if v < BAY:
		return dau.lerp(cuoi, v / BAY)
	if v < BAY + XOAY:
		return cuoi
	var k := minf(1.0, (v - BAY - XOAY) / (tb - BAY - XOAY))
	k = k * k * (3.0 - 2.0 * k) * 0.5 + k * 0.5
	var ngang := _ngang() if mat == "trai" else Vector3.RIGHT
	return cuoi.lerp(_diem(goc, VE[mat], 0.08 if mat != "len" else -0.08), k) + ngang * VONG_VE[mat] * 4.0 * k * (1.0 - k)


# ---------------------------------------------------------------- 4. Thiên Thương Trụy: vút khỏi màn hình, từ trên trời lao đầu xuống cắm giáo

func _quang_4(v: float) -> float:
	var len_: float = moc[7] + VUT
	var xuong: float = moc[10]
	var cheo := minf(xa, 5.0) if mat == "trai" else 0.0      # đánh ngang thì lao chéo xuống
	if v < xuong:
		return (xa - cheo) * clampf((v - len_) / (xuong - len_), 0.0, 1.0)
	return xa - cheo * (1.0 - clampf((v - xuong) / (tc - xuong), 0.0, 1.0))


## Sao băng sau lưng người, quanh giáo: mũi ở p, xoay g (radian, 0 = đâm thẳng xuống).
func _sao(k: int, p: Vector3, g: float) -> void:
	var s := _neo("sao", "kn_gn_sao", k, p, Vector2(40, 158))
	s.global_transform = Transform3D(Basis(Vector3(cos(g) * ben * 0.88, sin(g) * 1.05, 0), Vector3(-sin(g) * ben * 0.88, cos(g) * 1.05, 0), Vector3.BACK), p)


func _thien_truy(delta: float) -> void:
	var len_: float = moc[7]
	if t > len_ and t < tc + 0.04:
		_toi(_quang_4(t), delta)
	else:
		van = Vector3.ZERO
	var xuong: float = moc[10]
	mien = t > len_ - 0.05 and t < tc + 0.3
	var cao_cu := cao      # người đang vẽ ở độ cao của nhịp trước
	cao = 0.0
	an = false
	if t >= len_ and t < xuong:
		var k := (t - len_) / VUT
		cao = TROI * pow(k, 1.3) if k < 1.15 else TROI
		an = k > 1.15
		if _mot_lan("nhun"):
			tran.bui(goc)
			tran.rung(0.35)
	elif t >= xuong and t < tc:
		cao = TROI * (1.0 - (t - xuong) / (tc - xuong))
	var u := t - tc
	var tam := _diem(cho, TAM_NO[mat], 0.0)
	# vòng ngắm vàng trên đất báo chỗ rơi
	var v := t - len_ - 0.10
	var n := int(v * 34.0)
	if v > 0.0 and u < 0.10:
		_neo("vong", "kn_gn_vong", n if n < 8 else 8 + int(v * 26.0) % 12, tam, Vector2(96, 58), true)
	else:
		_tat("vong")
	var g := 0.0
	if mat == "trai":
		g = atan2(minf(xa, 5.0) * _man(huong).length() * NY, TROI)
	if t >= len_ and t < xuong and not an:
		_sao(int(t * 30.0) % 3, _cho_nguoi() + Vector3(0, cao_cu + 95.0 * NY, -0.06), PI)
	elif t >= xuong and t < tc:
		_sao(int(t * 30.0) % 3, _diem(_cho_nguoi(), CAM[mat] + Vector2({"trai": -3.0, "xuong": 0.0, "len": 12.0}[mat], -15), -0.06) + Vector3(0, cao_cu, 0), g)
	elif u >= 0.0 and int(u * 24.0) < 9:
		_sao(3 + int(u * 24.0), _diem(cho, CAM[mat], -0.06), g)
	else:
		_tat("sao")
	if u < 0.0:
		return
	if _mot_lan("cam"):
		tran.rung(0.8)
		tran.bui(cho)
		_den(tam + Vector3(0, 1.8, 0.8), 6.0, 8.0, 0.5)
		if _vung(tam, 3.5, 3.6, 9.0):
			_dung_hinh(0.08)
	# vương miện lưỡi sáng: nửa sau mọc sau lưng người, nửa trước mọc trước chân người
	var k := int(u * 38.0)
	if k > 7:
		k = 7 if u < 8.0 / 38.0 + 0.10 else 8 + int((u - 8.0 / 38.0 - 0.10) * 17.0)
	if k > 19:
		_tat("no")
		_tat("no2")
		return
	var y := tam.y / NY
	_neo("no", "kn_gn_no", k, tam + Vector3(0, 0, -0.12), Vector2(120, 127)).material_override.set_shader_parameter("cat", Vector4(0, 1.0 / NY, 0, y - 0.7))
	var p2 := _gan(tam, 1.4)
	_neo("no2", "kn_gn_no", k, p2, Vector2(120, 127)).material_override.set_shader_parameter("cat", Vector4(0, -1.0 / NY, 0, -p2.y / NY - 0.7))


# ---------------------------------------------------------------- 5. Kim Long Phá Thiên: rồng vàng trồi từ vòng mây, quấn quanh người, lao húc rồi vút lên trời

## Đặt đường bay vào cảnh: xoay theo hướng đánh thật, kéo dài hay rút ngắn cho tới đúng con địch.
func _ve_duong() -> void:
	var b: Dictionary = RONG[mat]
	var pha := Vector3(huong.z, 0, -huong.x)      # trục "phải" của đường bay
	if mat == "len":
		pha = -pha
	elif mat == "trai":
		pha = Vector3(-huong.z * ben, 0, huong.x * ben)
	lung = b.lung
	var chan_ := goc + Vector3(lech.x * ben * NX, 0, 0)
	dai.append(0.0)
	for i in b.diem.size():
		var q: Vector3 = b.diem[i]
		var truoc := q.x if mat == "trai" else q.z if mat == "xuong" else -q.z
		if i > b.roi:
			truoc *= lerpf(1.0, xa / 7.2, smoothstep(0.0, 1.0, minf(1.0, (i - b.roi) / float(b.huc - b.roi))))
		p_rong.append(chan_ + huong * truoc + pha * (q.z if mat == "trai" else q.x) + Vector3(0, q.y, 0))
		if i > 0:
			dai.append(dai[i - 1] + _man(p_rong[i] - p_rong[i - 1]).length())
	for i in 400:
		w_huc = i * 0.005
		if _dau_rong(tc + 0.02 + w_huc) >= dai[b.huc]:
			break


func _o_duong(s: float) -> int:
	return clampi(dai.bsearch(s), 1, dai.size() - 1)


func _tai(s: float) -> Vector3:
	var i := _o_duong(s)
	return p_rong[i - 1].lerp(p_rong[i], clampf((s - dai[i - 1]) / maxf(dai[i] - dai[i - 1], 0.001), 0.0, 1.0))


## Đầu rồng đi được bao xa trên đường bay (điểm ảnh).
func _dau_rong(v: float) -> float:
	var tr: float = moc[GOI] + 0.14
	var roi_: float = dai[RONG[mat].roi]
	var v0 := roi_ / (tc + 0.02 - tr)
	var w := v - tc - 0.02
	if w < 0.0:
		return v0 * (v - tr)
	return roi_ + v0 * w + pow(minf(w, 0.28), 2.0) * 1000.0 + maxf(0.0, w - 0.28) * 560.0


func _kim_long() -> void:
	van = Vector3.ZERO
	var tg: float = moc[GOI]
	mien = t > tg and t < tc + 0.6
	if t < tg:
		goc = _cho_nguoi()
		return
	if _mot_lan("goi"):
		cho = goc + huong * xa
		_ve_duong()
		tran.rung(0.2)
	# vòng mây hai đầu rồng dưới chân
	var v := t - tg - 0.02
	var e := t - tc - 0.12
	var k := int(v * 30.0)
	if k > 7:
		k = 8 + int((v - 8.0 / 30.0) * 22.0) % 12 if e < 0.0 else 20 + int(e * 20.0)
	if v < 0.0 or k > 30:
		_tat("may")
	else:
		_neo("may", "kn_gn_may", k, goc + Vector3(lech.x * ben * NX, 0, 0), Vector2(104, 66), true)
	var s := _dau_rong(t)
	_ve_rong(s)
	if s > 0.0 and _mot_lan("troi_len"):
		tran.rung(0.35)
		tran.bui(goc)
		_den(goc + Vector3(0, 1.6, 0.8), 4.0, 7.0, tc - t + 0.3)
	if s > 60.0 and t < tc and _mot_lan("quan%d" % int((t - tg) / 0.3)):      # rồng quấn: hất văng con áp sát
		_vung(goc, 2.7, 0.35, 0.0)
	var u := t - tc - 0.02 - w_huc
	if t > tc and u < 0.0:      # rồng lao: quét qua con nào trúng con đó
		var dau := _tai(s)
		for q: Node3D in _quai():
			if not da.has(["lao", q]) and Vector2(q.position.x - dau.x, q.position.z - dau.z).length() < 1.5:
				da[["lao", q]] = true
				_trung(q, 0.8, huong * 5.0)
	if u < 0.0:
		return
	if _mot_lan("huc"):
		tran.rung(1.0)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.5, 0.8), 7.0, 10.0, 0.7)
		for q: Node3D in _quai():
			var w := q.position - cho
			w.y = 0.0
			w -= huong * clampf(w.dot(huong), -1.5, 0.0)      # con đứng ngay trước chỗ húc cũng trúng
			if w.length() < 3.8 and _trung(q, 4.4, (w.normalized() if w.length() > 0.2 else huong) * 5.0, true, 11.0):
				tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.8)
		_dung_hinh(0.07)
	# mây cuộn bung ở chỗ húc
	var cho2 := cho + Vector3(lech.x * ben * NX, 0, 0.1 if mat != "len" else -0.1)
	k = int(u * 40.0)
	if k > 4:
		k = 4 if u < 0.225 else 5 + int((u - 0.225) * 13.0)
	if k > 12:
		_tat("bung")
	else:
		_neo("bung", "kn_gn_bung", k, cho2, Vector2(115, 113))
	# vảy vàng rơi dần từ trên xuống
	var z := u - 0.30
	k = int(z * 13.0)
	if z <= 0.0 or k > 16:
		_tat("vay")
		return
	var vy := _neo("vay", "kn_gn_vay", k, cho2 + Vector3(0, 0, 0.05), Vector2(96, 168))
	vy.material_override.set_shader_parameter("cat", Vector4(0, 1.0 / NY, 0, cho2.y / NY + 168.0 - z * 800.0) if z < 0.32 else Vector4.ZERO)
	vy.material_override.set_shader_parameter("rang", Vector2(0, 48))
	if _mot_lan("vay_roi"):
		_vung(cho, 4.0, 1.0, 0.0)


## Uốn ảnh con rồng theo đường bay; s: đầu rồng đang ở quãng nào. Đoạn đầu đường còn dưới đất thì chỉ hiện phần nhô lên.
func _ve_rong(s: float) -> void:
	if day == null:
		day = MeshInstance3D.new()
		day.mesh = ImmediateMesh.new()
		day.top_level = true
		day.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		day.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		for i in 2:
			var vl := ShaderMaterial.new()
			vl.shader = DUNG_HINH.SHADER
			vl.set_shader_parameter("anh", load("res://chien_dau/kn_gn_rong.png"))
			vl.set_shader_parameter("phat", 1.08)
			vl_rong.append(vl)
		vl_rong[0].set_shader_parameter("cat", Vector4(0, 1, 0, 0.0))
		add_child(day)
	var m: ImmediateMesh = day.mesh
	m.clear_surfaces()
	day.visible = s > 6.0 and s < dai[-1] + RONG_DAI - 6.0
	if not day.visible:
		return
	var k := int(t * 16.0) % 8
	var o := Vector2(k % 2, floorf(k / 2.0))
	for phan in 2:      # 0: đoạn trồi lên khỏi đất, 1: phần còn lại
		var tu := maxf(maxf(0.0, s - RONG_DAI), 150.0 if phan == 1 else 0.0)
		var het := minf(minf(s, dai[-1]), 150.0 if phan == 0 else INF)
		if het - tu < 2.0:
			continue
		var so_doan := ceili((het - tu) / 4.0)
		m.surface_begin(Mesh.PRIMITIVE_TRIANGLES, vl_rong[phan])
		var truoc: Array = []
		for i in so_doan + 1:
			var g := lerpf(tu, het, i / float(so_doan))
			var p := _tai(g)
			var h := _man(_tai(minf(dai[-1], g + 8.0)) - _tai(maxf(0.0, g - 8.0))).normalized()
			h.x *= ben
			var n: Vector2 = Vector2(-h.y, h.x) * lung[_o_duong(g)]
			var ra := Vector3(n.x * ben * NX, n.y * NY, 0)
			var x := clampf(RONG_DAI - (s - g), 0.5, RONG_DAI - 0.5)
			var nay: Array = [[p + ra * RONG_TRUC, Vector2(x, 0.5)], [p, Vector2(x, RONG_TRUC)], [p + ra * (RONG_TRUC - 96.0), Vector2(x, 95.5)]]
			if i > 0:
				for j in 2:
					for c: Array in [truoc[j], nay[j], truoc[j + 1], nay[j], nay[j + 1], truoc[j + 1]]:
						m.surface_set_uv((c[1] + o * Vector2(RONG_DAI, 96)) / Vector2(RONG_DAI * 2.0, 384))
						m.surface_add_vertex(c[0])
			truoc = nay
		m.surface_end()
