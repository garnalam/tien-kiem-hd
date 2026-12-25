extends "res://canh/lua_chay.gd"
## Khí tím rỉ lên từ khe nứt (đất nứt vì Quỷ Môn): đốm sáng bay lên và làn khói mỏng, ánh sáng tím thở theo nhịp đáy khe.

@export var dai := 3.6       # nửa chiều dài khe
@export var goc := 0.0       # khe quay bao nhiêu độ
var sang: OmniLight3D
var gio := 0.0


func _ready() -> void:
	rotation_degrees.y = goc
	var dom := _hat(22, 2.6, Vector2(0.5, 1.2), 0.1, 0.09,
		_mau([Color(0.8, 0.5, 1, 0.0), Color(0.86, 0.6, 1, 1.0), Color(0.62, 0.3, 1, 0.8), Color(0.45, 0.2, 0.9, 0.0)]), true, 0.25)
	_doc(dom, 0.25)
	var khoi := _hat(9, 4.2, Vector2(0.25, 0.55), 0.1, 1.3,
		_mau([Color(0.5, 0.3, 0.8, 0.0), Color(0.55, 0.36, 0.85, 0.26), Color(0.6, 0.45, 0.85, 0.15), Color(0.7, 0.6, 0.9, 0.0)]), false, 0.2)
	_doc(khoi, 0.3)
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
	var vl: StandardMaterial3D = (khoi.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = a
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	sang = OmniLight3D.new()
	sang.light_color = Color(0.62, 0.36, 1.0)
	sang.omni_range = 6.5
	sang.position.y = 0.5
	sang.distance_fade_enabled = true
	sang.distance_fade_begin = 38.0
	sang.distance_fade_length = 8.0
	add_child(sang)


func _doc(p: GPUParticles3D, sau: float) -> void:
	var m: ParticleProcessMaterial = p.process_material
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = Vector3(dai, 0.05, sau)
	p.position.y = -0.3
	p.visibility_aabb = AABB(Vector3(-8, -2, -6), Vector3(16, 8, 12))


func _process(delta: float) -> void:
	gio += delta
	sang.light_energy = 1.1 + 0.45 * sin(gio * 1.15 + position.x * 0.35)
