extends "res://canh/lua_chay.gd"
## Gió cuốn cát trên đỉnh cồn: dải bụi mỏng bay ngang từ tây sang đông, bám theo sống cồn.

## Nửa chiều dài đoạn sống cồn có cát bay.
@export var dai := 12.0
## Sống cồn chạy bắc nam (mặc định chạy đông tây).
@export var doc := false
## 1 = gió thổi sang đông, -1 = sang tây.
@export var chieu := 1.0
## Bụi đậm hay nhạt.
@export var dam := 1.0


func _ready() -> void:
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.5, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.5), Color(1, 1, 1, 0)])
	var a := GradientTexture2D.new()
	a.gradient = g
	a.width = 16
	a.height = 8
	a.fill = GradientTexture2D.FILL_RADIAL
	a.fill_from = Vector2(0.5, 0.5)
	a.fill_to = Vector2(1.0, 0.5)
	var p := _hat(22, 3.4, Vector2(2.6, 4.6), 1.0, 1.0,
		_mau([Color(1, 0.9, 0.68, 0.0), Color(1, 0.9, 0.68, 0.42 * dam), Color(1, 0.92, 0.74, 0.26 * dam), Color(1, 0.94, 0.8, 0.0)]), false, 0.0)
	var m: ParticleProcessMaterial = p.process_material
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = Vector3(0.6, 0.35, dai) if doc else Vector3(dai, 0.25, 0.6)
	m.direction = Vector3(chieu, 0.10, 0.15)
	m.spread = 6.0
	m.gravity = Vector3(0.5 * chieu, -0.12, 0)
	(p.draw_pass_1 as QuadMesh).size = Vector2(3.2, 0.55) if doc else Vector2(5.0, 0.7)
	var vl: StandardMaterial3D = (p.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = a
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	p.visibility_aabb = AABB(Vector3(-26, -4, -dai - 5), Vector3(52, 9, dai * 2 + 10)) if doc else AABB(Vector3(-dai - 4, -3, -4), Vector3(dai * 2 + 26, 7, 8))


func _process(_delta: float) -> void:
	pass                                            # không có đèn như lửa
