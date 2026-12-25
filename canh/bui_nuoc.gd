extends CPUParticles3D
## Bụi nước ở chân thác, đầu thác (và khói bếp): đám sương trắng bốc chậm rồi trôi theo gió sang tây, kèm giọt bắn lên.

@export var ngang := 3.0
@export var cao_len := 1.4
@export var to := 1.6
@export var dam := 0.34
@export var giot := 14
## Bề sâu chỗ bốc lên so với bề ngang bình thường (ống khói: nhỏ).
@export var ti := 1.0


func _ready() -> void:
	mesh = _tam(to, dam, true)
	lifetime = 2.6
	preprocess = 3.0
	emission_shape = EMISSION_SHAPE_BOX
	emission_box_extents = Vector3(ngang, 0.15 * ti, 0.4 * ti)
	direction = Vector3(-0.35, 1, 0.1)
	spread = 26.0 if ti >= 1.0 else 9.0
	gravity = Vector3(-0.35, -0.05, 0)
	initial_velocity_min = cao_len * 0.35
	initial_velocity_max = cao_len * 0.7
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.22, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 0), Color(1, 1, 1, 1), Color(1, 1, 1, 0)])
	color_ramp = g
	var k := Curve.new()
	k.add_point(Vector2(0, 0.45))
	k.add_point(Vector2(1, 1.0))
	scale_amount_curve = k
	if giot <= 0:
		return
	var p := CPUParticles3D.new()
	p.mesh = _tam(0.10, 0.9, false)
	p.amount = giot
	p.lifetime = 0.75
	p.lifetime_randomness = 0.4
	p.emission_shape = EMISSION_SHAPE_BOX
	p.emission_box_extents = Vector3(ngang * 0.9, 0.05, 0.3)
	p.direction = Vector3(0, 1, 0.35)
	p.spread = 34.0
	p.gravity = Vector3(-0.6, -7.5, 0)
	p.initial_velocity_min = 1.4
	p.initial_velocity_max = 2.9
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(p)


func _tam(co: float, a: float, mem: bool) -> QuadMesh:
	var m := StandardMaterial3D.new()
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
	m.vertex_color_use_as_albedo = true
	m.albedo_color = Color(0.93, 0.96, 0.95, a)
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	if mem:                                   # đốm tròn bậc thang, hợp tranh điểm ảnh
		var im := Image.create(24, 24, false, Image.FORMAT_RGBA8)
		for y in 24:
			for x in 24:
				var d := Vector2(x - 11.5, y - 11.5).length() / 12.0
				im.set_pixel(x, y, Color(1, 1, 1, floorf(clampf(1.0 - d, 0.0, 1.0) * 5.0) / 5.0))
		m.albedo_texture = ImageTexture.create_from_image(im)
	var q := QuadMesh.new()
	q.size = Vector2(co, co)
	q.material = m
	return q
