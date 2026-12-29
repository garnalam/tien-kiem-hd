extends "res://chien_dau/chieu_chung.gd"
## Một lần ra chiêu 1-5 của Kim kiếm nữ. Số đo chép từ ảnh động đã duyệt (tools/gif_chieu_kiem_nu.py); hình: tools/ghep_chieu.py.

const KHUNG := preload("res://chien_dau/kim_kiem_kn.gd").CHIEU
const TAM := {              # tấm hiệu ứng: cột, hàng
	"kn_nu_lua_dai": Vector2i(4, 5), "kn_nu_lua_ngan": Vector2i(5, 4), "kn_nu_en": Vector2i(4, 2),
	"kn_nu_vong": Vector2i(8, 7), "kn_nu_bung": Vector2i(4, 3),
	"kn_nu_luoi": Vector2i(4, 2), "kn_nu_cheo": Vector2i(5, 2),
	"kn_nu_kiem": Vector2i(3, 3), "kn_nu_trung": Vector2i(6, 1), "kn_nu_duoi": Vector2i(1, 1),
	"kn_nu_tran": Vector2i(4, 3), "kn_nu_sen": Vector2i(7, 4),
}
# khung đòn chạm: đáp xuống / vẩy kiếm / chém nhát hai / bắt lại kiếm / hất kiếm
const CHAM := [{"trai": 14, "xuong": 12, "len": 13}, {"trai": 20, "xuong": 18, "len": 17}, {"trai": 10, "xuong": 9, "len": 8},
	{"trai": 19, "xuong": 18, "len": 17}, {"trai": 12, "xuong": 15, "len": 10}]
const NGHI := [0.36, 0.26, 0.28, 0.12, 0.62]        # sau khi chạm bao lâu thì được cắt sang đòn khác / đi tiếp
const DAI_TONG := [1.1, 0.9, 1.2, 0.5, 1.7]         # sau khi chạm hiệu ứng còn chạy tối đa bao lâu

# chiêu 1: khung bật bay, quãng bay (m), độ cao dải lụa (điểm ảnh)
const BAT := {"trai": 6, "xuong": 7, "len": 4}
const BAY_XA := {"trai": 6.5, "xuong": 5.6, "len": 5.8}
const LUA_CAO := {"trai": 47.0, "xuong": 0.0, "len": 34.0}
const LUA_LUI := {"trai": -10.0, "xuong": 0.0, "len": -8.0}        # đầu dải lụa lùi sau chỗ đứng
const LUA_THEM := {"trai": 14.0, "xuong": 46.0, "len": 12.0}       # dải lụa hiện tới quá người bao nhiêu
# én: chỗ cất cánh dọc dải lụa (0-1), tốc độ bay (trước mặt / phải, xuống; điểm ảnh mỗi giây), bay trễ
const EN := {
	"trai": [[0.15, 125, -105, 0.0], [0.32, 150, -60, 0.05], [0.50, 145, -130, 0.03], [0.66, 165, -30, 0.09], [0.82, 150, -90, 0.06], [0.97, 170, -55, 0.11]],
	"xuong": [[0.10, -95, -65, 0.0], [0.28, 100, -75, 0.05], [0.48, -115, -30, 0.03], [0.64, 115, -35, 0.08], [0.82, -100, 15, 0.06], [0.97, 105, 20, 0.10]],
	"len": [[0.10, 100, -30, 0.0], [0.28, -105, -45, 0.05], [0.48, 110, -75, 0.03], [0.64, -100, -95, 0.08], [0.82, 95, -120, 0.06], [0.97, -85, -130, 0.10]],
}
# chiêu 2: khung bắt đầu quét kiếm. Vòng hoa nằm nghiêng quanh người: NGA phần chiều dọc của ảnh là chiều sâu thật.
const QUET := {"trai": 3, "xuong": 2, "len": 2}
const NGA := 0.7
# chiêu 3: khung rời đất, chạm đất, chém nhát một; chỗ mũi kiếm lúc chém (trước mặt, xuống)
const LUI_KHUNG := {"trai": [3, 10, 6], "xuong": [3, 10, 6], "len": [3, 11, 6]}
const MUI := {"trai": Vector2(56, -44), "xuong": Vector2(0, -14), "len": Vector2(0, -84)}
const LUI_XA := 1.6
const TOA := 1.9            # hai lưỡi trăng toả ngang bao xa (m) trước khi gặp nhau
const GAP := 0.40           # sau nhát hai bao lâu thì hai lưỡi gặp nhau
# chiêu 4: khung phóng kiếm; tay lúc phóng, lúc bắt (trước mặt, xuống); hướng kiếm khi về tay (độ)
const PHONG := {"trai": 2, "xuong": 2, "len": 2}
const TAY := {"trai": [Vector2(41, -33), Vector2(27, -25), 33.0], "xuong": [Vector2(-28, -24), Vector2(-28, -24), 205.0], "len": [Vector2(12, -72), Vector2(22, -42), 78.0]}
# đường kiếm: tới trước (m, địch ở 5), sang ngang (m), 1 = xuyên qua địch
const DUONG := [[2.6, 0.2, 0], [5.0, 0.0, 1], [7.4, -0.5, 0], [8.0, 0.7, 0], [6.8, 1.3, 0], [5.0, 0.0, 1], [3.7, -1.2, 0], [3.0, -0.3, 0], [3.7, 0.9, 0],
	[5.0, 0.0, 1], [6.6, -1.5, 0], [5.4, -2.3, 0], [2.8, -1.7, 0]]
