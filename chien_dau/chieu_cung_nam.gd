extends "res://chien_dau/chieu_giao.gd"
## Một lần ra chiêu 1-5 của Mộc cung nam. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_cung_nam.py); hình: tools/ghep_chieu.py.

const KHUNG := preload("res://chien_dau/moc_cung_kn.gd").CHIEU
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_cn_soi_b": Vector2i(8, 4), "kn_cn_soi_x": Vector2i(8, 4), "kn_cn_soi_l": Vector2i(8, 4), "kn_cn_tu": Vector2i(6, 2), "kn_cn_net": Vector2i(3, 2),
	"kn_cn_vong": Vector2i(6, 3), "kn_cn_vt_b": Vector2i(8, 1), "kn_cn_vt_d": Vector2i(4, 2), "ten_bay": Vector2i(1, 1),
	"kn_cn_tnho": Vector2i(4, 2), "kn_cn_tcuoi": Vector2i(4, 2), "kn_cn_chau": Vector2i(6, 2), "kn_cn_nu": Vector2i(7, 2), "kn_cn_nul": Vector2i(7, 3), "kn_cn_lua": Vector2i(3, 4),
	"kn_cn_truca": Vector2i(11, 3), "kn_cn_trucb": Vector2i(11, 3), "kn_cn_gio": Vector2i(5, 3),
	"kn_cn_dat0": Vector2i(4, 2), "kn_cn_dat1": Vector2i(4, 2), "kn_cn_dat2": Vector2i(4, 2), "kn_cn_dat3": Vector2i(4, 2),
	"kn_cn_huou_b": Vector2i(8, 5), "kn_cn_huou_x": Vector2i(8, 5), "kn_cn_huou_l": Vector2i(8, 5), "kn_cn_hoaa": Vector2i(5, 4), "kn_cn_hoab": Vector2i(5, 4),
	"kn_cn_keo": Vector2i(7, 2), "kn_cn_cung": Vector2i(10, 2), "kn_cn_may3": Vector2i(6, 4), "kn_cn_may4": Vector2i(6, 4), "kn_cn_mayb": Vector2i(6, 4),
	"kn_cn_tien": Vector2i(3, 3), "kn_cn_tienl": Vector2i(4, 2), "kn_cn_no": Vector2i(7, 3),
}
const DUOI := {"trai": "b", "xuong": "x", "len": "l"}
# khung buông tên (chiêu 2: mũi cuối)
const CHAM := [{"trai": 14, "xuong": 14, "len": 14}, {"trai": 41, "xuong": 38, "len": 40}, {"trai": 11, "xuong": 9, "len": 11},
	{"trai": 11, "xuong": 9, "len": 9}, {"trai": 23, "xuong": 21, "len": 23}]
const NGHI := [0.45, 0.50, 0.55, 0.60, 1.50]        # sau khi buông bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [1.9, 1.8, 2.0, 2.6, 2.8]         # sau khi buông hiệu ứng còn chạy tối đa bao lâu
const NGOC := Color(0.66, 1.0, 0.78)                # ánh sáng ngọc lục nhạt
const MX := 54.5            # một mét trên ảnh động duyệt: ngang, sâu, cao (một điểm ảnh của hình = 2)
const MZ := 29.7
const MY := 45.7

# chiêu 1: khung nhún nhảy, khung chạm đất, đầu mũi tên, chỗ sói hiện ra (m), tâm sói cao, chỗ đáp cuối (m)
const TH := {"trai": [2, 6, Vector2(40, -44), 2.9, 100.0, 9.6], "xuong": [1, 6, Vector2(2, -30), 4.0, 64.0, 9.4], "len": [2, 8, Vector2(0, -88), 4.4, 112.0, 10.0]}
const LUI := 1.4
const V_SOI := 12.0
const DA_VOT := 2.4         # sói bay bổng bao xa, bao lâu, đứng yên bao lâu sau khi đáp
const VOT := 0.40
const DUNG := 0.20
# chiêu 2: đầu mũi tên, chuỗi ngọc cao, [(chỗ ngọc m, lệch)]
const LC := {"trai": [Vector2(45, -44), 88.0, [[3.4, -14.0], [4.9, 14.0], [6.4, -14.0], [7.9, 14.0], [9.9, 0.0]]],
	"xuong": [Vector2(2, -30), 60.0, [[4.2, -58.0], [5.8, 58.0], [7.5, -58.0], [9.1, 58.0], [11.4, 0.0]]],
	"len": [Vector2(0, -90), 90.0, [[4.4, -58.0], [6.0, 58.0], [7.7, -58.0], [9.3, 58.0], [11.6, 0.0]]]}
