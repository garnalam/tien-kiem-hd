extends MeshInstance3D
## Vệt vung của phái Gậy, dài đúng bằng tầm đánh. Hai cách dùng:
##   theo gậy: mỗi khung hình gọi them(tay, đầu gậy), vệt nối liền các chỗ đầu gậy vừa đi qua;
##   vòng quét: vong(tran, p, r, ...) vẽ một vòng tròn bán kính r quanh p rồi tự tan.

const VL := preload("res://chien_dau/vet_gay.gdshader")
const GIAY := 0.17           # vệt còn lại bao lâu
const BUOC := 0.16           # khung hình nhảy góc lớn thì chia nhỏ (rad)

var diem: Array = []         # [lúc, tay, đầu, đậm]
var t := 0.0
var luoi := ImmediateMesh.new()
var vl := ShaderMaterial.new()


func _init() -> void:
	vl.shader = VL
	mesh = luoi
	material_override = vl
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	custom_aabb = AABB(Vector3.ONE * -400.0, Vector3.ONE * 800.0)


## a: chỗ tay cầm, b: đầu gậy. Khung hình trước tới khung này lệch góc nhiều thì tự nối bằng cung tròn.
func them(a: Vector3, b: Vector3) -> void:
	if not diem.is_empty():
		var c: Array = diem.back()
		var va: Vector3 = c[2] - c[1]
		var vb := b - a
		var goc := va.angle_to(vb) if va.length() > 0.1 and vb.length() > 0.1 else 0.0
		if t - c[0] > 0.12 or goc > 2.6:      # gậy vừa khuất hoặc đổi hẳn phía: vệt mới
			diem.append([t, b, b, 0.0])
			diem.append([t, a, b, 0.0])
			return
		if c[2].distance_to(b) < 0.03:
			c[0] = t if diem.size() == 1 else c[0]
			return
		var nhanh := clampf((c[2].distance_to(b) - 0.25) / 0.6, 0.0, 1.0)
		var may := maxi(ceili(goc / BUOC), 1)
		var truc := va.cross(vb)
		for i in range(1, may + 1):
			var u := float(i) / may
			var v := va.normalized().rotated(truc.normalized(), goc * u) * lerpf(va.length(), vb.length(), u) if truc.length() > 0.01 else va.lerp(vb, u)
			var a_: Vector3 = c[1].lerp(a, u)
			diem.append([t - 0.03 * (1.0 - u), a_, a_ + v, nhanh])
		return
	diem.append([t, a, b, 0.0])


func _process(delta: float) -> void:
	t += delta
	while not diem.is_empty() and t - diem[0][0] > GIAY:
		diem.pop_front()
	luoi.clear_surfaces()
	if diem.size() < 2:
		return
	luoi.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for e: Array in diem:
		for k in 2:
			luoi.surface_set_color(Color(1, 1, 1, e[3]))
			luoi.surface_set_uv(Vector2((t - e[0]) / GIAY, k))
			luoi.surface_add_vertex(e[2] if k == 1 else e[1].lerp(e[2], 0.25))
	luoi.surface_end()


## Một vòng quét bán kính r quanh p, bắt đầu từ góc `goc` (rad, quanh trục đứng, 0 = hướng h), quay theo `chieu` (1 / -1) trong `giay` giây.
static func vong(tran: Node3D, p: Vector3, h: Vector3, r: float, goc: float, chieu: float, giay: float, cao := 0.45) -> void:
	var m := MeshInstance3D.new()
	var l := ImmediateMesh.new()
	var v := ShaderMaterial.new()
	v.shader = VL
	m.mesh = l
	m.material_override = v
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.custom_aabb = AABB(Vector3.ONE * -20.0, Vector3.ONE * 40.0)
	m.position = p + Vector3(0, cao, 0)
	tran.add_child(m)
	m.set_instance_shader_parameter("dat", p.y)
	var ve := func(u: float) -> void:      # u chạy tới 1.5: nửa sau là tan dần
		l.clear_surfaces()
		l.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
		var dau := minf(u, 1.0) * TAU
		var duoi := maxf(dau - 4.2, 0.0)
		for i in 41:
			var x := i / 40.0
			var g := lerpf(dau, duoi, x)
			var d := h.rotated(Vector3.UP, goc + chieu * g)
			for k in 2:
				l.surface_set_color(Color(1, 1, 1, 1.0 if u <= 1.0 else 1.0 - (u - 1.0) * 1.4))
				l.surface_set_uv(Vector2(clampf((dau - g) / 4.2 + maxf(u - 1.0, 0.0) * 1.6, 0.0, 1.0), k))
				l.surface_add_vertex(d * r * (1.0 if k == 1 else 0.42))
		l.surface_end()
	ve.call(0.02)
	var tw := m.create_tween()
	tw.tween_method(ve, 0.02, 1.5, giay * 1.5)
	tw.tween_callback(m.queue_free)