const DUOI_DAI := 124.0     # vệt sáng sau kiếm (điểm ảnh)
# chiêu 5: sen mọc cách người bao xa nếu không có địch, gần nhất, xa nhất (xuống: phải đủ xa kẻo sen che người)
const SEN := {"trai": Vector3(5.4, 4.2, 8.0), "xuong": Vector3(8.8, 8.0, 9.4), "len": Vector3(6.3, 5.2, 8.0)}

var diem: PackedVector3Array        # chiêu 4: đường kiếm, quãng đường trên màn hình tới từng điểm, các quãng xuyên địch
var dai: PackedFloat32Array
var xuyen: Array = []
var day: MeshInstance3D


func _init() -> void:
	bang = KHUNG
	tam_hu = TAM
	cham = CHAM
	nghi = NGHI
	dai_tong = DAI_TONG


func _vao(cach: float) -> void:
	match so:
		0: xa = BAY_XA[mat]
		2: xa = clampf(cach, 3.4, 8.0) if cach > 0.0 else 5.6
		3: xa = clampf(cach, 4.0, 8.0) if cach > 0.0 else 5.0
		4:
			var v: Vector3 = SEN[mat]
			cho = goc + huong * (clampf(cach, v.y, v.z) if cach > 0.0 else v.x)


func _chay(delta: float) -> void:
	match so:
		0: _nhat_thiem(delta)
		1: _mai_vu()
		2: _kiem_khi(delta)
		3: _ngu_kiem()
		4: _van_kiem()


## Vectơ trong cảnh -> trên màn hình (điểm ảnh, x phải, y lên).
func _man(v: Vector3) -> Vector2:
	return Vector2(v.x / NX, (v.y - v.z * SAU) / NY)


# ---------------------------------------------------------------- 1. Kim Quang Nhất Thiểm: lướt kéo dải lụa vàng, lụa vỡ thành đàn én

func _quang_1(v: float) -> float:
	var tb: float = moc[BAT[mat]]
	return xa * (1.0 - pow(1.0 - clampf((v - tb) / (tc - tb), 0.0, 1.0), 1.8))