const V_TEN := 32.0
const V_CUOI := 19.0
# chiêu 3: điểm tên rời cung, tâm trận trúc (m), góc các khóm trên vòng (3 khóm đầu là chỗ 3 mũi tên cắm)
const TL := {"trai": [Vector2(45, -40), 7.0, [240, 0, 120, 180, 300, 60]], "xuong": [Vector2(0, -20), 8.2, [170, 90, 10, 218, 322, 130]], "len": [Vector2(0, -88), 8.0, [190, 270, 350, 142, 38, 230]]}
const VX := 150.0
const VY := 74.0
const TRUC_BAY := 0.20
const TRUC_XOAY := 0.62
const TRUC_NO := 1.32
# chiêu 4: khung bật nhảy, khung chạm đất, đầu mũi tên lúc ở trên không, hươu hiện ra cách chỗ đáp bao xa (m) và cao bao nhiêu, chỗ đáp (m), người nhảy cao
const LL := {"trai": [3, 13, Vector2(46, -28), 5.0, 170.0, 8.2, 150.0], "xuong": [3, 12, Vector2(4, -16), 1.8, 36.0, 9.4, 150.0], "len": [3, 12, Vector2(0, -90), 4.5, 90.0, 10.5, 100.0]}
const VONG_CO := [[0, 118.0, 46.0, 7], [1, 212.0, 88.0, 12]]      # (0: lúc đáp, 1: lúc gõ móng; bán kính ngang, sâu, số khóm hoa)
const H_BAY := 0.13
const H_DAP := 0.64
const H_GO := 1.26
const H_TAN := 1.68
# chiêu 5: khung nâng cung, khung giương, lòng cung thần cách chân (dọc hướng bắn), cao (chỉ góc ngang), chỗ rơi (m), bán kính vùng rơi
const VT := {"trai": [6, 9, 104.0, 206.0, 9.4, Vector2(190, 78)], "xuong": [4, 9, 74.0, 0.0, 10.8, Vector2(200, 84)], "len": [6, 10, 236.0, 0.0, 13.6, Vector2(200, 84)]}
const MAY := {"trai": [[3.7, 210.0, "may3"], [5.6, 96.0, "may4"], [6.4, 250.0, "mayb"]], "xuong": [[5.4, 0.0, "mayb"], [7.9, -70.0, "may4"], [9.0, 80.0, "may3"]], "len": [[8.6, 70.0, "mayb"], [10.6, -80.0, "may3"], [11.6, 90.0, "may4"]]}
const SO_TEN := 110
const DAU_TIEN := 26        # số tên giương sẵn trên cung
const XA_TEN := 1.05        # thời gian tuôn tên
const TEN_BAY := 0.34
const TEN_LON := 1.15       # mũi lớn rời cung / cắm xuống
const TEN_NO := 1.35

var ti := 1.0               # địch đứng gần thì cả thế đánh co lại theo
var net: Array = []         # chiêu 1: [chỗ, giờ] các nét bút sói lướt qua
var so_ten: Array = []      # chiêu 5: [5 số ngẫu nhiên] từng mũi
var duong: Array = []       # đường cong từng mũi (4 điểm trên màn hình)


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG
	mau_sang = NGOC
	gan_sat = []


## Có địch thì vùng chính rơi đúng vào nó, đứng gần cỡ nào cũng vậy.
func _vao(cach: float) -> void:
	var co := cach > 0.0
	match so:
		0: xa = minf(cach, 10.0) if co else float(TH[mat][5])
		1:
			var cuoi: float = LC[mat][2][4][0]
			ti = minf(cach / cuoi, 1.0) if co else (1.0 if mat == "trai" else 0.86)
			xa = cuoi * ti
		2: xa = minf(cach, 10.0) if co else float(TL[mat][1])
		3: xa = minf(cach, 10.0) if co else float(LL[mat][5])
		4: xa = minf(cach, 11.0) if co else float(VT[mat][4])
	cho = goc + huong * xa


func _chay(delta: float) -> void:
	for s: Sprite3D in hinh.values():
		s.visible = false
	if _trong_chieu():
		goc2 = _cho_nguoi()
	match so:
		0: _truy_hon(delta)
		1: _lien_chau()
		2: _truc_lam(delta)
		3: _linh_loc()
		4: _van_tien()


# ---------------------------------------------------------------- đồ nghề riêng

## Một điểm trên màn hình cách chân g bao nhiêu (số đo ảnh động: x về phía trước / phải, y xuống), đặt ở mặt phẳng sâu hơn g z mét.
func _mh(g: Vector3, p: Vector2, z: float) -> Vector3:
	return g + Vector3((p.x + lech.x * 2.0) * ben / MX, (z * MZ - p.y) / MY, z)


## Chỗ dính với người (mũi tên, lòng cung): tính theo điểm ảnh của hình.
func _tay(g: Vector3, p: Vector2, z: float) -> Vector3:
	return _mh(g, (p + Vector2(0, lech.y)) * 2.0, z)


func _tren_man(g: Vector3, q: Vector3) -> Vector2:
	return Vector2((q.x - g.x) * ben * MX, (q.z - g.z) * MZ - (q.y - g.y) * MY)


## Trước mặt người (hướng lên thì ở sau lưng người, xa máy quay hơn).
func _sat() -> float:
	return -0.12 if mat == "len" else 0.12


func _giua(ten: String, tam: String, k: int, p: Vector3, lat := false, kx := 1.0, ky := 1.0) -> Sprite3D:
	var s := _lop(ten, tam, k, p, Vector2(-ben if lat else ben, 0), 1.0, 1.08)
	if kx != 1.0 or ky != 1.0:
		s.global_transform.basis = Basis(s.global_transform.basis.x * kx, s.global_transform.basis.y * ky, Vector3.BACK)
	return s


