extends SceneTree
## Đo: tên phái và lời tả của 10 phái có vừa bảng không (phông Ark Pixel cỡ 24).
func _initialize() -> void:
	var f: Font = load("res://ui/phong_chu/ark_pixel_12.ttf")
	var he: Array = load("res://ui/chon_nv/chon_nv.gd").get_script_constant_map().HE
	for h in he:
		for p in h.phai:
			var ten := f.get_string_size(p.ten, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x
			var vk := f.get_string_size("Vũ khí: " + p.vk, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x
			var ta := f.get_multiline_string_size(p.ta, HORIZONTAL_ALIGNMENT_CENTER, 340, 24)
			print(p.ten, " ten=", ten, " vk=", vk, " ta=", ta)
	quit()
