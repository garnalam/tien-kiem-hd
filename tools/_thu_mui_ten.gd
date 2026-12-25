extends SceneTree
## Chụp mũi tên chỉ lối: vào từng map, đứng cách mỗi cổng vài bước rồi chụp; in hướng và tên.
## Godot --path . --rendering-driver vulkan --script tools/_thu_mui_ten.gd -- <thu_muc> <canh.tscn> ...
var a: PackedStringArray
var i := 0
var j := -1
var gio := 0.0
var cong: Array = []


func _initialize() -> void:
	a = OS.get_cmdline_user_args()
	change_scene_to_file(a[1])


func _process(delta: float) -> bool:
	gio += delta
	if j < 0:
		if current_scene and current_scene.has_node("Cong"):
			for c in current_scene.get_node("Cong").get_children():
				c.nghi = 999.0
		if gio < 1.2 or current_scene == null:
			return false
		cong = current_scene.get_node("Cong").get_children().filter(func(c): return c.mui != null)
		for c in current_scene.get_node("Cong").get_children():
			c.nghi = 999.0          # khóa cổng lúc thử, khỏi lỡ chuyển map
		for c in cong:
			print("MUI ", current_scene.name, " ", c.name, " ", c.huong_ra(), " y=", snappedf(c.cho_mui.y, 0.01), " | ", c.chu.text)
		j = 0
		_dung()
	elif gio > 0.5:
		root.get_texture().get_image().save_png("%s/%s_%s.png" % [a[0], current_scene.name, cong[j].name])
		j += 1
		if j < cong.size():
			_dung()
		else:
			i += 1
			if i + 1 >= a.size():
				return true
			j = -1
			gio = 0.0
			change_scene_to_file(a[i + 1])
	return false


func _dung() -> void:
	gio = 0.0
	var c: Node3D = cong[j]
	var nv: Node3D = current_scene.get_node("NhanVat")
	nv.global_position = c.global_position - c.ra * 5.0
	var cam: Camera3D = current_scene.get_node("MayQuay")
	cam.global_position = nv.global_position + cam.lech
