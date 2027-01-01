extends SceneTree
## Vẽ cây gậy lớn dần của phái Gậy, đúng kiểu và đúng màu cây gậy trong tay nhân vật (màu lấy từ khung hình moc_gay_kn2, moc_gay_nam_kn2):
##   nam: gậy gỗ đầu xoắn quấn dây leo; nữ: gậy trúc có đốt ngọc. Không dùng AI. Ra chien_dau/gs_nam*.png, gs_nu*.png; chạy xong nhớ --import.
##   godot --headless --path . -s res://tools/ve_gay_lon.gd
## Mỗi hình nằm ngang, đuôi bên trái, đầu bên phải. Chỗ tay nắm (điểm ảnh) ghi ở bảng HINH của chien_dau/gay_song.gd.

const GO := [Color8(178, 137, 106), Color8(153, 114, 88), Color8(123, 91, 73), Color8(90, 67, 56), Color8(66, 51, 45)]
const VIEN_GO := Color8(45, 37, 34)
const TRUC := [Color8(190, 220, 124), Color8(150, 196, 92), Color8(127, 182, 77), Color8(94, 145, 66), Color8(70, 112, 56)]
const VIEN_TRUC := Color8(48, 68, 40)
const NGOC := [Color8(190, 240, 205), Color8(117, 190, 140), Color8(68, 125, 86)]
const LA := [Color8(160, 212, 104), Color8(119, 180, 87), Color8(91, 149, 82), Color8(58, 104, 68)]
const VIEN_LA := Color8(38, 62, 48)
const HOA := [Color8(255, 246, 236), Color8(250, 206, 206), Color8(240, 200, 90)]
const SANG := Vector2(-0.35, -0.94)

var im: Image
var tron := false       # gậy trơn: không chùm lá, chỉ vài lá nhỏ theo dây leo
var vung := {}          # điểm nào thuộc lớp đang vẽ: để kẻ viền


func _init() -> void:
	seed(11)
	# tên: [cỡ hình, trục y, dài, nửa bề dày, bán kính vòng xoắn, chỗ đầu gậy cũ, số cành, có hoa]
	_luu("gs_nam1", _go(Vector2i(122, 56), 32, 92, 3.0, 8.0, 71, 0, false))
	_luu("gs_nam2", _go(Vector2i(184, 86), 48, 144, 4.4, 12.5, 79, 4, true))
	_luu("gs_nam3", _go(Vector2i(240, 116), 64, 186, 6.6, 18.0, 84, 6, true))
	_luu("gs_nu1", _cay_truc(Vector2i(122, 56), 28, 104, 3.4, 20.0, 12.0, false))
	_luu("gs_nu2", _cay_truc(Vector2i(184, 80), 40, 158, 4.6, 25.0, 18.0, true))
	_luu("gs_nu3", _cay_truc(Vector2i(240, 104), 52, 204, 6.6, 31.0, 25.0, true))
	_luu("gs_nam_dau", _go(Vector2i(122, 56), 32, 92, 3.4, 9.0, 71, 0, true).get_region(Rect2i(50, 0, 72, 56)))
	_luu("gs_nu_dau", _cay_truc(Vector2i(122, 56), 28, 104, 3.6, 20.0, 15.0, true).get_region(Rect2i(50, 0, 72, 56)))
	_luu("gs_nam_doan", _doan(false))
	_luu("gs_nu_doan", _doan(true))
	# cho nét vẽ của chiêu (chien_dau/ve_gay.gd): gậy trơn để đổ bóng mực, cành sống dài để quét và vươn
	seed(11)
	tron = true
	_luu("gs_nam_tron", _go(Vector2i(100, 44), 24, 72, 2.5, 7.0, 71, 0, false))
	_luu("gs_nu_tron", _cay_truc(Vector2i(100, 28), 14, 86, 2.9, 18.0, 9.0, false))
	seed(7)
	tron = false
	_luu("gs_nam_canh", _go(Vector2i(262, 64), 36, 224, 3.1, 9.0, 34, 6, true))
	_cay_truc(Vector2i(262, 64), 32, 232, 3.3, 20.0, 12.0, true)
	for i in [3, 6, 9]:      # hoa trắng như hoa cài tóc
		_hoa(Vector2(16.4 + 20.0 * i, 28 if i % 2 == 0 else 36))
	_luu("gs_nu_canh", im)
	quit()


func _luu(ten: String, a: Image) -> void:
	a.save_png("res://chien_dau/%s.png" % ten)
	print(ten, " ", a.get_size())


func _moi(o: Vector2i) -> void:
	im = Image.create(o.x, o.y, false, Image.FORMAT_RGBA8)


