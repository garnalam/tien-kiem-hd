extends "res://chien_dau/ve_gay.gd"
## Hiệu ứng phái Cung: mũi tên và cây cung đúng như cái đang cầm, đuôi mực, vệt xuyên, vòng khí, hạt bồ công anh (người dùng duyệt 31/12/2026, phác thảo ở gen_ai/phac_thao_hieu_ung/cung_2/).
## Bút nét mực, tia, cung, vòng sóng, lá, dây leo dùng lại của phái Tiêu, phái Gậy (ve_tieu.gd, ve_gay.gd) với bảng màu riêng. Mọi hình và màu khai ở MỘT chỗ là bảng CUNG:
## sau này đổi vũ khí thì chỉ thêm dòng ở đó. Tấm hình do ve_ten.py trong thư mục phác thảo vẽ; ô nào ở đâu: O_CAT, NEO, DAY.

const PHAI_ := Vector3(1, 0, 0)
const TREN := Vector3(0, 0.838, -0.5456)      # hướng lên trên của màn hình
const OO := 0.0366667                          # một điểm ảnh rộng mấy mét
## mau: 0..5 sáng tới sẫm (tia, lõi nét), 6 mực, 7 viền, 8 viền lá, 9 10 11 dây leo, 12 13 cánh hoa / lông hạt, 14 15 lá.
const CUNG := {
	"moc_cung": {"tam": preload("res://chien_dau/cu_vk_nam.png"),
		"mau": ["fffbe6", "ecdcb4", "c4d68a", "8fc466", "4f8a42", "2a5232", "10241a", "a9d27a", "1c3a22", "1f3a22", "3f7434", "86b454", "cfe6b4", "fffdf4", "5c9a4a", "a8cf6e"]},
	"moc_cung_nu": {"tam": preload("res://chien_dau/cu_vk_nu.png"),
		"mau": ["fffdf4", "f6e6c0", "e0bd8a", "b9824f", "7e4e36", "4f2f20", "43281b", "f6e6c0", "26402a", "1f3a22", "447a3c", "8dbd58", "f0dcae", "fffdf4", "6fa650", "a8cf6e"]},
}
## Sáu ô trong tấm hình: tên nhỏ, vừa, lớn, cung nhỏ, cung lớn, cung lớn kéo căng. Mỗi ô: khung cắt, điểm neo (đầu tên / tay cầm cung), hai đầu dây cung tính từ tay cầm.
enum { NHO, VUA, LON, C_NHO, C_THA, C_KEO }
const O_CAT := [Vector4(1, 1, 37, 13), Vector4(1, 16, 54, 17), Vector4(1, 35, 108, 27), Vector4(1, 64, 51, 76), Vector4(1, 142, 80, 142), Vector4(1, 286, 110, 130)]
const NEO := [Vector2(35, 6), Vector2(52, 8), Vector2(106, 13), Vector2(41, 38), Vector2(67, 71), Vector2(98, 65)]
const DAY := [[], [], [], [Vector2(-9.76, -28.37), Vector2(-9.76, 28.37)], [Vector2(-15.44, -58.56), Vector2(-15.44, 58.56)], [Vector2(-29.96, -53.07), Vector2(-29.96, 53.07)]]

var mui_ := {}                # tên đang bay: số -> {p, h, o, luc, bong}
var cam_: Array = []          # tên cắm lại: [lúc, chỗ, hướng, ô, giây]
var bong_cung: Array = []     # bóng cung: {p, h, luc, keo, giu, lon, tuot}
var hut_: Array = []          # gió tụ về đầu tên
var gio_: Array = []          # sợi gió thổi ngang: [lúc, chỗ, vận tốc, giây, dài, pha, dày]
var hat_: Array = []          # hạt bồ công anh bay: [lúc, chỗ, vận tốc, giây, pha, cỡ]
var bong_: Array = []         # bông lớn: {p, luc, vo, cao, r}
var gh: Node3D                # gio_hat: con nào đang dính hạt
var so_moi := 0
var vang := 0.0                # đã đổi sang nhân vật khác bao lâu
var san_tu := -9.0
var san_het := -9.0
var san_ban := [-9.0, -9.0, -9.0]      # mũi chờ thứ i vừa bắn đi lúc nào
var dinh_: Array = []          # tên cắm trên người quái: [quái, lệch, hướng, ô, lúc, giây]
var vach_: Array = []          # vệt xuyên thẳng: [lúc, đầu, cuối, dày, giây]
var khi_: Array = []           # vòng khí quanh đường tên: [lúc, chỗ, hướng, r, giây]


