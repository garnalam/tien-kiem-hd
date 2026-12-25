extends "res://canh/lua_hon.gd"
## Chậu lửa tím ở Tiền Điện: Người Châm Lửa rót bình vào thì lửa bùng cao một lúc rồi hạ xuống.

@export var nguoi: NodePath = ^"../NguoiChamLua"
@export var tam_cham := 2.6
var ng: Node3D
var bung := 0.0


func _ready() -> void:
	super()
	ng = get_node_or_null(nguoi)


func _process(delta: float) -> void:
	super(delta)
	var dich := 0.0
	if ng and ng.dang == "rieng" and not ng.dang_noi:
		var v := ng.global_position - global_position
		v.y = 0.0
		if v.length() < tam_cham:
			dich = 1.0
	bung = move_toward(bung, dich, delta * (1.4 if dich > bung else 0.35))
	for k in 2:
		ngon[k].scale = Vector3(1.0 + 0.25 * bung, 1.0 + 0.75 * bung, 1.0 + 0.25 * bung)
	den.light_energy *= 1.0 + 0.7 * bung
