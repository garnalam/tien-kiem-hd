extends Node3D
## Lửa cháy (chậu lửa, lò rèn): ngọn lửa (ngon_lua.gdshader) + tàn lửa bay lên + đèn chập chờn (tên "Den"
## để KhongKhi cũng làm lung linh). co_khoi: thêm khói cuộn bốc cao.

@export var co := 1.0
@export var co_khoi := false
## Gió ngả khói: âm là sang tây, dương là sang đông.
@export var gio_khoi := 0.25
## Lửa thường (đuốc, chậu lửa) cũng có làn khói mảnh; 0 = không khói.
@export var khoi_mong := 0.30
## Có lớp than hồng dưới chân lửa (bếp củi).
@export var than := false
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


const NHIEU := preload("res://canh/khong_khi/nhieu_lua.png")


func _tam(m: Mesh, sh: Shader, cho: Vector3, uu: int, so: Dictionary) -> ShaderMaterial:
	var v := ShaderMaterial.new()
	v.shader = sh
	v.set_shader_parameter("nhieu", NHIEU)
	for k: String in so:
		v.set_shader_parameter(k, so[k])
	v.render_priority = uu
	var n := MeshInstance3D.new()
	n.mesh = m
	n.material_override = v
	n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.position = cho
	add_child(n)
	return v


## Ngọn lửa: lớp sau đỏ rộng, lớp trước vàng gọn, cháy lệch nhịp nhau nên lúc nào cũng thấy lưỡi lửa mới.
func _ngon() -> void:
	var sh := preload("res://canh/khong_khi/ngon_lua.gdshader")
	for i in 2:
		var cd := Vector2(1.75, 1.95) * co * (1.0 if i == 0 else 0.72)
		var q := QuadMesh.new()
		q.size = cd
		q.center_offset = Vector3(0, cd.y * 0.5, 0)
		q.custom_aabb = AABB(Vector3(-cd.x, -0.5, -cd.x), Vector3(cd.x * 2.0, cd.y + 1.0, cd.x * 2.0))
		_tam(q, sh, Vector3(0, -0.20 * co, 0.05 * i), i, {"o": (cd * 30.0).round().max(Vector2(14, 16)), "lech": randf() * 9.0 + i * 3.7,
			"sang": ([0.80, 0.86][i] if lua_cam or lua_dam else [0.90, 1.0][i]), "ngot": gio_khoi * 0.16, "nhanh": 1.0 / sqrt(maxf(co, 0.4))})
	if than:
		var d := PlaneMesh.new()
		d.size = Vector2(1.5, 1.25) * co
		_tam(d, preload("res://canh/khong_khi/than_lua.gdshader"), Vector3(0, -0.20 * co, 0), 0, {"cd": 1.5 * co})


## Tàn lửa: đốm sáng nhỏ bị khí nóng cuốn lên, lượn vòng rồi tắt.
func _tan_bay() -> void:
	var p := _hat(maxi(6, roundi(14 * co)), 2.2, Vector2(0.9, 2.4), 0.2, 0.045,
		_mau([Color(1, 0.92, 0.6, 1), Color(1, 0.62, 0.18, 1), Color(1, 0.30, 0.05, 0.85), Color(0.5, 0.08, 0.02, 0.0)]), true, 0.35)
	p.randomness = 0.6
	var m: ParticleProcessMaterial = p.process_material
	m.lifetime_randomness = 0.6
	m.spread = 22.0
	m.gravity = Vector3(0.45 * gio_khoi, 0.35, 0)
	m.turbulence_enabled = true
	m.turbulence_noise_strength = 1.4
	m.turbulence_noise_scale = 3.0
	m.turbulence_influence_min = 0.02
	m.turbulence_influence_max = 0.09


## Cột khói. manh: đậm nhạt; cao: bốc cao bao nhiêu mét.
func _khoi(manh: float, cao: float) -> void:
	var cd := Vector2(cao * 0.78 + 0.6, cao)
	var q := QuadMesh.new()
	q.size = cd
	q.center_offset = Vector3(0, cao * 0.5, 0)
	_tam(q, preload("res://canh/khong_khi/khoi_lua.gdshader"), Vector3(0, 0.42 * co, -0.04), 2, {"co": cd, "day": 0.24 * co, "gio": gio_khoi, "dam": manh, "lech": randf()})


func _ready() -> void:
	_ngon()
	_tan_bay()
	if co_khoi:
		_khoi(0.88, 6.5 * maxf(co, 0.7))
	elif khoi_mong > 0.0:
		_khoi(khoi_mong, 3.4 * co)
	den = OmniLight3D.new()
	den.name = "Den"
	den.light_color = Color(1, 0.62, 0.3)
	den.light_energy = nang_den
	den.omni_range = tam_den
	den.position = Vector3(0, 0.4, 0.3)
	add_child(den)


func _process(delta: float) -> void:
	t += delta
	var k := 0.5 + 0.5 * sin(t * 2.3 + sin(t * 3.1) * 1.7)            # bùng, lụi thất thường chứ không đều nhịp
	den.light_energy = nang_den * (0.78 + 0.16 * k + 0.07 * sin(t * 11.0) + 0.05 * sin(t * 23.0 + k * 4.0))
	den.position = Vector3(0.05 * sin(t * 7.3), 0.4 + 0.05 * sin(t * 9.1), 0.3)
