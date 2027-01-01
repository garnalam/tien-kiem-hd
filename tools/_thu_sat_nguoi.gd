extends SceneTree
# Đứng sát quái mà đánh thì có ra sát thương không: mỗi nhân vật x 5 chiêu + J, JJ, JJJ, K x 3 hướng x các khoảng cách. Không cửa sổ.
#   godot --headless --fixed-fps 60 --path . -s res://tools/_thu_sat_nguoi.gd -- kim_kiem [đòn, vd 0,3,K]
# Mỗi ô: sát thương so với ô cao nhất trong hàng (%). Đứng sát (dưới 1,5 m) mà dưới 40% thì in SAI. QUAI=<loại> thay cọc gỗ bằng quái thật, để nó tự đánh lại.
var XA := Array(OS.get_environment("XA").split_floats(",")) if OS.get_environment("XA") != "" else [0.0, 0.3, 0.7, 1.2, 1.8, 3.0]
const H := {"trai": Vector3(-1, 0, 0), "xuong": Vector3(0, 0, 1), "len": Vector3(0, 0, -1)}
const PHIM := [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]
var LOAI := OS.get_environment("QUAI") if OS.get_environment("QUAI") != "" else "coc"
var nv: Node


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)


func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	_chay()


func _con_chieu() -> bool:
	for x: Node in nv.tran.get_children():
		if x.get_script() and "chieu_" in x.get_script().resource_path:
			return true
	return false


func _chay() -> void:
	for i in 5:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	var a := OS.get_cmdline_user_args()
	var ten := a[0]
	var don := (a[1] if a.size() > 1 else "0,1,2,3,4,J,JJ,JJJ,K").split(",")
	nv._nap_hinh(ten)
	nv.gioi_han_min = Vector2(-200, -200)
	nv.gioi_han_max = Vector2(200, 200)
	nv.collision_mask = 0
	nv.collision_layer = 0
	for b: Node in current_scene.find_children("*", "CollisionObject3D", true, false):
		if b != nv:
			b.collision_layer = 0
	var p0: Vector3 = nv.position
	var sai := 0
	for k: String in don:
		for h: String in H:
			var ra := []
			for xa: float in XA:
				ra.append(await _mot(ten, k, h, xa, p0))
			var cao := 1.0
			for r: float in ra:
				cao = maxf(cao, r)
			var hut := false
			for i in XA.size():
				hut = hut or (XA[i] < 1.5 and ra[i] < cao * 0.4 and cao > 1.0)
			sai += int(hut)
			print("%s %-4s %-6s %7d  %s%s" % [ten, k if k.length() > 1 or k in ["J", "K"] else "kn" + str(int(k) + 1), h, cao, " ".join(ra.map(func(r: float) -> String: return "%4d" % roundi(r / cao * 100.0))), "  SAI" if hut else ""])
	print("%s: %d hàng hụt khi đứng sát" % [ten, sai])
	quit()


func _mot(ten: String, k: String, h: String, xa: float, p0: Vector3) -> float:
	seed(hash([ten, k, h]))
	nv.position = p0
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	nv.dich = null
	nv.trang_thai = nv.THUONG
	nv.noi_luc_toi_da = 999.0
	nv.noi_luc = 999.0
	nv.hoi_chieu = 0.0
	nv.gio_noi = 0.0
	nv.don = 0
	nv.hoi_kn[ten] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv._quay(Vector2(H[h].x, H[h].z))
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = LOAI
	q.set("tran", nv.tran)
	q.set("nguoi", nv)
	nv.tran.add_child(q)
	q.mau = 9999999.0
	q.position = p0 + H[h] * xa
	for i in 2:
		await physics_frame
	q.position = p0 + H[h] * xa
	if k in ["0", "1", "2", "3", "4"]:
		_bam(PHIM[int(k)])
	elif k == "K":
		_bam(KEY_K)
	for i in 1000:
		nv.mau = nv.mau_toi_da
		nv.bat_tu = 1.0
		if k.begins_with("J") and i < k.length() * 16 and i % 16 == 0:
			_bam(KEY_J)
		if is_instance_valid(q) and LOAI == "coc":
			q.nghi = 5.0
		await physics_frame
		if i > 90 and nv.trang_thai == nv.THUONG and not _con_chieu():
			break
	var mat: float = 9999999.0 - q.mau
	for x: Node in get_nodes_in_group("quai"):
		x.queue_free()
	for x: Node in nv.tran.get_children():
		if x.get_script() and "chieu_" in x.get_script().resource_path:
			x.queue_free()
	await physics_frame
	return mat