## Mũi tên bay: tâm hình ở p, quay theo hướng h trên màn hình.
func _ten_o(ten: String, tam: String, k: int, p: Vector3, h: Vector2, dich_x := 0.0) -> Sprite3D:
	return _lop(ten, tam, k, p, h.normalized(), 1.0, 1.1, dich_x)


func _huong_man(a: Vector2, b: Vector2) -> Vector2:
	return Vector2((b.x - a.x) * ben, a.y - b.y).normalized()


func _vong_ten(u: float, p: Vector3, co: float) -> void:      # vòng bút lông mở ra quanh đường tên
	var k := int(u * 24.0)
	if u >= 0.0 and k < 8:
		_giua("vt", "kn_cn_vt_b" if mat == "trai" else "kn_cn_vt_d", k, p, false, co, co)


## Cứ mỗi đợt một con chỉ trúng tối đa may phát.
func _vung_it(tam: Vector3, rong: float, nhan: float, may: int, dot: String) -> bool:
	var trung := false
	for q: Node3D in _quai():
		var w := _lech_don(q, tam)
		if w.length() > rong or da.get([dot, q], 0) >= may:
			continue
		da[[dot, q]] = da.get([dot, q], 0) + 1
		if _trung(q, nhan, huong * 0.4):
			trung = true
	return trung


# ---------------------------------------------------------------- 1. Truy Hồn Tiễn: nhảy lùi, buông mũi tên hóa sói trắng chạy xuyên đám địch rồi vồ xuống trong vòng trăng

func _truy_hon(delta: float) -> void:
	var b: Array = TH[mat]
	var u := t - tc
	var t0: float = moc[b[0]]
	var t1: float = moc[b[1]]
	var q := clampf((t - t0) / (t1 - t0), 0.0, 1.0)
	var truot := clampf((t - t1) / 0.16, 0.0, 1.0)
	var giat := clampf(u / 0.16, 0.0, 1.0)
	if u < 0.2:
		_toi(-(LUI * (0.8 * q + 0.14 * (1.0 - (1.0 - truot) * (1.0 - truot))) + 0.18 * (1.0 - (1.0 - giat) * (1.0 - giat))), delta, 20.0)
	else:
		van = Vector3.ZERO
	mien = t > t0 and t < t1 + 0.05
	if t >= t0 and _mot_lan("nhun"):
		tran.bui(goc)
	if t >= t1 and _mot_lan("cham_dat"):
		tran.bui(goc2)
		tran.rung(0.12)
	var mui: Vector2 = b[2]
	var k := int((t - t1 - 0.06) / maxf(0.01, tc - t1 - 0.06) * 12.0)
	if u < 0.0:
		if t > t1 + 0.06 and k < 12:      # gió lá xoáy tụ vào mũi tên lúc nín thở
			var mat_lo := mat == "xuong"      # quay mặt ra: luồng gió nhỏ và thấp hơn để không che mặt
			_giua("tu", "kn_cn_tu", k, _tay(goc2, mui + Vector2(0, 9 if mat_lo else 0), _sat()), false, 0.7 if mat_lo else 1.0, 0.7 if mat_lo else 1.0)
		return
	if _mot_lan("buong"):
		tran.rung(0.2)
		_den(_tay(goc2, mui, 0.4), 2.5, 4.5, 0.25)
		if _co_dich():
			xa = maxf(0.05, _nham_lai() + (goc2 - goc).dot(huong))
			cho = goc + huong * xa
	_vong_ten(u, _tay(goc2, mui + Vector2(22, 0) if mat == "trai" else mui + Vector2(0, 42 if mat == "xuong" else -20), 0.12 if mat == "trai" else -0.12), 1.0)
	var d0: float = b[3]
	var chay := maxf(0.10, (xa - DA_VOT - d0) / V_SOI)
	var dau := xa - DA_VOT - chay * V_SOI
	var w := u - 0.05
	if w < 0.0:
		_ten_o("ten", "ten_bay", 0, _tay(goc2, mui, _sat()) + huong * (u * 30.0 + (1.4 if mat == "xuong" else 0.0)), d)
		return
	var dap := chay + VOT
	var o := xa
	var nang := 0.0
	k = int(w * 34.0)
	if w < chay:
		o = dau + V_SOI * w
		if k >= 4:
			k = 4 + int((w - 4.0 / 34.0) * 24.0) % 12
	elif w < dap:
		var p := (w - chay) / VOT
		o = xa - DA_VOT + DA_VOT * p
		nang = 44.0 * sin(p * PI)
		k = 16 + mini(5, int(p * 6.0))
	elif w < dap + DUNG:
		k = 22 if w < dap + 0.08 else 23
	else:
		k = 24 + int((w - dap - DUNG) * 15.0)
	if k < 32:
		_giua("soi", "kn_cn_soi_" + DUOI[mat], k, goc + huong * o + Vector3(lech.x * ben * NX, (b[4] + nang) / MY, 0.02))
	# sói lướt qua con nào thì để lại một nét bút gió trên con đó
	if w < dap:
		for q2: Node3D in _quai():
			var v := (_ao(q2) - goc) * Vector3(1, 0, 1)
			var doc := v.dot(huong)
			if da.has(["soi", q2]) or doc < 0.3 or doc > o + 0.3 or (v - huong * doc).length() > 1.3:
				continue
			da[["soi", q2]] = true
			net.append([q2.position, u])
			tran.rung(0.18)
			_trung(q2, 1.1, huong * 1.5)
	for i in net.size():
		k = int((u - net[i][1]) * 18.0)
		if k < 6:
			_giua("net%d" % i, "kn_cn_net", k, net[i][0] + Vector3(0, 64.0 / MY, 0.12), i % 2 == 1)
	# vòng trăng bút lông tự vẽ ra sau lưng sói lúc bay bổng, khép kín đúng lúc đáp, rồi gỡ dần
	w -= chay + VOT * 0.35
	k = int(w / (VOT * 0.65) * 6.0) if w < VOT * 0.65 else 6 + int((w - VOT * 0.65) * 20.0)
	if w >= 0.0 and k < 18:
		_giua("vong", "kn_cn_vong", k, cho + huong * 0.2 + Vector3(lech.x * ben * NX, (b[4] + 16.0) / MY, -0.10))
	if u - 0.05 >= dap and _mot_lan("vo"):
		tran.rung(0.55)
		tran.bui(cho)
		_den(cho + Vector3(0, 1.6, 0.6), 4.0, 6.0, 0.4)
		if _vung(cho, 2.5, 1.9, 5.0):
			_dung_hinh(0.04)


