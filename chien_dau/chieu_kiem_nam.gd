extends "res://chien_dau/chieu_chung.gd"
## Một lần ra chiêu 1-5 của Kim kiếm nam. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_kiem_nam.py); hình: tools/ghep_chieu.py.

const KHUNG := preload("res://chien_dau/kim_kiem_nam_kn.gd").CHIEU
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_tia_dai": Vector2i(4, 6), "kn_tia_ngan": Vector2i(6, 4), "kn_mai_nho": Vector2i(8, 3), "kn_mai_lon": Vector2i(8, 3),
	"kn_kiem_khi": Vector2i(8, 3), "kn_set_cam": Vector2i(7, 2), "kn_set_vet": Vector2i(4, 2),
	"kn_kiem_troi": Vector2i(8, 3), "kn_vong_set": Vector2i(5, 3), "kn_ho_dat": Vector2i(1, 1),
}
# khung đòn chạm của từng chiêu
const CHAM := [{"trai": 8, "xuong": 8, "len": 8}, {"trai": 21, "xuong": 20, "len": 16}, {"trai": 11, "xuong": 10, "len": 11},
	{"trai": 17, "xuong": 17, "len": 17}, {"trai": 14, "xuong": 14, "len": 13}]
const NGHI := [0.34, 0.22, 0.26, 0.32, 0.62]        # sau khi chạm bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [1.2, 1.1, 1.2, 1.0, 1.6]         # sau khi chạm hiệu ứng còn chạy tối đa bao lâu

# chiêu 2: [khung đâm, chỗ nở hoa từ chân (trước mặt, xuống)], mũi cuối
const MAI := {
	"trai": [[3, 98, -24], [6, 80, -62], [9, 138, -42], [12, 112, -88], [15, 130, 2]],
	"xuong": [[2, -62, 12], [5, 58, 12], [8, -28, 46], [11, 42, 52], [14, -70, 54]],
	"len": [[2, -58, -114], [5, 56, -114], [8, 0, -132], [10, -70, -72], [13, 70, -72]],
}
const MAI_LON := {"trai": Vector2(150, -30), "xuong": Vector2(0, 66), "len": Vector2(0, -150)}
const MAI_XOAY := [0.0, 14.0, -20.0, 30.0, -9.0]
# chiêu 3: tâm lưỡi khí lúc mới ra (trước mặt, xuống) và ứng với mấy mét trước người trên mặt đất
const LUOI := {"trai": Vector2(64, -34), "xuong": Vector2(-6, 24), "len": Vector2(-6, -64)}
const LUOI_TOI := {"trai": 2.4, "xuong": 1.6, "len": 2.0}
const LOE := {"trai": Vector2(-38, -110), "xuong": Vector2(44, -78), "len": Vector2(54, -104)}
# chiêu 4: khung bắt đầu cưỡi kiếm, chỗ đuôi kiếm, chỗ cắm
const CUOI := {"trai": 4, "xuong": 5, "len": 3}
const DUOI_KIEM := {"trai": Vector2(-12, -49), "xuong": Vector2(0, -84), "len": Vector2(0, -30)}
const CAM := {"trai": Vector2(50, 6), "xuong": Vector2(0, 14), "len": Vector2(0, -4)}
# chiêu 5: kiếm trời cắm cách người bao xa nếu không có địch, gần nhất, xa nhất (xuống: phải đủ xa kẻo kiếm che người)
const TROI := {"trai": Vector3(5.8, 4.0, 8.0), "xuong": Vector3(8.3, 7.4, 9.0), "len": Vector3(5.6, 4.0, 8.0)}
const NGAP := 34.0          # mũi kiếm trời ngập đất (điểm ảnh)

func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG


