extends Node3D
## Mảnh băng trôi trong chỗ hồ băng vỡ: nhấp nhô, xoay và dạt rất chậm quanh chỗ của nó.

@export var luoi: Array[Mesh] = []
@export var chat: Material
## Mỗi mảnh: (x, y, z, số thứ tự lưới).
@export var cho: PackedVector4Array = []
var manh: Array[MeshInstance3D] = []
var t := 0.0


func _ready() -> void:
	for c in cho:
		var m := MeshInstance3D.new()
		m.mesh = luoi[int(c.w)]
		m.material_override = chat
		add_child(m)
		manh.append(m)


func _process(delta: float) -> void:
	t += delta
	for i in cho.size():
		var c := cho[i]
		var k := i * 1.7
		manh[i].position = Vector3(c.x + sin(t * 0.13 + k) * 0.16, c.y + sin(t * 0.9 + k) * 0.035, c.z + cos(t * 0.11 + k) * 0.10)
		manh[i].rotation = Vector3(sin(t * 0.7 + k) * 0.022, sin(t * 0.09 + k) * 0.20, cos(t * 0.8 + k) * 0.022)