# ---------------------------------------------------------------- 2. Liên Châu Tiễn: năm mũi nhanh kết năm viên ngọc, mũi cuối kéo sợi lụa xâu qua làm ngọc nở hoa

func _xa_ngoc(i: int) -> float:
	var m: float = LC[mat][2][i][0]
	if i == 4:
		return xa
	var quanh := maxf(0.4, xa + (LC[mat][2][4][0] - m) * 0.33 * (1.0 if i % 2 else -1.0))      # địch đứng gần: chuỗi ngọc quây hai bên nó chứ không dồn một đống
	return lerpf(m * ti, quanh, clampf((0.66 - ti) / 0.25, 0.0, 1.0))


func _cho_ngoc(i: int) -> Vector3:
	var c: Array = LC[mat][2][i]
	var l: float = c[1]
	var p := goc + huong * _xa_ngoc(i) + Vector3(lech.x * ben * NX, LC[mat][1] / MY, 0)
	return p + (Vector3(0, -l / MY, 0) if mat == "trai" else Vector3(l / MX, 0, 0))


func _lien_chau() -> void:
	van = Vector3.ZERO
	var b: Array = LC[mat]
	var mui := _tay(goc2, b[0], _sat())
	var u := t - tc
	mien = u > -0.05 and u < 0.35
	var d0: float = _tren_man(goc2, mui).length() / _tren_man(goc2, goc2 + huong).length() if mat != "xuong" else 0.6
	var nho := (50.0 if mat != "xuong" else 110.0) / _tren_man(goc2, goc2 + huong).length()      # mũi cuối hiện ra ngay trước cung
	if mat == "len":
		d0 = 2.4
	var toi_ngoc := func(i: int) -> float: return maxf(0.01, _xa_ngoc(i) - d0 - nho) / V_CUOI
	for i in 5:
		var m := _xa_ngoc(i)
		var p1 := _cho_ngoc(i)
		var dat := Vector3(p1.x, goc.y, p1.z)
		var w: float = t - moc[1 + 6 * i]
		var bay := maxf(0.05, (m - d0) / V_TEN)
		if w < 0.0:
			continue
		if _mot_lan("ban%d" % i):
			tran.rung(0.10)
		if w < bay:
			var a := mui + Vector3(0, 0, 0.02)
			_ten_o("ten%d" % i, "kn_cn_tnho", int(t * 30.0) % 8, a.lerp(p1, w / bay), _man(p1 - a))
			continue
		if _mot_lan("cham%d" % i):
			_vung(dat, 1.5, 0.45, 0.0, "n%d" % i)
		var v: float = u - toi_ngoc.call(i)
		var lon := i == 4
		if v < 0.0:
			var z: float = [0.5, 0.75, 1.0][mini(2, int((w - bay) * 30.0))]
			_giua("chau%d" % i, "kn_cn_chau", int((t + i * 0.11) * 20.0) % 12, p1 + Vector3(0, -4.0 * sin(t * 5.0 + i) / MY, 0), false, z, z)
			continue
		if _mot_lan("no%d" % i):
			tran.rung(0.5 if lon else 0.2)
			if lon:
				_den(dat + Vector3(0, 2.0, 0.6), 4.5, 7.0, 0.5)
				if _vung(dat, 2.6, 2.4, 5.0):
					_dung_hinh(0.04)
			else:
				_vung(dat, 1.6, 0.7, 0.0, "h%d" % i)
		var n := 12 if lon else 8
		var tn := n / (34.0 if lon else 40.0)
		var giu := 0.28 if lon else 0.10
		var k := n - int(v / tn * n)
		if v >= tn + giu:
			k = n + 1 + int((v - tn - giu) * 20.0)
		elif v >= tn:
			k = 0
		if k < (21 if lon else 14):
			_giua("hoa%d" % i, "kn_cn_nul" if lon else "kn_cn_nu", k, p1 + Vector3(0, 0, 0.04))
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.3)
		goc = goc2
	var p2 := _cho_ngoc(4)
	var truc := _man(p2 - mui)
	var dai := truc.length()
	truc = truc.normalized()
	var di := minf(1.0, (u * V_CUOI + nho) / maxf(0.5, xa - d0))
	# sợi lụa mảnh trải theo mũi cuối, xâu qua chuỗi ngọc rồi nhạt dần
	var k2 := maxi(0, int((u - toi_ngoc.call(4) - 0.12) * 20.0))
	if k2 < 12:
		var p := _gan(mui, goc2.z - 0.12 - mui.z) if mat == "xuong" else mui
		var s := _lop("lua", "kn_cn_lua", k2, p, truc, 1.0, 1.1, 128.0)
		var n := Vector3(truc.x / NX, truc.y / NY, 0.0)
		s.material_override.set_shader_parameter("cat", Vector4(-n.x, -n.y, 0, -(n.dot(p) + dai * di)))
	if di < 1.0:
		_ten_o("cuoi", "kn_cn_tcuoi", int(t * 30.0) % 8, mui.lerp(p2, di) + Vector3(0, 0, 0.06), truc)
	_vong_ten(u, _tay(goc2, b[0] + (Vector2(20, 0) if mat == "trai" else Vector2(0, 35 if mat == "xuong" else -18)), 0.13 if mat == "trai" else -0.12), 0.85)


