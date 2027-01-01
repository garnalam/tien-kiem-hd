extends SceneTree
## Thử đòn ba loài quái Tháp Thiết Vệ: hình nhân quất tay, giáp trống cả hàng đâm một nhịp (một nhịp chỉ tính một đòn), Thiết Vệ Giáp đâm thẳng có vạch báo (bước ngang thì tránh được, nửa máu đâm hai mạch).
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_quai_thap.gd -- rom|giap|trum|huong [thư mục: chụp từng nhịp, bỏ --headless]
var nv: CharacterBody3D
var loi := 0
var ra := ""
var chup := 0
func _kiem(t: String, ok: bool, them := "") -> void:
	if not ok: loi += 1
	print("%s %s %s" % ["ĐẠT " if ok else "<<< SAI", t, them])
func _mo(t: int) -> Array:
	change_scene_to_file("res://canh/kim/thap_thiet_ve/thap_thiet_ve%s.tscn" % ("" if t == 1 else "_%d" % t))
	for i in 90: await process_frame
	nv = current_scene.get_node("NhanVat")
	return get_nodes_in_group("quai")
func _giu(ds: Array, so: int) -> Array:
	for i in range(so, ds.size()): ds[i].remove_from_group("quai"); ds[i].process_mode = Node.PROCESS_MODE_DISABLED; ds[i].collision_layer = 0; ds[i].visible = false
	return ds.slice(0, so)
func _anh(ten: String) -> void:
	if ra == "": return
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png("%s/don_%s_%02d.png" % [ra, ten, chup]); chup += 1
func _dat(q: Node3D, xa: float) -> void:
	var g := Vector3(q.vung[0], 0, q.vung[1])
	nv.position = g; nv.velocity = Vector3.ZERO; nv.mau = 1000.0
	q.position = g + Vector3(-xa, 0, 0.1); q._doi(1); q.nghi = 0.0; q.da_danh = true
	for i in 2: await physics_frame
func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 1: ra = a[1]
	await call("_" + a[0])
	print("XONG %s: %d lỗi" % [a[0], loi]); quit(1 if loi else 0)
func _rom() -> void:
	var ds := await _mo(1)
	_kiem("16 hình nhân, lúc đầu đứng im", ds.size() == 16 and ds.all(func(q: Node) -> bool: return q.trang_thai == q.NAP and q.hinh.frame == q.so.gia_cay[0]), str(ds.size()))
	var q: Node3D = _giu(ds, 1)[0]
	nv.position = Vector3(q.vung[0], 0, q.vung[1])
	var day := false
	for i in 240:
		await physics_frame
		if q.trang_thai == 1 or q.trang_thai == 2: day = true; break
	_kiem("bước vào vùng thì nó sáng mắt dậy", day)
	var trung := 0; var ne := 0
	for lan in 8:
		await _dat(q, 1.4)
		var da := false; var truoc: float = nv.mau
		for i in 150:
			await physics_frame
			if q.trang_thai == 2: da = true
			if lan % 2 == 1 and q.trang_thai == 2 and q.dong_ho > 0.2: Input.action_press("ui_right")
			else: Input.action_release("ui_right")
			if lan == 0 and da and i % 5 == 0: await _anh("rom")
			if da and q.trang_thai != 2: break
		Input.action_release("ui_right")
		if lan % 2 == 0 and nv.mau < truoc: trung += 1
		if lan % 2 == 1 and da and nv.mau >= truoc: ne += 1
		for i in 40: await physics_frame
	_kiem("đứng yên thì bị quất trúng", trung == 4, "%d/4" % trung)
	_kiem("lùi ra thì tránh được", ne == 4, "%d/4" % ne)
func _giap() -> void:
	var ds := _giu(await _mo(2), 10)
	var g := Vector3(ds[0].vung[0], 0, ds[0].vung[1])
	nv.position = g
	var lan := 0; var dong_nhip := 0; var don := 0; var max_dam := 0; var truoc: float = nv.mau; var dang := false; var don_nhip := 0; var qua := 0
	for i in 60 * 22:
		nv.position = Vector3(g.x, 0, g.z)
		await physics_frame
		var dam := ds.filter(func(q: Node3D) -> bool: return q.trang_thai == 2)
		if dam.size() and not dang:
			dang = true; lan += 1; don_nhip = 0
		if dang and dam.size():
			max_dam = maxi(max_dam, dam.size())
			var t: Array = dam.map(func(q: Node3D) -> float: return q.dong_ho)
			if t.max() - t.min() > 0.14: _kiem("lệch nhịp", false, str(t)); break
			if i % 6 == 0 and lan == 4: await _anh("giap")
		if nv.mau < truoc - 0.01: don += 1; don_nhip += 1
		if don_nhip > 1: qua += 1
		if not dam.size(): dang = false
		nv.mau = 1000.0; truoc = 1000.0
	_kiem("đâm nhiều nhịp", lan >= 6, "%d nhịp, đông nhất %d cây thương, trúng %d đòn" % [lan, max_dam, don])
	_kiem("cả hàng cùng đâm", max_dam >= 5, str(max_dam))
	_kiem("một nhịp chỉ trúng một đòn", qua == 0 and don >= 4, "%d" % qua)
	var truoc_ne := 0
	_giu(ds, 1)
	for v in 4:                                # đứng một mình với một bộ: thấy nó rút thương thì lùi
		await _dat(ds[0], 1.9)
		var da := false
		for i in 260:
			await physics_frame
			if ds[0].trang_thai == 2: da = true
			if ds[0].trang_thai == 2 and ds[0].dong_ho > 0.15: Input.action_press("ui_right")
			else: Input.action_release("ui_right")
			if da and ds[0].trang_thai != 2: break
		Input.action_release("ui_right")
		if da and nv.mau >= 999.0: truoc_ne += 1
	_kiem("thấy rút thương thì lùi ra tránh được", truoc_ne >= 3, "%d/4" % truoc_ne)
