extends Node3D
## Đàn cá biển bơi theo đàn: mỗi đàn có đường bơi uốn lượn riêng, từng con bám theo, lệch nhịp, lúc lướt lúc quẫy.
## kieu "dan" = bơi đàn (có thể nhảy khỏi mặt nước), "doi" = thơ thẩn từng đôi quanh san hô, "chuon" = cá chuồn phóng lên lượn, "duoi" = cá đuối vỗ cánh.

const Bien := preload("res://canh/mat_bien.gd")
@export var luoi: Mesh
@export var chat: ShaderMaterial
@export var kieu := "dan"
## Mỗi đàn: Vector4(x, z, bán kính ngang, bán kính dọc) của vùng bơi.
@export var vung: Array[Vector4] = []
@export var so_con := 8
@export var toc := 1.2
@export var sau := 0.5
@export var co := 1.0
## Cứ khoảng bấy nhiêu giây một con nhảy (0 = không nhảy).
@export var nhay := 0.0
var mm: MultiMesh
var ca: Array = []
var duong: Array = []
var rng := RandomNumberGenerator.new()
var cho_nhay := 3.0
var nuoc: Node = null


func _ready() -> void:
	rng.seed = hash(name)
	nuoc = get_parent().get_node_or_null("ToeNuoc")
	mm = MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.use_custom_data = true
	mm.mesh = luoi
	mm.instance_count = vung.size() * so_con
	var n := MultiMeshInstance3D.new()
	n.multimesh = mm
	n.material_override = chat
	n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.custom_aabb = AABB(Vector3(-70, -6, -60), Vector3(140, 14, 110))
	add_child(n)
	for d in vung.size():
		duong.append({"s": rng.randf() * TAU, "a": rng.randf() * TAU, "b": rng.randf() * TAU, "chieu": 1.0 if d % 2 == 0 else -1.0})
		for i in so_con:
			ca.append({"d": d, "tre": rng.randf_range(0.0, 0.16) * so_con / 8.0, "lech": Vector2.from_angle(rng.randf() * TAU) * sqrt(rng.randf()),
				"pha": rng.randf() * TAU, "rieng": rng.randf() * TAU, "sau": rng.randf_range(-0.16, 0.24), "to": rng.randf_range(0.84, 1.16), "cu": Vector3.INF, "huong": Vector3.RIGHT,
				"bay": -1.0, "dai_bay": 1.0, "tu": Vector3.ZERO, "toi": Vector3.ZERO, "cao": 1.0, "cho": rng.randf_range(0.5, 7.0)})


func _tren_duong(d: int, s: float) -> Vector2:
	var v: Vector4 = vung[d]
	var o: Dictionary = duong[d]
	return Vector2(v.x + v.z * (0.74 * cos(s) + 0.26 * cos(2.0 * s + o.a)), v.y + v.w * (0.74 * sin(s) + 0.26 * sin(3.0 * s + o.b)))


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	for d in duong.size():
		var v: Vector4 = vung[d]
		var nhanh := 1.0 + 0.45 * sin(Bien.t * 0.31 + d * 2.0) + 0.25 * sin(Bien.t * 0.83 + d)
		duong[d].s += delta * toc * nhanh * duong[d].chieu / maxf(1.0, (v.z + v.w) * 0.55)
	if nhay > 0.0:
		cho_nhay -= delta
		if cho_nhay < 0.0:
			cho_nhay = nhay * rng.randf_range(0.6, 1.4)
			_nhay(ca[rng.randi() % ca.size()])
	for i in ca.size():
		if kieu == "chuon":
			_chuon(i, delta)
		else:
			_boi(i, delta)


func _boi(i: int, delta: float) -> void:
	var c: Dictionary = ca[i]
	var d: int = c.d
	var o: Dictionary = duong[d]
	if c.bay >= 0.0:
		_dang_bay(i, delta, 0.0)
		return
	var s: float = o.s - c.tre * o.chieu * 2.0
	var p := _tren_duong(d, s)
	var rong := (1.25 if kieu == "dan" else 0.9) * sqrt(co)
	var lac: float = c.rieng + Bien.t * (0.5 if kieu == "dan" else 0.8)
	var l: Vector2 = c.lech * rong * (0.9 + 0.35 * sin(Bien.t * 0.37 + d))
	p += l + Vector2(sin(lac), cos(lac * 0.8 + 1.0)) * 0.28
	var sau_ := sau + float(c.sau) + 0.10 * sin(lac * 0.7)
	var vt := Vector3(p.x, Bien.muc + Bien.cao(p.x, p.y) - sau_, p.y)
	if c.cu == Vector3.INF:
		c.cu = vt
	var di: Vector3 = vt - c.cu
	c.cu = vt
	var v := di.length() / maxf(delta, 0.001)
	if v > 0.05:
		c.huong = (c.huong as Vector3).slerp(Vector3(di.x, di.y * 0.4, di.z).normalized(), 1.0 - exp(-6.0 * delta)).normalized()
	c.pha += delta * (5.0 + v * 4.5) if kieu != "duoi" else delta * 2.1
	_dat(i, vt, c.huong, sau_, clampf(v * 0.35, 0.0, 1.0), 1.0)