# ---------------------------------------------------------------- 3. Trúc Lâm Tiễn: ba mũi tên cắm quanh địch mọc thành rừng trúc, gió lá xoáy rồi vỡ tung

func _truc_lam(delta: float) -> void:
	var b: Array = TL[mat]
	var u := t - tc
	var q := clampf((t - moc[1]) / (moc[6] - moc[1]), 0.0, 1.0)
	if u < 0.0:
		_toi(0.5 * q * q * (3.0 - 2.0 * q), delta, 4.0)
	else:
		van = Vector3.ZERO
	mien = u > -0.05 and u < 0.30
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.2)
		if _co_dich():
			xa = _nham_lai() + (goc2 - goc).dot(huong)
	var tam := goc + huong * xa
	var tu := _tay(goc2, b[0], _sat())
	for i in 6:
		var g := deg_to_rad(b[2][i])
		var dat := tam + Vector3((VX * cos(g) + lech.x * 2.0) * ben / MX, 0, VY * sin(g) / MZ)
		if i < 3 and u < TRUC_BAY:
			_ten_o("ten%d" % i, "kn_cn_tnho", int(t * 30.0) % 8, tu.lerp(dat, u / TRUC_BAY), _man(dat - tu))
			continue
		var w := u - TRUC_BAY - (0.0 if i < 3 else 0.10 + 0.05 * (i - 3))
		if w < 0.0:
			continue
		if _mot_lan("moc%d" % i):
			tran.rung(0.12)
			tran.bui(dat)
			_vung_it(dat, 1.5, 0.6, 2, "moc")
		if int(w * 22.0) < 8:
			var v := _giua("dat%d" % i, "kn_cn_dat0", int(w * 22.0), dat)
			v.material_override.set_shader_parameter("lui", 1.5)
		var k := 12 + int(maxf(0.0, u - TRUC_XOAY + 0.05 * (i % 3)) * 17.0) % 12
		if u >= TRUC_NO:
			k = 24 + int((u - TRUC_NO) * 20.0)
		elif w < 0.30:
			k = int(w / 0.30 * 12.0)
		var chan_i := i % 2 == 0
		if k >= (32 if chan_i else 33):
			continue
		var p := dat
		var m := _tren_man(goc2, dat)
		if mat == "xuong" and absf(m.x) < 120.0 and m.y < 360.0:      # khóm trúc trước mặt người: lùi ra sau lưng để không che mặt
			p = _gan(dat, goc2.z - 0.12 - dat.z)
		var s := _neo("truc%d" % i, "kn_cn_truca" if chan_i else "kn_cn_trucb", k, p, Vector2(64, 168))
		if cos(g) < -0.1:
			s.global_transform.basis.x = -s.global_transform.basis.x
	# gió lá xoáy trong rừng
	var x := u - TRUC_XOAY
	if x >= 0.0 and int(x * 20.0) < 15:
		_giua("gio", "kn_cn_gio", int(x * 20.0), tam + Vector3(lech.x * ben * NX, 46.0 / MY, 0.05))
	for j in 3:
		if x > 0.08 + j * 0.2 and _mot_lan("gio%d" % j):
			tran.rung(0.12)
			_vung(tam, 3.0, 0.45, 0.0, "g%d" % j)
	if u >= TRUC_NO and _mot_lan("no"):
		tran.rung(0.6)
		_den(tam + Vector3(0, 2.0, 0.6), 4.5, 7.0, 0.5)
		if _vung(tam, 3.3, 2.3, 5.0):
			_dung_hinh(0.04)


# ---------------------------------------------------------------- 4. Linh Lộc Tiễn: nhảy lên bắn xuống, hươu trắng lướt từ trên cao đáp đúng chỗ tên cắm, hoa nở lan theo móng

