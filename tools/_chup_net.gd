extends SceneTree
## Chụp toàn cảnh cỡ 3840x2160, tắt lớp làm mờ xa gần và sương để ảnh rõ nét (chỉ trong ảnh, không đổi map).
## Godot --path . --rendering-driver vulkan --script tools/_chup_net.gd -- <canh.tscn> <anh.png> x,y,z goc_cui fov [suong 0..1]
var gio := 0.0
var khung: SubViewport


func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 2.5:
		return false
	var a := OS.get_cmdline_user_args()
	if khung == null:
		khung = SubViewport.new()
		khung.size = Vector2i(3840, 2160)
		khung.world_3d = root.world_3d
		khung.msaa_3d = Viewport.MSAA_4X
		khung.positional_shadow_atlas_size = 4096
		khung.render_target_update_mode = SubViewport.UPDATE_ALWAYS
		root.add_child(khung)
		var may := Camera3D.new()
		khung.add_child(may)
		var p := a[2].split(",")
		may.position = Vector3(float(p[0]), float(p[1]), float(p[2]))
		may.rotation_degrees.x = float(a[3])
		may.fov = float(a[4])
		may.far = 300.0
		may.attributes = CameraAttributesPractical.new()
		var we := root.find_children("*", "WorldEnvironment", true, false)
		if we:
			var e: Environment = we[0].environment.duplicate()
			e.fog_density *= float(a[5]) if a.size() > 5 else 0.0
			may.environment = e
		may.make_current()
	if gio < 6.0:
		return false
	khung.get_texture().get_image().save_png(a[1])
	return true