func _dat(i: int, vt: Vector3, huong: Vector3, sau_: float, nhip: float, xoe: float) -> void:
	var c: Dictionary = ca[i]
	var x := huong.normalized()
	var z := x.cross(Vector3.UP).normalized()
	var y := z.cross(x)
	var k: float = co * c.to
	mm.set_instance_transform(i, Transform3D(Basis(x * k, y * k, z * k), vt))
	mm.set_instance_custom_data(i, Color(fmod(c.pha, TAU * 8.0), nhip, sau_, xoe))


func _nhay(c: Dictionary) -> void:
	if c.bay >= 0.0 or c.cu == Vector3.INF:
		return
	c.bay = 0.0
	c.dai_bay = 0.85
	c.cao = rng.randf_range(0.9, 1.5)
	c.tu = c.cu
	var h := Vector3(c.huong.x, 0, c.huong.z).normalized()
	c.toi = c.cu + h * rng.randf_range(1.3, 2.1)
	if nuoc:
		nuoc.toe(c.tu.x, c.tu.z, 0.7)


func _dang_bay(i: int, delta: float, la_la: float) -> void:
	var c: Dictionary = ca[i]
	c.bay += delta / c.dai_bay
	var u: float = minf(c.bay, 1.0)
	var vom := 4.0 * u * (1.0 - u)
	if la_la > 0.0:                                                    # cá chuồn: vọt nhanh rồi lượn là là, gió nâng nhấp nhô
		vom = smoothstep(0.0, 0.16, u) * smoothstep(1.0, 0.72, u) * (0.82 + 0.18 * sin(u * 11.0 + c.pha))
	var p: Vector3 = (c.tu as Vector3).lerp(c.toi, u)
	var y0 := Bien.muc + Bien.cao(p.x, p.z)
	var vt := Vector3(p.x, y0 + vom * c.cao - 0.12, p.z)
	var di: Vector3 = vt - c.cu
	c.cu = vt
	if di.length() > 0.0005:
		c.huong = di.normalized()
	c.pha += delta * 16.0
	_dat(i, vt, c.huong, -1.0, 0.5, smoothstep(0.02, 0.14, u) * smoothstep(1.0, 0.92, u) if la_la > 0.0 else 1.0)
	if u >= 1.0:
		c.bay = -1.0
		if nuoc:
			nuoc.toe(vt.x, vt.z, 0.6 if la_la > 0.0 else 0.9)
		c.cho = rng.randf_range(5.0, 12.0)
		c.cu = Vector3.INF
		if la_la == 0.0:
			c.cu = Vector3(vt.x, y0 - sau, vt.z)


func _chuon(i: int, delta: float) -> void:
	var c: Dictionary = ca[i]
	if c.bay >= 0.0:
		_dang_bay(i, delta, 1.0)
		return
	c.cho -= delta
	mm.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ONE * 0.001), Vector3(0, -9, -50)))
	if c.cho > 0.0:
		return
	# cả tốp phóng lên gần như cùng lúc, cùng hướng
	var v: Vector4 = vung[c.d]
	var x := v.x + rng.randf_range(-v.z, v.z)
	var z := v.y + rng.randf_range(-v.w, v.w)
	var h := -1.0 if x > v.x else 1.0
	var bang := rng.randf_range(-0.22, 0.22)
	var dai := rng.randf_range(11.0, 17.0)
	for j in ca.size():
		var b: Dictionary = ca[j]
		if b.d != c.d or b.bay >= 0.0:
			continue
		b.bay = -0.0 + 0.0001
		b.tu = Vector3(x + rng.randf_range(-1.8, 1.8), Bien.muc, z + rng.randf_range(-1.4, 1.4))
		b.toi = b.tu + Vector3(h * dai * rng.randf_range(0.8, 1.15), 0, bang * dai)
		b.cao = rng.randf_range(0.8, 1.5)
		b.dai_bay = rng.randf_range(1.9, 2.5)
		b.cu = b.tu
		if nuoc:
			nuoc.toe(b.tu.x, b.tu.z, 0.6)
