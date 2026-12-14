extends SceneTree
## Thử hình hiệu ứng kỹ năng trong game thật và chụp màn hình.
## Chạy (ở thư mục project, cần cửa sổ, không headless):
##   Godot --path . --rendering-driver vulkan -s res://ky_nang/thu_ky_nang.gd -- huyen_hoa_dao phan_giap ...
## Chọn nhân vật: thêm nv=hoa_dai_dao (mặc định nhân vật đang chơi). Chiêu vũ khí (chuoi) ra qua nhân vật như bấm phím.
## Thêm khung=0.06 để chụp dày hơn, so=12 để chụp nhiều khung hơn.
## Ảnh ra: gen_ai/ket_qua/ky_nang/<id>_<n>.png (mỗi chiêu vài khung cách nhau 0.12 giây).
## Thử combo: combo=1,2,3,J,J,4,5 bấm lần lượt ô 1..5 / J, mỗi phím bấm ngay khi nhân vật nhận lệnh (huỷ đuôi chiêu);
##   chụp suốt chuỗi ra combo_<n>.png (cách khung giây, so ảnh).

const KN := preload("res://ky_nang/du_lieu.gd")
const RA := "res://gen_ai/ket_qua/ky_nang/"


func _initialize() -> void:
	_chay()


func _chay() -> void:
	var ids := []
	var nv := ""
	var cach := 0.12
	var so_anh := 8
	var combo := ""
	for a: String in OS.get_cmdline_user_args():
		if a.begins_with("combo="):
			combo = a.substr(6)
		elif a.begins_with("nv="):
			nv = a.substr(3)
		elif a.begins_with("khung="):
			cach = float(a.substr(6))
		elif a.begins_with("so="):
			so_anh = int(a.substr(3))
		else:
			ids.append(a)
	if ids.is_empty():
		for k: String in KN.CHIEU:
			if KN.CHIEU[k].has("kieu"):
				ids.append(k)
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(RA))
	change_scene_to_file("res://main.tscn")
	for i in 90:
		await process_frame
	var main := current_scene
	var nguoi: CharacterBody3D = main.get_node("NhanVat")
	var tran: Node3D = main.get_node("ChienDau")
	if nv != "":
		nguoi._nap_hinh(nv)
	if combo != "":
		await _thu_combo(nguoi, combo, cach, so_anh)
		quit()
		return
	for id: String in ids:
		var du: Dictionary = KN.CHIEU[id]
		# dọn chỗ: quái gần nhất đưa tới trước mặt người
		var ds := get_nodes_in_group("quai")
		nguoi.ngam = Vector3.RIGHT
		var j := 0
		for q: Node3D in ds:
			if q.con_song() and j < 4:
				q.position = nguoi.position + Vector3((4.5 if du.has("chuoi") else 2.2) + j * 0.9, 0, -0.6 + j * 0.5)
				j += 1
		await create_timer(0.2).timeout
		if du.has("chuoi"):
			nguoi.kn.hoc[id] = 3
			nguoi.kn.thanh[0] = id
			nguoi.kn.hoi.erase(id)
			nguoi.mp = nguoi.mp_toi_da
			nguoi._dung_o(0, Vector2.RIGHT)
		else:
			tran.thi_trien(nguoi, id, 3)
		var buff: bool = du.get("kieu", "") == "buff"
		var so: int = so_anh if not buff else 4
		for n in so:
			await create_timer(cach if not buff else 0.4).timeout
			await RenderingServer.frame_post_draw
			root.get_texture().get_image().save_png(RA + "%s_%d.png" % [id, n])
			print("%s #%d: trang_thai=%d buoc=%d khung=%d huong=%s lat=%s anh=%s x=%.2f" % [id, n, nguoi.trang_thai, nguoi.kn_buoc,
				nguoi.khung, nguoi.huong, nguoi.hinh.flip_h, nguoi.kn_anh != null, nguoi.position.x])
		await create_timer(1.2).timeout
	quit()

func _thu_combo(nguoi: CharacterBody3D, combo: String, cach: float, so_anh: int) -> void:
	# bốn con quái đứng thành cụm trước mặt, máu trâu để sống hết chuỗi
	var j := 0
	for q: Node3D in get_nodes_in_group("quai"):
		if q.con_song() and j < 4:
			q.position = nguoi.position + Vector3(4.0 + (j % 2) * 0.9, 0, -0.5 + (j / 2) * 0.9)
			q.mau = 5000.0
			j += 1
	nguoi.ngam = Vector3.RIGHT
	await create_timer(0.3).timeout
	_chup_combo(nguoi, cach, so_anh)
	for p: String in combo.split(","):
		var lenh := "chem" if p == "J" else "o%d" % (int(p) - 1)
		nguoi.kn.hoi.clear()
		nguoi.mp = nguoi.mp_toi_da
		for k in 600:
			nguoi.cho_bam = lenh
			nguoi.gio_bam = 0.35
			await physics_frame
			await physics_frame
			if nguoi.cho_bam == "":
				break
		print("bam %s: trang_thai=%d kn=%s lien_hoan=%d" % [p, nguoi.trang_thai, nguoi.kn_dang, nguoi.lien_hoan])
		await create_timer(0.08).timeout
	await create_timer(cach * so_anh).timeout


func _chup_combo(nguoi: CharacterBody3D, cach: float, so_anh: int) -> void:
	for n in so_anh:
		await create_timer(cach).timeout
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png(RA + "combo_%d.png" % n)
		print("anh %d: trang_thai=%d kn=%s buoc=%d khung=%d lien_hoan=%d x=%.2f" % [n, nguoi.trang_thai, nguoi.kn_dang, nguoi.kn_buoc,
			nguoi.khung, nguoi.lien_hoan, nguoi.position.x])