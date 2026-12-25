extends Node3D
## Một chỗ nước sủi bọt: lặng vài giây, rồi bọt nổi lên từng đợt, vòng nước loang ra. Đặt đúng một nơi, chẳng ai giải thích.

const Bien := preload("res://canh/mat_bien.gd")
@export var vat_vong: ShaderMaterial
@export var vat_giot: StandardMaterial3D
@export var nghi := 3.4
@export var lau := 2.8
var bot: CPUParticles3D
var vong: Array[MeshInstance3D] = []
var tuoi := PackedFloat32Array()
var dem := 1.0
var dang := false
var cho_vong := 0.0


func _ready() -> void:
	var q := QuadMesh.new()
	q.size = Vector2(0.12, 0.12)
	q.material = vat_giot
	bot = CPUParticles3D.new()
	bot.mesh = q
	bot.emitting = false
	bot.amount = 30
	bot.lifetime = 0.8
	bot.lifetime_randomness = 0.5
	bot.direction = Vector3.UP
	bot.spread = 18.0
	bot.gravity = Vector3(0, -1.2, 0)
	bot.initial_velocity_min = 0.3
	bot.initial_velocity_max = 0.75
	bot.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
	bot.emission_sphere_radius = 0.55
	bot.scale_amount_min = 0.5
	bot.scale_amount_max = 1.5
	bot.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(bot)
	var p := PlaneMesh.new()
	p.size = Vector2(2, 2)
	for i in 4:
		var v := MeshInstance3D.new()
		v.mesh = p
		v.material_override = vat_vong
		v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		v.visible = false
		add_child(v)
		vong.append(v)
		tuoi.append(9.0)


func _process(delta: float) -> void:
	var y := Bien.muc + Bien.cao(position.x, position.z)
	bot.position.y = y + 0.02
	dem -= delta
	if dem <= 0.0:
		dang = not dang
		bot.emitting = dang
		dem = lau * randf_range(0.8, 1.3) if dang else nghi * randf_range(0.7, 1.5)
	cho_vong -= delta
	for i in 4:
		if tuoi[i] < 1.0:
			tuoi[i] += delta / 1.9
			vong[i].scale = Vector3.ONE * (0.2 + tuoi[i] * 1.25)
			vong[i].position.y = y + 0.06
			vong[i].set_instance_shader_parameter("tuoi", tuoi[i])
			vong[i].visible = tuoi[i] < 1.0
		elif dang and cho_vong <= 0.0:
			cho_vong = 0.55
			tuoi[i] = 0.0
			vong[i].position = Vector3(randf_range(-0.5, 0.5), y + 0.06, randf_range(-0.35, 0.35))
			vong[i].set_instance_shader_parameter("tuoi", 0.0)
			vong[i].visible = true
