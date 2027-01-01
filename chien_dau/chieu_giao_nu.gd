extends "res://chien_dau/chieu_giao.gd"
## Một lần ra chiêu 1-5 của Kim giáo nữ. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_giao_nu.py); hình: tools/ghep_chieu.py.

const KHUNG := preload("res://chien_dau/kim_giao_nu_kn.gd").CHIEU
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_gu_canh_b": Vector2i(8, 2), "kn_gu_canh_t": Vector2i(8, 3), "kn_gu_vong1": Vector2i(5, 3),
	"kn_gu_duoi_b": Vector2i(5, 4), "kn_gu_duoi_t": Vector2i(5, 4), "kn_gu_long": Vector2i(4, 2), "kn_gu_cham": Vector2i(5, 2),
	"kn_gu_ung_b": Vector2i(5, 3), "kn_gu_ung_x": Vector2i(5, 3), "kn_gu_ung_l": Vector2i(5, 3), "kn_gu_cao": Vector2i(3, 2), "kn_gu_dau": Vector2i(5, 4),
	"kn_gu_nhan_b": Vector2i(6, 1), "kn_gu_nhan_x": Vector2i(6, 1), "kn_gu_nhan_l": Vector2i(6, 1),
	"kn_gu_bien_b": Vector2i(4, 2), "kn_gu_bien_x": Vector2i(4, 2), "kn_gu_bien_l": Vector2i(4, 2),
	"kn_gu_cam": Vector2i(5, 4), "kn_gu_dat": Vector2i(3, 3), "kn_gu_no": Vector2i(5, 3),
	"kn_gu_ph_b": Vector2i(7, 6), "kn_gu_ph_x": Vector2i(7, 6), "kn_gu_ph_l": Vector2i(7, 6),
	"kn_gu_bung": Vector2i(6, 3), "kn_gu_tia5": Vector2i(5, 3), "kn_gu_vong5": Vector2i(5, 2),
}
const DUOI := {"trai": "b", "xuong": "x", "len": "l"}
# khung đòn chạm: đáp đất / vung giáo / đâm ngược / chém xuống / phóng giáo
const CHAM := [{"trai": 13, "xuong": 15, "len": 13}, {"trai": 21, "xuong": 23, "len": 19}, {"trai": 7, "xuong": 6, "len": 5},
	{"trai": 16, "xuong": 13, "len": 18}, {"trai": 11, "xuong": 15, "len": 15}]
const NGHI := [0.40, 0.45, 0.75, 0.55, 0.75]        # sau khi chạm bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [0.85, 1.15, 2.0, 1.75, 1.6]      # sau khi chạm hiệu ứng còn chạy tối đa bao lâu
const MX := 54.5            # một mét trên ảnh động duyệt: ngang, sâu, cao (một điểm ảnh của hình = 2)
const MZ := 29.7
const MY := 45.7

