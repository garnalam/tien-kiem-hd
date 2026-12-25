extends SceneTree
## Đo thời gian vẽ một khung của một bản đồ, tắt thử từng thứ rồi bật lại, xen kẽ với mốc gốc để trừ phần máy nóng dần.
## Godot --path . --rendering-driver vulkan --disable-vsync --script tools/_do_toc_do.gd -- <canh.tscn> [x,z]
const KHUNG_BO := 12
const KHUNG_DO := 50
var viec: Array[String] = ["goc", "phi_kiem", "goc", "bong_mat_troi", "goc", "ssao", "goc", "glow", "goc", "xoa_phong", "goc", "den", "goc", "bong_den", "goc", "hat", "goc", "nguoi", "goc"]
var i := 0
var khung := 0
var gpu := 0.0
var cpu := 0.0
var bat_dau := 0
var gio := 0.0
var hoan: Array[Callable] = []
var sua_soan := false
var anh_ra := ""


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 2:                       # tham số 3: danh sách việc, cách nhau dấu phẩy, tự chen mốc gốc
		viec = ["goc"]
		for v in a[2].split(","): viec.append_array([v, "goc"])
	if a.size() > 3: anh_ra = a[3]
	change_scene_to_file(a[0])


func _dat(o: Object, ten: String, gt: Variant) -> void:
	var cu: Variant = o.get(ten)
	o.set(ten, gt)
	hoan.append(func() -> void: o.set(ten, cu))


func _bong(c: Node) -> void:
	for n in c.find_children("*", "DirectionalLight3D", true, false):
		_dat(n, "directional_shadow_mode", DirectionalLight3D.SHADOW_ORTHOGONAL)
		_dat(n, "directional_shadow_max_distance", 75.0)


func _phong_nhe() -> void:
	RenderingServer.camera_attributes_set_dof_blur_bokeh_shape(RenderingServer.DOF_BOKEH_BOX)
	RenderingServer.camera_attributes_set_dof_blur_quality(RenderingServer.DOF_BLUR_QUALITY_LOW, false)
	hoan.append(func() -> void:
		RenderingServer.camera_attributes_set_dof_blur_bokeh_shape(RenderingServer.DOF_BOKEH_HEXAGON)
		RenderingServer.camera_attributes_set_dof_blur_quality(RenderingServer.DOF_BLUR_QUALITY_MEDIUM, false))


func _glow_nhe() -> void:
	RenderingServer.environment_glow_set_use_bicubic_upscale(false)
	hoan.append(func() -> void: RenderingServer.environment_glow_set_use_bicubic_upscale(true))


func _ssao_nhe() -> void:
	RenderingServer.environment_set_ssao_quality(RenderingServer.ENV_SSAO_QUALITY_VERY_LOW, true, 0.5, 2, 50, 300)
	hoan.append(func() -> void: RenderingServer.environment_set_ssao_quality(RenderingServer.ENV_SSAO_QUALITY_MEDIUM, true, 0.5, 2, 50, 300))