func _vao(cach: float) -> void:
	match so:
		0: xa = 6.5 if mat == "trai" else 6.0
		1: xa = clampf(cach - 2.6, 0.0, 3.6) if cach > 0.0 else 1.3
		3: xa = clampf(cach - (1.7 if mat == "trai" else 0.8), 3.2, 8.0) if cach > 0.0 else 6.2
		4:
			var v: Vector3 = TROI[mat]
			cho = goc + huong * (clampf(cach, v.y, v.z) if cach > 0.0 else v.x)


func _chay(delta: float) -> void:
	match so:
		0: _nhat_thiem(delta)
		1: _mai_hoa(delta)
		2: _kiem_khi(delta)
		3: _ngu_kiem(delta)
		4: _van_kiem()


# ---------------------------------------------------------------- 1. Kim Quang Nhất Thiểm

func _quang_1(u: float) -> float:
	return 0.0 if u <= 0.0 else minf(1.0, u / 0.13) * xa + sqrt(clampf((u - 0.13) / 0.25, 0.0, 1.0)) * 0.35


func _nhat_thiem(delta: float) -> void:
	var u := t - tc
	_di(_quang_1(u), _quang_1(u - delta), delta)
	mien = u > -0.05 and u < 0.4
	if u < 0.0:
		goc = _cho_nguoi()
		return
	if _mot_lan("luot"):
		tran.bui(nguoi.position)
		tran.rung(0.18)
	if u < 0.2:
		_bong_luot(delta, 0.035, 0.32)
		for q: Node3D in _quai():        # lướt qua con nào con đó khựng lại, một nhịp sau mới toé vết chém
			if not da.has(q) and q.position.distance_to(nguoi.position) < 1.7:
				da[q] = true
				q.troi_chan(0.42)
	if _trong_chieu():
		goc2 = _cho_nguoi()
	var duong := goc2 - goc
	var di := (duong.x / NX) * d.x + (-duong.z * SAU / NY) * d.y
	# tia kim quang: hướng ngang dùng tia dài, hướng dọc tia ngắn; đi chéo thì kéo cho vừa quãng lướt
	var day := (xa + 0.35) * Vector2(huong.x / NX, huong.z * SAU / NY).length()
	var dai := day > 135.0
	var keo := clampf(day / (187.0 if dai else 94.0), 0.7, 1.25)
	var lui := -42.0 if dai else -40.0
	var cao := 27.0 if dai else 24.0
	var v := u - 0.30
	var k := int(u * 24.0) % 8 if v < 0.0 else 8 + int(v * 24.0)
	if u < 0.02 or k > 20:
		_tat("tia")
	else:
		var p := goc + Vector3(lech.x * ben * NX, cao * NY, -0.06 if mat != "len" else 0.06)
		var s := _lop("tia", "kn_tia_dai" if dai else "kn_tia_ngan", k, p, d, keo, 1.15, (120.0 if dai else 72.0) + lui)
		_cat(s, p, di + 6.0, true)
	if v >= 0.0 and _mot_lan("no"):
		var trung := false
		var l := maxf(duong.length(), 0.1)
		for q: Node3D in _quai():
			var w := q.position - goc
			w.y = 0.0
			var doc := w.dot(huong)
			if doc > -0.6 and doc < l + 1.4 and (w - huong * doc).length() < 1.4:
				if _trung(q, 2.6, huong * 4.0, true, 5.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.8)
					trung = true
		tran.rung(0.35 if trung else 0.15)
		_den(goc + duong * 0.5 + Vector3(0, 1.2, 0.5), 4.0, 6.0, 0.35)
		if trung:
			_dung_hinh(0.05)


# ---------------------------------------------------------------- 2. Mai Hoa Kiếm Vũ

func _quang_2(v: float) -> float:
	var t1: float = moc[MAI[mat][0][0]]
	return clampf((v - t1 + 0.10) / 0.12, 0.0, 1.0) * xa + clampf((v - tc + 0.02) / 0.08, 0.0, 1.0) * 1.0


