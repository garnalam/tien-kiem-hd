extends SceneTree
## Quay bản đồ thế giới (Vulkan): vào main.tscn, bấm M, rê chuột qua các vùng, đóng.
## Ra gen_ai/ui/ban_do/chup/k_XXX.png. Thêm "-- thu" để chạy ngầm không lưu ảnh.
var dem := 0
var gio := 0.0
var buoc := 0
var thu := false
## [giây, việc]; "c x y" = rê chuột tới điểm màn hình
const LICH := [[1.5, "M"], [3.4, "c 690 120"], [4.8, "c 420 260"], [6.0, "c 950 260"], [7.2, "c 420 520"],
		[8.4, "c 980 520"], [9.6, "c 690 660"], [10.8, "c 690 400"], [12.0, "c 1230 50"], [12.8, "M"]]

func _initialize() -> void:
	thu = "thu" in OS.get_cmdline_user_args()
	change_scene_to_file("res://main.tscn")

func _ban_do() -> Control:
	for c in root.find_children("*", "Control", true, false):
		if c.has_method("bat_tat") and c.get("chon_cu") != null:
			return c
	return null

func _process(delta: float) -> bool:
	gio += delta
	if buoc < LICH.size() and gio >= LICH[buoc][0]:
		var v: String = LICH[buoc][1]
		if v == "M":
			for p in [true, false]:
				var e := InputEventKey.new()
				e.physical_keycode = KEY_M
				e.keycode = KEY_M
				e.pressed = p
				Input.parse_input_event(e)
		else:
			var s := v.split(" ")
			var m := InputEventMouseMotion.new()
			m.position = Vector2(float(s[1]), float(s[2]))
			m.global_position = m.position
			Input.parse_input_event(m)
		buoc += 1
		var b := _ban_do()
		if thu and b:
			print(v, " mo=", b.mo, " chon=", b.chon, " chuot=", b.chuot, " troi=", b.troi, " paused=", paused)
	if not thu and gio >= dem * 0.1 + 1.0:
		root.get_texture().get_image().save_png("res://gen_ai/ui/ban_do/chup/k_%03d.png" % dem)
		dem += 1
	return gio > 14.0
