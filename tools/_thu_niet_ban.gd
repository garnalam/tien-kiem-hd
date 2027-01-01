extends SceneTree
# Đao nữ: Niết Bàn (khoác áo, gục thì tái sinh, sóng lửa hất bầy, sát thương trả về đúng) và cờ lửa (tiếp sức, thiêu, chậm chân). Không cửa sổ. DUMP=<tệp>: ghi hình.
var t := 0
var nv: Node
var ds := []
var f: FileAccess
var st := 0.0
var p0 := Vector3.ZERO
var cau := 0
func bam(k: Key, giu := false) -> void:
	for b in ([true] if giu else [true, false]):
		var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
		Input.parse_input_event(e)
func tha(k: Key) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = false
	Input.parse_input_event(e)
func _initialize() -> void:
	if OS.get_environment("DUMP") != "": f = FileAccess.open(OS.get_environment("DUMP"), FileAccess.WRITE)
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _ve(sp: SpriteBase3D, ten: String) -> Dictionary:
	var m: ShaderMaterial = sp.material_override
	var g := sp.global_transform
	var fr: int; var hf := 1; var vf := 1; var tx: Texture2D; var rg := []
	if sp is AnimatedSprite3D:
		var a: Texture2D = sp.sprite_frames.get_frame_texture(sp.animation, sp.frame); tx = a.atlas if a is AtlasTexture else a
		if a is AtlasTexture: rg = [a.region.position.x, a.region.position.y, a.region.size.x, a.region.size.y]
	else: tx = sp.texture; hf = sp.hframes; vf = sp.vframes; fr = sp.frame
	if sp is Sprite3D and sp.region_enabled: rg = [sp.region_rect.position.x, sp.region_rect.position.y, sp.region_rect.size.x, sp.region_rect.size.y]
	var lay := func(k: String, mac): var v = m.get_shader_parameter(k) if m else null; return mac if v == null else v
	return {n = ten, a = tx.resource_path, hf = hf, vf = vf, f = fr, fl = sp.flip_h, o = [sp.offset.x, sp.offset.y], x = [g.basis.x.x, g.basis.x.y, g.basis.x.z], y = [g.basis.y.x, g.basis.y.y, g.basis.y.z], p = [g.origin.x, g.origin.y, g.origin.z], ps = sp.pixel_size, rg = rg,
		tan = lay.call("tan", 0.0), tr = m != null and m.shader.resource_path.ends_with("hinh_mo.gdshader"), lui = lay.call("lui", 1.0), san = lay.call("san", 0.06), nguoc = lay.call("nguoc", 0.0)}
func _c() -> Node:
	for x in nv.tran.get_children(): if x.get_script() and "chieu_dao_nu" in x.get_script().resource_path: return x
	return null