## Bút vẽ của người đang chơi, chưa có thì tạo; đổi sang người khác thì ít lâu sau tự bỏ.
static func lay_ve(n: CharacterBody3D) -> Node3D:
	var c: Variant = n.get_meta("ve_cung") if n.has_meta("ve_cung") else null
	if is_instance_valid(c) and c.bo == n.bo_hinh:
		return c
	if is_instance_valid(c):
		c.queue_free()
	var v: Node3D = load("res://chien_dau/ve_cung.gd").new()
	v.nguoi = n
	v.bo = n.bo_hinh
	n.tran.add_child(v)
	n.set_meta("ve_cung", v)
	return v


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	vk = CUNG[bo]
	for h: String in vk.mau:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	toi_da_net = 3200
	tia_ = _dam(TOI_DA_TIA, preload("res://chien_dau/tia_mai.gdshader"))
	net_ = _dam(toi_da_net, preload("res://chien_dau/net_tieu.gdshader"))
	gay_ = _dam(200, preload("res://chien_dau/cung_net.gdshader"))
	for i in TOI_DA_TIA:
		tia_.multimesh.set_instance_transform(i, Transform3D(Basis(Vector3.ZERO, Vector3.ZERO, Vector3.ZERO), Vector3.ZERO))
	net_.multimesh.visible_instance_count = 0
	gay_.multimesh.visible_instance_count = 0
	for m: MultiMeshInstance3D in [tia_, net_, gay_]:
		_to_mau(m.material_override)
	gay_.material_override.set_shader_parameter("o_cat", PackedVector4Array(O_CAT))
	gay_.material_override.set_shader_parameter("neo_cat", PackedVector2Array(NEO))
	gay_.material_override.set_shader_parameter("tam", vk.tam)


# ---------------------------------------------------------------- gọi từ chiêu

## Mũi tên `so` đang ở p, bay theo h. day, dai: đuôi mực; bong: mấy bóng tên theo sau.
func bay(so: int, p: Vector3, h: Vector3, o := VUA, day := 5.0, dai := 0.16, bong := 2, may_tia := 0.35) -> void:
	theo(so, p, day, dai, 0.0, may_tia, 0)
	mui_[so] = {"p": p, "h": h, "o": o, "luc": t, "bong": bong}


func cam_lai(p: Vector3, h: Vector3, o := NHO, giay := 0.7) -> void:
	cam_.append([t, p, h, o, giay])


## Gió tụ về đầu mũi tên trong `giay` giây.
func tu(p: Vector3, h: Vector3, giay: float, co := 1.0) -> void:
	hut_.append([t, p + h * 0.7, giay, co, randf() * TAU])


## Bóng cung hiện ra quanh tay: kéo căng trong `keo` giây, bật dây, rồi tan trong `giu` giây.
func cung_bong(p: Vector3, h: Vector3, lon: bool, keo: float, giu := 0.3) -> void:
	bong_cung.append({"p": p, "h": h.normalized(), "luc": t, "keo": keo, "giu": giu, "lon": lon, "bat": false})


