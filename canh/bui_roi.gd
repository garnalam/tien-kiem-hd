extends "res://canh/lua_chay.gd"
## Mái sập lâu ngày: thỉnh thoảng một vốc bụi vôi và vài mảnh vụn rơi từ trên xuống, tan dần trước khi chạm đất.

@export var rong := 2.0
@export var cao := 6.0
var bui: GPUParticles3D
var vun: GPUParticles3D
var cho := 2.0


func _ready() -> void:
	bui = _hat(16, 2.2, Vector2(0.1, 0.5), 0.6, 0.9,
		_mau([Color(0.36, 0.29, 0.41, 0.0), Color(0.36, 0.29, 0.41, 0.30), Color(0.32, 0.26, 0.37, 0.16), Color(0.30, 0.24, 0.35, 0.0)]), false, -2.0)
	vun = _hat(9, 1.5, Vector2(0.0, 0.3), 0.4, 0.10,
		_mau([Color(0.13, 0.10, 0.17, 1.0), Color(0.13, 0.10, 0.17, 1.0), Color(0.13, 0.10, 0.17, 1.0), Color(0.13, 0.10, 0.17, 0.0)]), false, -6.2)
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1))
	g.set_color(1, Color(1, 1, 1, 0))
	var tron := GradientTexture2D.new()      # hạt bụi tròn, mép tan dần
	tron.gradient = g
	tron.width = 16
	tron.height = 16
	tron.fill = GradientTexture2D.FILL_RADIAL
	tron.fill_from = Vector2(0.5, 0.5)
	tron.fill_to = Vector2(1.0, 0.5)
	((bui.draw_pass_1 as QuadMesh).material as StandardMaterial3D).albedo_texture = tron
	for p in [bui, vun]:
		var m: ParticleProcessMaterial = p.process_material
		m.direction = Vector3(0, -1, 0)
		m.scale_curve = null
		p.one_shot = true
		p.explosiveness = 0.72
		p.preprocess = 0.0
		p.emitting = false
		p.visibility_aabb = AABB(Vector3(-4, -cao - 2.0, -4), Vector3(8, cao + 4.0, 8))


func _process(delta: float) -> void:
	cho -= delta
	if cho > 0.0:
		return
	cho = randf_range(3.2, 7.5)
	var x := randf_range(-rong, rong)
	for p in [bui, vun]:
		p.position = Vector3(x, randf_range(-0.6, 0.2), randf_range(-0.2, 0.3))
		p.restart()
