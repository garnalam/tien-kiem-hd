extends Node3D
## Tuyết rơi theo nhân vật (bản đồ vùng Kim). Hạt to nhỏ, trôi nghiêng theo gió, lấp lánh nhẹ.
## Đặt trong cảnh, gán muc_tieu = NhanVat. F5 (KhongKhi.doi) không tắt cái này.

@export var muc_tieu: Node3D
@export var so_hat := 700
@export var gio := Vector3(0.5, 0, 0.15)

var hat: GPUParticles3D
var hat_xa: GPUParticles3D


func _tao(so: int, co: float, toc: float, mau: Color) -> GPUParticles3D:
	var p := GPUParticles3D.new()
	p.amount = so
	p.lifetime = 9.0
	p.preprocess = 9.0
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	p.visibility_aabb = AABB(Vector3(-40, -10, -40), Vector3(80, 30, 80))
	var m := ParticleProcessMaterial.new()
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = Vector3(22, 0.5, 18)
	m.direction = Vector3(0, -1, 0)
	m.spread = 12.0
	m.initial_velocity_min = toc * 0.7
	m.initial_velocity_max = toc
	m.gravity = gio
	m.turbulence_enabled = true
	m.turbulence_noise_strength = 0.6
	m.turbulence_noise_scale = 3.0
	m.turbulence_influence_min = 0.05
	m.turbulence_influence_max = 0.15
	m.scale_min = 0.6
	m.scale_max = 1.3
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.1, 0.85, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 0), Color(1, 1, 1, 1), Color(1, 1, 1, 1), Color(1, 1, 1, 0)])
	var gt := GradientTexture1D.new()
	gt.gradient = g
	m.color_ramp = gt
	p.process_material = m
	var q := QuadMesh.new()
	q.size = Vector2(co, co)
	var vl := StandardMaterial3D.new()
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.vertex_color_use_as_albedo = true
	vl.albedo_color = mau
	vl.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	vl.billboard_keep_scale = true
	q.material = vl
	p.draw_pass_1 = q
	add_child(p)
	return p


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	hat = _tao(so_hat, 0.09, 1.3, Color(1, 1, 1, 0.95))
	hat_xa = _tao(so_hat / 2, 0.05, 0.9, Color(0.85, 0.9, 1.0, 0.7))


func _process(_delta: float) -> void:
	if muc_tieu:
		var p := muc_tieu.global_position
		hat.global_position = p + Vector3(-2, 11, -4)
		hat_xa.global_position = p + Vector3(-2, 9, -8)
