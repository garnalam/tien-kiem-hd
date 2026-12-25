extends SceneTree
## Chụp bản đồ thế giới (phím M) lúc trỏ từng vùng, soát bảng chú thích.
## Godot --path . --rendering-driver vulkan --script tools/_thu_ban_do_the_gioi.gd -- <thu_muc>
var gio := 0.0
var k := 0
var m: Control


func _initialize() -> void:
	change_scene_to_file("res://canh/hac_vuc/pho_ma/pho_ma.tscn")


func _process(delta: float) -> bool:
	gio += delta
	if k == 0:
		if gio < 1.2: return false
		for x in root.find_children("*", "Control", true, false):
			if x.has_method("_vung_tai"): m = x
		m.mo_ra(); k = 1; gio = -0.8
	elif gio > 0.5:
		root.get_texture().get_image().save_png("%s/the_gioi_%d.png" % [OS.get_cmdline_user_args()[0], k])
		k += 1; gio = 0.0
		if k > 7: return true
	if k > 0:
		m.da_re = true
		m.chuot = m._man(m.TAM[k])
	return false
