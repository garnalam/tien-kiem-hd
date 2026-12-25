extends Node3D
## Nước toé: vòng sóng loang và giọt bắn khi cá nhảy; sóng đập vào đá, chân hải đăng thì tung bọt theo gió.

const Bien := preload("res://canh/mat_bien.gd")
@export var vat_vong: ShaderMaterial
@export var vat_giot: StandardMaterial3D
## Chỗ sóng đập: Vector3(x, z, độ mạnh).
@export var cho_dap: PackedVector3Array = []
const SO := 8
var vong: Array[MeshInstance3D] = []
var giot: Array[CPUParticles3D] = []
var tuoi := PackedFloat32Array()
var lon := PackedFloat32Array()
var ke := 0
var dap := PackedFloat32Array()


func _ready() -> void:
	var q := PlaneMesh.new()
	q.size = Vector2(2, 2)
	var g := QuadMesh.new()
	g.size = Vector2(0.085, 0.085)
	g.material = vat_giot
	for i in SO:
		var v := MeshInstance3D.new()
		v.mesh = q
		v.material_override = vat_vong
		v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		v.visible = false
		add_child(v)
		vong.append(v)
		var p := CPUParticles3D.new()
		p.mesh = g
		p.emitting = false
		p.one_shot = true
		p.explosiveness = 0.92
		p.amount = 14
		p.lifetime = 0.75
		p.direction = Vector3(0.25, 1, 0.2)
		p.spread = 34.0
		p.gravity = Vector3(1.2, -9.0, 1.0)
		p.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
		p.emission_sphere_radius = 0.18
		p.scale_amount_min = 0.6
		p.scale_amount_max = 1.5
		p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(p)
		giot.append(p)
		tuoi.append(9.0)
		lon.append(1.0)
	dap.resize(cho_dap.size())


func toe(x: float, z: float, manh: float, vong_song := true) -> void:
	var i := ke
	ke = (ke + 1) % SO
	var y := Bien.muc + Bien.cao(x, z)
	lon[i] = manh
	tuoi[i] = 0.0 if vong_song else 9.0
	vong[i].visible = vong_song
	vong[i].position = Vector3(x, y + 0.06, z)
	giot[i].position = Vector3(x, y + 0.05, z)
	giot[i].initial_velocity_min = 1.6 * sqrt(manh) + manh * 0.6
	giot[i].initial_velocity_max = 2.6 * sqrt(manh) + manh * 1.4
	giot[i].emission_sphere_radius = 0.16 * manh + 0.06
	giot[i].restart()


func _process(delta: float) -> void:
	for i in SO:
		if tuoi[i] < 1.5:
			tuoi[i] += delta
			var u := tuoi[i] / 1.5
			vong[i].scale = Vector3.ONE * (0.25 + u * 1.5) * lon[i]
			vong[i].position.y = Bien.muc + Bien.cao(vong[i].position.x, vong[i].position.z) + 0.06
			vong[i].set_instance_shader_parameter("tuoi", u)
			if u >= 1.0:
				vong[i].visible = false
	for i in cho_dap.size():
		dap[i] -= delta
		var c := cho_dap[i]
		if dap[i] < 0.0 and Bien.cao(c.x, c.y) > 0.09 * lerpf(1.35, 0.35, smoothstep(-24.0, 14.0, c.y)):
			dap[i] = 2.6 + fposmod(c.x * 3.7, 1.7)
			toe(c.x, c.y, c.z, false)