func _mai_hoa(delta: float) -> void:
	_di(_quang_2(t), _quang_2(t - delta), delta)
	if van.length() > 4.0:
		_bong_luot(delta, 0.04, 0.22)
	var ds: Array = MAI[mat]
	var z := 0.08 if mat != "len" else -0.1
	for i in ds.size():
		var v: float = t - moc[ds[i][0]]
		if v < 0.0:
			continue
		var ten := "hoa%d" % i
		if _mot_lan(ten):
			da[ten] = _cho_nguoi()
			_dam(0.34, 4.2, false)
		var r := t - tc - 0.05 - i * 0.035
		var k: int = [6, 5, 1, 0][int(v / 0.025)] if v < 0.099 else 8 if r < 0.0 else 9 + int(r * 18.0)
		if k > 18:
			_tat(ten)
			continue
		var g := deg_to_rad(MAI_XOAY[i])
		_lop(ten, "kn_mai_nho", k, _diem(da[ten], Vector2(ds[i][1], ds[i][2]), z, true), Vector2(cos(g), sin(g)), 1.0, 1.15)
	var c := t - tc
	if c < 0.0:
		return
	if _mot_lan("cuoi"):
		_dam(1.5, 6.0, true)
		tran.rung(0.4)
		tran.bui(nguoi.position)
	if c < 0.1 and _trong_chieu():
		goc2 = _cho_nguoi()
	var k2: int = [7, 6, 5, 5, 2, 1][mini(int(c / 0.025), 5)] if c < 0.15 else 8 + int((c - 0.15) * 18.0)
	if k2 > 20:
		_tat("lon")
	else:
		_lop("lon", "kn_mai_lon", k2, _diem(goc2, MAI_LON[mat], z * 1.3, true), Vector2.RIGHT, 1.0, 1.15)


## Một mũi đâm: trúng mọi con trong hình quạt trước mặt.
func _dam(nhan: float, tam: float, cuoi: bool) -> void:
	var trung := false
	for q: Node3D in _quai():
		var w := q.position - nguoi.position
		w.y = 0.0
		var l := w.length()
		if l > tam or (l > 1.2 and w.normalized().dot(huong) < (0.75 if cuoi else 0.55)):
			continue
		if _trung(q, nhan, huong * (9.0 if cuoi else 0.6), cuoi, 5.0 if cuoi else 0.0):
			trung = true
	if trung:
		_dung_hinh(0.06 if cuoi else 0.015)
		tran.rung(0.08)


# ---------------------------------------------------------------- 3. Kiếm Khí Trảm

func _kiem_khi(_delta: float) -> void:
	van = Vector3.ZERO
	var v := t - (tc - 0.20)
	if v >= 0.0 and v < 0.15:      # loé sáng dọc lưỡi kiếm lúc gồng
		_lop("loe", "kn_mai_nho", [7, 6, 5, 5, 6, 7][int(v / 0.0251)], _diem(_cho_nguoi(), LOE[mat], 0.08))
	else:
		_tat("loe")
	if t >= tc and _mot_lan("bo"):
		goc = _cho_nguoi()
		tran.rung(0.4)
		tran.bui(goc + huong * 1.4)
		_den(goc + huong * 1.6 + Vector3(0, 1.0, 0.4), 3.5, 5.0, 0.3)
		var trung := false
		for q: Node3D in _quai():      # nhát bổ: hất tung con đứng sát
			var w := q.position - goc
			w.y = 0.0
			if w.length() < 2.6 and (w.length() < 0.8 or w.normalized().dot(huong) > 0.3):
				trung = _trung(q, 1.3, huong * 3.0, true, 9.0) or trung
		if trung:
			_dung_hinh(0.06)
	for i in 3:
		var xoay: float = [0.0, -26.0, 26.0][i]
		var u: float = t - tc - 0.02 - (0.0 if i == 0 else 0.07)
		var het := 7.2 if i == 0 else 6.2
		var ten := "luoi%d" % i
		if u < 0.0:
			continue
		var con := u * 15.0 < het
		var qd := minf(u * 15.0, het)
		var k := (int(u * 24.0) + i * 4) % 12 if con else 12 + int((u - het / 15.0) * 20.0)
		if k > 19:
			_tat(ten)
			continue
		var h := huong.rotated(Vector3.UP, deg_to_rad(xoay))
		var truc := Vector2(h.x / NX, -h.z * SAU / NY).normalized()
		var dau: Vector3 = _diem(goc, LUOI[mat], 0.07 if mat != "len" else -0.1, true)
		var s := _lop(ten, "kn_kiem_khi", k, dau + h * (qd + 0.6), truc, 1.0, 1.15)
		if con:
			for q: Node3D in _quai():
				var w := q.position - goc
				w.y = 0.0
				var doc := w.dot(h)
				if da.has([i, q]) or doc < 0.2 or doc > qd + LUOI_TOI[mat] or (w - h * doc).length() > 0.95:
					continue
				da[[i, q]] = true
				if _trung(q, 0.9, h * 6.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.5)
		# đuôi sét dài dần ra
		var duoi := s.position
		var n := Vector3(truc.x / NX, truc.y / NY, 0.0)
		s.material_override.set_shader_parameter("cat", Vector4(n.x, n.y, 0, n.dot(duoi) + 8.0 - qd * 34.0) if qd < 1.6 else Vector4.ZERO)


