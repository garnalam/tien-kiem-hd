extends SceneTree
## Nướng sẵn bóng thuyền, cầu, kè, hải đăng soi xuống mặt biển thành một ảnh phủ đúng vùng nước (bien.gdshader đọc lại, làm rung theo sóng).
## Máy chụp trực giao nằm dưới nước ngước lên, đúng hướng tia nhìn của máy quay game sau khi dội mặt nước.
## Godot --path . --rendering-driver vulkan --script tools/_nuong_phan_chieu.gd -- <canh.tscn> <anh.png> goc_x,goc_z rong,dai [px mỗi đơn vị] [mực nước]
var gio := 0.0
var vp: SubViewport


func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 1.5:
		return false
	var a := OS.get_cmdline_user_args()
	if vp == null:
		var g := a[2].split(",")
		var c := a[3].split(",")
		var px := float(a[4]) if a.size() > 4 else 12.0
		var muc := float(a[5]) if a.size() > 5 else -1.5
		var rong := float(c[0])
		var dai := float(c[1])
		var an := ["Bien", "BaiCat", "MatCat", "NhanVat", "HaiAu", "ChumDen", "KhongKhi", "GioBien", "ToeNuoc", "DenTroi", "BotSui", "DoChay", "Xa", "VitBoi", "ChuonChuon", "ThuyenGiay", "QuatBay"]
		for n in current_scene.get_children():
			var t := String(n.name)
			var s: Script = n.get_script()
			if t in an or t.begins_with("Ca") or t.begins_with("Nen") or t.begins_with("May") or t.begins_with("Suong") or (s and s.resource_path.ends_with("nguoi_cho.gd")):
				if n is Node3D:
					(n as Node3D).visible = false
		for m in current_scene.find_children("*", "MeshInstance3D", true, false):      # mặt đất: lưới phẳng dùng nen_ke
			if (m as MeshInstance3D).mesh is PlaneMesh:
				(m as MeshInstance3D).visible = false
		vp = SubViewport.new()
		var nghieng := deg_to_rad(33.0)
		vp.size = Vector2i(roundi(rong * px), roundi(dai * sin(nghieng) * px))
		vp.transparent_bg = true
		vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
		root.add_child(vp)
		vp.world_3d = root.world_3d
		var cam := Camera3D.new()
		cam.projection = Camera3D.PROJECTION_ORTHOGONAL
		cam.keep_aspect = Camera3D.KEEP_HEIGHT
		cam.size = dai * sin(nghieng)
		cam.near = 0.1
		cam.far = 400.0
		var e := Environment.new()
		e.background_mode = Environment.BG_CLEAR_COLOR
		e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
		e.ambient_light_color = Color(0.80, 0.88, 1.0)
		e.ambient_light_energy = 0.75
		cam.environment = e
		vp.add_child(cam)
		var truoc := Vector3(0, sin(nghieng), -cos(nghieng))
		var tam := Vector3(float(g[0]) + rong * 0.5, muc, float(g[1]) + dai * 0.5)
		cam.look_at_from_position(tam - truoc * 120.0, tam, Vector3(0, cos(nghieng), sin(nghieng)))
		cam.make_current()
	if gio < 3.5:
		return false
	var im := vp.get_texture().get_image()
	im.flip_y()                                                                        # hàng trên cùng = phía bắc, khớp ban_do_nuoc
	im.resize(im.get_width(), roundi(float(im.get_width()) * float(a[3].split(",")[1]) / float(a[3].split(",")[0]) * 0.5), Image.INTERPOLATE_BILINEAR)
	im.save_png(a[1])
	print("NUONG ", im.get_size())
	return true
