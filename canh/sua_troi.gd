extends Node3D
## Sứa trôi ngoài nước sâu: dù co lại thì nhích tới, xòe ra thì chậm dần, trôi lững lờ quanh chỗ cũ. Chỉ là cảnh, không đánh người.

const Bien := preload("res://canh/mat_bien.gd")
@export var chat: ShaderMaterial
## Từng con: Vector3(x, z, cỡ).
@export var cho: PackedVector3Array = []
const KHUNG := 8
const CHU_KY := 2.6
var con: Array = []
var t := 0.0


func _ready() -> void:
	var q := PlaneMesh.new()
	q.size = Vector2(56, 72 / 0.545) / 24.0        # nằm trên mặt nước, kéo dài theo chiều sâu để máy quay nghiêng nhìn vẫn đúng hình
	for i in cho.size():
		var m := MeshInstance3D.new()
		m.mesh = q
		m.material_override = chat
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.scale = Vector3.ONE * cho[i].z
		add_child(m)
		con.append({"m": m, "pha": fposmod(cho[i].x * 0.37 + cho[i].y * 0.19, 1.0), "g": cho[i].x})


func _process(delta: float) -> void:
	t += delta
	for i in con.size():
		var c: Dictionary = con[i]
		var u := fposmod(t / CHU_KY + c.pha, 1.0)
		var vong: float = t * 0.045 + c.g
		var day := smoothstep(0.1, 0.55, u) - smoothstep(0.55, 1.0, u)
		var x := cho[i].x + cos(vong) * 2.4 + sin(vong * 2.3) * 0.7
		var z := cho[i].y + sin(vong) * 2.0 - day * 0.38
		var m: MeshInstance3D = c.m
		m.position = Vector3(x, Bien.muc + Bien.cao(x, z) + 0.16, z)
		m.rotation.y = 0.16 * sin(vong * 1.7)
		m.set_instance_shader_parameter("khung", float(int(u * KHUNG)))