# ---------------------------------------------------------------- 4. Ngự Kiếm Phi Tiên

func _quang_4(v: float, tb: float) -> float:
	return xa * pow(clampf((v - tb) / (tc - tb), 0.0, 1.0), 1.35)


func _ngu_kiem(delta: float) -> void:
	var tb: float = moc[CUOI[mat]]
	_di(_quang_4(t, tb), _quang_4(t - delta, tb), delta)
	mien = t > tb and t < tc + 0.15
	if t > tb + 0.12 and t < tc:
		_bong_luot(delta, 0.06, 0.26)
	if t > tb + 0.05 and t < tc - 0.01:
		var w := clampf((t - tb - 0.05) / 0.2, 0.0, 1.0)
		# hình đặt theo chỗ người sẽ tới trong nhịp này (nhân vật chạy trước nút này một nhịp)
		var p := _diem(_cho_nguoi(), DUOI_KIEM[mat], -0.07)
		_cat(_lop("vet", "kn_set_vet", int(t * 24.0) % 8, p, d, 1.0, 1.15, 64.0 - 117.0), p, -91.0 * w)
	else:
		_tat("vet")
	var u := t - tc
	if u < 0.0:
		return
	if _mot_lan("cam"):
		goc2 = _cho_nguoi()
		var tam := goc2 + huong * (1.6 if mat == "trai" else 0.5)
		tran.rung(0.6)
		_den(tam + Vector3(0, 1.4, 0.5), 5.0, 7.0, 0.45)
		var trung := false
		for q: Node3D in _quai():
			var v := q.position - tam
			v.y = 0.0
			if v.length() < 3.2:
				trung = _trung(q, 3.0, (v.normalized() if v.length() > 0.2 else huong) * 8.0, true, 8.0) or trung
		if trung:
			_dung_hinh(0.08)
	var k := int(u * 20.0)
	if k > 13:
		_tat("cam")
	else:
		# tấm cột sét: chỗ cắm ở (104, 98) của ô 208x144
		_lop("cam", "kn_set_cam", k, _diem(goc2, CAM[mat], -0.06, true) + Vector3(0, 26.0 * NY, 0), Vector2.RIGHT, 1.0, 1.15)


# ---------------------------------------------------------------- 5. Vạn Kiếm Quy Tông

func _kiem_o(ten: String, k: int, cao: float, phat := 1.0) -> Sprite3D:
	# mũi kiếm ở hàng 176 của ô 184 (tâm 92); cao: mũi kiếm cách mặt đất (điểm ảnh), âm = ngập đất
	var s := _lop(ten, "kn_kiem_troi", k, cho + Vector3(0, (84.0 + cao) * NY, 0.02), Vector2.RIGHT, 1.0, phat)
	s.material_override.set_shader_parameter("cat", Vector4(0, 1, 0, 0.0) if cao < 8.0 else Vector4.ZERO)
	return s