# chiêu 1: khung rời đất, khung dang cánh, gốc cánh lúc dang / lúc quỳ, mũi giáo lúc quỳ; nhấc cao lúc lượn (điểm ảnh)
const XV := {"trai": [8, 12, Vector2(-9, -47), Vector2(-9, -34), Vector2(44, 6)], "xuong": [8, 14, Vector2(0, -62), Vector2(0, -46), Vector2(3, 30)], "len": [7, 11, Vector2(0, -56), Vector2(0, -42), Vector2(0, -60)]}
const LUON := 34.0
const LAO := 0.10
# chiêu 2: khung xòe đuôi công, gốc đuôi; mỗi lông: hướng trên quạt (độ, 0 = dựng đứng), góc lệch khi tới đất (độ), trễ, bay xa (m)
const LC := {"trai": [9, Vector2(-10, -26)], "xuong": [11, Vector2(0, -34)], "len": [7, Vector2(0, -36)]}
const TIA := {
	"trai": [[-78, 20, 0.0, 5.4], [-64, -14, 0.03, 6.2], [-50, 8, 0.06, 7.0], [-36, -26, 0.10, 5.6], [-22, 26, 0.13, 6.2], [-8, -4, 0.16, 7.2], [6, 14, 0.20, 6.6], [-30, 2, 0.24, 5.0]],
	"xuong": [[-84, -27, 0.0, 5.2], [84, 27, 0.03, 5.2], [-68, -18, 0.07, 6.4], [68, 18, 0.10, 6.4], [-52, -9, 0.15, 5.4], [52, 9, 0.18, 5.4], [-40, -3, 0.23, 7.0], [40, 6, 0.26, 6.8]],
	"len": [[-70, -27, 0.0, 5.2], [70, 27, 0.03, 5.2], [-50, -17, 0.07, 6.4], [50, 17, 0.10, 6.4], [-32, -9, 0.14, 5.4], [32, 9, 0.17, 5.4], [-14, -3, 0.21, 7.0], [14, 4, 0.24, 6.6]],
}
const LONG_GIUA := 5.9      # giữa chùm lông cách người bao xa trong ảnh động duyệt
const TIA_BAY := 0.34
# chiêu 3: khung đưa tay đón ưng, khung hạ tay, mũi giáo, chỗ ưng đậu trên tay
const HT := {"trai": [17, 26, Vector2(62, -32), Vector2(33, -42)], "xuong": [13, 24, Vector2(4, 26), Vector2(34, -37)], "len": [15, 25, Vector2(-2, -70), Vector2(33, -45)]}
const UNG_DI := 0.50
const UNG_NGHI := 0.17
# chiêu 4: khung chỉ trời, độ cao đàn nhạn, nhạn hóa giáo mấy khung; chữ V: (tới trước m, lệch bên m)
const TT := {"trai": [6, 320.0, 6], "xuong": [6, 420.0, 7], "len": [7, 330.0, 5]}
const VV := {"trai": [[7.4, 0.0], [5.4, -1.6], [5.4, 1.6], [3.4, -3.2], [3.4, 3.2]], "xuong": [[7.0, 0.0], [5.2, -1.7], [5.2, 1.7], [3.4, -3.4], [3.4, 3.4]], "len": [[7.0, 0.0], [5.2, -1.7], [5.2, 1.7], [3.4, -3.4], [3.4, 3.4]]}
# chiêu 5: lòng bàn tay, chỗ phượng vỗ cánh trên đầu (số đo ảnh động), xa (m), số khung tụ / lao, giây lao
const KP := {"trai": [Vector2(20, -66), Vector2(-30, -330), 7.0, 10, 16], "xuong": [Vector2(30, -62), Vector2(0, -330), 8.6, 11, 15], "len": [Vector2(24, -50), Vector2(0, -340), 7.6, 11, 15]}
const KP_LAO := {"trai": 0.42, "xuong": 0.46, "len": 0.42}


var xa_long := LONG_GIUA     # chiêu 2: giữa chùm lông rơi cách người bao xa


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG
	gan_sat = []


func _vao(cach: float) -> void:
	match so:
		0: xa = clampf(cach - 1.1, 0.0, 8.5) if cach > 0.0 else 5.0
		2: xa = minf(cach, 9.0) * 7.0 / (6.2 if mat == "trai" else 7.0) if cach > 0.0 else 7.0      # cú cào thứ hai trúng ngay con quái
		3: xa = minf(cach, 10.0) if cach > 0.0 else 5.4
		4: xa = minf(cach, 10.0) if cach > 0.0 else float(KP[mat][2])
	cho = goc + huong * xa


func _chay(delta: float) -> void:
	for s: Sprite3D in hinh.values():
		s.visible = false
	if _trong_chieu():
		goc2 = _cho_nguoi()
	match so:
		0: _xuyen_van(delta)
		1: _long_cong()
		2: _hoi_thuong(delta)
		3: _thien_truy()
		4: _kim_phuong()


## Một điểm trên màn hình cách chân g bao nhiêu (số đo ảnh động: x về phía trước / phải, y xuống), đặt ở mặt phẳng sâu hơn g z mét.
func _mh(g: Vector3, p: Vector2, z: float) -> Vector3:
	return g + Vector3((p.x + lech.x * 2.0) * ben / MX, (z * MZ - p.y) / MY, z)


## Chỗ trên mặt đất -> số đo màn hình tính từ chân g.
func _tren_man(g: Vector3, q: Vector3) -> Vector2:
	return Vector2((q.x - g.x) * ben * MX, (q.z - g.z) * MZ)


