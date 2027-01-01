extends SceneTree
# Quạt nữ chiêu 2 Vũ Y Nước: mặc áo xong đi lại, J, J, J, lướt né, đổi hướng, trúng đòn, bấm 2 cởi sớm, bấm chiêu 1 khi đang mặc. Không cửa sổ. DUMP=<tệp>: ghi lớp hình (tools/dung_chieu.py, lượt 0)
var t := 0
var nv: Node
var ds := []
var p0 := Vector3.ZERO
var f: FileAccess
var mh := ""
var G = load("res://tools/_thu_chieu.gd")
var ve
func phim(k: Key, b: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
	Input.parse_input_event(e)
func bam(k: Key) -> void: phim(k, true); phim(k, false)
func _initialize() -> void:
	if OS.get_environment("DUMP") != "": f = FileAccess.open(OS.get_environment("DUMP"), FileAccess.WRITE)
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _ve(sp: Sprite3D, ten: String) -> Dictionary:
	var m: ShaderMaterial = sp.material_override
	var g := sp.global_transform
	var lay := func(k: String, mac): var v = m.get_shader_parameter(k); return mac if v == null else v
	return {n = ten, a = sp.texture.resource_path, hf = sp.hframes, vf = sp.vframes, f = sp.frame, fl = sp.flip_h, o = [sp.offset.x, sp.offset.y],
		x = [g.basis.x.x, g.basis.x.y, g.basis.x.z], y = [g.basis.y.x, g.basis.y.y, g.basis.y.z], p = [g.origin.x, g.origin.y, g.origin.z], ps = sp.pixel_size, rg = [sp.region_rect.position.x, sp.region_rect.position.y, sp.region_rect.size.x, sp.region_rect.size.y] if sp.region_enabled else [], tan = lay.call("tan", 0.0), bong = lay.call("bong", 0.0), rang = [0, 0], lui = lay.call("lui", 1.0), san = lay.call("san", 0.06), nuoc = -1.0, tr = m.shader.resource_path.ends_with("hinh_mo.gdshader"), cat = [0, 0, 0, 0]}
func bao(s: String) -> void: print(t, " ", s, ": tt ", nv.trang_thai, " khung ", nv.chieu_nay.khung if is_instance_valid(nv.chieu_nay) else -1, " pha ", nv.chieu_nay.pha if is_instance_valid(nv.chieu_nay) and "pha" in nv.chieu_nay else -1, " hướng ", nv.huong, " chỗ ", (nv.position - p0).snapped(Vector3.ONE * 0.1), " máu ", nv.mau, " mất máu ", ds.map(func(q): return roundi(50000 - q.mau)))
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5:
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
		p0 = nv.position; nv._nap_hinh("thuy_quat"); nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200); nv.collision_mask = 0; nv.collision_layer = 0
		nv.huong = "trai"; nv.hinh.flip_h = true; nv.noi_luc = 100.0
		for k in 4:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = ["coc", "ma", "khi", "ma"][k]; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
			q.position = nv.position + [Vector3(5, 0, 0), Vector3(6.5, 0, 0.5), Vector3(7.5, 0, -0.5), Vector3(0, 0, -6)][k]
	if t > 5:
		for k in ds.size(): ds[k].nghi = 5.0
	match t:
		12: bam(KEY_2)
		60: bao("đang dệt áo")
		125: bao("mặc xong")
		130: phim(KEY_D, true)
		155: bao("đang lướt sang phải")
		156: phim(KEY_D, false)
		170: bao("lơ lửng"); phim(KEY_J, true)
		280: phim(KEY_J, false); bao("giữ J")
		330: bao("thả J"); bam(KEY_L)
		335: bao("lướt né")
		360: nv.bat_tu = 0.0; nv.trung_don(100.0, Vector3(3, 0, 0)); bao("trúng đòn (không bị ngắt)")
		370: phim(KEY_W, true)
		372: bam(KEY_J)
		376: phim(KEY_W, false); bao("chưởng lên bắc")
		420: bao("sau chưởng bắc"); bam(KEY_2)
		424: bao("bấm 2: cởi áo")
		480: bao("xong"); print("  hồi ", nv.hoi_kn["thuy_quat"][1]); nv.hoi_kn["thuy_quat"][1] = 0.0; nv.noi_luc = 100.0; bam(KEY_2)
		620: bao("mặc lại"); nv.hoi_kn["thuy_quat"][0] = 0.0; bam(KEY_1)
		625: bao("bấm 1: ra chiêu 1"); print("  tấm ", nv.ten_dang)
		860: bao("hết"); nv.hoi_kn["thuy_quat"][1] = 0.0; nv.noi_luc = 100.0; bam(KEY_2)
		1560: bao("để hết giờ")
		1640: bao("áo tự tan"); print("  sót ", nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size())
	if f and t > 12 and t < 480:
		var L := []
		if nv.hinh_danh.visible: L.append(_ve(nv.hinh_danh, "nguoi"))
		elif nv.hinh.visible: pass
		for x: Node in nv.tran.get_children():
			if x.get_script() and "chieu_" in x.get_script().resource_path:
				for k in x.hinh: if x.hinh[k].visible: L.append(_ve(x.hinh[k], k))
			elif x is Sprite3D: L.append(_ve(x, "khac"))
		for q in ds: L.append(_ve(q.hinh, "quai"))
		f.store_line(JSON.stringify({i = 0, t = t - 12, n = [nv.position.x, nv.position.z], L = L}))
	return t > 1650