func _cham(x: int, y: int, c: Color) -> void:
	if x >= 0 and y >= 0 and x < im.get_width() and y < im.get_height():
		im.set_pixel(x, y, c)
		vung[Vector2i(x, y)] = true


## Kẻ viền tối quanh lớp vừa vẽ (chỗ còn trống, hoặc đè lên lớp dưới nếu de).
func _vien(c: Color, de := false) -> void:
	for p: Vector2i in vung.keys():
		for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var q := p + d
			if vung.has(q) or q.x < 0 or q.y < 0 or q.x >= im.get_width() or q.y >= im.get_height():
				continue
			if de or im.get_pixelv(q).a < 0.5:
				im.set_pixelv(q, c)
	vung.clear()


## Nét gỗ: đường gãy khúc `d` (điểm), bề dày r0 -> r1; bắt sáng từ trên xuống, có thớ gỗ chạy dọc.
func _net(d: PackedVector2Array, r0: float, r1: float, mau: Array, tho := 0.5) -> void:
	var tong := 0.0
	var moc: Array[float] = [0.0]
	for i in range(1, d.size()):
		tong += d[i].distance_to(d[i - 1])
		moc.append(tong)
	var pha := randf() * 9.0
	for y in im.get_height():
		for x in im.get_width():
			var p := Vector2(x, y)
			var tot := 1.0
			var ve := Vector2.ZERO
			var doc := 0.0
			for i in range(1, d.size()):
				var g := Geometry2D.get_closest_point_to_segment(p, d[i - 1], d[i])
				var m := moc[i - 1] + g.distance_to(d[i - 1])
				var r := lerpf(r0, r1, m / maxf(tong, 1.0)) + 0.35 * sin(m * 0.33 + pha)
				var k := p.distance_to(g) / maxf(r, 0.5)
				if k < tot:
					tot = k
					ve = (p - g) / maxf(r, 0.5)
					doc = m
			if tot < 1.0:
				var s := -ve.dot(SANG)      # -1 sáng .. 1 tối
				s += tho * 0.55 * sin(doc * 0.42 + ve.y * 5.0 + pha) * (1.0 - absf(s) * 0.5)
				_cham(x, y, mau[clampi(int((s + 1.0) * 0.5 * mau.size()), 0, mau.size() - 1)])


## Chiếc lá hình hạnh nhân, gân sáng ở giữa.
func _la(p: Vector2, goc: float, dai: float, rong: float, toi := 0) -> void:
	var u := Vector2.from_angle(goc)
	var n := Vector2(-u.y, u.x)
	if n.y > 0.0:
		n = -n
	for x in range(int(p.x - dai) - 2, int(p.x + dai) + 3):
		for y in range(int(p.y - dai) - 2, int(p.y + dai) + 3):
			var v := Vector2(x, y) - p
			var a := v.dot(u) / dai
			var b := v.dot(n)
			if a < 0.0 or a > 1.0:
				continue
			var w := rong * pow(sin(PI * pow(a, 0.75)), 0.8)
			if absf(b) <= w:
				_cham(x, y, LA[clampi((0 if b > w * 0.35 else 1 if b > -w * 0.25 else 2) + toi, 0, 3)])
	_vien(VIEN_LA, true)


func _hoa(p: Vector2) -> void:
	var h := [".AA.", "AABB", "BCCA", "ABBA", ".AB."]
	for y in h.size():
		for x in 4:
			var k := "ABC".find(h[y][x])
			if k >= 0:
				_cham(roundi(p.x) + x - 2, roundi(p.y) + y - 2, HOA[k])
	_vien(Color8(132, 84, 84), true)


# ---------------------------------------------------------------- gậy gỗ của Kha Trì

