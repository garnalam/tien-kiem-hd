extends Node3D
## Vật treo (gàu quặng của cần cẩu) đung đưa nhẹ quanh chỗ buộc.

## Góc lắc lớn nhất (độ).
@export var goc := 4.0
## Giây cho một vòng qua lại.
@export var chu_ky := 3.4

var t := 0.0


func _ready() -> void:
	t = randf() * chu_ky


func _process(delta: float) -> void:
	t += delta
	var a := TAU * t / chu_ky
	rotation_degrees = Vector3(sin(a * 0.63 + 1.0) * goc * 0.45, sin(a * 0.21) * 14.0, sin(a) * goc)
