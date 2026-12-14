extends SceneTree
## Quay cửa sổ Nhân vật + Túi đồ (Vulkan): vào main.tscn, bấm B mở, rê chuột qua vài ô, đổi thẻ, đóng.
## Ra gen_ai/ui/tui_do/chup/k_XXX.png
var dem := 0
var gio := 0.0
var buoc := 0
const LICH := [[1.5, "mo"], [3.2, "o13"], [4.6, "o6"], [5.8, "mac0"], [7.0, "the2"], [8.0, "o1"], [9.2, "the1"], [10.0, "o0"], [11.4, "dong"]]

func _initialize() -> void:
	change_scene_to_file("res://main.tscn")

func _tui() -> Control:
	var h := root.find_children("*", "Control", true, false)
	for c in h:
		if c.has_method("bat_tat"):
			return c
	return null

func _process(delta: float) -> bool:
	gio += delta
	var t := _tui()
	if t and buoc < LICH.size() and gio >= LICH[buoc][0]:
		var v: String = LICH[buoc][1]
		if v == "mo":
			t.mo_ra()
		elif v == "dong":
			t.dong()
		elif v.begins_with("the"):
			t._loc(int(v.substr(3)))
		else:
			t.tro = v
			t.tro_gio = 0.0
		buoc += 1
	if gio >= dem * 0.1 + 1.0:
		root.get_texture().get_image().save_png("res://gen_ai/ui/tui_do/chup/k_%03d.png" % dem)
		dem += 1
	return dem >= 115
