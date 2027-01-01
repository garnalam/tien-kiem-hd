extends SceneTree
## Phi tiêu nữ: năm chiêu phải đánh vào quái thật (ảnh động vẽ cho bầy quái ảo, xem chien_dau/tieu_nu_gan.gd). Chiêu 3: quái bị hút vào cổng thành ảo ảnh rồi văng ra.
## Xong chiêu thì con nào cũng về cỡ thường, hiện hình, đứng dưới đất, đi lại được.
## godot --headless --fixed-fps 60 --path . -s res://tools/_thu_tieu_nu_vai.gd -- [chiêu 1-5]
var nv: Node3D
var p0: Vector3
var dat := 0
var sai := 0


func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	_chay()


func _kt(ten: String, dung: bool, them := "") -> void:
	if dung: dat += 1
	else: sai += 1
	print("  ", "đạt " if dung else "SAI ", ten, " ", them)


func _quai_moi(loai: String, cho: Vector3, mau: float) -> Node3D:
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = loai
	q.set("tran", nv.tran)
	q.set("nguoi", nv)
	nv.tran.add_child(q)
	q.position = cho
	q.so = q.so.duplicate()
	q.so.toc = 0.0      # đứng yên tại chỗ: quái cả đàn hay tản ra vây quanh, chạy khỏi vùng chiêu trước khi đòn rơi
	if mau > 0.0: q.mau = mau
	return q


func _con_chieu() -> Node:
	for c: Node in nv.tran.get_children():
		if c.get_script() and c.get_script().resource_path.ends_with("chieu_tieu_nu.gd"): return c
	return null


func _chay() -> void:
	for i in 5: await physics_frame
	nv = current_scene.get_node("NhanVat")
	nv._nap_hinh("hoa_tieu4")
	for i in 20: await physics_frame
	p0 = nv.position
	var chon := OS.get_cmdline_user_args()
	for k in 5:
		if not chon.is_empty() and int(chon[0]) != k + 1:
			continue
		for h: Vector3 in [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1)] if k != 2 else [Vector3(-1, 0, 0), Vector3(0, 0, 1)]:
			await _mot_ca(k, h, "một con", ["coc"], 3.0, 0.0, 0)
			await _mot_ca(k, h, "bảy con", ["coc", "coc", "ma", "khi", "coc", "soi", "coc"], 3.0, 0.0, 0)
		await _mot_ca(k, Vector3(-1, 0, 0), "cây lớn (không nhấc được)", ["yeu_moc"], 4.0, 0.0, 0)
		await _mot_ca(k, Vector3(-1, 0, 0), "chết ở đòn đầu", ["coc", "coc"], 3.0, 10.0, 0)
		await _mot_ca(k, Vector3(-1, 0, 0), "chết ở đòn sau", ["coc", "coc"], 3.0, 130.0, 0)
		await _mot_ca(k, Vector3(-1, 0, 0), "người bị ngắt chiêu", ["coc", "coc"], 3.0, 0.0, 95)
		await _mot_ca(k, Vector3(-1, 0, 0), "không có quái", [], 3.0, 0.0, 0)
	print("tieu_nu_vai: đạt %d, sai %d" % [dat, sai])
	quit(1 if sai else 0)


func _mot_ca(k: int, huong: Vector3, ten: String, loai: Array, xa: float, mau: float, ngat: int) -> void:
	print("chiêu ", k + 1, " ", huong, " ", ten)
	nv.position = p0
	nv.van = Vector3.ZERO
	nv.dich = null
	nv.khoa = null
	nv.trang_thai = nv.THUONG
	nv.noi_luc_toi_da = 999.0
	nv.noi_luc = 999.0
	nv.hoi_kn[nv.bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv._quay(Vector2(huong.x, huong.z))
	var ngang := Vector3(huong.z, 0, huong.x)
	var ds := []
	var co := []
	for i in loai.size():
		ds.append(_quai_moi(loai[i], p0 + huong * (xa + 0.5 * (i % 3)) + ngang * (0.6 * ((i + 1) / 2) * (1 if i % 2 else -1)), mau if mau > 0.0 else 99999.0))
	for i in 8: await physics_frame
	for q: Node3D in ds:
		co.append(q.hinh.scale)
		if q.trang_thai >= q.NAP: q._doi(q.DUOI)
	await physics_frame
	var e := InputEventKey.new()
	e.physical_keycode = KEY_1 + k
	e.keycode = KEY_1 + k
	e.pressed = true
	Input.parse_input_event(e)
	await physics_frame
	e = e.duplicate()
	e.pressed = false
	Input.parse_input_event(e)
	var nho := loai.map(func(_l: String) -> float: return 1.0)
	var khuat := loai.map(func(_l: String) -> bool: return false)
	var co_chieu := false
	for i in 480:
		if ngat == 0:
			nv.mau = nv.mau_toi_da
			nv.bat_tu = 1.0
		for q: Variant in ds:
			if is_instance_valid(q): q.nghi = 5.0
		await physics_frame
		var c := _con_chieu()
		co_chieu = co_chieu or c != null
		if ngat > 0 and i == ngat:
			nv.bat_tu = 0.0
			nv.trung_don(50.0, Vector3(3, 0, 0))
		for j in ds.size():
			var q: Variant = ds[j]
			if is_instance_valid(q) and q.con_song():
				nho[j] = minf(nho[j], q.thu)
				khuat[j] = khuat[j] or not q.hinh.visible
		if co_chieu and c == null and i > 60 and not ds.any(func(q: Variant) -> bool: return is_instance_valid(q) and (q.cao > 0.01 or q.mang > 0.0 or not q.con_song())):
			for n in 25: await physics_frame
			break
	var song := ds.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	_kt("ra được chiêu", co_chieu)
	if mau > 0.0:
		_kt("quái chết và biến mất", ds.all(func(q: Variant) -> bool: return not is_instance_valid(q)))
	elif not ds.is_empty():
		var st := ds.map(func(q: Variant) -> int: return int(99999.0 - q.mau))
		if ngat == 0:
			_kt("con nào cũng trúng", st.min() > 0, str(st))
		if k == 2:
			if loai == ["yeu_moc"]: _kt("cây lớn không bị hút", nho[0] == 1.0)
			elif ngat == 0: _kt("bị hút vào thành rồi khuất hẳn", khuat.all(func(x: bool) -> bool: return x), str(nho.map(func(x: float) -> float: return snappedf(x, 0.01))))
	var hong := ""
	for j in ds.size():
		var q: Variant = ds[j]
		if not is_instance_valid(q) or not q.con_song(): continue
		if q.cao > 0.01 or q.mang > 0.0 or q.thu != 1.0 or not q.hinh.visible or not q.hinh.scale.is_equal_approx(co[j]) or absf(q.hinh.rotation.z) > 0.01 or q.collision_mask != 5:
			hong += "%s cao %.2f mang %.2f thu %.2f hiện %s cỡ %s/%s xoay %.2f lớp %d; " % [q.loai, q.cao, q.mang, q.thu, q.hinh.visible, q.hinh.scale, co[j], q.hinh.rotation.z, q.collision_mask]
	_kt("xong thì về như thường", hong == "", hong)
	for q: Variant in ds:
		if is_instance_valid(q): q.queue_free()
	for i in 20: await physics_frame
