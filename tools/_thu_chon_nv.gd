extends SceneTree
## Thử headless: nạp đủ 20 nhân vật trong màn chọn, ra đòn J và K từng hướng, báo lỗi nếu có.
var n := 0
func _initialize() -> void:
	change_scene_to_file("res://ui/chon_nv/chon_nv.tscn")
func _process(_d: float) -> bool:
	n += 1
	var c := current_scene
	if n == 5 and c:
		for i in 5:
			for j in 2:
				for g in [false, true]:
					c.he = i; c.phai = j; c.nu = g
					c._doi_nv()
					for h in ["xuong", "trai", "len", "phai"]:
						c.huong = h
						c._ra_don("j"); c._ra_don("k")
					print(c._bo(), " ok, so hang k=", c.hang_danh)
	return n > 8