func _linh_loc() -> void:
	van = Vector3.ZERO
	var b: Array = LL[mat]
	var u := t - tc
	var len_ := clampf((t - moc[b[0]]) / 0.34, 0.0, 1.0)
	var xuong := clampf((u - 0.12) / (moc[b[1]] - tc - 0.12), 0.0, 1.0)
	var z: float = b[6] * (1.0 - (1.0 - len_) * (1.0 - len_)) * (1.0 - xuong * xuong)
	var cao_cu := cao
	cao = z / MY if _trong_chieu() else 0.0
	mien = t > moc[b[0]] and xuong < 1.0
	if t >= moc[b[0]] and _mot_lan("bat"):
		tran.bui(goc2)
		tran.rung(0.12)
	if xuong >= 1.0 and _mot_lan("xuong_dat"):
		tran.bui(goc2)
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.2)
		goc = goc2
		if _co_dich():
			xa = _nham_lai()
		cho = goc + huong * xa
	var tam := cho + Vector3(lech.x * ben * NX, 0, 0)
	if u < H_BAY:
		var tu := _tay(goc, b[2], _sat()) + Vector3(0, cao_cu, 0)
		_ten_o("ten", "kn_cn_tnho", int(t * 30.0) % 8, tu.lerp(tam, u / H_BAY), _man(tam - tu))
	elif _mot_lan("cam"):
		tran.rung(0.2)
		_vung(cho, 1.6, 0.6, 0.0)
	# ba vòng bút lan trên đất: tên cắm, hươu đáp, gõ móng
	for i in 3:
		var v: float = u - [H_BAY, H_DAP, H_GO][i]
		var k := int(v * (18.0 if i else 26.0))
		if v >= 0.0 and k < 8:
			var s := _giua("dat%d" % i, "kn_cn_dat%d" % (i + 1), k, tam)
			s.material_override.set_shader_parameter("lui", 1.5)
	_huou(u, b, tam)
	for j in 2:
		var c: Array = VONG_CO[j]
		var n: int = c[3]
		for i in n:
			var g := TAU / n * (i + 0.5 * j)
			var dat := tam + Vector3(c[1] * cos(g) * ben / MX, 0, c[2] * sin(g) / MZ)
			var w: float = u - (H_GO if j else H_DAP) - c[1] / 1100.0 - 0.012 * (i * 7 % 5)
			if w < 0.0:
				continue
			var v: float = u - H_TAN - 0.10 - c[1] / 1500.0
			var k := mini(11, int(w * 40.0)) if v < 0.0 else 12 + int(v * 14.0)
			if k < 19:
				var m := _tren_man(goc2, dat)
				if mat == "xuong" and absf(m.x) < 90.0 and m.y < 150.0:
					dat = _gan(dat, goc2.z - 0.1 - dat.z)
				var s := _neo("hoa%d_%d" % [j, i], "kn_cn_hoaa" if (i + j) % 2 == 0 else "kn_cn_hoab", k, dat, Vector2(40, 64))
				if i % 2:
					s.global_transform.basis.x = -s.global_transform.basis.x
	if u >= H_DAP and _mot_lan("dap"):
		tran.rung(0.5)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.0, 0.6), 4.0, 6.5, 0.4)
		if _vung(cho, 2.7, 1.7, 0.0):
			_dung_hinh(0.03)
	if u >= H_GO and _mot_lan("go"):
		tran.rung(0.5)
		_den(cho + Vector3(0, 2.0, 0.6), 4.5, 8.0, 0.5)
		_vung(cho, 4.2, 2.1, 5.0)


func _huou(u: float, b: Array, tam: Vector3) -> void:
	var w := u - H_BAY - 0.05
	if w < 0.0:
		return
	var luon := H_DAP - H_BAY - 0.05
	var p := minf(1.0, w / luon)
	var xa_: float = maxf(minf(b[3], xa - 0.8), 1.2)
	var k := 34
	if w < 0.11:
		k = mini(3, int(w / 0.11 * 4.0))
	elif w < luon:
		k = 4 + int((w - 0.11) * 24.0) % 12
	elif u < H_GO:      # đáp nhẹ, đứng yên, nhấc một móng
		var v := u - H_DAP
		k = 16 + mini(5, int(v * 22.0)) if v < 0.36 else 22 + mini(2, int((v - 0.36) / 0.087))
	elif u < H_TAN:
		k = 25 if u < H_GO + 0.12 else 26
	else:
		k = 27 + int((u - H_TAN) * 16.0)
	if k >= 34:
		return
	var q := tam - huong * xa_ * (1.0 - p)
	var cao_: float = b[4] * (1.0 - p * p) / MY
	if mat == "xuong":      # hươu to, đứng gần thì lùi ra sau lưng người để không che mặt
		var m := _tren_man(goc2, q)
		if m.y - cao_ * MY < 470.0 and absf(m.x) < 200.0:
			q = _gan(q, goc2.z - 0.14 - q.z)
	_neo("huou", "kn_cn_huou_" + DUOI[mat], k, q + Vector3(0, cao_, 0.02), Vector2(88 if mat != "trai" else 120, 224))


# ---------------------------------------------------------------- 5. Vạn Tiễn Xuyên Vân: cung thần hiện sau lưng, hàng trăm tiên tiễn xuyên mây cắm kín đất, mũi lớn kết thúc, tất cả hóa cánh hoa

