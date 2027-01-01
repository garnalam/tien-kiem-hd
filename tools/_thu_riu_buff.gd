extends "res://tools/_thu_chieu.gd"
# Rìu nam, chiêu 2 Thiên Địa Quy Nhất: lúc còn hiệu lực đứng, chạy, J JJ JJJ, bị đánh dồn (né), chí mạng; rồi hết giờ, gục, đổi nhân vật. Không cửa sổ. DUMP=<tệp>: xem bằng tools/dung_chieu.py (lượt 0)
var ne := 0
var don_ := 0
var chi := 0      # số vệt chí mạng
var nhat := 0
var t0 := -1
var tg := {}
func _ve2(sp, ten: String) -> Dictionary:
	var d := {}
	if sp is AnimatedSprite3D:
		var a: AtlasTexture = sp.sprite_frames.get_frame_texture(sp.animation, sp.frame); var s := Sprite3D.new(); s.texture = a.atlas; s.region_enabled = true; s.region_rect = a.region; s.flip_h = sp.flip_h; s.pixel_size = sp.pixel_size; s.offset = sp.offset; s.material_override = sp.material_override; root.add_child(s); s.global_transform = sp.global_transform
		d = _ve(s, ten); s.queue_free()
	else: d = _ve(sp, ten)
	d.a = sp.material_override.get_shader_parameter("anh").resource_path
	return d
func _sot() -> int: return nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size()
func _tt(ten: String) -> void: print(ten, ": bạc ", nv.bac, " tốc ", nv.he_toc, " đánh ", nv.he_danh, " buff ", is_instance_valid(nv.buff), " tấm ", nv.vl_danh.get_shader_parameter("anh").resource_path.get_file(), " / ", nv.hinh.material_override.get_shader_parameter("anh").resource_path.get_file(), " hào quang ", nv.get_children().filter(func(x): return x is Sprite3D and x.texture and "hao" in x.texture.resource_path).size(), " sót ", _sot(), " nhân vật ", nv.bo_hinh)
func _quai_moi(cho: Vector3) -> void:
	var q: Node3D = preload("res://chien_dau/quai.gd").new(); q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 50000.0; ds.append(q); q.position = nv.position + cho
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5:
		seed(7); nv._nap_hinh("tho_riu"); nv.collision_mask = 0; nv.collision_layer = 0; nv.huong = "trai"; nv.hinh.flip_h = false; nv.noi_luc = 100.0
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8: _quai_moi(Vector3(-2.4, 0, 0)); _quai_moi(Vector3(-3.4, 0, 0.6))
	for q in ds:
		if is_instance_valid(q): q.nghi = 5.0; q.van = Vector3.ZERO
	# đo một vòng J JJ JJJ lúc thường và lúc có buff
	if t in [12, 272]: nhat = 0; t0 = t
	if is_instance_valid(nv.buff) and nv.buff.no_ds.size() > chi: print("  chí mạng lúc ", t, " đòn ", nv.don + 1)
	chi = nv.buff.no_ds.size() if is_instance_valid(nv.buff) else 0
	if t0 > 0 and t - t0 < 110:
		if nv.trang_thai == nv.THUONG or nv.trang_thai == nv.CHEM: bam(KEY_J)
		if nv.trang_thai == nv.CHEM and nv.don == 2 and nv.da_trung == false and not tg.has(t0) and nv.khung >= 5: tg[t0] = t - t0
	if t == 200: nv._doi(nv.THUONG); nv.hoi_kn["tho_riu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.noi_luc = 100.0; bam(KEY_2)
	if t == 265: _tt("đang buff")
	if t == 210: _tt("vừa ra")
	if t == 380: print("từ J tới lúc bổ JJJ: thường ", tg.get(12), " khung, có buff ", tg.get(272), " khung"); t0 = -1
	if t == 440: phim(KEY_RIGHT, true); phim(KEY_D, true)
	if t == 470: print("chạy nhanh ", snappedf(nv.van.length(), 0.1), " (gốc ", nv.toc_do_chay, " / ", nv.toc_do_di, ")")
	if t == 480: phim(KEY_RIGHT, false); phim(KEY_D, false)
	if t > 500 and t < 760 and t % 20 == 0 and is_instance_valid(nv.buff):
		var m: float = nv.mau; nv.bat_tu = 0.0; nv.mau = nv.mau_toi_da; don_ += 1
		if not nv.trung_don(50.0, Vector3(2, 0, 0), ds[0]): ne += 1
	if f and t >= 200 and t < 520:
		var L := []
		if nv.hinh_danh.visible: L.append(_ve2(nv.hinh_danh, "nguoi"))
		elif nv.hinh.visible: L.append(_ve2(nv.hinh, "nguoi"))
		if nv.vet.visible: L.append(_ve2(nv.vet, "vet"))
		for x in nv.get_children(): if x is Sprite3D and x.visible and x.texture and "hao" in x.texture.resource_path: L.append(_ve2(x, "hao"))
		for x: Node in nv.tran.get_children():
			if x.get_script() and "chieu_" in x.get_script().resource_path: for k in x.hinh: if x.hinh[k].visible: L.append(_ve(x.hinh[k], k))
			elif x is Sprite3D and x.material_override is ShaderMaterial and x.texture and x.texture.resource_path != "": L.append(_ve2(x, "khac"))
		for q in ds: L.append(_ve(q.hinh, "quai"))
		f.store_line(JSON.stringify({i = 0, t = t, n = [nv.position.x, nv.position.z], L = L}))
	if t == 860:
		_tt("hết giờ"); print("đòn tới ", don_, " né ", ne)
		nv.mau = nv.mau_toi_da; nv.noi_luc = 100.0; nv.hoi_kn["tho_riu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.trang_thai = nv.THUONG; bam(KEY_2)
	if t == 930: _tt("buff lần 2"); bam(KEY_F2)
	if t == 936: _tt("đổi nhân vật"); nv._nap_hinh("tho_riu"); nv.noi_luc = 100.0; nv.hoi_kn["tho_riu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.trang_thai = nv.THUONG
	if t == 940: bam(KEY_2)
	if t == 1000: _tt("buff lần 3"); bam(KEY_1)
	if t == 1010: _tt("ra chiêu 1 lúc có buff")
	if t == 1230: nv.noi_luc = 100.0; bam(KEY_5)
	if t == 1250: nv.buff = null; nv.bat_tu = 0.0; nv.trung_don(9000.0, Vector3(2, 0, 0)); print("gục giữa chiêu: ", nv.trang_thai)
	if t == 1260: _tt("đã gục")
	if t == 1500: _tt("sống lại"); return true
	return false