## Hình đặt giữa tâm tại p; lat: soi gương.
func _giua(ten: String, tam: String, k: int, p: Vector3, lat := false) -> Sprite3D:
	return _lop(ten, tam, k, p, Vector2(-ben if lat else ben, 0), 1.0, 1.08)


## Bóng vàng mờ kéo theo sau.
func _bong_mo(s: Sprite3D, con: float) -> void:
	s.material_override.set_shader_parameter("bong", 1.0)
	s.material_override.set_shader_parameter("bong_mau", VANG)
	_mo(s, con)


func _cong(a: Vector2, b: Vector2, c: Vector2, k: float) -> Vector2:
	return a * (1.0 - k) * (1.0 - k) + b * 2.0 * k * (1.0 - k) + c * k * k


## Hướng đi trên đường cong (x phải, y lên, đã tính bên trái / phải).
func _cong_huong(a: Vector2, b: Vector2, c: Vector2, k: float) -> Vector2:
	var v := (b - a) * (1.0 - k) + (c - b) * k
	return Vector2(v.x * ben, -v.y).normalized()


## Nhiều lông / nhiều giáo rơi cùng chỗ: mỗi con chỉ ăn tối đa hai phát.
func _vung2(tam: Vector3, rong: float, nhan: float, hat: float) -> bool:
	var trung := false
	for q: Node3D in _quai():
		var w := _lech_don(q, tam)
		if w.length() > rong or da.get(["x2", q], 0) >= 2:
			continue
		da[["x2", q]] = da.get(["x2", q], 0) + 1
		if _trung(q, nhan, huong * (2.0 if hat > 0.0 else 0.4), hat > 0.0, hat):
			trung = true
	return trung


# ---------------------------------------------------------------- 1. Long Thương Xuyên Vân: lộn lên không, dang cánh hạc lượn rồi bổ xuống

func _xuyen_van(delta: float) -> void:
	var b: Array = XV[mat]
	var t0: float = moc[b[0]]
	var u := t - tc
	var quang := 0.0
	var cao_cu := cao
	cao = 0.0
	if t >= t0 and t < tc - LAO:
		var k := (t - t0) / (tc - LAO - t0)
		quang = 0.62 * (1.0 - pow(1.0 - k, 1.6))
		cao = LUON * sin(minf(1.0, k * 1.5) * PI * 0.5) * NY
	elif t >= tc - LAO and u < 0.0:
		var k := (u + LAO) / LAO
		quang = 0.62 + 0.38 * k
		cao = LUON * (1.0 - k * k) * NY
	elif u >= 0.0:
		quang = 1.0
	if t >= t0 and u < 0.05:
		_toi(quang * xa, delta)
	else:
		van = Vector3.ZERO
	mien = t > t0 - 0.05 and u < 0.25
	if t < t0:
		goc = _cho_nguoi()
		return
	if _mot_lan("nhay"):
		tran.bui(goc)
		tran.rung(0.15)
	if u > -LAO and u < 0.02:
		_bong_luot(delta, 0.03, 0.25, true)
	if u < 0.0:
		for q: Node3D in _quai():      # lượn qua đầu con nào thì cánh quạt trúng con đó
			if not da.has(["luon", q]) and Vector2(q.position.x - goc2.x, q.position.z - goc2.z).length() < 1.5:
				da[["luon", q]] = true
				_trung(q, 0.8, huong * 1.0)
	elif u > 0.03 and _mot_lan("dap"):      # chờ khung quỳ hiện ra rồi mới khựng hình
		tran.rung(0.6)
		tran.bui(goc2)
		_den(goc2 + huong + Vector3(0, 1.5, 0.6), 4.0, 6.0, 0.35)
		if _vung(goc2 + huong * 1.1, 2.5, 2.0, 5.0):
			_dung_hinh(0.05)
	if u > 0.10 and _mot_lan("quat"):
		_vung(goc2, 3.3, 0.8, 0.0)
	# vòng lông vũ dạt ra trên đất
	if u >= 0.0:
		var k := int(u * 40.0)
		if k > 3:
			k = 4 + maxi(0, int((u - 0.13) * 18.0))
		if k < 15:
			var m: Vector2 = b[4]
			_neo("vong", "kn_gu_vong1", k, _mh(goc2, Vector2(m.x, m.y * 0.8), 0.0), Vector2(120, 72), true)
	# đôi cánh hạc
	var v: float = t - moc[b[1]]
	if v < 0.0:
		return
	var ngang := mat == "trai"
	var dap := 2 if ngang else 3
	var r: Vector2 = b[2]
	var k := mini(7, int(v * 46.0))
	if u >= 0.0:
		r = b[3]
		var j := int(floorf((u - dap / 26.0 - 0.10) * 15.0))
		k = 8 + mini(dap - 1, int(u * 26.0))
		if int(u * 26.0) >= dap and j >= 0:
			k = 8 + dap + j
			if ngang:
				r.y += 14.0
			if j >= (6 if ngang else 12):
				return
	var truoc := mat == "len" and u < 0.0      # nhìn từ sau lưng: cánh đè lên lưng lúc lượn
	_neo("canh", "kn_gu_canh_b" if ngang else "kn_gu_canh_t", k, _mh(goc2, r * 2.0, 0.12 if truoc else -0.12) + Vector3(0, cao_cu, 0), Vector2(147, 120) if ngang else Vector2(102.5, 104))