func _go(o: Vector2i, y0: int, dai: int, r: float, xoan: float, dau_cu: int, canh: int, hoa: bool) -> Image:
	_moi(o)
	var cong := func(x: float) -> float: return y0 + sin(x / dai * PI * 1.3 + 0.2) * r * 0.32
	# cành con mọc ra từ thân, vẽ trước để gốc cành nằm sau thân
	var ngon: Array = []
	for i in canh:
		var x := lerpf(dau_cu - 4.0, dai - 6.0, (i + 0.5) / canh)
		var len_ := -1.0 if i % 2 == 0 else 1.0
		var g := len_ * randf_range(0.75, 1.0)
		var d := PackedVector2Array([Vector2(x, cong.call(x))])
		var b := r * randf_range(1.5, 2.0)
		d.append(d[0] + Vector2.from_angle(g) * b)
		d.append(d[1] + Vector2.from_angle(g * 0.55) * b)
		_net(d, r * 0.42, r * 0.22, GO, 0.2)
		_vien(VIEN_GO)
		ngon.append([d[2], g * 0.5])
	# thân: đuôi thon, đầu to, rồi cuộn xoắn vào trong như cây gậy cũ
	var than := PackedVector2Array()
	var x_ := 3.0
	while x_ < dai:
		than.append(Vector2(x_, cong.call(x_)))
		x_ += 5.0
	_net(than, r * 0.72, r, GO, 0.75)
	_vien(VIEN_GO)
	var tam := Vector2(dai + xoan * 0.55, cong.call(dai) - xoan * 0.42)
	var cuon := PackedVector2Array([than[-2], than[-1]])
	for i in 27:
		var u := i / 26.0
		var g := lerpf(2.1, 2.1 - TAU * 1.5, u)
		cuon.append(tam + Vector2.from_angle(g) * lerpf(xoan, xoan * 0.12, pow(u, 0.9)))
	_net(cuon, r * 0.95, xoan * 0.13 + 0.5, GO, 0.45)
	_vien(VIEN_GO, true)
	# mắt gỗ
	for i in int(dai / 40.0):
		var x := lerpf(30.0, dai - 14.0, (i + 0.5) / int(dai / 40.0)) + randf_range(-4, 4)
		var y: float = cong.call(x)
		for q: Vector2 in [Vector2(-1, 0), Vector2(0, 0), Vector2(1, 0), Vector2(0, 1)]:
			im.set_pixel(int(x + q.x), int(y + q.y), GO[4])
		im.set_pixel(int(x), int(y - 1), GO[0])
	# dây leo quấn quanh nửa trên thân, lá mọc ở chỗ dây vòng ra mép; chỗ đầu gậy cũ có chùm lá to che kín
	var buoc := r * 5.2
	var dau := dau_cu - 26.0
	var x := dau
	while x < dai + 2.0:
		var pha := (x - dau) / buoc * TAU
		var y: float = cong.call(x) - cos(pha) * (r + 1.0)
		if sin(pha) > -0.25:
			_cham(roundi(x), roundi(y), LA[2])
			_cham(roundi(x), roundi(y) + 1, LA[3])
		x += 0.6
	vung.clear()
	x = dau
	var i_ := 0
	while x < dai + 2.0:
		var tren := i_ % 2 == 0
		var y: float = cong.call(x) + (-1.0 if tren else 1.0) * (r + 0.6)
		_la(Vector2(x, y), (-1.0 if tren else 1.0) * randf_range(0.5, 1.3), r + 1.6 if tron else r * randf_range(1.35, 1.9) + 1.5, r * 0.3 + 0.7 if tron else r * 0.36 + 0.9, randi() % 2)
		x += buoc * 0.5
		i_ += 1
	if not tron:
		_chum(Vector2(dau_cu, cong.call(dau_cu)), 8.5 + r * 0.7, r * 1.5 + 2.5)
	for e: Array in ngon:
		_chum(e[0], r * 1.15, r * 1.45 + 1.0)
	# vòng lá đội trên đầu xoắn
	for i in (0 if tron else 4 + canh):
		var g := lerpf(-2.7, 0.35, i / (3.0 + canh))
		_la(tam + Vector2.from_angle(g) * (xoan + 0.5), g + randf_range(-0.5, 0.5), r * 1.5 + 1.5, r * 0.4 + 0.9, i % 2)
	if hoa:
		for i in range(0, ngon.size(), 2):
			_hoa(ngon[i][0] + Vector2(randf_range(-2, 2), randf_range(-3, 1)))
		_hoa(tam + Vector2(-0.4, -1.0) * xoan)
		_hoa(Vector2(dau_cu + 3, cong.call(dau_cu) - 5))
	return im


## Chùm lá xoè tròn quanh một điểm.
func _chum(p: Vector2, r: float, dai: float) -> void:
	for lop in 2:
		var may := 9 if lop == 0 else 5
		for i in may:
			var g := TAU * i / may + randf_range(-0.25, 0.25) + lop * 0.4
			_la(p + Vector2(cos(g), sin(g) * 0.85) * r * (0.5 if lop == 0 else 0.12), g, dai * (1.0 if lop == 0 else 0.8), dai * 0.24 + 0.4, 1 - lop + int(sin(g) > 0.3))


# ---------------------------------------------------------------- gậy trúc của Đỗ Linh Chi