func _nhat_thiem(delta: float) -> void:
	_di(_quang_1(t), _quang_1(t - delta), delta)
	var u: float = t - moc[BAT[mat]]
	mien = u > -0.05 and t < tc + 0.12
	if u < 0.0:
		goc = _cho_nguoi()
		return
	if _mot_lan("luot"):
		tran.bui(nguoi.position)
		tran.rung(0.12)
	if t < tc:
		_bong_luot(delta, 0.05, 0.3)
		for q: Node3D in _quai():        # dải lụa quét qua con nào con đó khựng lại, lụa vỡ mới trúng đòn
			if not da.has(q) and q.position.distance_to(nguoi.position) < 1.8:
				da[q] = true
				q.troi_chan(tc + 0.2 - t)
	if _trong_chieu():
		goc2 = _cho_nguoi()
	# dải lụa nằm dọc đường bay thật trong cảnh; đi chéo thì kéo cho vừa quãng lướt
	var duong := goc2 - goc
	var moi := Vector2(huong.x / NX, huong.z * SAU / NY).length()       # mấy điểm ảnh cho 1 m
	var la_dai := xa * moi > 125.0
	var keo := clampf(xa * moi / (177.0 if la_dai else 85.0), 0.75, 1.2)
	var dau: Vector3 = goc + huong * (LUA_LUI[mat] / moi) + Vector3(lech.x * ben * NX, LUA_CAO[mat] * NY, 0)
	var v := t - tc - 0.16
	var k := int(u * 18.0) % 8 if v < 0.0 else 8 + int(v * 18.0)
	if u < 0.03 or k > 19:
		_tat("lua")
	else:
		var s := _lop("lua", "kn_nu_lua_dai" if la_dai else "kn_nu_lua_ngan", k, dau, d, 1.0, 1.15, 103.0 if la_dai else 62.0)
		var doc := Vector2(-d.y, d.x) * (1.0 if d.x > -0.0001 else -1.0)
		s.global_transform = Transform3D(Basis(huong * keo / (moi * 0.0416667), Vector3(doc.x * 0.88, doc.y * 1.05, 0), Vector3.BACK), dau + Vector3(0, 0, -0.07))
		s.material_override.set_shader_parameter("cat", Vector4(-huong.x, 0, -huong.z, -(huong.dot(goc) + duong.dot(huong) + LUA_THEM[mat] / moi)))
	for i in 6:
		var e: Array = EN[mat][i]
		var w: float = v - e[3]
		var ten := "en%d" % i
		if w < 0.0 or w >= 0.62:
			_tat(ten)
			continue
		var l := w + w * w * 0.9
		var p: Vector3 = dau + huong * ((204.0 if la_dai else 124.0) * keo * e[0] / moi)
		p += Vector3(e[1] * l * NX * ben, -e[2] * l * NY, 0.1 if e[0] < 0.4 else -0.12)       # con cất cánh sát người thì ở sau lưng người
		_mo(_lop(ten, "kn_nu_en", (int(w * 22.0) + i * 3) % 8, p, Vector2(signf(e[1]) * ben, 0)), (0.62 - w) / 0.2)
	if v >= 0.0 and _mot_lan("no"):
		var trung := false
		var l := maxf(duong.length(), 0.1)
		for q: Node3D in _quai():
			var w := q.position - goc
			w.y = 0.0
			var doc := w.dot(huong)
			if doc > -0.6 and doc < l + 1.4 and (w - huong * doc).length() < 1.5:
				if _trung(q, 2.6, huong * 3.0, true, 5.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.8)
					trung = true
		tran.rung(0.3 if trung else 0.1)
		_den(goc + duong * 0.5 + Vector3(0, 1.4, 0.5), 3.5, 6.0, 0.4)


# ---------------------------------------------------------------- 2. Mai Hoa Kiếm Vũ: xoay người múa kiếm, vòng cánh mai quanh người rồi vẩy bung ra

## Hình nằm nghiêng quanh người: điểm (x, y) của ảnh đặt tại p, nửa trên ngả ra sau, nửa dưới ngả ra trước.
func _nam(ten: String, tam: String, k: int, p: Vector3, neo: Vector2, co: Vector2) -> Sprite3D:
	var s := _lop(ten, tam, k, p, Vector2.RIGHT, 1.0, 1.15, co.x * 0.5 - neo.x)
	s.offset.y = neo.y - co.y * 0.5
	s.global_transform = Transform3D(Basis(Vector3(0.88 * ben, 0, 0), Vector3(0, 1.05 * (1.0 - NGA), -1.05 * NGA / SAU), Vector3.BACK), p)
	return s


func _mai_vu() -> void:
	van = Vector3.ZERO
	var u: float = t - moc[QUET[mat]]
	if u < 0.0:
		return
	if _trong_chieu():
		goc2 = _cho_nguoi()
	mien = t < tc
	var cao := 8.0 + 22.0 * clampf((u - 0.25) / 0.45, 0.0, 1.0) + (8.0 if mat == "xuong" else 0.0)
	if t < tc + 0.03:      # vòng hoa mọc theo đường kiếm, càng lúc càng nhanh
		var k: int = nguoi.THE[mat] * 13 + mini(int(u / 0.42 * 13.0), 12) if u < 0.42 else 39 + int(u * 16.0 + u * u * 5.0) % 12
		_nam("vong", "kn_nu_vong", k, goc2 + Vector3(lech.x * ben * NX, cao * NY, 0), Vector2(116, 74), Vector2(224, 144))
		if u > 0.3 and tc - t > 0.12 and _mot_lan("quet%d" % int((u - 0.3) / 0.25)):
			_vung(goc2, 3.6, 0.4, 0.0)
		return
	_tat("vong")
	var v := t - tc - 0.03
	var k2 := int(v * 30.0) if v < 0.1 else 3 + int((v - 0.1) * 13.0)
	if k2 > 10:
		_tat("bung")
	else:
		var p := goc2 + huong * 1.1 * (1.0 - pow(1.0 - minf(1.0, v / 0.35), 3.0))
		_nam("bung", "kn_nu_bung", k2, p + Vector3(lech.x * ben * NX, (cao - 22.0 * maxf(0.0, v - 0.15)) * NY, 0), Vector2(132, 98), Vector2(256, 192))
	if _mot_lan("vay"):
		tran.rung(0.4)
		tran.bui(goc2)
		_den(goc2 + Vector3(0, 1.6, 0.6), 4.0, 7.0, 0.4)
		if _vung(goc2 + huong * 0.8, 4.4, 1.5, 6.0):
			_dung_hinh(0.05)