## Điểm trên cung thần: a dọc hướng bắn (0 = lòng cung, âm = lùi về dây), b ngang.
func _diem_cung(a: float, b: float) -> Vector2:
	var v: Array = VT[mat]
	if mat == "trai":
		return Vector2(v[2] + a, -v[3] - 22.0 + b + lech.y * 2.0)
	var hy := 1.0 if mat == "xuong" else -1.0
	return Vector2(b, hy * (v[2] + a) + lech.y * 2.0)


func _tinh_duong() -> void:
	var R := RandomNumberGenerator.new()
	R.seed = 5
	var hang := range(DAU_TIEN)
	for i in range(DAU_TIEN - 1, 0, -1):
		var j := R.randi_range(0, i)
		var tam_ = hang[i]
		hang[i] = hang[j]
		hang[j] = tam_
	var c := _tren_man(goc, cho)
	var r: Vector2 = VT[mat][5]
	var ngang := mat == "trai"
	var gx := Vector2(1, 0) if ngang else Vector2(0, 1 if mat == "xuong" else -1)
	var n := Vector2(0, 1) if ngang else Vector2(1, 0)
	for i in SO_TEN:
		var s := [R.randf(), (hang[i] + 0.5) / DAU_TIEN if i < DAU_TIEN else R.randf(), R.randf(), R.randf(), R.randf()]
		so_ten.append(s)
		var w: float = (s[1] - 0.5) * 400.0
		var p0 := _diem_cung(-34.0 - 60.0 * (1.0 - pow(2.0 * s[1] - 1.0, 2.0)) * s[2], w)
		var v: float = w / 200.0 * 0.8 + (s[3] - 0.5) * 0.5
		var l: float = (2.0 * s[4] - 1.0) * sqrt(maxf(0.2, 1.0 - v * v))
		var p3 := c + (Vector2(r.x * l, r.y * v) if ngang else Vector2(r.x * v, r.y * l))      # mũi ở đâu trên cung thì rơi ở bên đó: dòng tên không chéo nhau
		var p1 := p0 + gx * p0.distance_to(p3) * 0.38 + n * w * -0.12
		var p2 := p0 * 0.34 + p3 * 0.66 + (Vector2(0, -70.0 * (s[2] + 0.3)) if ngang else n * w * -0.18)
		duong.append([p0, p1, p2, p3, 0.0 if i < DAU_TIEN else XA_TEN * (i - DAU_TIEN) / float(SO_TEN - DAU_TIEN)])


func _van_tien() -> void:
	van = Vector3.ZERO
	var b: Array = VT[mat]
	var u := t - tc
	var t0: float = moc[b[0]] + 0.05
	mien = t > t0 and u < TEN_NO + 0.1
	if t < t0:
		return
	if _mot_lan("goi"):
		goc = goc2
		if _co_dich():
			xa = _nham_lai()
		cho = goc + huong * xa
		_tinh_duong()
		tran.rung(0.2)
		_den(goc + Vector3(0, 3.5, 0.8), 3.5, 8.0, tc - t + 0.6)
	_nhin(huong * (2.6 if mat != "trai" else 2.0) if u < TEN_NO + 0.5 else Vector3.ZERO)
	_cung_than(u, t0, moc[b[1]])
	_dam_may(u, moc[b[1]])
	_mua_ten(u, moc[b[1]])
	if u < 0.0:
		return
	if _mot_lan("buong"):
		tran.rung(0.5)
		_den(_mh(goc, _diem_cung(0, 0), 0.4), 4.0, 7.0, 0.4)
	for j in 5:
		if u > TEN_BAY + 0.02 + j * 0.2 and _mot_lan("mua%d" % j):
			tran.rung(0.25)
			for q: Node3D in _quai():
				if _duoi_mua(q).length() < 3.7:
					_trung(q, 0.4, huong * 0.4)
	var tam := cho + Vector3(lech.x * ben * NX, 0, 0)
	var v := u - TEN_LON
	if v >= 0.0 and u < TEN_NO:
		var p0 := _mh(goc, _diem_cung(-20, 0), _sat())
		var p3 := tam + Vector3(0, 20.0 / MY, 0.1)
		_ten_o("lon", "kn_cn_tienl", int(t * 24.0) % 8, p0.lerp(p3, v / (TEN_NO - TEN_LON)), _man(p3 - p0))
	v = u - TEN_NO
	if v < 0.0:
		return
	if _mot_lan("no"):
		tran.rung(1.0)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.5, 0.8), 7.0, 10.0, 0.8)
		for q: Node3D in _quai():
			var w := _duoi_mua(q)
			if w.length() < 3.9:
				_trung(q, 4.4, (w.normalized() if w.length() > 0.2 else huong) * 5.0, true, 10.0)
		_dung_hinh(0.07)
	var k := int(v * 30.0)
	if k >= 11:
		k = 11 + int((v - 11.0 / 30.0) * 12.0)
	if k < 21:
		var p := tam + Vector3(0, 30.0 / MY, 0.12)
		if mat == "xuong" and _tren_man(goc2, cho).y < 320.0:
			p = _gan(p, goc2.z - 0.1 - p.z)
		_giua("no", "kn_cn_no", k, p)