# ---------------------------------------------------------------- 2. Bách Điểm Thương Ảnh: đuôi công xòe sau lưng, vung giáo thì lông công bắn ra trước

func _long_cong() -> void:
	van = Vector3.ZERO
	var b: Array = LC[mat]
	var v: float = t - moc[b[0]]
	var u := t - tc
	mien = u > -0.05 and u < 0.45
	if v < 0.0:
		return
	var r: Vector2 = b[1]
	var ngang := mat == "trai"
	var k := int(v * 22.0)
	if k > 7:
		k = 8 + int((v - 8.0 / 22.0) * 12.0) % 8
	if u >= 0.0:
		k = 16 + int(u * 26.0)
	if k < 19:
		_neo("duoi", "kn_gu_duoi_b" if ngang else "kn_gu_duoi_t", k, _mh(goc2, r * 2.0, -0.12), Vector2(146.5, 146.5) if ngang else Vector2(102.5, 141))
	if _mot_lan("xoe"):
		tran.rung(0.12)
		_den(goc2 + Vector3(0, 2.2, 0.6), 2.5, 5.0, tc - t + 0.1)
	if u < 0.0:
		return
	if _mot_lan("vung"):
		tran.rung(0.35)
		cho = goc2
		xa_long = minf(_nham_lai(), 10.0) if _co_dich() else LONG_GIUA
		_vung(goc2 + huong * minf(1.3, xa_long), 2.2, 1.0, 0.0)
	if u > 0.22 and _mot_lan("quet"):      # cả chùm lông quét qua hình quạt trước mặt
		for q: Node3D in _quai():
			var w := (_ao(q) - cho) * Vector3(1, 0, 1)
			if w.length() < maxf(7.6, xa_long + 1.2) and (w.length() < 0.6 or w.normalized().dot(huong) > 0.8):
				_trung(q, 0.7, huong * 1.0)
	var rr := (112.0 if ngang else 100.0) * 1.6
	var o := r * 2.0
	var ds: Array = TIA[mat]
	for i in ds.size():
		var c: Array = ds[i]
		var w: float = u - c[2]
		if w < 0.0:
			continue
		var a := deg_to_rad(c[0])
		var g := deg_to_rad(c[1])
		var xa_: float = c[3]
		var dat := cho + huong * _dat_lai(xa_ * cos(g), LONG_GIUA, xa_long, 1.6) + _ngang() * xa_ * sin(g)      # chùm lông cắm quanh con quái
		var p0 := Vector2(o.x + sin(a) * rr, o.y - cos(a) * rr)
		var p2 := _tren_man(cho, dat) + Vector2(0, -8)
		var p1 := Vector2(p0.x * 0.5 + p2.x * 0.5 + signf(c[0]) * 26.0, p0.y * 0.6 + p2.y * 0.4)
		if ngang:
			p1 = Vector2(p0.x * 0.4 + p2.x * 0.6, minf(p0.y, o.y - rr * 0.75) - 10.0)
		elif mat == "xuong":
			p1 = Vector2(p0.x + signf(c[0]) * 46.0, p0.y * 0.55 + p2.y * 0.45)
		if w < TIA_BAY:
			k = 0
			var q := pow(w / TIA_BAY, 1.5)
			var z := -0.12 if w < TIA_BAY * 0.6 else lerpf(0.12 if mat != "len" else -0.12, dat.z - cho.z, q)      # mới rời quạt thì còn ở sau lưng
			var h := _cong_huong(p0, p1, p2, q)
			if q < 0.12:
				h = Vector2(sin(a) * ben, cos(a)).slerp(h, q / 0.12)
			_lop("tia%d" % i, "kn_gu_long", int(w * 30.0 + i * 3) % 8, _mh(cho, _cong(p0, p1, p2, q), z), h, 1.0, 1.1, -38.0)
			continue
		if _mot_lan("tia%d" % i):
			tran.rung(0.14)
			if _vung2(dat, 1.7, 0.75, 4.0 if i > 5 else 0.0):
				_dung_hinh(0.02)
		k = int((w - TIA_BAY) * 20.0)
		if k < 10:
			_giua("cham%d" % i, "kn_gu_cham", k, _mh(cho, p2, dat.z - cho.z + 0.05), i % 2 == 1)


