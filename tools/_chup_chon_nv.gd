extends SceneTree
## Quay màn chọn nhân vật (Vulkan, có cửa sổ): tự đổi hệ, phái, nam/nữ cho thấy chuyển động.
## Ra gen_ai/ui/chon_nv/chup/k_XXX.png. Chạy: Godot --rendering-driver vulkan -s tools/_chup_chon_nv.gd

var dem := 0
var gio := 0.0
var buoc := 0
const LICH := [[9.5, "he3"], [13.0, "nu"], [16.0, "he4"]]

func _initialize() -> void:
	change_scene_to_file("res://ui/chon_nv/chon_nv.tscn")

func _process(delta: float) -> bool:
	gio += delta
	var c := current_scene
	if c and buoc < LICH.size() and gio >= LICH[buoc][0]:
		c._bam(LICH[buoc][1])
		buoc += 1
	if gio >= dem * 0.1 + 0.3:
		root.get_texture().get_image().save_png("res://gen_ai/ui/chon_nv/chup/k_%03d.png" % dem)
		dem += 1
	return dem >= 40