## Trúng mọi con quanh tam. Trả về có trúng con nào không.
func _vung(tam: Vector3, rong: float, nhan: float, hat: float) -> bool:
	var trung := false
	for q: Node3D in _quai():
		var w := q.position - tam
		w.y = 0.0
		if w.length() < rong and _trung(q, nhan, (w.normalized() if w.length() > 0.2 else huong) * (7.0 if hat > 0.0 else 0.4), hat > 0.0, hat):
			trung = true
	return trung


# ---------------------------------------------------------------- 3. Kiếm Khí Trảm: bật lùi trên không chém hai nhát, hai lưỡi trăng bay vòng rồi chéo nhau

func _quang_3(v: float) -> float:
	var tr: float = moc[LUI_KHUNG[mat][0]]
	var td: float = moc[LUI_KHUNG[mat][1]]
	return -LUI_XA * (1.0 - pow(1.0 - clampf((v - tr) / (td - tr), 0.0, 1.0), 1.7))


func _kiem_khi(delta: float) -> void:
	_di(_quang_3(t), _quang_3(t - delta), delta)
	var tr: float = moc[LUI_KHUNG[mat][0]]
	var td: float = moc[LUI_KHUNG[mat][1]]
	mien = t > tr and t < td
	if t > tr + 0.03 and t < td:
		_bong_luot(delta, 0.06, 0.26, true)
	var tg := tc + GAP
	var dich_den := goc + huong * xa + Vector3(lech.x * ben * NX, 26.0 * NY, 0.0)
	# sang ngang: đánh ngang thì toả về phía trước màn hình, đánh dọc thì toả sang phải
	var ngang := Vector3(-huong.z, 0, huong.x)
	if (mat == "trai" and ngang.z < 0.0) or (mat != "trai" and ngang.x < 0.0):
		ngang = -ngang
	for i in 2:
		var ta: float = moc[LUI_KHUNG[mat][2]] if i == 0 else tc
		var ten := "luoi%d" % i
		if t < ta or t >= tg:
			_tat(ten)
			continue
		if _mot_lan(ten):
			da[ten] = _diem(_cho_nguoi(), MUI[mat], 0.06 if mat != "len" else -0.06)
			tran.rung(0.15)
		var tu: Vector3 = da[ten]
		var w := pow((t - ta) / (tg - ta), 1.25)
		var cong := ngang * TOA * (-1.0 if i == 0 else 1.0)
		var o := func(x: float) -> Vector3: return tu.lerp(dich_den, x) + cong * sin(PI * pow(clampf(x, 0.0, 1.0), 0.9))
		var p: Vector3 = o.call(w)
		var truc := _man(o.call(minf(1.02, w + 0.03)) - o.call(maxf(0.0, w - 0.01))).normalized()
		var s := _lop(ten, "kn_nu_luoi", int((t - ta) * 24.0) % 8, p, truc, 1.0, 1.15, -46.0)
		var n := Vector3(truc.x / NX, truc.y / NY, 0.0)        # mới ra thì chỉ hiện phần đầu lưỡi
		s.material_override.set_shader_parameter("cat", Vector4(n.x, n.y, 0, n.dot(p) - 18.0) if w < 0.12 else Vector4.ZERO)
		for q: Node3D in _quai():
			if not da.has([i, q]) and Vector2(q.position.x - p.x, q.position.z - p.z).length() < 1.15:
				da[[i, q]] = true
				if _trung(q, 0.7, huong * 1.0):
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.5)
	if t < tg:
		return
	var k := int((t - tg) * 17.0)
	if k > 9:
		_tat("cheo")
	else:
		var s := _lop("cheo", "kn_nu_cheo", k, dich_den + Vector3(0, 0, 0.1), Vector2(ben, 0), 1.0, 1.15, 88.0 - 94.0)
		s.offset.y = 71.0 - 72.0
	if _mot_lan("cheo_no"):
		tran.rung(0.45)
		_den(dich_den + Vector3(0, 0.4, 0.5), 4.5, 6.0, 0.35)
		if _vung(Vector3(dich_den.x, 0, dich_den.z), 2.5, 2.0, 7.0):
			_dung_hinh(0.05)


