extends SceneTree
## Thử đòn yêu thú leo tường (vồ) và lính Hắc Vực (ném lao): đứng yên thì trúng, bước sang ngang đúng lúc thì tránh được, đánh trúng yêu thú giữa không trung thì nó rơi xuống đất.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_quai_thanh_luy.gd      | thêm -- <thư mục> (bỏ --headless): chụp từng nhịp hai đòn
var nv: CharacterBody3D
var loi := 0
func _kiem(t: String, ok: bool, them := "") -> void:
	if not ok: loi += 1
	print("%s %s %s" % ["ĐẠT " if ok else "<<< SAI", t, them])
func _mot(loai: String) -> Node3D:      # chỉ giữ lại một con loài này, người đứng cách nó 3,6 bước
	var giu: Node3D
	for q in get_nodes_in_group("quai"):
		if q.loai == loai and giu == null and q.con_song(): giu = q
	for q in get_nodes_in_group("quai"):
		if q != giu: q.process_mode = Node.PROCESS_MODE_DISABLED; q.visible = false; q.collision_layer = 0; q.remove_from_group("quai")
	return giu
func _dat(q: Node3D, xa: float) -> void:
	var g := Vector3(q.vung[0], 0, q.vung[1])
	nv.position = g; nv.position.y = MatCao.cao_tai(g.x, g.z); nv.velocity = Vector3.ZERO
	q.position = g + Vector3(-xa, 0, 0.3); q._doi(1); q.nghi = 0.0; q.da_danh = true
	nv.mau = 1000.0
	for i in 3: await physics_frame
func _initialize() -> void:
	var ra := OS.get_cmdline_user_args()
	change_scene_to_file("res://canh/kim/thanh_luy_hac_bien/thanh_luy_hac_bien.tscn")
	for i in 90: await process_frame
	var cap: Dictionary = {}
	for loai in ["yeu_thu", "linh_hac"]:
		if loai == "linh_hac":
			change_scene_to_file("res://canh/kim/thanh_luy_hac_bien/thanh_luy_hac_bien.tscn")
			for i in 90: await process_frame
		nv = current_scene.get_node("NhanVat")
		var q := _mot(loai)
		var thay_vach := false
		var trung := 0; var ne := 0; var cao_nhat := 0.0
		for lan in 8:
			await _dat(q, 3.6 if loai == "yeu_thu" else 5.0)
			var dung_yen: bool = lan % 2 == 0
			var da := 0.0; var chup := 0; var truoc: float = nv.mau
			for i in 220:
				await physics_frame
				if q.trang_thai == 2: da += 1.0 / 60.0
				if loai == "yeu_thu": cao_nhat = maxf(cao_nhat, q.do_bay)
				var cho_re: bool = loai == "linh_hac" and root.find_children("*", "Node3D", true, false).any(func(n: Node) -> bool: return "chu" in n and "hinh" in n and not n.is_queued_for_deletion())
				if loai == "linh_hac" and q.trang_thai == 2 and q.dong_ho > 0.2 and q.dong_ho < 0.5: thay_vach = thay_vach or (q.vach_dat != null and q.vach_dat.visible)
				var di: bool = (q.trang_thai == 2 and q.dong_ho > q.so.lay - 0.1) if loai == "yeu_thu" else ((q.trang_thai == 2 and q.dong_ho > 0.33) or cho_re)
				if not dung_yen and di: Input.action_press("ui_down")
				else: Input.action_release("ui_down")
				if ra.size() and lan == 0 and da > 0.0 and i % 6 == 0 and chup < 24:
					await RenderingServer.frame_post_draw
					root.get_texture().get_image().save_png("%s/don_%s_%02d.png" % [ra[0], loai, chup]); chup += 1
				if (loai == "yeu_thu" and da > 0.0 and q.trang_thai != 2) or (loai == "linh_hac" and da > 0.0 and q.trang_thai != 2 and not cho_re): break
			Input.action_release("ui_down")
			if dung_yen and nv.mau < truoc: trung += 1
			if not dung_yen and nv.mau >= truoc: ne += 1
			for i in 40: await physics_frame
		_kiem("%s: đứng yên bị trúng" % loai, trung == 4, "%d/4" % trung)
		_kiem("%s: bước sang ngang thì tránh được" % loai, ne == 4, "%d/4" % ne)
		if loai == "linh_hac": _kiem("có vạch báo trước lúc giơ lao, ném xong thì tắt", thay_vach and not q.vach_dat.visible)
		if loai == "yeu_thu":
			_kiem("yêu thú bật cao rồi về lại đất", cao_nhat > 0.8 and q.do_bay < 0.05, "%.2f / %.2f" % [cao_nhat, q.do_bay])
			await _dat(q, 3.6)
			for i in 200:
				await physics_frame
				if q.trang_thai == 2 and q.do_bay > 0.7: break
			q.trung_don(5.0, Vector3(-6, 0, 0), false)
			for i in 40: await physics_frame
			_kiem("đang vồ bị đánh trúng thì rơi xuống đất", q.do_bay < 0.05 and q.cao < 0.05, "%.2f" % q.do_bay)
	print("XONG: %d lỗi" % loi); quit(1 if loi else 0)
