extends Node3D
## Thớt trên cối đá: quay theo người đẩy (nguoi_cho.gd đi vòng quanh cối). Người đứng lại nói chuyện thì cối cũng dừng.
## Cần gỗ dài về phía +x của lưới.

@export var tho: Node3D
## Cần đi trước ngực người bấy nhiêu độ.
@export var truoc := 11.0


func _process(_delta: float) -> void:
	if tho == null:
		return
	var d := tho.position - position
	rotation.y = -(atan2(d.z, d.x) + deg_to_rad(truoc))
