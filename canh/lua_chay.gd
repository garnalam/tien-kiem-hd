extends Node3D
## Lửa cháy (chậu lửa, lò rèn): ngọn lửa hạt cộng sáng + tàn lửa bay lên + đèn chập chờn (tên "Den"
## để KhongKhi cũng làm lung linh). co_khoi: thêm khói xám bốc cao (ống khói lò rèn).

@export var co := 1.0
@export var co_khoi := false
@export var nang_den := 1.2
@export var tam_den := 5.0
@export var lua_cam := false          # cảnh chạng vạng: lửa cam đỏ rõ ngọn (đuốc, chậu lửa trên tường thành)
@export var lua_dam := false          # nền sáng (tuyết): lửa cam đậm thay vì cộng sáng, khỏi cháy trắng

var den: OmniLight3D
var t := randf() * 10.0


func _hat(so: int, song: float, toc: Vector2, rong: float, kich: float, g: Gradient, cong: bool, troi: float) -> GPUParticles3D:
	var p := GPUParticles3D.new()
	p.amount = so
	p.lifetime = song
	p.preprocess = song
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var m := ParticleProcessMaterial.new()
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_SPHERE
	m.emission_sphere_radius = rong * co
	m.direction = Vector3(0, 1, 0)
	m.spread = 14.0
	m.initial_velocity_min = toc.x * co
	m.initial_velocity_max = toc.y * co
	m.gravity = Vector3(0.15, troi, 0)
	m.scale_min = 0.6
	m.scale_max = 1.2
	var c := Curve.new()
	c.add_point(Vector2(0, 1.0))
	c.add_point(Vector2(1, 0.3 if cong else 2.2))
	var ct := CurveTexture.new()
	ct.curve = c
	m.scale_curve = ct
	var gt := GradientTexture1D.new()
	gt.gradient = g
	m.color_ramp = gt
	p.process_material = m
	var q := QuadMesh.new()
	q.size = Vector2(kich, kich) * co
	var vl := StandardMaterial3D.new()
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.blend_mode = BaseMaterial3D.BLEND_MODE_ADD if cong and not lua_dam and not lua_cam else BaseMaterial3D.BLEND_MODE_MIX
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.vertex_color_use_as_albedo = true
	vl.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	vl.billboard_keep_scale = true
	q.material = vl
	p.draw_pass_1 = q
	add_child(p)
	return p


func _mau(ds: Array) -> Gradient:
	var g := Gradient.new()
	var o := PackedFloat32Array()
	var c := PackedColorArray()
	for i in ds.size():
		o.append(float(i) / (ds.size() - 1))
		c.append(ds[i])
	g.offsets = o
	g.colors = c
	return g


func _ready() -> void:
	_hat(26, 0.7, Vector2(0.9, 1.5), 0.16, 0.32, _mau([Color(1, 0.84, 0.36, 0.0), Color(1, 0.6, 0.12, 0.95), Color(0.98, 0.32, 0.04, 0.85), Color(0.7, 0.12, 0.03, 0.0)]) if lua_cam else
		_mau([Color(1, 0.95, 0.6, 0.0), Color(1, 0.8, 0.3, 0.9), Color(1, 0.45, 0.1, 0.7), Color(0.6, 0.15, 0.05, 0.0)]), true, 0.6)
	_hat(8, 1.8, Vector2(1.2, 2.2), 0.2, 0.06,
		_mau([Color(1, 0.9, 0.5, 1), Color(1, 0.55, 0.15, 0.9), Color(1, 0.3, 0.05, 0.0)]), true, 0.2)
	if co_khoi:
		var k := _hat(14, 3.5, Vector2(0.6, 1.0), 0.2, 0.7,
			_mau([Color(0.5, 0.5, 0.55, 0.0), Color(0.55, 0.55, 0.6, 0.45), Color(0.75, 0.75, 0.8, 0.0)]), false, 0.3)
		k.position = Vector3(0, 0.6, 0)
	den = OmniLight3D.new()
	den.name = "Den"
	den.light_color = Color(1, 0.62, 0.3)
	den.light_energy = nang_den
	den.omni_range = tam_den
	den.position = Vector3(0, 0.4, 0.3)
	add_child(den)


func _process(delta: float) -> void:
	t += delta
	den.light_energy = nang_den * (0.85 + 0.1 * sin(t * 9.0) + 0.06 * sin(t * 23.0))
