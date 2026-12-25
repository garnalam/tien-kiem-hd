extends SceneTree
## Chụp toàn cảnh một bản đồ, ẩn giao diện, để so với ảnh chốt.
## Godot --path . --rendering-driver vulkan --script tools/_chup_toan_canh.gd -- <canh.tscn> <anh.png> x,y,z goc_cui fov
var gio := 0.0
var may: Camera3D


func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 2.5:
		return false
	var a := OS.get_cmdline_user_args()
	if may == null:
		var p := a[2].split(",")
		may = Camera3D.new()
		root.add_child(may)
		may.position = Vector3(float(p[0]), float(p[1]), float(p[2]))
		may.rotation_degrees.x = float(a[3])
		may.fov = float(a[4])
		may.far = 300.0
		for n in root.find_children("*", "CanvasLayer", true, false):
			n.visible = false
	may.make_current()
	if gio < 4.5:
		return false
	root.get_texture().get_image().save_png(a[1])
	return true