func _cay_truc(o: Vector2i, y0: int, dai: int, r: float, khuc: float, la: float, ngon: bool) -> Image:
	_moi(o)
	var cong := func(x: float) -> float: return y0 + sin(x / dai * PI) * r * 0.25
	var dot: Array[float] = []
	var x := khuc * 0.62
	while x < dai - 6.0:
		dot.append(x)
		x += khuc
	# lá mọc sau thân
	for i in dot.size():
		if dot[i] > dai * 0.34 and not tron:
			_nhanh_truc(Vector2(dot[i], cong.call(dot[i])), -1.0 if i % 2 == 0 else 1.0, la, r, true)
	for i in range(3, dai):
		var c: float = cong.call(i)
		var w := r * lerpf(0.88, 1.0, float(i) / dai)
		for y in range(floori(c - w), ceili(c + w) + 1):
			var k := (y - c + w) / (2.0 * w)
			if k >= 0.0 and k <= 1.0:
				_cham(i, y, TRUC[0] if k > 0.16 and k < 0.34 else TRUC[1] if k <= 0.16 else TRUC[2] if k < 0.62 else TRUC[3] if k < 0.85 else TRUC[4])
	_vien(VIEN_TRUC, true)
	for i in 5:      # vài vệt sẫm dọc thân cho khỏi trơn
		var a := randi_range(8, dai - 14)
		for j in randi_range(3, 7):
			im.set_pixel(a + j, int(cong.call(a) + r * 0.25), TRUC[3])
	# đốt ngọc: gờ nhô ra như cây gậy cũ
	for m in dot:
		var c: float = cong.call(m)
		for j in 2 + int(r > 4.0):
			for y in range(floori(c - r - 1.0), ceili(c + r + 1.0) + 1):
				var k := (y - c + r + 1.0) / (2.0 * r + 2.0)
				_cham(roundi(m) + j, y, NGOC[0] if k < 0.4 else NGOC[1] if k < 0.75 else NGOC[2])
		_vien(VIEN_TRUC, true)
	# đầu gậy: miệng ống trúc cắt ngang
	var ce: float = cong.call(dai - 1)
	for y in range(floori(ce - r * 0.5), ceili(ce + r * 0.5) + 1):
		im.set_pixel(dai - 3, y, VIEN_TRUC)
		im.set_pixel(dai - 2, y, NGOC[0])
	# lá mọc trước thân
	for i in dot.size():
		if dot[i] > dai * 0.34 and not tron:
			_nhanh_truc(Vector2(dot[i] + 1, cong.call(dot[i])), 1.0 if i % 2 == 0 else -1.0, la, r, false)
	if ngon:
		for i in 5:
			var g := lerpf(-1.05, 0.95, i / 4.0)
			_la(Vector2(dai - 5, ce) + Vector2(0, sin(g) * r * 0.7), g, la * (1.25 - absf(g) * 0.3), la * 0.13 + 0.3, int(g > 0.2))
	return im


## Nhánh lá trúc: hai ba lá dài, nhọn, xoè về phía đầu gậy.
func _nhanh_truc(p: Vector2, phia: float, la: float, r: float, sau: bool) -> void:
	var g0 := phia * (0.72 if phia < 0.0 else 0.6)
	var goc := p + Vector2(0, phia * r)
	for i in (3 if not sau else 2):
		_la(goc + Vector2(i, 0), g0 + phia * (0.42 * i - 0.3) + randf_range(-0.08, 0.08), la * (1.0 - 0.13 * i), la * 0.12 + 0.35, int(sau) + int(phia > 0.0 and i == 0))


## Một khúc thân 40 điểm nối liền được nhau (chiêu Vươn Cành).
func _doan(truc: bool) -> Image:
	_moi(Vector2i(40, 15))
	for x in 40:
		var r := 3.4 if truc else 3.6 + 0.4 * sin(TAU * x / 40.0)
		var c := 7.0 if truc else 7.0 + 0.8 * sin(TAU * x / 40.0 + 1.2)
		for y in 15:
			var k := (y - c + r) / (r * 2.0)
			if k < 0.0 or k > 1.0:
				if absf(y - c) < r + 1.0:
					im.set_pixel(x, y, VIEN_TRUC if truc else VIEN_GO)
				continue
			if truc:
				im.set_pixel(x, y, TRUC[1] if k <= 0.16 else TRUC[0] if k < 0.34 else TRUC[2] if k < 0.62 else TRUC[3] if k < 0.85 else TRUC[4])
			else:
				var s := k * 2.0 - 1.0 + 0.4 * sin(TAU * (x / 40.0 * 3.0) + k * 5.0) * 0.8
				im.set_pixel(x, y, GO[clampi(int((s + 1.0) * 2.5), 0, 4)])
	if truc:
		for y in range(2, 13):
			var k := (y - 2) / 10.0
			for j in 2:
				im.set_pixel(19 + j, y, NGOC[0] if k < 0.4 else NGOC[1] if k < 0.75 else NGOC[2])
			im.set_pixel(18, y, VIEN_TRUC)
			im.set_pixel(21, y, VIEN_TRUC)
	return im