func _van_kiem() -> void:
	van = Vector3.ZERO
	mien = t < tc + 0.5
	var ti := tc + 0.10
	var u := t - ti
	# vòng sét: co lại báo chỗ kiếm rơi, rồi bung ra lúc chạm đất (nửa trên sau kiếm, nửa dưới nằm trên đất trước kiếm)
	var kv := -1
	if t >= tc - 0.72 and t < tc:
		kv = maxi(3, 12 - int((t - tc + 0.72) / 0.07))
	elif u >= 0.0 and int(u * 20.0) < 13:
		kv = int(u * 20.0)
	if kv >= 0:
		_lop("vong", "kn_vong_set", kv, cho + Vector3(0, 0, -0.06), Vector2.RIGHT, 1.0, 1.15)
	else:
		_tat("vong")
	# kiếm trời
	var treo := 62.0 if mat != "xuong" else 330.0       # đánh xuống: rơi thẳng từ ngoài màn hình, không treo sau lưng người
	if t < tc:
		var v := t - (tc - 0.62)
		if v >= 0.0 and mat != "xuong":
			_kiem_o("kiem", 8 + [14, 13, 12, 11, 11][int(v / 0.0501)] if v < 0.25 else [7, 0, 1, 2, 3, 4, 5, 6, 7][mini(8, int((v - 0.25) / 0.045))], treo)
	elif u < 0.0:
		var w := pow((t - tc) / 0.10, 1.6)
		var cao := treo * (1.0 - w) - NGAP * w
		_kiem_o("kiem", 0, cao)
		for i in 2:
			var b := _kiem_o("bong%d" % i, 0, cao + (i + 1) * 34.0)
			b.material_override.set_shader_parameter("bong", 1.0)
			b.material_override.set_shader_parameter("bong_mau", VANG)
			_mo(b, 0.45 - i * 0.2)
	else:
		_tat("bong0")
		_tat("bong1")
		var k := int((u - 0.52) * 15.0)
		if u < 0.52:
			_kiem_o("kiem", [4, 5, 6, 7, 0, 1, 2, 4][int(u / 0.0651) % 8], -NGAP)
		elif k < 6:
			_kiem_o("kiem", 8 + [7, 8, 11, 12, 13, 14][k], -NGAP)
		else:
			_tat("kiem")
		if u < 1.15:
			_mo(_lop("ho", "kn_ho_dat", 0, cho + Vector3(-2.0 * NX, 7.0 * NY, -0.05), Vector2.RIGHT, 1.0, 0.35), (1.15 - u) / 0.3)
		else:
			_tat("ho")
		if _mot_lan("cam"):
			tran.rung(0.8)
			_den(cho + Vector3(0, 2.5, 0.6), 7.0, 9.0, 0.6)
			_vung(4.0, 4.6, 9.0)
			_dung_hinh(0.06)
		if u >= 0.52 and _mot_lan("vo"):
			tran.rung(0.35)
			_den(cho + Vector3(0, 2.0, 0.6), 4.0, 7.0, 0.35)
			_vung(1.2, 4.2, 0.0)


func _vung(nhan: float, rong: float, hat: float) -> void:
	for q: Node3D in _quai():
		var v := q.position - cho
		v.y = 0.0
		var w := v
		if mat == "xuong":        # kiếm cắm xa trước mặt: con đứng giữa người và kiếm cũng trúng
			w -= huong * clampf(v.dot(huong), -(cho - goc).length(), 0.0)
		if w.length() < rong:
			if _trung(q, nhan, (v.normalized() if v.length() > 0.2 else huong) * 6.0, hat > 0.0, hat):
				tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.7)
