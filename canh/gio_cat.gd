extends "res://canh/lua_chay.gd"
## Gió sa mạc thổi sát đất: cụm bụi cát mờ lăn từ tây sang đông và hạt cát bay ngang, đi theo nhân vật.

@export var nhan_vat: NodePath = ^"../NhanVat"
## 1 = thổi sang đông, -1 = thổi sang tây.
@export var chieu := 1.0
## Bật thì bụi lên cao theo nhân vật (map nhiều tầng).
@export var theo_cao := false
## Bật thì thành bụi tuyết (trắng ánh xanh) thay cho cát.
@export var tuyet := false
var nv: Node3D


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	var bui := _hat(16, 5.0, Vector2(1.6, 2.6), 1.0, 3.2,
		_mau([Color(0.98, 0.98, 1, 0.0), Color(0.98, 0.98, 1, 0.26), Color(0.95, 0.96, 1, 0.18), Color(1, 1, 1, 0.0)] if tuyet else
			[Color(0.98, 0.86, 0.62, 0.0), Color(0.98, 0.86, 0.62, 0.20), Color(0.98, 0.88, 0.66, 0.14), Color(1, 0.9, 0.7, 0.0)]), false, 0.0)
	_ngang(bui, Vector3(19, 0.1, 13), 7.0)
	bui.position.y = 0.5
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.5, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.55), Color(1, 1, 1, 0)])
	var a := GradientTexture2D.new()
	a.gradient = g
	a.width = 16
	a.height = 16
	a.fill = GradientTexture2D.FILL_RADIAL
	a.fill_from = Vector2(0.5, 0.5)
	a.fill_to = Vector2(1.0, 0.5)
	var vl: StandardMaterial3D = (bui.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = a
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	(bui.draw_pass_1 as QuadMesh).size = Vector2(3.6, 1.3)
	var hat := _hat(70, 2.6, Vector2(4.0, 7.0), 1.0, 0.07,
		_mau([Color(1, 1, 1, 0.0), Color(1, 1, 1, 0.95), Color(0.86, 0.9, 1, 0.9), Color(1, 1, 1, 0.0)] if tuyet else
			[Color(1, 0.93, 0.74, 0.0), Color(1, 0.93, 0.74, 0.9), Color(0.92, 0.76, 0.5, 0.9), Color(1, 0.9, 0.7, 0.0)]), false, 0.0)
	_ngang(hat, Vector3(20, 1.1, 13), 6.0)
	hat.position.y = 1.2
	(hat.draw_pass_1 as QuadMesh).size = Vector2(0.16, 0.05)


func _ngang(p: GPUParticles3D, hop: Vector3, toa: float) -> void:
	var m: ParticleProcessMaterial = p.process_material
	m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	m.emission_box_extents = hop
	m.direction = Vector3(chieu, 0.03, 0.25)
	m.spread = toa
	m.gravity = Vector3.ZERO
	p.local_coords = false
	p.visibility_aabb = AABB(Vector3(-40, -4, -30), Vector3(80, 12, 60))


func _process(_delta: float) -> void:
	if nv:
		position = Vector3(nv.position.x - 6.0 * chieu, nv.position.y if theo_cao else 0.0, nv.position.z - 5.0)
