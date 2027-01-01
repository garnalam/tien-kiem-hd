extends "res://tools/_thu_chieu.gd"
# Rìu nữ, chiêu 2 Kim Ngưu Giáp: chịu nửa đòn, không lùi, không ngắt; J JJ JJJ K lúc mặc giáp, hồi máu; ra chiêu khác, lướt, cưỡi ngựa; hết giờ giữa lúc bấm J liên tục; gục; đổi nhân vật. Không cửa sổ. CA=0..4
var ca := int(OS.get_environment("CA"))
var mau_q := 0.0
var tt_ := {}
var hoi := 0
func _sot() -> int: return nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size()
func _tt(ten: String) -> void: print("ca ", ca, " t", t, " ", ten, ": tt ", nv.trang_thai, " buff ", is_instance_valid(nv.buff), " bộ ", nv.ten_combo, " tấm ", nv.vl_danh.get_shader_parameter("anh").resource_path.get_file(), " đi ", nv.hinh.material_override.get_shader_parameter("anh").resource_path.get_file(), " máu ", snappedf(nv.mau, 0.1), " sót ", _sot(), " ánh ", nv.vl_danh.get_shader_parameter("bong"))
func _quai_moi(cho: Vector3) -> void:
	var q: Node3D = preload("res://chien_dau/quai.gd").new(); q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 50000.0; ds.append(q); q.position = nv.position + cho
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5:
		nv._nap_hinh("tho_riu_nu"); nv.collision_mask = 0; nv.collision_layer = 0; nv.huong = "trai"; nv.hinh.flip_h = false; nv.noi_luc = 100.0
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8: _quai_moi(Vector3(-2.4, 0, 0)); _quai_moi(Vector3(-3.0, 0, 0.6))
	for q in ds: if is_instance_valid(q): q.nghi = 5.0; q.van = Vector3.ZERO; if q.position.distance_to(nv.position) > 3.0: q.position = nv.position + Vector3(-2.0, 0, 0)
	if t == 12: bam(KEY_2)
	if t == 45: _tt("vừa mặc giáp")
	if t < 110: return false
	if t == 110: _tt("xong chiêu"); mau_q = ds[0].mau; nv.mau = 500.0
	match ca:
		0:      # đánh thường, bị đánh, hết giờ lúc bấm J liên tục
			if t % 3 == 0 and (t < 400 or t > 560): bam(KEY_J)
			if nv.trang_thai == nv.CHEM: tt_["%s don %d" % [nv.ten_combo, nv.don]] = tt_.get("%s don %d" % [nv.ten_combo, nv.don], 0) + 1
			if t == 400: print("  sau J liên tục: quái mất ", roundi(mau_q - ds[0].mau), " máu cô ", snappedf(nv.mau, 0.1), " khung mỗi đòn ", tt_)
			if t == 470:
				nv.bat_tu = 0.0; nv.mau = nv.mau_toi_da; var p: Vector3 = nv.position; var tt: int = nv.trang_thai; nv.trung_don(200.0, Vector3(9, 0, 0), ds[0]); print("  trúng 20: máu ", nv.mau, " (90) tt ", tt, " -> ", nv.trang_thai, " đẩy ", nv.day)
			if t == 760: _tt("quá giờ"); return true
		1:      # K, lướt, ra chiêu 1 rồi 5 lúc có giáp
			if t == 115: phim(KEY_K, true)
			if t == 150: phim(KEY_K, false); _tt("K")
			if t == 250: _tt("sau K"); bam(KEY_L)
			if t == 253: _tt("lướt")
			if t == 300: mau_q = ds[0].mau; nv.mau = 500.0; nv.noi_luc = 100.0; bam(KEY_1)
			if t == 340: _tt("chiêu 1 lúc có giáp")
			if t == 460: _tt("sau chiêu 1"); print("  quái mất ", roundi(mau_q - ds[0].mau)); nv.noi_luc = 100.0; bam(KEY_5)
			if t == 640: _tt("hết giờ giữa chiêu 5")
			if t == 900: _tt("cuối"); return true
		2:      # gục lúc có giáp
			if t == 120: nv.bat_tu = 0.0; nv.trung_don(5000.0, Vector3(3, 0, 0), ds[0]); _tt("gục")
			if t == 125: _tt("gục 5 nhịp")
			if t == 330: _tt("sống lại"); bam(KEY_J)
			if t == 340: _tt("J"); return true
		3:      # đổi nhân vật, cưỡi ngựa
			if t == 120: nv.len_ngua()
			if t == 150: _tt("cưỡi"); nv.xuong_ngua()
			if t == 180: _tt("xuống ngựa"); nv._nap_hinh("tho_riu")
			if t == 185: _tt("sang rìu nam"); bam(KEY_J)
			if t == 260: _tt("rìu nam đánh"); nv.hoi_kn["tho_riu"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.noi_luc = 100.0; bam(KEY_2)
			if t == 340: _tt("rìu nam buff"); nv._nap_hinh("tho_riu_nu")
			if t == 345: _tt("về rìu nữ"); return true
		4:      # đi, chạy, ba hướng đánh
			if t == 112: phim(KEY_DOWN, true)
			if t == 130: _tt("đi " + String(nv.hinh.animation)); phim(KEY_DOWN, false); bam(KEY_J)
			if t in [150, 170, 190, 210]: bam(KEY_J)
			if t == 215: _tt("J xuống " + nv.huong); 
			if t == 300: phim(KEY_UP, true)
			if t == 320: phim(KEY_UP, false); bam(KEY_J)
			if t in [340, 360, 380]: bam(KEY_J)
			if t == 385: _tt("J lên " + nv.huong); return true
	return false
