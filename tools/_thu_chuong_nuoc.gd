extends SceneTree
## Chụp liên tiếp cảnh đệ tử phái Trượng bắn chưởng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_chuong_nuoc.gd -- <cảnh> <x,y,z chỗ nhân vật> <tiền tố ảnh> [số ảnh]
var a: PackedStringArray
var gio := 0.0
var i := 0
var ke := 0.0


func _initialize() -> void:
	a = OS.get_cmdline_user_args()
	change_scene_to_file(a[0])


func _process(d: float) -> bool:
	gio += d
	if gio < 3.0 or current_scene == null:
		return false
	var nv: Node3D = current_scene.get_node("NhanVat")
	if i == 0 and ke == 0.0:
		var p := a[1].split_floats(",")
		nv.position = Vector3(p[0], p[1], p[2])
	ke += d
	if ke < (2.5 if i == 0 else 0.09):
		return false
	ke = 0.001
	root.get_texture().get_image().save_png("%s_%02d.png" % [a[2], i])
	i += 1
	return i >= (int(a[3]) if a.size() > 3 else 16)
