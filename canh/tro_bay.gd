extends Node3D
## Tro tàn bay lơ lửng quanh nhân vật, rơi chậm, lật qua lật lại, trôi theo gió sang đông. Ảnh: 6 khung x 3 màu, ô 8 px.

@export var anh: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
@export var so := 70
var nv: Node3D


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	for hang in 3:
		var p := GPUParticles3D.new()
		p.amount = maxi(1, so / 3)
		p.lifetime = 9.0
		p.preprocess = 9.0
		p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		p.local_coords = false
		p.visibility_aabb = AABB(Vector3(-40, -12, -30), Vector3(80, 30, 60))
		var m := ParticleProcessMaterial.new()
		m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
		m.emission_box_extents = Vector3(18, 1.5, 13)
		m.direction = Vector3(1, -0.55, 0.2)
		m.spread = 22.0
		m.initial_velocity_min = 0.6
		m.initial_velocity_max = 1.3
		m.gravity = Vector3(0.05, -0.06, 0)
		m.turbulence_enabled = true
		m.turbulence_noise_strength = 0.5
		m.turbulence_noise_scale = 3.0
		m.turbulence_influence_min = 0.04
		m.turbulence_influence_max = 0.12
		m.scale_min = 0.7
		m.scale_max = 1.25
		m.anim_speed_min = 5.0
		m.anim_speed_max = 9.0
		m.anim_offset_max = 1.0
		p.process_material = m
		var a := AtlasTexture.new()
		a.atlas = anh
		a.region = Rect2(0, hang * 8, 48, 8)
		var vl := StandardMaterial3D.new()
		vl.albedo_texture = ImageTexture.create_from_image(a.get_image())
		vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
		vl.alpha_scissor_threshold = 0.5
		vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		vl.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
		vl.particles_anim_h_frames = 6
		vl.particles_anim_v_frames = 1
		vl.particles_anim_loop = true
		var q := QuadMesh.new()
		q.size = Vector2(0.3333, 0.3333)
		q.material = vl
		p.draw_pass_1 = q
		add_child(p)


func _process(_delta: float) -> void:
	if nv:
		position = nv.position + Vector3(-4.0, 6.0, -5.0)
