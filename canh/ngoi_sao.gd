extends MeshInstance3D
## Ngôi sao trên Tế Đàn: người bước vào giữa sao thì các nét sao sáng dần, đi ra thì tắt.

@export var nhan_vat: NodePath = ^"../NhanVat"
@export var tam := Vector2(0, 2)
## Trong tầm này thì sáng hết cỡ; ngoài tam_ngoai thì tắt.
@export var tam_trong := 5.0
@export var tam_ngoai := 9.0
var nv: Node3D
var sang := 0.0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	visible = false


func _process(delta: float) -> void:
	if nv == null:
		return
	var r := Vector2(nv.global_position.x, nv.global_position.z).distance_to(tam)
	var dich := 1.0 - smoothstep(tam_trong, tam_ngoai, r)
	sang = move_toward(sang, dich, delta * (0.55 if dich > sang else 0.8))
	visible = sang > 0.01
	(material_override as ShaderMaterial).set_shader_parameter("sang", sang)
