extends Node3D
## Người ngủ trên võng mắc giữa hai cây: võng đung đưa quanh hai đầu dây. Bắt chuyện thì võng đứng lại, nói xong lại đưa.
## Nút đặt ngang tầm hai chỗ buộc dây; hộp thoại tìm như mọi người trong nhóm "nguoi_cho".

@export var xa_them := 1.0
@export var duong: PackedVector3Array = []
## Góc đưa lớn nhất (độ) và giây cho một vòng qua lại.
@export var goc := 9.0
@export var chu_ky := 3.6

var t := 0.0
var manh := 1.0
var dang_noi := false


func _ready() -> void:
	add_to_group("nguoi_cho")


func bat_dau_noi(_p: Vector3) -> void:
	dang_noi = true


func het_noi() -> void:
	dang_noi = false


func _process(delta: float) -> void:
	t += delta
	manh = move_toward(manh, 0.12 if dang_noi else 1.0, delta * 0.8)
	rotation_degrees.x = sin(TAU * t / chu_ky) * goc * manh