## Con quái cách dải đất tên rơi bao xa (cả quãng từ trước mặt tới chỗ rơi đều nằm dưới mưa tên).
func _duoi_mua(q: Node3D) -> Vector3:
	var c := q.position - cho
	c.y = 0.0
	return c - huong * clampf(c.dot(huong), minf(1.5 - xa, 0.0), 0.0)


func _nhin(v: Vector3) -> void:      # máy quay ngó theo dòng tên
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	if so == 4:
		_nhin(Vector3.ZERO)


func _cung_than(u: float, t0: float, t1: float) -> void:
	var tam := "kn_cn_cung"
	var k := int(t * 12.0) % 12
	if t < t0 + 0.33:
		k = 17 - mini(5, int((t - t0) / 0.055))
	elif t < t1:
		pass
	elif u < 0.0:
		tam = "kn_cn_keo"
		k = mini(12, int((t - t1) / (tc - t1 - 0.12) * 12.0))
	elif u < 0.09:
		tam = "kn_cn_keo"
		k = [8, 4, 2][mini(2, int(u / 0.03))]
	elif u < TEN_LON:
		k = int(t * 24.0) % 12
	else:
		k = 12 + int((u - TEN_LON) * 18.0)
		if k > 18:
			return
	var keo := tam == "kn_cn_keo"
	var truc := Vector2(ben, 0) if mat == "trai" else Vector2(0, -1 if mat == "xuong" else 1)
	_lop(tam, tam, k, _mh(goc2, _diem_cung(0, 0), -0.16), truc, 1.0, 1.08, (116.0 - 216.0) if keo else (88.0 - 136.0))


func _dam_may(u: float, t1: float) -> void:
	for c: Array in MAY[mat]:
		var ten: String = "kn_cn_" + c[2]
		var o := _tren_man(goc, goc + huong * float(c[0]) * xa / float(VT[mat][4]))
		o += Vector2(0, -c[1]) if mat == "trai" else Vector2(c[1], 0)
		var v: float = u - 0.02 - c[0] * 0.018
		var k := int((t - t1 - 0.25 - c[0] * 0.03) * 14.0)
		if v < 0.0 and k >= 0:
			k = mini(9, k)
			o.x += 3.0 * sin(t * 3.0 + c[0])
		elif v >= 0.0 and v * 15.0 < 13.0:
			k = 10 + int(v * 15.0)
		else:
			continue
		_giua(ten, ten, k, _mh(goc, o, -0.14))


func _mua_ten(u: float, t1: float) -> void:
	var c := _tren_man(goc, cho)
	var truc := Vector2(1, 0) if mat == "trai" else Vector2(0, 1 if mat == "xuong" else -1)
	for i in SO_TEN:
		var s: Array = so_ten[i]
		var g: Array = duong[i]
		var p0: Vector2 = g[0]
		var p1: Vector2 = g[1]
		var p2: Vector2 = g[2]
		var p3: Vector2 = g[3]
		var v: float = u - g[4] - 0.03 * s[2]
		var bay: float = TEN_BAY + 0.05 * s[3]
		if v < 0.0:
			if i >= DAU_TIEN:
				continue
			var hien: float = t - t1 - 0.18 - 0.62 * s[0]      # tên hiện dần dọc cung, lùi theo dây
			if hien >= 0.0:
				_ten_o("tien%d" % i, "kn_cn_tien", int(t * 12.0 + i) % 8, _mh(goc, p0 - truc * 26.0 * minf(1.0, hien / 0.5), -0.13), Vector2(truc.x * ben, -truc.y))
			continue
		if v < bay:
			var k: float = v / bay
			var q: float = 1.0 - k
			var p := p0 * q * q * q + p1 * 3.0 * q * q * k + p2 * 3.0 * q * k * k + p3 * k * k * k
			var h := (p1 - p0) * q * q + (p2 - p1) * 2.0 * q * k + (p3 - p2) * k * k
			_ten_o("tien%d" % i, "kn_cn_tien", int(t * 24.0 + i) % 8, _mh(goc, p, lerpf(-0.13, p3.y / MZ, k)), Vector2(h.x * ben, -h.y))
			continue
		v -= bay
		var w: float = u - TEN_NO - 0.03 - Vector2(p3.x - c.x, (p3.y - c.y) * 2.0).length() / 1300.0
		if w < 0.0 and v > 0.25 and da.has(["yen", i]):      # đã cắm yên thì khỏi đặt lại
			hinh["tien%d" % i].visible = true
			continue
		var dat := _mh(goc, p3, p3.y / MZ)
		if mat == "xuong" and absf(p3.x) < 70.0 and p3.y < 130.0:
			dat = _gan(dat, goc2.z - 0.1 - dat.z)
		if w < 0.0:      # cắm kín đất, mũi lớn nổ thì lan từ giữa ra, tan thành cánh hoa
			if v > 0.22:
				da[["yen", i]] = true
			_ten_o("tien%d" % i, "kn_cn_tien", 8, dat + Vector3(2.0 * sin(v * 70.0) * maxf(0.0, 1.0 - v / 0.2) / MX, 0, 0), _huong_man(p2, p3))
		elif w * 14.0 < 7.0:
			_neo("canh%d" % i, "kn_cn_hoaa" if i % 2 == 0 else "kn_cn_hoab", 13 + int(w * 14.0), dat, Vector2(40, 64))