# ---------------------------------------------------------------- 4. Ngự Kiếm Phi Tiên: phóng kiếm, bắt quyết cho kiếm tự bay xuyên địch ba lượt rồi về tay

## Đường cong mượt qua các mốc, chia theo quãng đường thấy trên màn hình.
func _ve_duong() -> void:
	var ngang := Vector3(0, 0, 1.25) if mat == "trai" else Vector3(0.95 if mat == "xuong" else -0.95, 0, 0)
	if mat == "trai":       # đánh chéo thì sang ngang vẫn vuông góc với hướng đánh
		ngang = Vector3(-huong.z * ben, 0, huong.x * ben) * 1.25
	var q: Array[Vector3] = [_diem(goc, TAY[mat][0], 0.08 if mat != "len" else -0.08)]
	for m: Array in DUONG:
		q.append(goc + huong * (m[0] + xa - 5.0) + ngang * m[1] + Vector3(0, 24.0 * NY, 0))
	q.append(_diem(goc, TAY[mat][1], 0.08))
	q.push_front(q[0])
	q.append(q[-1])
	var dau: Array[int] = []
	for i in range(1, q.size() - 2):
		dau.append(diem.size())
		for j in 24:
			diem.append(q[i].cubic_interpolate(q[i + 1], q[i - 1], q[i + 2], j / 24.0))
	diem.append(q[-1])
	dai.append(0.0)
	for i in range(1, diem.size()):
		dai.append(dai[i - 1] + _man(diem[i] - diem[i - 1]).length())
	for i in DUONG.size():
		if DUONG[i][2] == 1:
			xuyen.append(dai[dau[i + 1]])


func _tai(s: float) -> Vector3:
	var i := clampi(dai.bsearch(s), 1, dai.size() - 1)
	return diem[i - 1].lerp(diem[i], clampf((s - dai[i - 1]) / maxf(dai[i] - dai[i - 1], 0.001), 0.0, 1.0))


func _ngu_kiem() -> void:
	van = Vector3.ZERO
	var t1: float = moc[PHONG[mat]]
	if t < t1:
		goc = _cho_nguoi()
		return
	if _mot_lan("phong"):
		_ve_duong()
		tran.rung(0.12)
	var w := (t - t1) / (tc - t1)
	var tong_dai := dai[-1]
	if w < 1.0:
		var s := tong_dai * w
		var p := _tai(s)
		var truc := _man(_tai(minf(tong_dai, s + 3.0)) - _tai(maxf(0.0, s - 3.0))).normalized()
		truc.x *= ben       # tính như đang quay phải, vẽ thì soi gương
		var g := truc.angle()
		if w > 0.88:        # sắp về tay: xoay chuôi về phía tay
			g += wrapf(deg_to_rad(TAY[mat][2]) - g, -PI, PI) * pow((w - 0.88) / 0.12, 0.7)
		var h := _lop("kiem", "kn_nu_kiem", int(t * 20.0) % 9, p, Vector2.RIGHT, 1.0, 1.1, 63.0 - 75.0)
		h.offset.y = 21.0 - 23.0
		h.global_transform = Transform3D(Basis(Vector3(cos(g) * ben * 0.88, sin(g) * 1.05, 0), Vector3(-sin(g) * ben * 0.88, cos(g) * 1.05, 0), Vector3.BACK), p)
		_ve_duoi(s, minf(1.0, (1.0 - w) / 0.1))
		for q: Node3D in _quai():
			if Vector2(q.position.x - p.x, q.position.z - p.z).length() < 1.15 and t - da.get(q, -1.0) > 0.28:
				da[q] = t
				var cuoi: bool = s > xuyen[2] - 40.0
				if _trung(q, 1.0, huong * (6.0 if cuoi else 0.5), cuoi, 5.0 if cuoi else 0.0):
					tran.rung(0.2)
					tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.45)
	else:
		_tat("kiem")
		if day:
			day.visible = false
	for i in 3:
		var u: float = t - (t1 + xuyen[i] / tong_dai * (tc - t1) - 0.05)
		if u < 0.0 or u >= 0.3:
			_tat("trung%d" % i)
		else:
			_lop("trung%d" % i, "kn_nu_trung", int(u * 20.0), _tai(xuyen[i]) + Vector3(0, 0, 0.12), Vector2(-1.0 if i == 1 else 1.0, 0), 1.0, 1.15)


