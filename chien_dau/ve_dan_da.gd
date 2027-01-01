extends "res://chien_dau/ve_riu.gd"
## Hiệu ứng năm chiêu Đàn, nam nữ chung (phác thảo ở gen_ai/phac_thao_hieu_ung/dan_1): nốt nhạc tạc bằng đá. Nốt là khối thật dựng từ khuôn dan_not_<cỡ>.png (ve_not.py vẽ), ăn nắng, đổ bóng, khe nứt hực sáng khi đàn gảy.
## Mượn bút đá, bụi, khe nứt của ve_riu.gd, đổi sang màu đất vàng nâu.

const KHUON := {48: preload("res://chien_dau/dan_not_48.png"), 72: preload("res://chien_dau/dan_not_72.png"), 100: preload("res://chien_dau/dan_not_100.png")}
## Các nốt năm chiêu dùng tới: [nốt, cỡ].
const HAY_DUNG := [[0, 48], [1, 48], [2, 48], [3, 48], [4, 100], [0, 72], [1, 72], [3, 72]]
## Đá Thổ ngả vàng nâu cho khác đá xám của Rìu; cùng thứ tự với DA.
const THO := ["fff3d2", "dccbab", "b39c7c", "85735c", "5c4e40", "3a3029", "150d09", "6b4a33", "0b0706", "432d20", "8c6543", "c09a68", "cdb48a", "9c7f59", "fff0c0", "f0a640"]
## Giữa đầu nốt, tính theo phần trăm khuôn (x phải, y xuống).
const DAU := [Vector2(45, 81), Vector2(34, 82), Vector2(48, 76), Vector2(48, 76), Vector2(50, 70)]
static var khuon := {}
static var hinh := {}
static var chat_not: ShaderMaterial
var not_: Array = []


static func dat(n: CharacterBody3D) -> Node3D:
	var c: Variant = n.get_meta("ve_dan_da") if n.has_meta("ve_dan_da") else null
	if is_instance_valid(c) and c.bo == n.bo_hinh:
		return c
	var v: Node3D = load("res://chien_dau/ve_dan_da.gd").new()
	v.nguoi = n
	v.bo = n.bo_hinh
	n.tran.add_child(v)
	n.set_meta("ve_dan_da", v)
	return v


func _ready() -> void:
	var b: String = bo
	bo = "tho_riu"      # ve_riu.gd đòi tên một người cầm rìu
	super()
	bo = b
	mau_.clear()
	vk = {"mau": THO}
	for h: String in THO:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	for m: MultiMeshInstance3D in [tia_, net_, gay_, tg_]:
		_to_mau(m.material_override)
	if chat_not == null:
		chat_not = ShaderMaterial.new()
		chat_not.shader = preload("res://chien_dau/dan_da.gdshader")
		chat_not.set_shader_parameter("anh", preload("res://chien_dau/riu_van_da.png"))
		chat_not.next_pass = ShaderMaterial.new()
		chat_not.next_pass.shader = preload("res://chien_dau/dan_da_vien.gdshader")
	for co: int in [48, 72, 100]:
		if not khuon.has(co):
			khuon[co] = KHUON[co].get_image()
	san_hinh(HAY_DUNG)


func _them(loai: String, i := -1) -> MeshInstance3D:
	var m := super(loai, i)
	m.material_override = chat_not
	return m


func _ve_luon(delta: float) -> void:
	super(delta)
	for x: Dictionary in not_:
		if not is_instance_valid(x.chu) or not x.ham.call(t - x.luc, x):      # chiêu ra nốt này đã bỏ thì nốt cũng đi
			x.m.queue_free()
			x.xong = true
			continue
		x.m.global_transform = _dang(x)
		x.m.set_instance_shader_parameter("sang", x.sang)
		x.m.set_instance_shader_parameter("nong", x.nong)
	not_ = not_.filter(func(x: Dictionary) -> bool: return not x.xong)


