extends "res://canh/tho_tuyet.gd"
## Thằn lằn cát: nằm phơi nắng, người lại gần thì phóng đi sát mặt đất. Ảnh (tools/quai_hoang_sa.py): 12 khung 56x34, quay phải; 0-3 nằm, 4-11 chạy.


func _ve(_cao: float, khung: int) -> void:
	super(0.0, khung)
	hinh.position.y = 11.4 * 0.0416667 * 1.12 + 0.03