func _quai(L: Array) -> void:
	for q in ds: if is_instance_valid(q): q.queue_free()
	ds = []
	for k in L.size():
		var q: Node3D = preload("res://chien_dau/quai.gd").new()
		q.loai = ["coc", "ma", "khi"][k % 3]; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 50000.0; q.position = nv.position + L[k]; ds.append(q)
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	for q in ds: if is_instance_valid(q): q.nghi = 5.0
	if f and t > 12 and t % 2 == 0:
		var L := []
		for s in [nv.hinh, nv.hinh_danh]: if s.visible and (s != nv.hinh or nv.trang_thai == nv.THUONG): L.append(_ve(s, "nguoi"))
		var c := _c()
		if c:
			for k in c.hinh: if c.hinh[k].visible: L.append(_ve(c.hinh[k], k))
			for k in c.dinh: if c.dinh[k].visible: L.append(_ve(c.dinh[k], "dinh_" + k))
			for s in c.lop_j: if s.visible and not c.hinh.values().has(s): L.append(_ve(s, "j"))
		for q in ds: L.append(_ve(q.hinh, "quai"))
		f.store_line(JSON.stringify({i = 0, t = t, n = [nv.position.x, nv.position.z], L = L}))
	match t:
		2:
			nv._nap_hinh("hoa_dai_dao_nu"); p0 = nv.position; nv.collision_layer = 0; st = nv.sat_thuong
			nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200); nv.collision_mask = 0
			for b: Node in current_scene.find_children("*", "CollisionObject3D", true, false): if b != nv: b.collision_layer = 0
			for x: Node in get_nodes_in_group("quai"): x.queue_free()
		12: nv.huong = "trai"; nv.hinh.flip_h = false; bam(KEY_3)
		85: print("khoác áo: tt ", nv.trang_thai, " (0) sát thương x", nv.sat_thuong / st, " (1.2) hộ mệnh ", nv.ho_menh != null); _quai([Vector3(-1.8, 0, 0), Vector3(1.6, 0, 0.6), Vector3(0.3, 0, -1.7), Vector3(-3.2, 0, 0.8), Vector3(2.8, 0, -0.9)]); bam(KEY_A, true)
		125: tha(KEY_A); bam(KEY_S, true)
		160: tha(KEY_S); bam(KEY_W, true)
		195: tha(KEY_W); bam(KEY_A)
		200: bam(KEY_J)
		212: bam(KEY_J)
		230: bam(KEY_J)
		250: bam(KEY_J)
		275: nv.trang_thai = nv.THUONG; nv.hoi_kn["hoa_dai_dao_nu"][0] = 0.0; nv.noi_luc = 100.0; bam(KEY_1)
		280: print("áo + chiêu 1: tt ", nv.trang_thai, " (8) sát thương x", nv.sat_thuong / st)
		330: nv.bat_tu = 0.0; nv.nhay = 0.0; nv.chieu_nay.mien = false; print("đánh 500: ", nv.trung_don(5000.0, Vector3(3, 0, 0)), " tt ", nv.trang_thai, " (8) máu ", nv.mau, " sát thương x", nv.sat_thuong / st); _quai([Vector3(-1.8, 0, 0), Vector3(1.6, 0, 0.6), Vector3(0.3, 0, -1.7), Vector3(-3.2, 0, 0.8), Vector3(2.8, 0, -0.9)])
		360: print("đánh lúc hóa tro: ", nv.trung_don(5000.0, Vector3(3, 0, 0)), " (false) tt ", nv.trang_thai)
		520: print("tái sinh xong: tt ", nv.trang_thai, " (0) máu ", nv.mau, " (40) mất máu ", ds.map(func(q): return roundi(50000 - q.mau)), " cao ", ds.map(func(q): return q.cao), " xa ", ds.map(func(q): return snappedf((q.position - nv.position).length(), 0.1)), " hộ mệnh ", nv.ho_menh, " còn chiêu ", _c())
		530: nv.mau = nv.mau_toi_da; nv.noi_luc = 100.0; nv.hoi_kn["hoa_dai_dao_nu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; bam(KEY_3)
		620: nv.trang_thai = nv.THUONG
		1060: print("hết 8 giây: áo ", _c(), " sát thương x", nv.sat_thuong / st, " (1) hộ mệnh ", nv.ho_menh); nv.bat_tu = 0.0; nv.nhay = 0.0; nv.hoi_kn["hoa_dai_dao_nu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.noi_luc = 100.0; nv.huong = "trai"; nv.hinh.flip_h = false; _quai([Vector3(-2.2, 0, 0)]); bam(KEY_2)
		1225: print("cờ đứng: tt ", nv.trang_thai, " sát thương x", nv.sat_thuong / st, " (1.25) mất máu ", ds.map(func(q): return roundi(50000 - q.mau)), " cách cờ ", snappedf((ds[0].position - _c().cho_co).length(), 0.1)); ds[0].position = _c().cho_co + Vector3(-1.5, 0, 0.5); bam(KEY_J)
		1240: bam(KEY_J)
		1285: cau = roundi(5000 - ds[0].mau); print("địch trong vòng: mất máu ", cau, " chậm ", ds[0].get("cham"))
		1345: print("1 giây sau: mất thêm ", roundi(5000 - ds[0].mau) - cau)
		1560: print("cờ tàn: còn ", _c(), " sát thương x", nv.sat_thuong / st, " (1)"); bam(KEY_5)
		1600: nv.bat_tu = 0.0; nv.nhay = 0.0; nv.chieu_nay.mien = false; nv.hoi_kn["hoa_dai_dao_nu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.trung_don(5000.0, Vector3(3, 0, 0)); print("không áo mà gục: tt ", nv.trang_thai, " (5) bóng đen ", nv.vl_danh.get_shader_parameter("nguoc"), ds[0].vl.get_shader_parameter("nguoc"))
		1612: print("quái hết đen: ", ds[0].vl.get_shader_parameter("nguoc")); return true
	return false