func _tat(v: String) -> void:
	var c := current_scene
	var mt: WorldEnvironment = c.find_children("*", "WorldEnvironment", true, false)[0]
	if v.begins_with("an:"):              # ẩn các nút theo mẫu tên, nhiều mẫu cách nhau dấu +
		for mau in v.substr(3).split("+"):
			for n in c.find_children(mau, "Node3D", true, false): _dat(n, "visible", false)
		return
	match v:
		"phi_kiem":
			for n in c.find_children("PhiKiem*", "Node3D", true, false):
				_dat(n, "visible", false)
				_dat(n, "process_mode", Node.PROCESS_MODE_DISABLED)
		"bong_mat_troi":
			for n in c.find_children("*", "DirectionalLight3D", true, false): _dat(n, "shadow_enabled", false)
		"ssao": _dat(mt.environment, "ssao_enabled", false)
		"glow": _dat(mt.environment, "glow_enabled", false)
		"xoa_phong":
			for a in [root.get_camera_3d().attributes, mt.camera_attributes]:
				if a:
					_dat(a, "dof_blur_far_enabled", false)
					_dat(a, "dof_blur_near_enabled", false)
		# cách làm nhẹ mà giữ hình
		"bong_1_lop": _bong(c)
		"phong_nhe": _phong_nhe()
		"glow_nhe": _glow_nhe()
		"ssao_nhe": _ssao_nhe()
		"cu":                           # võ đường: như trước khi làm nhẹ
			for n in c.find_children("*", "DirectionalLight3D", true, false):
				_dat(n, "directional_shadow_mode", DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS)
				_dat(n, "directional_shadow_max_distance", 100.0)
			var nhe := c.get_node("DoHoaNhe")
			nhe._exit_tree()
			hoan.append(nhe._enter_tree)
		"tat_hau_ky":                   # mức trần nếu bỏ hẳn xóa phông, quầng sáng, bóng khe
			_tat("xoa_phong")
			_tat("glow")
			_tat("ssao")
		"ve_75":                        # vẽ cảnh 3D ở 75% rồi phóng lên
			_dat(root, "scaling_3d_scale", 0.75)
		"gop":
			_bong(c)
			_phong_nhe()
			_glow_nhe()
			_ssao_nhe()
		"den":
			for n in c.find_children("*", "OmniLight3D", true, false): _dat(n, "visible", false)
		"bong_den":
			for n in c.find_children("*", "OmniLight3D", true, false): _dat(n, "shadow_enabled", false)
		"hat":
			for n in c.find_children("*", "GPUParticles3D", true, false): _dat(n, "visible", false)
		"nuoc":                         # hồ: mặt đất không có nước động
			for n in c.find_children("*", "MeshInstance3D", true, false):
				var m: Material = n.get_active_material(0) if n.mesh and n.mesh.get_surface_count() > 0 else null
				if m is ShaderMaterial and m.shader and m.shader.resource_path.ends_with("nen_nuoc.gdshader"): _dat(m, "shader", load("res://canh/khong_khi/nen.gdshader"))
		"tia":
			for n in c.find_children("TiaNang*", "MeshInstance3D", true, false): _dat(n, "visible", false)
		"koi":
			for n in c.find_children("HoSong*", "Node3D", true, false):
				_dat(n, "visible", false)
				_dat(n, "process_mode", Node.PROCESS_MODE_DISABLED)
		"nguoi":
			for n in get_nodes_in_group("nguoi_cho"):
				_dat(n, "visible", false)
				_dat(n, "process_mode", Node.PROCESS_MODE_DISABLED)


func _process(delta: float) -> bool:
	gio += delta
	if current_scene == null or gio < 3.0:
		return false
	var rid := root.get_viewport_rid()
	if not sua_soan:
		sua_soan = true
		RenderingServer.viewport_set_measure_render_time(rid, true)
		var a := OS.get_cmdline_user_args()
		if a.size() > 1:
			var p := a[1].split(",")
			current_scene.get_node("NhanVat").position = Vector3(float(p[0]), 0, float(p[1]))
		print("DO %s  may ve: %s  cua so %s" % [current_scene.name, RenderingServer.get_video_adapter_name(), root.size])
		_tat(viec[0])
	khung += 1
	if khung == KHUNG_BO:
		bat_dau = Time.get_ticks_usec()
		gpu = 0.0
		cpu = 0.0
	elif khung > KHUNG_BO:
		gpu += RenderingServer.viewport_get_measured_render_time_gpu(rid)
		cpu += RenderingServer.viewport_get_measured_render_time_cpu(rid)
	if khung < KHUNG_BO + KHUNG_DO:
		return false
	print("DO %-14s khung %.1f ms  gpu %.1f  cpu ve %.1f  xu ly %.1f  lenh ve %d" % [viec[i], (Time.get_ticks_usec() - bat_dau) / 1000.0 / KHUNG_DO, gpu / KHUNG_DO, cpu / KHUNG_DO, Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0, Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)])
	if anh_ra != "":
		root.get_texture().get_image().save_png("%s/%02d_%s.png" % [anh_ra, i, viec[i]])
	for h in hoan: h.call()
	hoan.clear()
	i += 1
	khung = 0
	if i >= viec.size():
		return true
	_tat(viec[i])
	return false