func _dang(x: Dictionary) -> Transform3D:
	var b: Basis = x.truc if x.has("truc") else Basis(PHAI_, TREN, MAY) * Basis.from_euler(x.xoay)
	return Transform3D(b.scaled_local(Vector3.ONE * x.kich), x.p - b * dau_not(x.so, x.co) * x.kich)


## Từ giữa khuôn tới đầu nốt (m): x.p luôn là chỗ của đầu nốt, vì đầu nốt là chỗ nện.
static func dau_not(so: int, co: int) -> Vector3:
	return Vector3(DAU[so].x - 50.0, 50.0 - DAU[so].y, 0) * 0.01 * co * OO


## Một nốt đá. so: 0 đen, 1 móc đơn, 2 hai móc đơn, 3 hai móc kép, 4 khóa Sol. xoay: gật, ngoảnh, nghiêng.
func not_da(so: int, co: int, p: Vector3, ham: Callable, them := {}) -> Dictionary:
	var m := MeshInstance3D.new()
	m.mesh = _hinh_not(so, co, 0)[0]
	m.material_override = chat_not
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.top_level = true
	add_child(m)
	var x := {"m": m, "so": so, "co": co, "p": p, "ham": ham, "chu": ham.get_object(), "luc": t, "kich": 1.0, "xoay": Vector3.ZERO, "sang": 0.0, "nong": 0.0, "xong": false}
	x.merge(them, true)
	not_.append(x)
	m.global_transform = _dang(x)
	return x