func _huong() -> void:                     # chụp trùm đâm các hướng: trái, chéo lên, chéo xuống, thẳng xuống
	var q: Node3D = (await _mo(3))[0]
	for k in 4:
		var h: Vector3 = [Vector3(-1, 0, 0), Vector3(0.75, 0, -0.66), Vector3(-0.75, 0, 0.66), Vector3(0, 0, 1)][k]
		nv.position = Vector3(0, 0, 1.4) + h * 4.0; nv.mau = 1000.0; nv.velocity = Vector3.ZERO
		q.position = Vector3(0, 0, 1.4) - h * 2.0; q._doi(1); q.nghi = 0.0; q.van = Vector3.ZERO
		var da := false
		for i in 120:
			await physics_frame
			if q.trang_thai == 2: da = true
			if da and i % 3 == 0 and q.dong_ho > 0.4 and q.dong_ho < 1.15: await _anh("h%d" % k)
			if da and q.trang_thai != 2: break
		_kiem("hướng %d: trúng, và dừng trước mặt chứ không trượt lố" % k, nv.mau < 1000.0 and (nv.position - q.position).dot(h) > 0.4, "%.2f" % (nv.position - q.position).dot(h))
		for i in 30: await physics_frame
func _trum() -> void:
	var q: Node3D = (await _mo(3))[0]
	_kiem("trùm đứng im giữa sàn", q.trang_thai == q.NAP and q.position.distance_to(Vector3(0, 0, 1.4)) < 0.3)
	nv.position = Vector3(-13, 0, 2)
	for i in 120: await physics_frame
	_kiem("đứng ngoài sàn gỗ thì nó không dậy", q.trang_thai == q.NAP)
	nv.position = Vector3(6, 0, 2)
	var day := false
	for i in 260:
		await physics_frame
		if i % 12 == 0 and i < 140: await _anh("day")
		if q.trang_thai == 1 or q.trang_thai == 2: day = true; break
	_kiem("bước lên sàn thì nó dậy", day)
	for che in ["yên", "ngang"]:
		var dem := 0; var vach := true
		for lan in 4:
			nv.position = Vector3(5, 0, 1.4); nv.mau = 1000.0; nv.velocity = Vector3.ZERO
			q.position = Vector3(-1.5, 0, 1.4); q._doi(1); q.nghi = 0.0; q.van = Vector3.ZERO
			var da := false; var thay := false
			for i in 300:
				await physics_frame
				if q.trang_thai == 2:
					da = true
					if q.dong_ho > 0.15 and q.dong_ho < 0.5: thay = thay or (q.vach_dat != null and q.vach_dat.visible)
				if che == "ngang" and q.trang_thai == 2 and q.dong_ho > 0.36 and q.dong_ho < 1.0: Input.action_press("ui_down")
				else: Input.action_release("ui_down")
				if che == "yên" and lan == 0 and i % 3 == 0: await _anh("trum")
				if da and q.trang_thai != 2: break
			Input.action_release("ui_down")
			vach = vach and thay
			if (nv.mau < 999.0) == (che == "yên"): dem += 1
		_kiem("đứng %s: %s" % [che, "bị đâm trúng" if che == "yên" else "tránh được"], dem == 4, "%d/4" % dem)
		_kiem("lần nào cũng có vạch báo", vach)
	q.mau = q.so.mau * 0.4
	nv.position = Vector3(5, 0, 1.4); q.position = Vector3(-1.5, 0, 1.4); q._doi(1); q.nghi = 0.0; q.mach_hai = false
	var luc: Array = []; var cu := 0
	for i in 60 * 9:
		nv.mau = 1000.0; nv.position = Vector3(5, 0, 1.4)
		await physics_frame
		if q.trang_thai == 2 and cu != 2: luc.append(i / 60.0)
		cu = q.trang_thai
	_kiem("còn nửa máu thì đâm liền hai mạch", luc.size() >= 3 and luc[1] - luc[0] < 1.7 and luc[2] - luc[1] > luc[1] - luc[0] + 0.4, str(luc))
	q.trung_don(5000.0, Vector3(1, 0, 0), false)
	for i in 20: await physics_frame
	_kiem("hạ được trùm", not is_instance_valid(q) or q.trang_thai == q.CHET)