# ---------------------------------------------------------------- 3. Phi Long Hồi Thương: giả lui rồi đâm ngược, ưng bạc cào hai lượt, ưng nhỏ bay về đậu tay

func _hoi_thuong(delta: float) -> void:
	var b: Array = HT[mat]
	var u := t - tc
	var kb: int = CHAM[2][mat]
	if u < 0.0:
		_toi(-0.9 * clampf((t - moc[1]) / (moc[kb - 1] - moc[1]), 0.0, 1.0), delta, 20.0)
	elif u < 0.12:
		_toi(-0.9 + 1.7 * minf(1.0, u / 0.07), delta, 20.0)
	else:
		van = Vector3.ZERO
	mien = u > -0.10 and u < 0.35
	if u < 0.0:
		return
	if u > 0.03 and _mot_lan("dam"):
		tran.rung(0.35)
		tran.bui(goc2)
		if _vung(goc + huong * 2.2, 1.9, 1.1, 0.0):
			_dung_hinh(0.04)
	var co := xa / 7.0
	var ra := _tren_man(goc, goc + huong)      # 1 m về phía trước trên màn hình
	var mui: Vector2 = b[2]
	var trai := mat == "trai"
	var w := u - 0.02
	var p0 := ra * 0.8 + mui * 2.0 + (Vector2(30, 0) if trai else Vector2(0, 24.0 * signf(huong.z)))
	var p2 := ra * xa * (1.0 if trai else 1.057) + Vector2(0, -20.0 if mat == "xuong" else -70.0)
	var k := 0
	if w >= 0.0:      # ưng lớn tụ từ lông vũ ở mũi giáo, lao đi, vút lên rồi rã lông
		var q := minf(1.0, w / UNG_DI)
		var s := 1.0 - pow(1.0 - q, 1.5)
		k = int(w * 26.0) % 6
		if w < 0.06:
			k = 6 + 4 - int(w * 50.0)
		elif w >= UNG_DI:
			k = 7 + int((w - UNG_DI) * 22.0)
		if k < (13 if mat == "xuong" else 15):
			_giua("ung", "kn_gu_ung_" + DUOI[mat], k, _mh(goc, p0.lerp(p2, s) - Vector2(0, 30.0 * sin(q * PI) if trai else 0.0), huong.z * lerpf(0.9, xa, s) + (0.14 if mat != "len" else 0.0)))
	for i in 2:
		var xa_: float = ([4.2, 6.2] if trai else [5.2, 7.0])[i] * co
		var v: float = u - ([0.20, 0.34] if trai else [0.22, 0.36])[i]
		if v < 0.0:
			continue
		if _mot_lan("cao%d" % i):
			tran.rung([0.3, 0.5][i])
			var cho_ := goc + huong * xa_
			_den(cho_ + Vector3(0, 1.4, 0.5), 3.0, 5.0, 0.25)
			if _vung(cho_, 1.9, [1.5, 2.2][i], [0.0, 6.0][i], "cao%d" % i):
				_dung_hinh(0.03)
		if int(v * 20.0) < 6:
			_giua("cao%d" % i, "kn_gu_cao", int(v * 20.0), _mh(goc, ra * xa_ + Vector2(0, -34), huong.z * xa_ + 0.1), i == 1)
	# ưng nhỏ hiện từ đám lông, lượn cong về đậu tay rồi tan thành vài lông vũ
	w = u - UNG_DI - UNG_NGHI
	var ha: float = moc[b[1]] - tc
	var ve := ha - 0.30 - (UNG_DI + UNG_NGHI)
	if w < 0.0:
		return
	var tay: Vector2 = b[3]
	var z2 := goc2.z - goc.z
	var ph := _tren_man(goc, goc2) + tay * 2.0
	if w < ve:
		var q := w / ve
		q = q * q * (3.0 - 2.0 * q) * 0.5 + q * 0.5
		var p1 := Vector2((ph.x + p2.x) * 0.5, minf(ph.y, p2.y) - 70.0) if trai else Vector2((ph.x + p2.x) * 0.5 + 190.0, (ph.y + p2.y) * 0.5)
		var con := (ve - w) * 26.0
		k = 12 - int(con) if con < 10.0 else int(w * 18.0) % 3
		_neo("nho", "kn_gu_dau", k, _mh(goc, _cong(p2, p1, ph, q), lerpf(huong.z * xa, z2, q) + 0.15), Vector2(45, 67))
		if not trai and w < ve * 0.38:      # vòng ra thì quay đầu lại phía ngoài
			var n: Sprite3D = hinh["nho"]
			n.global_transform.basis.x = -n.global_transform.basis.x
		return
	k = 12 if u < ha else 14 + int((u - ha) * 16.0)
	if k < 20:
		_neo("nho", "kn_gu_dau", k, _mh(goc, ph, z2 + 0.15), Vector2(45, 67))
	if _mot_lan("dau"):
		tran.rung(0.06)