## [khối, giữa khối] của cả nốt (manh = 0) hay một mảnh.
static func _hinh_not(so: int, co: int, manh: int) -> Array:
	var khoa := so * 100000 + co * 100 + manh
	if hinh.has(khoa):
		return hinh[khoa]
	var im: Image = khuon[co]
	var W := co + 2
	var d := PackedFloat32Array()
	d.resize(W * W)
	var tam := Vector2.ZERO
	var dem := 0
	for y in co:
		for x in co:
			var c := im.get_pixel(so * co + x, y)
			if c.a > 0.5 and (manh == 0 or roundi(c.g * 255.0 / 40.0) == manh):
				d[(y + 1) * W + x + 1] = c.b * 255.0 / 12.0
				tam += Vector2(x + 0.5, y + 0.5)
				dem += 1
	if dem < 6:
		hinh[khoa] = [null, Vector3.ZERO]
		return hinh[khoa]
	tam = tam / dem if manh else Vector2.ONE * co * 0.5
	var R := co * 0.15
	var z := PackedFloat32Array()
	z.resize(W * W)
	var lung := -roundf(co * 0.06)
	for i in W * W:
		z[i] = lung if d[i] <= 0.0 else roundf(sqrt(minf(d[i], R) * (2.0 * R - minf(d[i], R))))
	var g := RandomNumberGenerator.new()
	g.seed = khoa
	var V := PackedVector3Array()
	var N := PackedVector3Array()
	var C := PackedColorArray()
	var U := PackedVector2Array()
	var o := Vector2(8 + 120 * (so % 3), 168)
	var ra := func(cx: int, cy: int) -> Vector2:      # hướng ra ngoài ở góc ô (cx, cy)
		var r := Vector2.ZERO
		for q: Vector2i in [Vector2i(-1, -1), Vector2i(0, -1), Vector2i(-1, 0), Vector2i(0, 0)]:
			if d[(cy + q.y) * W + cx + q.x] <= 0.0:
				r += Vector2(q.x + 0.5, -(q.y + 0.5)) * 2.0
		return r.limit_length(1.0)
	var tam4 := func(p: Array, n: Vector3, s: float, uv: Vector2, vien := 0.0) -> void:      # p: [[cột, hàng, sâu] x4]
		var v: Array = []
		var c: Array = []
		for q: Array in p:
			v.append(Vector3(q[0] - 1 - tam.x, tam.y - q[1] + 1, q[2]) * OO)
			var r: Vector2 = ra.call(q[0], q[1])
			c.append(Color(s, r.x * 0.5 + 0.5, r.y * 0.5 + 0.5, vien))
		var th := [0, 1, 2, 0, 2, 3] if (v[1] - v[0]).cross(v[2] - v[0]).dot(n) < 0.0 else [0, 2, 1, 0, 3, 2]
		for k: int in th:
			V.append(v[k])
			N.append(n)
			C.append(c[k])
			U.append(uv / O_ANH)
	# mặt đẽo: gom ô thành từng mảng, mỗi mảng một mặt phẳng nghiêng và một độ sáng
	var B := 6.0 if co < 60 else 9.0
	var goc_: Array = []
	var cot := int(W / B) + 2
	for k in cot * cot:
		goc_.append((Vector2(k % cot, k / cot) + Vector2(g.randf(), g.randf())) * B)
	var mang := PackedInt32Array()
	mang.resize(W * W)
	var ng := {}
	for y in range(1, co + 1):
		for x in range(1, co + 1):
			var i := y * W + x
			if d[i] <= 0.0:
				continue
			var gan := 1e9
			for a in range(maxi(int(y / B) - 1, 0), mini(int(y / B) + 2, cot)):
				for b in range(maxi(int(x / B) - 1, 0), mini(int(x / B) + 2, cot)):
					var q: float = goc_[a * cot + b].distance_squared_to(Vector2(x, y))
					if q < gan:
						gan = q
						mang[i] = a * cot + b
			var v := Vector3(maxf(z[i - 1], 0.0) - maxf(z[i + 1], 0.0), maxf(z[i + W], 0.0) - maxf(z[i - W], 0.0), 1.6)
			ng[mang[i]] = ng.get(mang[i], Vector3.ZERO) + v
	for k: int in ng:
		ng[k] = (ng[k].normalized() + Vector3(g.randf_range(-0.3, 0.3), g.randf_range(-0.3, 0.3), 0)).normalized()
	var sm := {}
	for k: int in ng:
		sm[k] = g.randf_range(0.8, 1.06)
	for y in range(1, co + 1):
		for x in range(1, co + 1):
			var i := y * W + x
			if d[i] <= 0.0:
				continue
			var uv := o + Vector2(x, y) + Vector2(0.5, 0.5)
			var n: Vector3 = ng[mang[i]]
			var s: float = sm[mang[i]] * (0.78 if g.randf() < 0.04 else 1.0)
			if mang[i - W] != mang[i] and d[i - W] > 0.0 or mang[i - 1] != mang[i] and d[i - 1] > 0.0:      # gờ giữa hai mặt đẽo bắt sáng
				s *= 1.16
			tam4.call([[x, y, z[i]], [x + 1, y, z[i]], [x + 1, y + 1, z[i]], [x, y + 1, z[i]]], n, s, uv)
			tam4.call([[x, y, lung], [x + 1, y, lung], [x + 1, y + 1, lung], [x, y + 1, lung]], Vector3(0, 0, -1), 0.6, uv, 1.0)
			for h: Array in [[i - 1, x, y, x, y + 1, Vector3(-1, 0, 0)], [i + 1, x + 1, y, x + 1, y + 1, Vector3(1, 0, 0)], [i - W, x, y, x + 1, y, Vector3(0, 1, 0)], [i + W, x, y + 1, x + 1, y + 1, Vector3(0, -1, 0)]]:
				if z[h[0]] < z[i]:
					tam4.call([[h[1], h[2], z[i]], [h[3], h[4], z[i]], [h[3], h[4], z[h[0]]], [h[1], h[2], z[h[0]]]], n if z[h[0]] > lung else (h[5] + Vector3(0, 0, 0.6)).normalized(), s if z[h[0]] > lung else s * 0.8, uv, 0.0 if z[h[0]] > lung else 1.0)
	var a: Array = []
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX] = V
	a[Mesh.ARRAY_NORMAL] = N
	a[Mesh.ARRAY_COLOR] = C
	a[Mesh.ARRAY_TEX_UV] = U
	var m := ArrayMesh.new()
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)
	hinh[khoa] = [m, Vector3(tam.x - co * 0.5, co * 0.5 - tam.y, 0) * OO]
	return hinh[khoa]


