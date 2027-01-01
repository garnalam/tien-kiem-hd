extends "res://canh/nguoi_cho.gd"
## Phu Xe: nói chuyện như người thường; hộp thoại gọi lam() khi chọn câu có đoạn kế bắt đầu bằng "@".

const BEN := preload("res://canh/phu_xe/ben.gd")


## Vùng của bến này (theo bản đồ đang đứng).
func vung() -> int:
	for v: int in BEN.BEN:
		if BEN.BEN[v][1] == get_tree().current_scene.scene_file_path:
			return v
	return 1


func khoa_loi() -> String:
	return "PhuXe%d" % vung()


func lam(viec: String, hud: Node) -> void:
	match viec:
		"@di_xa":
			hud.the_gioi.mo_di_xa()
		"@ve":
			BEN.di(1)