# ---------------------------------------------------------------- 4. Thiên Thương Trụy: gọi đàn nhạn bạc, nhạn khép cánh hóa thành giáo rơi cắm xuống

func _thien_truy() -> void:
	van = Vector3.ZERO
	var b: Array = TT[mat]
	var v: float = t - moc[b[0]]
	var u := t - tc
	mien = v > -0.05 and u < 0.35
	if v < 0.0:
		return
	if _mot_lan("goi"):
		cho = goc2
		if _co_dich():
			xa = _nham_lai()
		tran.rung(0.1)
	if u < -0.1 and _co_dich():      # đàn nhạn còn đang bay tới: bám theo con quái
		xa = lerpf(xa, _nham_lai(), 0.2)
	var cao_: float = b[1]
	var roi_: float = b[2] / 30.0
	var keo := roi_ + 0.12      # khép cánh + rơi
	var tong_: float = tc - moc[b[0]]
	for i in 5:
		var o: Array = VV[mat][i]
		var dat: Vector3 = cho + huong * (o[0] + xa - 5.4) + _ngang() * o[1]
		var tb := -0.10 + i * 0.085
		var w := u - tb
		var g := dat + Vector3(lech.x * ben * NX, 0, 0)
		if w >= keo:
			var c := w - keo
			if _mot_lan("cam%d" % i):
				tran.rung(0.3)
				tran.bui(dat)
				_den(dat + Vector3(0, 1.4, 0.5), 2.5, 4.5, 0.25)
				if _vung2(dat, 1.9, 1.3, 0.0):
					_dung_hinh(0.02)
			if int(c * 20.0) < 9:
				_neo("dat%d" % i, "kn_gu_dat", int(c * 20.0), g, Vector2(75, 41), true)
			var vo := w - (0.95 - tb + i * 0.03)
			var k := int(c * 14.0) % 8 if vo < 0.0 else 8 + int(vo * 18.0)
			if k < 20:
				var s := _neo("cam%d" % i, "kn_gu_cam", k, g + Vector3((2.0 / MX) * (1 if int(w * 40.0) % 2 else -1) if c < 0.12 else 0.0, 0, 0), Vector2(72, 127))
				s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, goc.y) if k < 10 else Vector4.ZERO)      # mũi giáo ngập trong đất
			if vo >= 0.0 and _mot_lan("vo"):
				tran.rung(0.4)
				_vung(cho + huong * xa, 3.9, 1.3, 6.0)
			if int(c * 24.0) < 13:
				_neo("no%d" % i, "kn_gu_no", int(c * 24.0), g + Vector3(0, 0, 0.04), Vector2(110, 128))
			continue
		if w >= roi_:
			var q := (w - roi_) / 0.12
			for j in 3:
				var z: float = cao_ * (1.0 - q * q) + j * 45.0
				if z <= cao_ or j == 0:
					var p := g + Vector3(0, z / MY, 0)
					if mat == "xuong" and _tren_man(goc2, g).y - z - 254.0 < -60.0:      # rơi ngang sau lưng, không che mặt
						p = _gan(p, goc2.z - 0.12 - p.z)
					var s := _neo("roi%d_%d" % [i, j], "kn_gu_cam", 0, p, Vector2(72, 127))
					if j > 0:
						_bong_mo(s, 0.75 - j * 0.25)
			continue
		var p := g + Vector3(0, (cao_ + 42.0 - 5.0 * sin(t * 9.0 + i * 1.7)) / MY, 0)
		if w >= 0.0:
			_giua("bien%d" % i, "kn_gu_bien_" + DUOI[mat], int(w * 30.0), _gan(p, goc2.z - 0.2 - p.z))
		else:      # bay từ sau lưng tới, chậm dần trên đầu địch
			var lui := pow(1.0 - minf(1.0, v / (tong_ - 0.10)), 1.5) * 10.5
			p -= huong * lui * (1.0 if mat == "trai" else 1.4)
			_giua("nhan%d" % i, "kn_gu_nhan_" + DUOI[mat], int(v * 15.0 + i * 2) % 6, _gan(p, goc2.z - 0.2 - p.z))


