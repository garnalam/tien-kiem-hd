extends SceneTree
## Chụp liên tiếp một chỗ để soi hoạt ảnh. --script tools/_chup_nhip.gd -- <canh.tscn> <thu_muc> x,z so_anh giay_moi_anh
var gio := 0.0
var i := 0


func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])


func _process(delta: float) -> bool:
	gio += delta
	var a := OS.get_cmdline_user_args()
	if current_scene and gio < 2.0:
		var p := a[2].split(",")
		var nv: Node3D = current_scene.get_node_or_null("NhanVat")
		if nv:
			nv.position = Vector3(float(p[0]), nv.position.y, float(p[1]))
	if gio > 5.0 + i * float(a[4]):
		root.get_texture().get_image().save_png("%s/nhip_%02d.png" % [a[1], i])
		i += 1
	return i >= int(a[3])
