extends SceneTree
## Người đi bộ có đứng đúng mặt nền ngay từ lúc vào cảnh không: nạp mỗi cảnh nhiều lần (điểm đầu ngẫu nhiên), so độ cao chân với MatCao.
## Godot --headless --path . --script tools/_thu_chan_nguoi.gd -- <canh.tscn> ...
const LAN := 6
var canh: PackedStringArray
var i := 0
var gio := 0.0
var lech := {}
var dem := 0


func _initialize() -> void:
	canh = OS.get_cmdline_user_args()
	change_scene_to_file(canh[0])


func _process(delta: float) -> bool:
	if current_scene == null:
		return false
	gio += delta
	if gio < 0.25:
		return false
	var mc: GDScript = load("res://canh/mat_cao.gd")
	for n in get_nodes_in_group("nguoi_cho"):
		var d: Variant = n.get("duong")
		if d == null or d.size() < 2:
			continue
		dem += 1
		var h: float = mc.cao_tai(n.position.x, n.position.z)
		if absf(n.position.y - h) > 0.12:
			lech[current_scene.name + "/" + n.name] = "chan %.2f, nen %.2f" % [n.position.y, h]
	gio = 0.0
	i += 1
	if i >= canh.size() * LAN:
		print("DA XEM %d luot nguoi; lech: %s" % [dem, lech])
		return true
	change_scene_to_file(canh[i / LAN])
	return false