## Buông tên: chớp ở đầu cung, tia văng tới, lá bay theo.
func buong(p: Vector3, h: Vector3, manh := 1.0) -> void:
	sao(p + h * 0.7 + MAY * 0.4, 0.5 * manh, 4, 0.09)
	for i in int(12 * manh):
		tia(p + h * 0.6, h * randf_range(4.0, 11.0) * manh + Vector3(randf_range(-1.2, 1.2), randf_range(-0.8, 2.2), randf_range(-1.0, 1.0)), randf_range(0.2, 0.45), randf())
	for i in (int(4 * manh) if manh > 0.7 else 0):
		la(p + h * 0.3, h * randf_range(1.0, 4.0) + Vector3(0, randf_range(0.5, 2.0), randf_range(-1.0, 1.0)))
	var ng := Vector3(-h.z, 0, h.x)
	for k: float in [-1.0, 1.0]:
		gio_.append([t, p + h * 0.3 + ng * 0.35 * k + Vector3(0, 0.12 * k, 0), h * 13.0, 0.26, 1.5 * manh, k, 3.0])


## Tên xuyên qua con quái theo hướng h.
func xuyen(p: Vector3, h: Vector3, manh := 1.0) -> void:
	var v := h.normalized()
	nhat_cua.append([t, p, v * minf(manh, 1.5)])
	if manh > 0.8:
		van(p + MAY * 0.6, 5, 1.1 * manh, 0.28, atan2(v.dot(TREN), v.x), 0.7)
		van_muc(p, int(7 * manh), 3.0, 7.0, 2.0, 4.0)
	for i in int(8 * manh):
		tia(p + MAY * 0.2, v * randf_range(3.0, 9.0) + Vector3(randf_range(-1.5, 1.5), randf_range(0.0, 2.5), randf_range(-1.0, 1.0)), randf_range(0.2, 0.45), randf())
	if manh > 0.8:
		for i in 3:
			la(p, v * randf_range(1.5, 3.5) + Vector3(0, randf_range(0.8, 2.4), randf_range(-1, 1)))


func hat_bay(p: Vector3, v: Vector3, giay := 1.1, co := 1.0) -> void:
	if hat_.size() < 90:
		hat_.append([t, p, v, giay, randf() * TAU, co])


## Bông nhỏ vỡ: hạt toả ra.
func vo_nho(p: Vector3, so := 9, nhanh := 2.2) -> void:
	for i in so:
		var g := TAU * i / so + randf() * 0.4
		hat_bay(p, Vector3(cos(g), sin(g) * 0.8 + 0.5, 0.2 * sin(g * 3.0)) * randf_range(0.6, 1.0) * nhanh, randf_range(0.8, 1.3))


## Một đợt gió thổi từ quanh p theo h: nhiều sợi mực uốn.
func thoi(p: Vector3, h: Vector3, rong: float, so: int, giay: float, toc: float) -> void:
	var ng := Vector3(-h.z, 0, h.x)
	for i in so:
		gio_.append([t + randf() * giay * 0.5, p + ng * randf_range(-rong, rong) + Vector3(0, randf_range(0.15, 2.1), 0), h * toc * randf_range(0.8, 1.25), giay * randf_range(0.55, 0.8), randf_range(1.4, 2.8), randf() * TAU, randf_range(2.0, 5.0)])


## Xoáy mực quanh p trôi đi `di` mét trong `giay` giây.
func xoay_troi(p: Vector3, di: Vector3, r: float, giay: float) -> void:
	for i in 4:
		var y: float = [0.08, 0.6, 1.2, 1.8][i]
		var ra: float = r * [0.95, 0.62, 0.72, 0.85][i]
		var g0 := i * 1.3
		var m := cung(p + Vector3(0, y, 0), [4, 3, 3, 2][i], true, giay + 0.25, r + 0.4, func(k: float) -> Array: return [ra * (0.75 + 0.25 * sin(k * PI)), g0 - k * 13.0, 1.7, [6.5, 5.0, 4.5, 4.0][i] * minf(k * 8.0, 1.0) * clampf((1.0 - k) * 4.0, 0.0, 1.0)])
		m.create_tween().tween_property(m, "position", m.position + di, giay).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)


