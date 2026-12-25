extends MeshInstance3D
## Hồn quỷ nhốt trong lưỡi hái ở Tiền Điện: bình thường gần như ngủ, có người lại gần thì cựa mình, sáng dọc lưỡi.

@export var nhan_vat: NodePath = ^"../NhanVat"
## Trong tầm này thì thức hẳn; ngoài tam_ngoai thì chỉ còn sáng lờ mờ.
@export var tam_trong := 2.6
@export var tam_ngoai := 5.6
@export var ngu := 0.16
var nv: Node3D
var sang := 0.0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	sang = ngu


func _process(delta: float) -> void:
	if nv == null:
		return
	var v := nv.global_position - global_position
	v.y = 0.0
	var dich := lerpf(1.0, ngu, smoothstep(tam_trong, tam_ngoai, v.length()))
	sang = move_toward(sang, dich, delta * (1.1 if dich > sang else 0.5))
	(material_override as ShaderMaterial).set_shader_parameter("sang", sang)
