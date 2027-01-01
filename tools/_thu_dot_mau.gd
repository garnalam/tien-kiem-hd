extends SceneTree
# Hỏa đao nam chiêu 3 Đốt Máu: bốc cháy xong đi lại, J, J, J, lướt né, đổi hướng, trúng đòn, bấm 3 tắt sớm, bấm chiêu 1 khi đang cháy. Không cửa sổ. DUMP=<tệp>: ghi lớp hình (tools/dung_chieu.py, lượt 0)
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
		p0 = nv.position; nv._nap_hinh("hoa_dai_dao"); nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200); nv.collision_mask = 0; nv.collision_layer = 0
		nv.huong = "trai"; nv.hinh.flip_h = true; nv.noi_luc = 100.0
		for k in 4:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = ["coc", "ma", "khi", "ma"][k]; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
			q.position = nv.position + [Vector3(6, 0, 0), Vector3(7.2, 0, 0.6), Vector3(7.8, 0, -0.5), Vector3(8, 0, -4)][k]
	if t > 5:
		for k in ds.size(): ds[k].nghi = 5.0
	match t:
		12: bam(KEY_3)
		60: bao("đang quỳ")
		125: bao("bốc cháy xong")
		130: phim(KEY_D, true)
		155: bao("đang chạy sang phải")
		164: phim(KEY_D, false)
		176: bao("đứng"); phim(KEY_J, true)
		300: phim(KEY_J, false); bao("giữ J: ba nhát rồi vòng lại")
		350: bao("thả J"); bam(KEY_L)
		355: bao("lướt né")
		380: nv.bat_tu = 0.0; nv.trung_don(100.0, Vector3(3, 0, 0)); bao("trúng đòn (không bị ngắt)")
		390: phim(KEY_W, true)
		400: bao("chạy lên bắc"); bam(KEY_J)
		404: phim(KEY_W, false); bao("chém lên bắc")
		450: phim(KEY_S, true); bam(KEY_J)
		454: phim(KEY_S, false); bao("chém xuống nam")
		500: bao("sau chém"); bam(KEY_3)
		504: bao("bấm 3: tắt lửa")
		560: bao("xong"); print("  hồi ", nv.hoi_kn["hoa_dai_dao"][2]); nv.hoi_kn["hoa_dai_dao"][2] = 0.0; nv.noi_luc = 100.0; bam(KEY_3)
		700: bao("cháy lại"); nv.hoi_kn["hoa_dai_dao"][0] = 0.0; bam(KEY_1)
		705: bao("bấm 1: ra chiêu 1"); print("  tấm ", nv.ten_dang, " sát thương ", nv.chieu_nay.sat)
		1020: bao("hết"); nv.hoi_kn["hoa_dai_dao"][2] = 0.0; nv.noi_luc = 100.0; bam(KEY_3)
		1760: bao("để hết giờ")
		1860: bao("lửa tự tắt"); print("  sót ", nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size())
	if f and t > 12 and t < 540:
		var L := []
		if nv.hinh_danh.visible: L.append(_ve(nv.hinh_danh, "nguoi"))
		elif nv.hinh.visible: pass
		for x: Node in nv.tran.get_children():
			if x.get_script() and "chieu_" in x.get_script().resource_path:
				for k in x.hinh: if x.hinh[k].visible: L.append(_ve(x.hinh[k], k))
			elif x is Sprite3D: L.append(_ve(x, "khac"))
		for q in ds: L.append(_ve(q.hinh, "quai"))
		f.store_line(JSON.stringify({i = 0, t = t - 12, n = [nv.position.x, nv.position.z], L = L}))
	return t > 1870