## Vệt sáng mảnh uốn theo đường kiếm vừa bay qua; s: kiếm đang ở quãng nào, con: còn dài bao nhiêu phần.
func _ve_duoi(s: float, con: float) -> void:
	if day == null:
		day = MeshInstance3D.new()
		day.mesh = ImmediateMesh.new()
		day.top_level = true
		day.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		day.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("anh", load("res://chien_dau/kn_nu_duoi.png"))
		vl.set_shader_parameter("phat", 1.15)
		day.material_override = vl
		add_child(day)
	var m: ImmediateMesh = day.mesh
	m.clear_surfaces()
	var l := minf(DUOI_DAI * con, s)
	day.visible = l > 4.0
	if not day.visible:
		return
	m.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for i in 41:
		var e := l * i / 40.0
		var p := _tai(s - e)
		var h := _man(_tai(minf(dai[-1], s - e + 2.0)) - _tai(maxf(0.0, s - e - 2.0))).normalized()
		var n := Vector3(-h.y * NX, h.x * NY, 0.0) * 3.0
		for b in 2:
			m.surface_set_uv(Vector2(1.0 - e / DUOI_DAI, b))
			m.surface_add_vertex(p + (n if b == 0 else -n) + Vector3(0, 0, -0.02))
	m.surface_end()


# ---------------------------------------------------------------- 5. Vạn Kiếm Quy Tông: hất kiếm, đoá sen cánh là lưỡi kiếm mọc từ đất

func _van_kiem() -> void:
	van = Vector3.ZERO
	mien = t < tc + 0.5
	var tm := tc + 0.03
	var tv := tm + 0.80
	# vòng sen vẽ dần trên đất báo chỗ, mờ đi lúc sen vỡ
	var u := t - (tc - 0.62)
	if u >= 0.0 and t < tv + 0.25:
		var v := _lop("tran", "kn_nu_tran", mini(11, int(u / 0.05)), cho, Vector2(ben, 0), 1.0, 1.1)
		v.offset.y = 58.0 - 56.0
		v.material_override.set_shader_parameter("lui", 1.5)      # dán sát mặt đất, ai đứng trên cũng ở trước vòng
		_mo(v, (tv + 0.25 - t) / 0.25)
	else:
		_tat("tran")
	u = t - tm
	if u < 0.0:
		return
	var k := 17 + int((t - tv) * 17.0)
	if u < 0.30:
		k = mini(8, int(u / 0.034))
	elif t < tv:
		k = 9 + int((u - 0.30) * 18.0) % 8
	if k > 26:
		_tat("sen")
	else:
		var s := _lop("sen", "kn_nu_sen", k, cho + Vector3(0, 0, -0.12), Vector2.RIGHT, 1.0, 1.0)
		s.offset.y = 163.0 - 104.0
	if _mot_lan("moc"):
		tran.rung(0.4)
	if u > 0.1 and _mot_lan("no"):
		tran.rung(0.8)
		tran.bui(cho)
		_den(cho + Vector3(0, 2.5, 0.8), 6.0, 9.0, 0.6)
		_trung_sen(4.0, 4.0, 9.0)
		_dung_hinh(0.06)
	if t >= tv and _mot_lan("vo"):
		tran.rung(0.35)
		_den(cho + Vector3(0, 2.0, 0.8), 4.5, 7.0, 0.35)
		_trung_sen(1.2, 4.4, 0.0)


func _trung_sen(nhan: float, rong: float, hat: float) -> void:
	for q: Node3D in _quai():
		var v := q.position - cho
		v.y = 0.0
		var w := v
		if mat == "xuong":        # sen mọc xa trước mặt: con đứng giữa người và sen cũng trúng
			w -= huong * clampf(v.dot(huong), -(cho - goc).length(), 0.0)
		if w.length() < rong and _trung(q, nhan, (v.normalized() if v.length() > 0.2 else huong) * 5.0, hat > 0.0, hat):
			tran.no_vang(q.position + Vector3(0, 1.0, 0.2), 0.7)
