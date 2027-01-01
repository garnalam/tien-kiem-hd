extends SceneTree
# Chụp chiêu trên đất dốc: xem hiệu ứng có bị cồn cát, sườn đồi che mất không. Mỗi chiêu một tấm: hàng = 4 hướng, cột = các lúc chụp.
#   CHUP=<thư mục> godot --rendering-driver vulkan --resolution 1280x720 --path . -s res://tools/_chup_chieu_doc.gd -- <canh.tscn> <nhân vật> <chiêu, vd 3,4; j = đánh thường> [x,z | - | doc] [khung chụp, vd 30,50,70,95] [hướng, vd trai,len]
const H := {"trai": Vector3(-1, 0, 0), "phai": Vector3(1, 0, 0), "xuong": Vector3(0, 0, 1), "len": Vector3(0, 0, -1)}
var nv: Node3D
var a := OS.get_cmdline_user_args()


func _initialize() -> void:
	change_scene_to_file(a[0])
	_chay()


func _doc(x: float, z: float) -> float:      # sườn dốc quanh chỗ này gắt cỡ nào
	var h0 := MatCao.cao_tai(x, z)
	return maxf(maxf(absf(MatCao.cao_tai(x + 5, z) - h0), absf(MatCao.cao_tai(x - 5, z) - h0)), maxf(absf(MatCao.cao_tai(x, z + 5) - h0), absf(MatCao.cao_tai(x, z - 5) - h0)))


func _quai(p: Vector3) -> Node3D:
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = "ma"
	q.nguoi = nv
	q.tran = nv.tran
	q.position = p
	nv.tran.add_child(q)
	q.mau = 9999999.0
	return q


func _chay() -> void:
	await create_timer(1.5).timeout
	nv = root.find_children("*", "CharacterBody3D", true, false).filter(func(n: Node) -> bool: return n.has_method("nhin"))[0]
	nv._nap_hinh(a[1])
	nv.collision_mask = 0
	await create_timer(0.8).timeout
	for q in get_nodes_in_group("quai"):
		q.queue_free()
	var p0: Vector3 = nv.position
	if a.size() > 3 and a[3] == "doc":      # tự tìm chỗ sườn dốc lên phía bắc
		var tot := 0.0
		for i in 900:
			var x := randf_range(nv.gioi_han_min.x + 10, nv.gioi_han_max.x - 10)
			var z := randf_range(nv.gioi_han_min.y + 10, nv.gioi_han_max.y - 10)
			var d := MatCao.cao_tai(x, z - 5) - MatCao.cao_tai(x, z)
			if d > tot and d < 4.0:
				tot = d
				p0 = Vector3(x, 0, z)
	elif a.size() > 3 and a[3] != "-":
		p0 = Vector3(float(a[3].split(",")[0]), 0, float(a[3].split(",")[1]))
	p0 = MatCao.san(p0)
	print("cho dung ", p0, " doc ", _doc(p0.x, p0.z), " nguoi ", nv.bo_hinh)
	var luc: Array = Array((a[4] if a.size() > 4 else "30,50,70,95").split(",")).map(func(s: String) -> int: return int(s))
	var ds_h: Array = Array(a[5].split(",")) if a.size() > 5 else H.keys()
	for k: String in a[2].split(","):
		var hang := 0
		var to := Image.create(480 * luc.size(), 270 * ds_h.size(), false, Image.FORMAT_RGB8)
		for h: String in ds_h:
			nv.position = p0
			nv.noi_luc = 9999.0
			nv.hoi_kn[nv.bo_hinh].fill(0.0)
			nv._quay(Vector2(H[h].x, H[h].z))
			var q := _quai(MatCao.san(p0 + H[h] * 5.0))
			var q2 := _quai(MatCao.san(p0 + H[h] * 6.5 + Vector3(0.9, 0, 0.6)))
			await create_timer(0.7).timeout
			if OS.has_environment("BUFF"):      # bật chiêu buff trước rồi mới ra chiêu cần xem
				nv.cho_bam = "kn2"
				nv.gio_bam = 0.3
				await create_timer(1.3).timeout
				nv.position = p0
			if OS.has_environment("XA"):      # quái đứng cách đúng bấy nhiêu mét
				q.position = MatCao.san(p0 + H[h] * float(OS.get_environment("XA")))
				q2.position = MatCao.san(p0 + H[h] * float(OS.get_environment("XA")) + Vector3(0.9, 0, 1.2))
			nv.khoa = q
			if nv.gay and OS.has_environment("NHUA"):      # phái Gậy: cây gậy đã lớn sẵn cỡ nào (0-100)
				nv.gay.nhua = float(OS.get_environment("NHUA"))
				nv.gay.lau = 0.0
			nv.noi_luc = 9999.0
			nv.cho_bam = "chem" if k == "j" else "chieu" if k == "k" else "kn" + k
			nv.gio_bam = 0.3
			for i in luc.max() + 1:
				q.nghi = 5.0
				q2.nghi = 5.0
				nv.bat_tu = 1.0
				if k == "j" and i % 6 == 0:
					nv.cho_bam = "chem"
					nv.gio_bam = 0.3
				await physics_frame
				if i in luc:
					await process_frame
					await process_frame
					var im := root.get_texture().get_image()
					im.convert(Image.FORMAT_RGB8)
					var c := im.get_size()
					var gan := OS.has_environment("GAN")      # cắt sát người cho rõ
					im = im.get_region(Rect2i(c / 4, c / 2) if gan else Rect2i(c / 8, c * 3 / 4))
					im.resize(480, 270, Image.INTERPOLATE_BILINEAR)
					to.blit_rect(im, Rect2i(0, 0, 480, 270), Vector2i(480 * luc.find(i), 270 * hang))
			q.queue_free()
			q2.queue_free()
			await create_timer(1.2).timeout
			hang += 1
		to.save_png(OS.get_environment("CHUP") + "/%s_%s.png" % [a[1], k])
	quit()
