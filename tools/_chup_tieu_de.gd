extends SceneTree
## Mở màn tiêu đề (Vulkan, có cửa sổ), chụp 1 khung mỗi 0.1 giây trong 8 giây rồi tắt.
## Ra gen_ai/ui/tieu_de/chup/k_XXX.png. Chạy: Godot --rendering-driver vulkan -s tools/_chup_tieu_de.gd

var dem := 0
var gio := 0.0

func _initialize() -> void:
	change_scene_to_file("res://ui/tieu_de/tieu_de.tscn")

func _process(delta: float) -> bool:
	gio += delta
	if gio >= dem * 0.1 + 0.2:
		var anh := root.get_texture().get_image()
		anh.save_png("res://gen_ai/ui/tieu_de/chup/k_%03d.png" % dem)
		dem += 1
	return dem >= 80
