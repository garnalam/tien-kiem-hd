extends Node3D
## Đèn giấy thả nổi quanh đài: trôi rất chậm quanh chỗ thả, nhấp nhô và nghiêng theo mặt sóng, hắt một quầng vàng xuống nước.

const Bien := preload("res://canh/mat_bien.gd")
@export var luoi: Mesh
@export var chat: Material
@export var quang: ShaderMaterial
## Chỗ thả: Vector3(x, z, lệch nhịp).
@export var cho: PackedVector3Array = []
var den: Array[MeshInstance3D] = []
var sang: Array[MeshInstance3D] = []


func _ready() -> void:
	var q := PlaneMesh.new()
	q.size = Vector2(3.4, 2.8)
	for c in cho:
		var m := MeshInstance3D.new()
		m.mesh = luoi
		m.material_override = chat
		add_child(m)
		den.append(m)
		if quang == null:
			continue
		var s := MeshInstance3D.new()
		s.mesh = q
		s.material_override = quang
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(s)
		s.set_instance_shader_parameter("lech", c.z)
		sang.append(s)


func _process(_delta: float) -> void:
	for i in cho.size():
		var c := cho[i]
		var k := Bien.t * 0.085 + c.z * 2.3
		var x := c.x + sin(k) * 0.75 + sin(k * 2.3 + c.z) * 0.2
		var z := c.y + cos(k * 0.8 + c.z) * 0.55
		var y := Bien.muc + Bien.cao(x, z)
		var doc_x := Bien.cao(x + 0.6, z) - Bien.cao(x - 0.6, z)
		var doc_z := Bien.cao(x, z + 0.6) - Bien.cao(x, z - 0.6)
		den[i].position = Vector3(x, y, z)
		den[i].rotation = Vector3(doc_z * 1.4 + sin(Bien.t * 1.1 + c.z) * 0.035, c.z + k * 1.6, -doc_x * 1.4 + sin(Bien.t * 0.9 + c.z * 3.0) * 0.035)
		if i < sang.size():
			sang[i].position = Vector3(x, y + 0.10, z + 0.5)
