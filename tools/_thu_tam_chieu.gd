extends SceneTree
# Vùng chính của chiêu có rơi đúng vào con quái đang nhắm không: in tâm các đòn mạnh lệch con quái bao nhiêu mét, và hình hiệu ứng lúc đó.
#   godot --headless --fixed-fps 60 --path . -s res://tools/_thu_tam_chieu.gd -- moc_gay [chiêu, vd 0,3]
#   XA=0.5,3,7 : quái đứng cách bao xa.   CHEO=1 : quái đứng chéo 30 độ.
#   Có cửa sổ + CHUP=<thư mục> : ghép 8 hình của mỗi lượt thành một tấm.
const PHIM := [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]
const H := {"trai": Vector3(-1, 0, 0), "xuong": Vector3(0, 0, 1), "len": Vector3(0, 0, -1)}
var XA := Array(OS.get_environment("XA").split_floats(",")) if OS.get_environment("XA") != "" else [0.5, 2.5, 7.0]
var CHUP := OS.get_environment("CHUP")
var HUONG := OS.get_environment("HUONG").split(",") if OS.get_environment("HUONG") != "" else PackedStringArray(["trai", "xuong", "len"])
var nv: Node
var tam_gop := {}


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


func _con_chieu() -> Node:
	for x: Node in nv.tran.get_children():
		if x.get_script() and "/chieu_" in x.get_script().resource_path:
			return x
	return null


func _chay() -> void:
	for i in 5:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	var a := OS.get_cmdline_user_args()
	nv._nap_hinh(a[0])
	nv.gioi_han_min = Vector2(-200, -200)
	nv.gioi_han_max = Vector2(200, 200)
	nv.collision_mask = 0
	nv.collision_layer = 0
	for b: Node in current_scene.find_children("*", "CollisionObject3D", true, false):
		if b != nv:
			b.collision_layer = 0
	var p0: Vector3 = nv.position
	for k: String in (a[1] if a.size() > 1 else "0,1,2,3,4").split(","):
		for h: String in HUONG:
			var ra := []
			for xa: float in XA:
				ra.append(await _mot(a[0], int(k), h, xa, p0))
			print("%-16s kn%d %-6s %s" % [a[0], int(k) + 1, h, "  ".join(ra)])
	quit()


func _mot(ten: String, k: int, h: String, xa: float, p0: Vector3) -> String:
	seed(7)
	var huong: Vector3 = H[h].rotated(Vector3.UP, 0.5 if OS.get_environment("CHEO") != "" else 0.0)
	nv.position = p0
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	nv.dich = null
	nv.khoa = null
	nv.trang_thai = nv.THUONG
	nv.noi_luc_toi_da = 999.0
	nv.noi_luc = 999.0
	nv.hoi_kn[ten] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv._quay(Vector2(H[h].x, H[h].z))
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = "coc"
	q.set("tran", nv.tran)
	q.set("nguoi", nv)
	nv.tran.add_child(q)
	q.mau = 9999999.0
	for i in 3 if CHUP == "" else 25:
		q.position = p0 + huong * xa
		await physics_frame
	var G := preload("res://chien_dau/chieu_chung.gd")
	G.so_ghi = []
	_bam(PHIM[k] if k < 5 else KEY_K if k == 5 else KEY_J)      # 5 = đòn K, 6 = J J J
	var anh := []
	var dau := {}
	var ds := []
	var da_xem := 0
	var mau_cu: float = q.mau
	var doi_cho := -1.0      # đòn đầu trúng: con quái đã bị kéo khỏi chỗ nó đứng bao xa
	for i in 1000:
		nv.mau = nv.mau_toi_da
		nv.bat_tu = 1.0
		q.nghi = 5.0
		var chan: Vector3 = q.position
		await physics_frame
		for j in range(da_xem, G.so_ghi.size()):      # con quái đứng đâu lúc đòn đó rơi xuống
			var e: Array = G.so_ghi[j]
			ds.append([Vector2(e[2].x - chan.x, e[2].z - chan.z).length(), e[4]])
		da_xem = G.so_ghi.size()
		if doi_cho < 0.0 and q.mau < mau_cu:
			doi_cho = Vector2(q.position.x - p0.x - huong.x * xa, q.position.z - p0.z - huong.z * xa).length()
		var c := _con_chieu()
		if k == 6 and i < 90 and i % 8 == 0:
			_bam(KEY_J)
		if k < 5 and i > 5 and c == null and nv.trang_thai == nv.THUONG or k >= 5 and i > 130:
			break
		if q.mang <= 0.0 and q.cao <= 0.0 and OS.get_environment("DUNG") != "":
			q.position = p0 + huong * xa
		if CHUP != "" and (c or k >= 5):
			var buoc: float = (0.16 if k == 5 else 0.3) if c == null else float(OS.get_environment("BUOC")) if OS.get_environment("BUOC") != "" else (c.tc + 0.9) / 7.0 if OS.get_environment("GOP") != "" else (c.tc + 1.6) / 9.0
			var n := int(((c.t if c else i / 60.0) - float(OS.get_environment("TU"))) / buoc)      # TU: chụp từ giây thứ mấy
			if n > 0 and n <= 9 and not dau.has(n):
				dau[n] = true
				await process_frame
				await process_frame
				var im := root.get_texture().get_image()
				im.convert(Image.FORMAT_RGB8)
				if OS.get_environment("GOP") != "":
					var c0 := im.get_size()
					im = im.get_region(Rect2i(c0 / 6, c0 * 2 / 3))
					im.resize(384, 216, Image.INTERPOLATE_BILINEAR)
				else:
					im.resize(560, 315, Image.INTERPOLATE_BILINEAR)
				anh.append(im)
	if not anh.is_empty() and OS.get_environment("GOP") != "":      # mỗi chiêu một hàng, cả năm chiêu một tấm
		var ma := "%s/%s_%s_%s.png" % [CHUP, ten, h, str(xa)]
		if not tam_gop.has(ma):
			tam_gop[ma] = Image.create(6 * 384, 7 * 216, false, Image.FORMAT_RGB8)
		for i in mini(6, anh.size()):
			tam_gop[ma].blit_rect(anh[i], Rect2i(0, 0, 384, 216), Vector2i(i * 384, k * 216))
		tam_gop[ma].save_png(ma)
	elif not anh.is_empty():
		var to := Image.create(1680, 945, false, Image.FORMAT_RGB8)
		for i in anh.size():
			to.blit_rect(anh[i], Rect2i(0, 0, 560, 315), Vector2i(i % 3 * 560, i / 3 * 315))
		to.save_png("%s/%s_%d_%s_%s.png" % [CHUP, ten, k + 1, h, str(xa)])
	# đòn mạnh nhất rơi lệch con quái bao nhiêu
	var tot := 0.0
	for e: Array in ds:
		tot = maxf(tot, e[1])
	var lech := INF
	var gan := INF
	for e: Array in ds:
		gan = minf(gan, e[0])
		if e[1] >= tot * 0.99:
			lech = minf(lech, e[0])
	var st: float = 9999999.0 - q.mau
	G.so_ghi = null
	for x: Node in get_nodes_in_group("quai"):
		x.queue_free()
	for x: Node in nv.tran.get_children():
		if x.get_script() and "/chieu_" in x.get_script().resource_path:
			x.queue_free()
	await physics_frame
	return "%4.1fm: %s%s k%.1f/%5d" % [xa, "  - " if lech == INF else "%4.1f" % lech, "" if gan == INF or gan == lech else "(%.1f)" % gan, doi_cho, st]
