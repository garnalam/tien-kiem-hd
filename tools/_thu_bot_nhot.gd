extends SceneTree
## Chiêu 3 trượng nam (Bọt Khí Đáy Hồ): quái phải bị nhốt giữa bọt, nổi lên, bọt vỡ thì bị hất vọt, rồi rơi xuống đất đi lại như thường.
## godot --headless --fixed-fps 60 --path . -s res://tools/_thu_bot_nhot.gd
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
		if c.get_script() and c.get_script().resource_path.ends_with("chieu_truong_nam.gd"): return c
	return null


func _chay() -> void:
	for i in 5: await physics_frame
	nv = current_scene.get_node("NhanVat")
	nv._nap_hinh("thuy_truong")
	for i in 20: await physics_frame
	p0 = nv.position
	for ca: Array in [["một con", ["coc"], 3.0, 0.0, false], ["năm con", ["coc", "coc", "ma", "khi", "coc"], 3.0, 0.0, false], ["chó sói, yêu mộc nhỏ", ["soi", "yeu_moc_nho"], 3.0, 0.0, false],
			["cây lớn (không nhấc được)", ["yeu_moc"], 4.0, 0.0, false], ["chết giữa bọt", ["coc"], 3.0, 45.0, false], ["chết lúc bọt vỡ", ["coc"], 3.0, 150.0, false], ["người bị ngắt chiêu", ["coc"], 3.0, 0.0, true]]:
		await _mot_ca(ca)
	print("bot_nhot: đạt %d, sai %d" % [dat, sai])
	quit(1 if sai else 0)


func _mot_ca(ca: Array) -> void:
	print(ca[0])
	nv.position = p0
	nv.van = Vector3.ZERO
	nv.dich = null
	nv.khoa = null
	nv.trang_thai = nv.THUONG
	nv.noi_luc_toi_da = 999.0
	nv.noi_luc = 999.0
	nv.hoi_kn[nv.bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv._quay(Vector2(-1, 0))
	var ds := []
	for i in ca[1].size():
		ds.append(_quai_moi(ca[1][i], p0 + Vector3(-ca[2] - 0.25 * (i % 3), 0, 0.5 * (i - ca[1].size() / 2) if i else 0.0), ca[3] if ca[3] > 0.0 else 99999.0))
	for i in 8: await physics_frame
	for q: Node3D in ds:      # yêu mộc giả làm cây khô: cho tỉnh dậy
		if q.trang_thai >= q.NAP: q._doi(q.DUOI)
	await physics_frame
	var e := InputEventKey.new()
	e.physical_keycode = KEY_3
	e.keycode = KEY_3
	e.pressed = true
	Input.parse_input_event(e)
	await physics_frame
	e = e.duplicate()
	e.pressed = false
	Input.parse_input_event(e)
	var cao_nhot := []
	var dinh := []
	var lech := 0.0
	var tung := 0
	for q in ds:
		cao_nhot.append(0.0)
		dinh.append(0.0)
	for i in 330:
		if not ca[4]:
			nv.mau = nv.mau_toi_da
			nv.bat_tu = 1.0
		await physics_frame
		var c := _con_chieu()
		if ca[4] and i == 75:
			nv.bat_tu = 0.0
			print("  người trúng đòn: ", nv.trung_don(50.0, Vector3(3, 0, 0)))
		for j in ds.size():
			var q: Variant = ds[j]
			if not is_instance_valid(q): continue
			if q.mang > 0.0 and c:
				cao_nhot[j] = maxf(cao_nhot[j], q.cao)
				if c.nhot.has(q) and c.t - c.nhot[q][1] > 0.4:
					var b: Vector3 = c._cho_bot(c.nhot[q][0])
					lech = maxf(lech, Vector2(q.position.x - b.x, q.position.z - b.z).length())
			else:
				dinh[j] = maxf(dinh[j], q.cao)
	var song := ds.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())
	if ca[3] > 0.0:
		_kt("quái chết và biến mất", song.is_empty() and ds.all(func(q: Variant) -> bool: return not is_instance_valid(q)))
	elif ca[1] == ["yeu_moc"]:
		_kt("cây lớn ở dưới đất", cao_nhot[0] == 0.0 and dinh[0] < 0.1)
	else:
		_kt("bị nhấc nổi", cao_nhot.filter(func(x: float) -> bool: return x > 0.4).size() == ds.size(), str(cao_nhot.map(func(x: float) -> float: return snappedf(x, 0.1))))
		_kt("nằm giữa bọt", lech < 0.7, "%.2f m" % lech)
		if not ca[4]:
			_kt("bọt vỡ thì bị hất cao hơn nữa", range(ds.size()).all(func(j: int) -> bool: return dinh[j] > cao_nhot[j] + 0.8), str(dinh.map(func(x: float) -> float: return snappedf(x, 0.1))))
	_kt("sau đó về đất, không còn bị giữ", song.all(func(q: Node3D) -> bool: return q.cao <= 0.01 and q.mang <= 0.0 and q.collision_mask == 5 and absf(q.hinh.rotation.z) < 0.01))
	for q: Variant in ds:
		if is_instance_valid(q): q.queue_free()
	for i in 30: await physics_frame