## Bông bồ công anh lớn mọc ở p, `vo` giây nữa thì vỡ.
func bong_lon(p: Vector3, vo: float, cao := 3.5, r := 1.5) -> void:
	bong_.append({"p": p, "luc": t, "vo": vo, "cao": cao, "r": r})


# ---------------------------------------------------------------- mỗi khung

func _ranh() -> bool:
	return false


func _ve_luon(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	vang = 0.0 if nguoi.bo_hinh == bo else vang + delta
	if vang > 8.0:
		queue_free()
		return
	for so: int in mui_.keys():
		var m: Dictionary = mui_[so]
		if t - m.luc > 0.05:
			mui_.erase(so)
			continue
		if duong.has(so):
			var ds: Array = duong[so].ds
			for j in range(m.bong, 0, -1):
				var p1 := _cho_luc(ds, t - 0.04 * j)
				var h1 := p1 - _cho_luc(ds, t - 0.04 * j - 0.03)
				if p1.distance_to(m.p) > 0.35 and h1.length() > 0.02:
					_hinh(p1, h1, m.o, true, 0.12 + 0.24 * j, -0.12)
		_hinh(m.p, m.h, m.o, false, 0.0, 0.3)
	for x: Array in cam_:
		var e: float = t - x[0]
		var rung: float = sin(e * 55.0) * 0.09 * exp(-e * 9.0)
		_hinh(x[1], (x[2] as Vector3).rotated(MAY, rung), x[3], false, clampf((e - x[4]) / 0.25, 0.0, 1.0), 0.2)
	cam_ = cam_.filter(func(x: Array) -> bool: return t - x[0] < x[4] + 0.25)
	for b: Dictionary in bong_cung:
		_ve_cung(b)
	bong_cung = bong_cung.filter(func(b: Dictionary) -> bool: return t - b.luc < b.keo + b.giu)
	_ve_hut()
	_ve_gio()
	_ve_hat()
	for b: Dictionary in bong_:
		_ve_bong_lon(b)
	bong_ = bong_.filter(func(b: Dictionary) -> bool: return t - b.luc < b.vo + 0.4)
	_ve_dinh()
	_ve_san()
	_ve_dinh_ten()
	_ve_vach()
	_ve_khi()
	for id: int in day_.keys():
		var d: Dictionary = day_[id]
		if not is_instance_valid(d.q) or t > d.het + 0.25:
			day_.erase(id)
			continue
		if not d.q.con_song():
			d.het = minf(d.het, t)
		var e: float = t - d.luc
		_day(d.q.get_global_transform_interpolated().origin + Vector3(0, d.q.cao, 0), 0.6, 0.42, 1.05, 1.75, clampf(e / 0.26, 0.0, 1.0), clampf((t - d.het + 0.05) / 0.3, 0.0, 0.97), e)
	_ve_van()
	_ve_la_bay()


func _hinh(p: Vector3, h: Vector3, o: int, bong: bool, tan: float, gan: float) -> void:
	if so_gay >= 200:
		return
	gay_.multimesh.set_instance_transform(so_gay, Transform3D(Basis(h, Vector3(1.0 if bong else 0.0, tan, gan), Vector3(o, 0, 1)), p))
	so_gay += 1


## Điểm (x tới trước, y xuống dưới, tính bằng điểm ảnh) quanh tay cầm của cây cung đang chĩa theo h.
func _diem(p: Vector3, h: Vector3, x: float, y: float) -> Vector3:
	var d := Vector2(h.x, h.dot(TREN)).normalized()
	var n := Vector2(d.y, -d.x) if d.x < 0.0 else Vector2(-d.y, d.x)
	var e := (d * x - n * y) * OO
	return p + PHAI_ * e.x + TREN * e.y


func _ve_cung(b: Dictionary) -> void:
	var e: float = t - b.luc
	var u := clampf(e / b.keo, 0.0, 1.0)
	var tan := clampf(1.0 - u * 2.5, 0.0, 1.0) if e < b.keo else clampf((e - b.keo) / b.giu, 0.0, 1.0)
	var keo: bool = e < b.keo and u > 0.45
	var o := (C_KEO if keo else C_THA) if b.lon else C_NHO
	var p: Vector3 = b.p
	var lui := -0.55
	_hinh(p, b.h, o, true, tan, lui)
	if tan > 0.8:
		return
	var d: Array = DAY[o]
	var a := _diem(p, b.h, d[0][0], d[0][1])
	var c := _diem(p, b.h, d[1][0], d[1][1])
	var tay: float = d[0][0]
	if e < b.keo:
		tay -= (46.0 if b.lon else 20.0) * u * u
	else:      # dây bật: rung mấy nhịp
		tay += (9.0 if b.lon else 5.0) * sin((e - b.keo) * 90.0) * exp(-(e - b.keo) * 14.0)
	var g := _diem(p, b.h, tay, 0.0)
	for k: Vector3 in [a, c]:
		_doan(k, g, 3.0, 3.0, 5, 5, lui + 0.02, minf(tan, 0.98))
		_doan(k, g, 1.0, 1.0, 1, 0, lui + 0.05, minf(tan, 0.98))


func _ve_hut() -> void:
	for x: Array in hut_:
		var k: float = (t - x[0]) / x[2]
		for i in 6:
			var ki := clampf(k * 1.35 - 0.06 * i, 0.0, 1.0)
			if ki <= 0.0 or ki >= 1.0:
				continue
			var cu := Vector3.INF
			for j in 6:
				var kj := clampf(ki - 0.05 * j, 0.0, 1.0)
				var r: float = 1.7 * x[3] * (1.0 - kj * kj) + 0.1
				var g: float = x[4] + TAU * i / 6.0
				var c: Vector3 = x[1] + PHAI_ * cos(g) * r + TREN * sin(g) * r * 0.8
				if cu != Vector3.INF:
					_net_muc(cu, c, 4.0 - j * 0.6, 3.4 - j * 0.6)
				cu = c
	hut_ = hut_.filter(func(x: Array) -> bool: return t - x[0] < x[2])


func _ve_gio() -> void:
	for x: Array in gio_:
		var e: float = t - x[0]
		if e < 0.0:
			continue
		var k: float = e / x[3]
		var h: Vector3 = (x[2] as Vector3).normalized()
		var ng := Vector3(-h.z, 0, h.x)
		var dau: Vector3 = x[1] + x[2] * e * (1.0 - 0.3 * k)
		var dai: float = x[4] * minf(k * 4.0, 1.0) * (1.0 - 0.5 * k)
		var cu := Vector3.INF
		for j in 8:
			var s := dai * j / 7.0
			var c := dau - h * s + (Vector3.UP * 0.16 + ng * 0.12) * sin(x[5] + (dau.dot(h) - s) * 2.2)
			if cu != Vector3.INF:
				var w0: float = x[6] * sin(PI * clampf((j - 0.6) / 7.0, 0.08, 1.0)) * clampf((1.0 - k) * 2.5, 0.0, 1.0)
				var w1: float = x[6] * sin(PI * clampf((j + 0.4) / 7.0, 0.0, 0.96)) * clampf((1.0 - k) * 2.5, 0.0, 1.0)
				_net_muc(cu, c, maxf(w0, 0.8), maxf(w1, 0.8), 0.0, 0.1)
			cu = c
	gio_ = gio_.filter(func(x: Array) -> bool: return t - x[0] < x[3])


## Một hạt: cuống mảnh, trên đầu xoè chùm lông tơ trắng.
func _hat(c: Vector3, g: float, co: float, tan: float) -> void:
	var v := PHAI_ * cos(g) + TREN * sin(g)
	var n := PHAI_ * -sin(g) + TREN * cos(g)
	var dau := c + v * 0.12 * co
	_doan(c, dau, 1.0, 1.0, 5, 4, 0.33, tan)
	for k: float in [-1.0, 0.0, 1.0]:
		var e := dau + (v * (1.0 - absf(k) * 0.5) + n * k) * 0.09 * co
		_doan(dau, e, 1.0, 2.6, 5, 5, 0.3, tan)
		_doan(dau, e, 1.0, 1.0, 12, 13, 0.34, tan)


func _ve_hat() -> void:
	for x: Array in hat_:
		var e: float = t - x[0]
		var c: Vector3 = x[1] + x[2] * (1.0 - exp(-e * 2.2)) / 2.2 + Vector3(sin(e * 3.0 + x[4]) * 0.15, 0.16 * e, 0)
		_hat(c, PI * 0.5 + 0.5 * sin(e * 3.0 + x[4]), x[5], clampf((e / x[3] - 0.7) / 0.3, 0.0, 0.97))
	hat_ = hat_.filter(func(x: Array) -> bool: return t - x[0] < x[3])


## Con nào đang dính hạt: bông nhỏ mọc trên đầu.
func _ve_dinh() -> void:
	if not is_instance_valid(gh) or gh.tan_roi:
		return
	for q: Variant in gh.hat:
		if not is_instance_valid(q) or not q.con_song():
			continue
		var e: Dictionary = gh.hat[q]
		var moc := clampf(e.t / 0.25, 0.0, 1.0) * clampf(e.con / 0.35, 0.0, 1.0)
		var g: Vector3 = q.get_global_transform_interpolated().origin + Vector3(0, q.so.cao - 0.95 + q.cao, 0.1)
		var lac: float = sin(e.t * 3.0) * 0.07
		var dau := g + Vector3(lac, 0.42 * moc, 0)
		_doan(g, dau, 3.0, 3.0, 8, 8, 0.3)
		_doan(g, dau, 1.0, 1.0, 11, 11, 0.33)
		_cau(dau, 0.15 * moc, 8, 0.0, 0.0)


## Quả cầu lông tơ bán kính r.
func _cau(c: Vector3, r: float, so: int, xoay_ := 0.0, tan := 0.0) -> void:
	if r < 0.03:
		return
	for lop in 2:
		for i in so:
			var g := TAU * i / so + xoay_
			var ra: float = r * (1.0 if i % 2 == 0 else 0.8)
			var b := c + (PHAI_ * cos(g) + TREN * sin(g)) * ra
			if lop == 0:
				_doan(c, b, 3.0, 3.0, 5, 5, 0.3, tan)
			else:
				_doan(c, b, 1.0, 1.0, 1, 13, 0.34, tan)
	_doan(c - PHAI_ * 0.02, c + PHAI_ * 0.02, 4.0, 4.0, 3, 3, 0.36, tan)


func _ve_bong_lon(b: Dictionary) -> void:
	var e: float = t - b.luc
	var moc := 1.0 - pow(1.0 - clampf(e / 0.42, 0.0, 1.0), 3.0)
	var no := clampf((e - 0.28) / 0.34, 0.0, 1.0)
	no = 1.0 - pow(1.0 - no, 3.0)
	var tan := clampf((e - b.vo) / 0.4, 0.0, 0.97)
	var lac: float = sin(e * 4.0) * 0.12
	var cu: Vector3 = b.p
	for i in range(1, 11):      # cuống: nét mực mọc lên, hơi cong
		var u := i / 10.0
		var c: Vector3 = b.p + Vector3((lac + 0.25) * u * u, b.cao * moc * u, 0)
		var w := lerpf(9.0, 4.0, u)
		_doan(cu, c, w + 2.0, w + 2.0, 7, 7, -0.05, tan)
		_doan(cu, c, w, w, 6, 6, 0.1, tan)
		_doan(cu + Vector3(-0.03, 0, 0), c + Vector3(-0.03, 0, 0), 1.0, 1.0, 11, 11, 0.14, tan)
		if i in [3, 5]:
			_ve_la(c + Vector3(0.28 if i == 3 else -0.28, 0.08, 0), 0.5 if i == 3 else PI - 0.5, 0.42 * moc, tan, 0.2)
		cu = c
	if no <= 0.0 or e > b.vo + 0.02:
		return
	var r: float = b.r * no
	var px := r / OO
	for lop in 3:      # quả bông xốp: ba lớp lấm tấm chồng nhau, ngoài thưa trong dày
		_doan(cu - PHAI_ * 0.02, cu + PHAI_ * 0.02, px * [1.72, 1.4, 0.95][lop], px * [1.72, 1.4, 0.95][lop], [12, 13, 13][lop], [12, 13, 13][lop], 0.02 + lop * 0.03, [0.55, 0.5, 0.45][lop])
	for i in 58:      # chùm lông tơ của từng hạt, xếp kiểu nhuỵ hoa
		var g := i * 2.39996 + 0.12 * sin(e * 2.0 + i)
		var k := sqrt((i + 0.5) / 58.0)
		var h := PHAI_ * cos(g) + TREN * sin(g)
		var ng := PHAI_ * -sin(g) + TREN * cos(g)
		var d := cu + h * r * k * 0.86
		var dam := k > 0.8
		if dam:
			_doan(cu + h * r * 0.2, d, 1.0, 1.0, 4, 3, 0.12)
		for lan in 2:
			for m: float in [-1.0, -0.4, 0.4, 1.0]:
				var x := d + (h * (1.0 - 0.45 * absf(m)) + ng * m * 0.85) * 0.2 * no
				if lan == 0:
					if dam:
						_doan(d, x, 3.0, 3.0, 5, 5, 0.1)
				else:
					_doan(d, x, 1.0, 1.0, 12, 13, 0.16 + 0.04 * k)
	_doan(cu - PHAI_ * 0.05, cu + PHAI_ * 0.05, 9.0, 9.0, 5, 5, 0.22)
	_doan(cu - PHAI_ * 0.05, cu + PHAI_ * 0.05, 6.0, 6.0, 3, 2, 0.24)


## Hai Ngón Tay: ba mũi tên xếp sẵn sau lưng, chĩa thẳng tới trước, suốt lúc còn phép.
func san_ten(giay: float) -> void:
	san_tu = t
	san_het = t + giay


## Đầu mũi chờ thứ i (0..2).
func cho_san(i: int) -> Vector3:
	var h: Vector3 = nguoi.nhin()
	return nguoi.get_global_transform_interpolated().origin - h * (0.25 + 0.2 * absf(i - 1.0)) + Vector3(-h.z, 0, h.x) * 0.34 * (i - 1.0) + Vector3(0, 1.75 + 0.36 * (i - 1.0) * absf(h.x), -0.05)


## Lấy mũi thứ i bắn đi: nó biến mất một lúc rồi mũi khác hiện vào chỗ ấy. Trả về chỗ xuất phát.
func lay_san(i: int) -> Vector3:
	san_ban[i % 3] = t
	return cho_san(i % 3) + nguoi.nhin() * 0.4


func _ve_san() -> void:
	if t >= san_het or not is_instance_valid(gh) or gh.tan_roi:
		return
	for i in 3:
		var moc: float = maxf(san_tu + 0.12 * i, san_ban[i] + 0.3)
		var tan := maxf(clampf(1.0 - (t - moc) / 0.18, 0.0, 1.0), clampf(1.0 - (san_het - t) / 0.4, 0.0, 1.0))
		if tan < 1.0:
			_hinh(cho_san(i) - nguoi.nhin() * 0.5 * tan, nguoi.nhin(), NHO, false, tan, -0.1)


## Mũi tên cắm lại trên người quái, đi theo nó.
func cam_quai(q: Node3D, h: Vector3, o := NHO, giay := 0.9) -> void:
	dinh_.append([q, Vector3(randf_range(-0.12, 0.12), randf_range(0.55, 1.35), 0.2) + h * 0.25, (h + Vector3(0, randf_range(-0.2, 0.12), 0)).normalized(), o, t, giay])


## Mũi chốt tới: mấy mũi đang cắm gãy tung ra.
func gay_ten(q: Node3D) -> void:
	for x: Array in dinh_:
		if is_instance_valid(x[0]) and x[0] == q and t - x[4] < x[5]:
			x[5] = t - x[4]
			for i in 5:
				tia(q.position + x[1], Vector3(randf_range(-3, 3), randf_range(1.0, 5.0), randf_range(-1, 1)), randf_range(0.25, 0.5), randf())


func _ve_dinh_ten() -> void:
	dinh_ = dinh_.filter(func(x: Array) -> bool: return is_instance_valid(x[0]) and t - x[4] < x[5] + 0.2)
	for x: Array in dinh_:
		var e: float = t - x[4]
		_hinh(x[0].get_global_transform_interpolated().origin + x[1] + Vector3(0, x[0].cao, 0), (x[2] as Vector3).rotated(MAY, sin(e * 60.0) * 0.1 * exp(-e * 10.0)), x[3], false, clampf((e - x[5]) / 0.2, 0.0, 1.0), 0.25)


## Vệt xuyên thẳng từ a tới b: một nét mực lớn, hai bên có nét mảnh chạy song song.
func vach(a: Vector3, b: Vector3, day := 16.0, giay := 0.5) -> void:
	vach_.append([t, a, b, day, giay])


func _ve_vach() -> void:
	for x: Array in vach_:
		var k: float = (t - x[0]) / x[4]
		var a: Vector3 = (x[1] as Vector3).lerp(x[2], 0.55 * k * k)
		var b: Vector3 = x[2]
		var w: float = x[3] * pow(1.0 - k, 1.4)
		if w > 0.7:
			_net_muc(a, a.lerp(b, 0.7), w * 0.25, w, 0.0, 0.1)
			_net_muc(a.lerp(b, 0.7), b, w, 1.0, 0.0, 0.1)
			_doan(a.lerp(b, 0.12), b, maxf(w * 0.12, 1.0), maxf(w * 0.22, 1.0), 2, 0, 0.12)
		var h := (b - a).normalized()
		var n := TREN * PHAI_.dot(h) - PHAI_ * TREN.dot(h)
		for j in 6:
			var y: float = [0.42, -0.36, 0.7, -0.62, 0.22, -0.18][j]
			var u: float = [0.05, 0.2, 0.42, 0.55, 0.62, 0.0][j]
			var c := a.lerp(b, u) + n * y * (1.0 + 0.5 * k)
			_net_muc(c, c + h * (2.6 - 0.3 * j) * (1.0 - k), 1.0, 2.6 * (1.0 - k), 0.0, 0.05)
	vach_ = vach_.filter(func(x: Array) -> bool: return t - x[0] < x[4])


## Vòng khí bung ra quanh đường tên (nhìn nghiêng nên thành hình bầu dục hẹp).
func khi(p: Vector3, h: Vector3, r := 0.9, giay := 0.28) -> void:
	khi_.append([t, p, h.normalized(), r, giay])


func _ve_khi() -> void:
	for x: Array in khi_:
		var k: float = (t - x[0]) / x[4]
		var r: float = x[3] * (0.35 + 0.65 * (1.0 - pow(1.0 - k, 2.5)))
		var hm: Vector3 = PHAI_ * x[2].x + TREN * x[2].dot(TREN)
		hm = hm.normalized() if hm.length() > 0.05 else PHAI_
		var n := TREN * PHAI_.dot(hm) - PHAI_ * TREN.dot(hm)
		var cu: Vector3 = x[1] + hm * r * 0.32
		for i in range(1, 15):
			var g := TAU * i / 14.0
			var c: Vector3 = x[1] + hm * cos(g) * r * 0.32 + n * sin(g) * r
			_net_muc(cu, c, 3.4 * (1.0 - k) + 0.4, 3.4 * (1.0 - k) + 0.4, 0.0, 0.0 if sin(g) > 0.0 else -0.1)
			cu = c
	khi_ = khi_.filter(func(x: Array) -> bool: return t - x[0] < x[4])
