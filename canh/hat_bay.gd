extends CPUParticles3D
## Hạt bồ công anh bay theo gió từ chỗ bụi hoa: lúc nhiều lúc ít theo từng cơn, bay chậm về đông rồi bốc lên cao.

@export var anh: Texture2D
@export var rong := 3.0


func _ready() -> void:
	var q := QuadMesh.new()
	q.size = Vector2(0.375, 0.445)
	var vl := StandardMaterial3D.new()
	vl.albedo_texture = anh
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
	vl.particles_anim_h_frames = 3
	vl.particles_anim_v_frames = 1
	vl.particles_anim_loop = true
	vl.vertex_color_use_as_albedo = true
	q.material = vl
	mesh = q
	lifetime = 9.0
	preprocess = 9.0
	randomness = 0.6
	emission_shape = EMISSION_SHAPE_BOX
	emission_box_extents = Vector3(rong, 0.2, rong * 0.5)
	direction = Vector3(1, 0.35, -0.1)
	spread = 24.0
	gravity = Vector3(0.09, 0.05, 0)
	initial_velocity_min = 0.35
	initial_velocity_max = 0.95
	anim_offset_max = 1.0
	anim_speed_min = 0.4
	anim_speed_max = 1.2
	angle_min = -20.0
	angle_max = 20.0
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.1, 0.75, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 0), Color(1, 1, 1, 0.95), Color(1, 1, 1, 0.8), Color(1, 1, 1, 0)])
	color_ramp = g