func san_hinh(ds: Array) -> void:      # dựng sẵn để lúc đánh khỏi khựng: [[nốt, cỡ]...]
	for x: Array in ds:
		for k in 7:
			_hinh_not(x[0], x[1], k)


## Nốt vỡ: gãy đúng thành đầu, thân, cờ, văng ra như đá thật, kèm đá vụn.
func vo_not(x: Dictionary, luc := 1.0, so_hon := 5, giua := Vector3.INF, toi_da := 6, lau := 1.0) -> void:
	var g := _dang(x)
	var c: Vector3 = x.p if giua == Vector3.INF else giua
	for k in range(1, toi_da + 1):
		var h := _hinh_not(x.so, x.co, k)
		if h[0] == null:
			continue
		var m := MeshInstance3D.new()
		m.mesh = h[0]
		m.material_override = chat_not
		m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		m.top_level = true
		add_child(m)
		var p: Vector3 = g * h[1]
		var v := (p - c) * Vector3(1, 0.4, 1)
		v = (v.normalized() if v.length() > 0.05 else Vector3(randf_range(-1, 1), 0, 1)) * randf_range(2.6, 5.0) * luc + Vector3(randf_range(-1, 1), randf_range(3.5, 7.0) * luc, randf_range(-0.6, 1.2))
		_vang(m, Transform3D(g.basis.orthonormalized(), p), v, 0.16 * x.co / 48.0 * x.kich, randf_range(0.7, 1.1) * lau, x.kich, 9.0)
	for i in so_hon:
		var a := randf() * TAU
		hon(c + Vector3(cos(a), 0.3, sin(a)) * 0.4, Vector3(cos(a) * 3.6, randf_range(3.0, 7.0), sin(a) * 2.6) * luc, randf_range(4.0, 9.0), randf_range(0.5, 0.9))


func gay_tieng(p: Vector3, h: Vector3, co := 1.0) -> void:
	sao(p + MAY * 0.4, 0.5 * co, 6, 0.08)
	bui_vong(p - Vector3(0, 0.3, 0), 0.1, 3, 1.2, 0.7)
	for i in int(6 * co):
		tia(p, h * randf_range(3.0, 8.0) + Vector3(randf_range(-1, 1), randf_range(-0.5, 2.5), randf_range(-1, 1)), randf_range(0.2, 0.35), randf())


## Cú nện xuống đất. co: 0.5 nhỏ, 1 vừa, 1.6 lớn.
func nen_dat(p: Vector3, co: float, bui_ := 1.0) -> void:
	var g := _san(p, 0.05)
	sao(g + Vector3(0, 0.35, 0) + MAY * 0.6, 0.95 * co, 8, 0.09)
	vanh(g + Vector3(0, 0.08, 0), 0.0, TAU, 0.4 * co, 2.1 * co, 0.28, 10.0 * co, 0.0, 0.0)
	bui_vong(g, 0.4 * co, int((9 * co + 3) * bui_), 4.2 * co, 0.7 + 0.45 * co)
	tia_nut(g, 5 + int(co * 2.0), 0.15 * co, 1.55 * co, 0.12 + 0.12 * co, 1.7)
	for i in int(5 * co):
		var a := randf() * TAU
		hon(g + Vector3(cos(a), 0.3, sin(a)) * 0.35 * co, Vector3(cos(a) * 3.0, randf_range(3.0, 6.5), sin(a) * 2.2) * (0.6 + 0.4 * co), randf_range(3.0, 7.0), randf_range(0.4, 0.8))
