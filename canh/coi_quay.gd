extends Node3D
## Cối đá mài tự quay quanh trục nằm ngang (trục z): lúc nhanh lúc chậm như có gì trong trục đang giãy.

@export var luoi: Mesh
@export var chat: Material
## Vòng mỗi giây.
@export var toc := 0.28
var da: MeshInstance3D
var t := 0.0


func _ready() -> void:
	da = MeshInstance3D.new()
	da.mesh = luoi
	da.material_override = chat
	add_child(da)


func _process(delta: float) -> void:
	t += delta
	da.rotate_z(-TAU * toc * delta * (1.0 + 0.45 * sin(t * 0.9) + 0.25 * sin(t * 2.3)))
