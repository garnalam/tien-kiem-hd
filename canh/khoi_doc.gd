extends "res://canh/lua_chay.gd"
## Khói độc ở Rừng Tro: hai lớp khói tím mỏng bò sát đất, vài cụm khói cuộn lên và đốm tím bay.

@export var rong := Vector2(10, 6)   # nửa rộng, nửa sâu
@export var manh := 1.0
@export var dai := 0                 # 1 = vệt nhỏ, ít hạt


func _ready() -> void:
	for i in 2:
		var m := MeshInstance3D.new()
		var q := PlaneMesh.new()
		q.size = rong * 2.0
		var v := ShaderMaterial.new()
		v.shader = preload("res://canh/khong_khi/khoi_doc.gdshader")
		v.set_shader_parameter("co", rong * 2.0)
		v.set_shader_parameter("lech", position.x * 0.31 + i * 4.7)
		v.set_shader_parameter("manh", manh * (0.72 if i == 0 else 0.42))
		v.render_priority = i
		q.material = v
		m.mesh = q
		m.position.y = 0.12 + i * 0.55
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(m)
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.45, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.5), Color(1, 1, 1, 0)])
	var a := GradientTexture2D.new()
	a.gradient = g
	a.width = 14
	a.height = 14
	a.fill = GradientTexture2D.FILL_RADIAL
	a.fill_from = Vector2(0.5, 0.5)
	a.fill_to = Vector2(1.0, 0.5)
	var khoi := _hat(5 if dai else 12, 5.0, Vector2(0.12, 0.32), 1.0, 1.7,
		_mau([Color(0.48, 0.28, 0.56, 0.0), Color(0.48, 0.28, 0.56, 0.24 * manh), Color(0.56, 0.36, 0.62, 0.14 * manh), Color(0.7, 0.6, 0.75, 0.0)]), false, 0.05)
	_trai(khoi)
	(khoi.draw_pass_1 as QuadMesh).size = Vector2(2.4, 1.3)
	var vl: StandardMaterial3D = (khoi.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = a
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	var dom := _hat(4 if dai else 14, 3.4, Vector2(0.25, 0.7), 1.0, 0.08,
		_mau([Color(0.85, 0.55, 1, 0.0), Color(0.88, 0.62, 1, 0.9), Color(0.6, 0.35, 0.85, 0.0)]), false, 0.1)
	_trai(dom)


func _trai(p: GPUParticles3D) -> void:
	var m: ParticleProcessMaterial = p.process_material
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = Vector3(rong.x * 0.66, 0.1, rong.y * 0.66)
	p.position.y = 0.3
	p.visibility_aabb = AABB(Vector3(-rong.x - 3.0, -2, -rong.y - 3.0), Vector3(rong.x * 2.0 + 6.0, 8, rong.y * 2.0 + 6.0))


func _process(_delta: float) -> void:
	pass
