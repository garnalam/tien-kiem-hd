extends Node3D
## Đèn hải đăng: chùm sáng quay đều.

@export var toc := 0.45


func _process(delta: float) -> void:
	rotation.y = fposmod(rotation.y + delta * toc, TAU)
