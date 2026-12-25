extends SceneTree
## Chụp hộp thoại của từng người trong một bản đồ (soát chân dung, chữ tràn khung).
## Godot --path . --rendering-driver vulkan --script tools/_thu_thoai.gd -- <canh.tscn> <thu_muc_anh> <TenNut> ...
var a: PackedStringArray
var i := 2
var gio := 0.0
var bam := false


func _initialize() -> void:
	a = OS.get_cmdline_user_args()
	change_scene_to_file(a[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio > 1.6 and not bam and current_scene:
		var n: Node3D = current_scene.get_node(a[i])
		current_scene.get_node("NhanVat").global_position = n.global_position + Vector3(1.3, 0, 0.7)
		if gio > 2.4:
			bam = true
			for p in [true, false]:
				var e := InputEventKey.new()
				e.physical_keycode = KEY_E
				e.keycode = KEY_E
				e.pressed = p
				Input.parse_input_event(e)
	if gio > 6.4:
		root.get_texture().get_image().save_png("%s/thoai_%s.png" % [a[1], a[i]])
		i += 1
		gio = 0.0
		bam = false
		if i >= a.size():
			return true
		change_scene_to_file(a[0])
	return false