# ---------------------------------------------------------------- 5. Kim Phượng Phá Thiên: lông vũ tụ thành phượng vàng trên đầu, bổ xuống rồi bung thành đôi cánh ánh sáng

func _kim_phuong() -> void:
	van = Vector3.ZERO
	var b: Array = KP[mat]
	var v: float = t - moc[3] - 0.04
	var u := t - tc
	var lao: float = KP_LAO[mat]
	mien = v > 0.0 and u < 0.7
	if v < 0.0:
		return
	if _mot_lan("goi"):
		goc = goc2
		if _co_dich():
			xa = _nham_lai()
		cho = goc + huong * xa
		tran.rung(0.2)
		_den(goc + Vector3(0, 3.5, 0.8), 4.0, 8.0, tc - t + 0.5)
		_vung(goc, 2.6, 0.5, 0.0)
	if int(v * 22.0) < 10:
		_neo("vong", "kn_gu_vong5", int(v * 22.0), _mh(goc, Vector2(-40.0 if mat == "trai" else 0.0, 0), 0.0), Vector2(132, 72), true)
	if u < 0.0 and _co_dich():      # phượng còn vỗ cánh trên đầu: bám theo con quái
		xa = lerpf(xa, _nham_lai(), 0.2)
		cho = goc + huong * xa
	var tay: Vector2 = b[0] * 2.0
	var tren: Vector2 = b[1]
	var tam: String = "kn_gu_ph_" + DUOI[mat]
	var tu: int = b[3]
	if u < 0.0:      # phượng tụ từ lông vũ bay lên khỏi lòng bàn tay, vỗ cánh trên đầu
		var q := minf(1.0, v / 0.42)
		var k := int(v * 20.0)
		if k >= tu:
			k = tu + int((v - tu / 20.0) * 25.0) % 16
		_giua("phuong", tam, k, _mh(goc, tay.lerp(tren, 1.0 - (1.0 - q) * (1.0 - q)) + Vector2(0, 6.0 * sin(v * 5.0) * q), -0.15))
		return
	if u < lao:
		_phuong_lao(u, lao, tren, tam, tu + 16)
		for q: Node3D in _quai():      # phượng lao tới đâu quét trúng tới đó
			var w := (_ao(q) - goc) * Vector3(1, 0, 1)
			var doc := w.dot(huong)
			if not da.has(["lao", q]) and u > lao * 0.55 and doc > 0.5 and doc < xa * u / lao and (w - huong * doc).length() < 1.6:
				da[["lao", q]] = true
				_trung(q, 0.8, huong * 2.0)
		return
	var w := u - lao
	if _mot_lan("bo"):
		tran.rung(1.0)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.5, 0.8), 7.0, 10.0, 0.8)
		for q: Node3D in _quai():
			var c := _lech_don(q, cho)
			c -= huong * clampf(c.dot(huong), -1.5, 0.0)      # con đứng ngay trước chỗ bổ xuống cũng trúng
			if c.length() < 3.8 and _trung(q, 4.4, (c.normalized() if c.length() > 0.2 else huong) * 5.0, true, 10.0):
				tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.8)
		_dung_hinh(0.07)
	if w > 0.45 and _mot_lan("mua_long"):
		_vung(cho, 4.2, 1.0, 0.0)
	var g := cho + Vector3(lech.x * ben * NX, 0, 0.05)
	if mat == "xuong" and xa < 7.6:      # địch đứng sát: đôi cánh lùi ra sau lưng để không che mặt
		g = _gan(g, goc2.z - 0.12 - g.z)
	if int(w * 20.0) < 10:
		_neo("vong", "kn_gu_vong5", int(w * 20.0), cho + Vector3(lech.x * ben * NX, 0, 0), Vector2(132, 72), true)
	if int(w * 17.0) < 18:
		_neo("bung", "kn_gu_bung", int(w * 17.0), g, Vector2(102.5, 174))
	if int(w * 24.0) < 13:
		_neo("tia", "kn_gu_tia5", int(w * 24.0), g + Vector3(0, 0, 0.03), Vector2(132, 153.6))


## Phượng bổ xuống theo mũi giáo, kéo hai bóng mờ. Hướng xuống: vòng sang bên rồi mới vào trước mặt.
func _phuong_lao(u: float, lao: float, tren: Vector2, tam: String, dau: int) -> void:
	var dich_ := _tren_man(goc, cho)
	var p1 := Vector2(190, -420)
	var p2 := dich_ + Vector2(-110, -120)
	var nhip := 34.0
	if mat == "xuong":
		p1 = Vector2(440, -300)
		p2 = dich_ + Vector2(100, -130)
		nhip = 28.0
	elif mat == "len":
		p1 = Vector2(dich_.x * 0.5, -620)
		p2 = dich_ + Vector2(0, -120)
		nhip = 30.0
	for j in 3:
		var w := u - j * 0.035
		if w < 0.0:
			continue
		var q := pow(w / lao, 1.35)
		var n := int(w * nhip)
		var z := lerpf(-0.15, cho.z - goc.z, q) if mat == "len" else -0.15 if mat == "xuong" and u < lao * 0.45 else lerpf(0.12, cho.z - goc.z, q)
		var p := _mh(goc, _cong(tren, p1, p2, q), z - j * 0.02)
		var s := _giua("phuong%d" % j, tam, dau + mini(int(KP[mat][4]) - 1, n), p)
		if mat != "len" and (mat == "trai" or n >= 5):
			var h := _cong_huong(tren, p1, p2, q)
			var guong := ben
			if mat == "trai":
				h = Vector2.from_angle(atan2(h.y, h.x * ben) * minf(1.0, w / 0.12) * 0.85)
				h.x *= ben
			else:
				guong = -1.0      # hướng xuống: con phượng quay mặt sang trái
			var doc := Vector2(-h.y, h.x) * guong
			s.global_transform = Transform3D(Basis(Vector3(h.x * 0.88, h.y * 1.05, 0), Vector3(doc.x * 0.88, doc.y * 1.05, 0), Vector3.BACK), p)
		if j > 0:
			_bong_mo(s, 0.62 - j * 0.2)
