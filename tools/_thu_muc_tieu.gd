extends SceneTree
## Thử nhắm quái: giữ mục tiêu giữa các đòn, Tab khoá / đổi, Q bỏ khoá, đủ 20 nhân vật. Không cửa sổ.
## Chạy: Godot --headless --path . -s tools/_thu_muc_tieu.gd     (có dòng SAI hoặc mã thoát 1 là hỏng)
## Chụp hình: Godot --path . --rendering-driver vulkan -s tools/_thu_muc_tieu.gd -- chup <thư mục> [cảnh.tscn]

const QUAI := preload("res://chien_dau/quai.gd")
var nv: Node
var sai := 0
var dung_ := 0


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var canh := "res://canh/trung_chau/quang_truong/quang_truong.tscn"
	if a.size() > 2:
		canh = a[2]
	change_scene_to_file(canh)
	_chay(a)


func _phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = k
	e.keycode = k
	e.pressed = bam
	Input.parse_input_event(e)


func _bam(k: Key) -> void:
	_phim(k, true)
	_phim(k, false)
	Input.flush_buffered_events()     # phím tới ngay, không đợi khung hình sau


func _cho(n: int) -> void:
	for i in n:
		await physics_frame


func _kiem(ten: String, dat: bool) -> void:
	if dat:
		dung_ += 1
	else:
		sai += 1
		print("SAI: ", ten)


func _tha(v: Vector3, loai := "coc") -> Node3D:
	var q := QUAI.new()
	q.loai = loai
	q.tran = nv.tran
	q.nguoi = nv
	q.position = nv.position + v
	nv.tran.add_child(q)
	q.mau = 50000.0
	q.troi = 9999.0                   # trói chân: đứng yên, không đánh
	return q


func _don_quai() -> void:
	for q in get_nodes_in_group("quai"):
		q.free()


## Về đứng yên, sẵn sàng ra đòn.
func _nghi() -> void:
	nv.trang_thai = nv.THUONG
	nv._doi(nv.THUONG)
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	nv.position = goc
	nv.dung = 0.0
	nv.cho_bam = ""
	nv.gio_noi = 0.0
	nv.hoi_chieu = 0.0
	nv.noi_luc = 100.0
	nv.bat_tu = 9.0
	nv.phan_cong = 0.0
	nv.hoi_kn[nv.bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]

var goc := Vector3.ZERO


func _chay(a: PackedStringArray) -> void:
	while current_scene == null or current_scene.get_node_or_null("NhanVat") == null or current_scene.get_node("NhanVat").tran == null:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	await _cho(10)
	goc = nv.position
	if a.size() > 1 and a[0] == "chup":
		await _chup(a[1])
		quit()
		return
	nv.gioi_han_min = Vector2(-200, -200)
	nv.gioi_han_max = Vector2(200, 200)
	nv.collision_mask = 0
	nv.collision_layer = 0
	nv._nap_hinh("kim_kiem_nam")
	_nghi()
	_don_quai()
	_kiem("chưa có quái thì không có mục tiêu", nv.muc_tieu() == null)
	_bam(KEY_TAB)
	await _cho(2)
	_kiem("Tab lúc không có quái không khoá gì", nv.khoa == null)

	var A := _tha(Vector3(2.0, 0, 0))
	var B := _tha(Vector3(4.2, 0, 0.6))
	var C := _tha(Vector3(-3.0, 0, 0))
	var D := _tha(Vector3(0, 0, -5.5))
	# tự nhắm và giữ mục tiêu
	_bam(KEY_J)
	await _cho(3)
	_kiem("J tự nhắm con gần nhất", nv.dich == A)
	_nghi()
	C.position = goc + Vector3(-1.2, 0, 0)
	_bam(KEY_J)
	await _cho(3)
	_kiem("có con khác lại gần hơn vẫn giữ con cũ", nv.dich == A)
	_nghi()
	_phim(KEY_A, true)
	await _cho(1)
	_bam(KEY_J)
	await _cho(3)
	_phim(KEY_A, false)
	_kiem("bấm hướng ngược lại thì sang con phía đó", nv.dich == C)
	_nghi()
	await _cho(60)
	_kiem("1 giây sau vẫn nhớ", nv.muc_tieu() == C)
	await _cho(140)
	_kiem("hơn 3 giây không đánh thì quên", nv.muc_tieu() == null)
	C.position = goc + Vector3(-3.0, 0, 0)

	# Tab
	_nghi()
	var qua: Array = []
	for i in 4:
		_bam(KEY_TAB)
		await _cho(2)
		_kiem("Tab lần %d có khoá" % (i + 1), nv.khoa != null)
		qua.append(nv.khoa)
	_kiem("Tab đi từ gần tới xa, đủ 4 con", qua == [A, C, B, D])
	_bam(KEY_TAB)
	await _cho(2)
	_kiem("hết vòng thì quay lại con gần nhất", nv.khoa == A)
	_bam(KEY_TAB)
	await _cho(2)
	_kiem("vòng hai đi tiếp", nv.khoa == C)
	_phim(KEY_D, true)
	await _cho(1)
	_bam(KEY_J)
	await _cho(3)
	_phim(KEY_D, false)
	_kiem("đang khoá: bấm hướng khác vẫn đánh con khoá", nv.dich == C and nv.ngam.x < -0.9)
	_nghi()
	nv.khoa = D
	_bam(KEY_J)
	await _cho(3)
	_kiem("con khoá ngoài tầm J: đánh con trong tầm, vẫn giữ khoá", nv.dich != D and nv.dich != null and nv.khoa == D)
	_nghi()
	_bam(KEY_Q)
	await _cho(2)
	_kiem("Q bỏ khoá", nv.khoa == null and nv.muc_tieu() == null)

	# mất mục tiêu
	nv.khoa = B
	B.position = goc + Vector3(17, 0, 0)
	await _cho(2)
	_kiem("chạy quá 16 m thì bỏ khoá", nv.khoa == null)
	nv.khoa = A
	nv.dich = A
	A.trang_thai = QUAI.CHET
	await _cho(2)
	_kiem("con khoá chết thì bỏ khoá", nv.khoa == null and nv.muc_tieu() == null)
	nv.khoa = C
	nv.dich = C
	nv.da_chon.assign([C, D])
	C.free()
	_kiem("con khoá bị xoá: muc_tieu không lỗi", nv.muc_tieu() == null)
	_bam(KEY_TAB)
	await _cho(3)
	_kiem("Tab sau khi con cũ bị xoá", nv.khoa == D)
	_bam(KEY_TAB)
	await _cho(2)
	_kiem("chỉ còn một con thì Tab vẫn giữ nó", nv.khoa == D)

	# ô bấm trên HUD
	var hud: Control = nv.tran.bang
	await _cho(30)
	_kiem("có quái thì hiện ô đổi mục tiêu", hud.nut_doi.visible)
	hud.nut_bo.pressed.emit()
	_kiem("bấm ô Q bỏ khoá", nv.khoa == null)
	hud.nut_doi.pressed.emit()
	_kiem("bấm ô Tab khoá con gần nhất", nv.khoa == D)

	# 20 nhân vật: J, K, chiêu 1-5 đều nhắm con đã khoá dù có con khác gần hơn
	for bo: String in nv.BO_HINH:
		_don_quai()
		nv._nap_hinh(bo)
		_nghi()
		var gan := _tha(Vector3(1.8, 0, 0))
		var xa := _tha(Vector3(-3.6, 0, 0.8))
		for k: Key in [KEY_J, KEY_K, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]:
			_nghi()
			nv.dich = null
			nv.khoa = xa
			_bam(k)
			await _cho(3)
			_kiem("%s phím %s nhắm con đang khoá" % [bo, OS.get_keycode_string(k)], nv.trang_thai != nv.THUONG and nv.dich == xa and nv.ngam.x < -0.9)
			if k != KEY_J and k != KEY_K:
				_kiem("%s chiêu %s nhận đúng con" % [bo, OS.get_keycode_string(k)], is_instance_valid(nv.chieu_nay) and nv.chieu_nay.dich == xa)
			if is_instance_valid(nv.chieu_nay):
				nv.chieu_nay.queue_free()
			_kiem("con gần còn đó", is_instance_valid(gan))
	_nghi()
	nv.khoa = get_nodes_in_group("quai")[0]
	nv.trang_thai = nv.CHET
	await _cho(2)
	_kiem("mình gục thì bỏ khoá", nv.khoa == null)
	print("ĐẠT ", dung_, " · SAI ", sai)
	quit(1 if sai else 0)


func _luu(thu_muc: String, ten: String) -> void:
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png(thu_muc.path_join(ten + ".png"))


func _chup(thu_muc: String) -> void:
	_don_quai()
	_nghi()
	_tha(Vector3(2.4, 0, 0.6))
	_tha(Vector3(-3.2, 0, 1.0), "soi")
	_tha(Vector3(5.6, 0, -1.5), "bo_hoang")
	for q in get_nodes_in_group("quai"):
		q.troi = 0.0                  # cho quái chạy vài nhịp để hình đứng đúng độ cao rồi mới trói
	await _cho(4)
	for q in get_nodes_in_group("quai"):
		q.troi = 9999.0
	await _cho(30)
	_bam(KEY_J)
	await _cho(45)
	await _luu(thu_muc, "1_tu_nham")
	for i in 3:
		_bam(KEY_TAB)
		await _cho(40)
		await _luu(thu_muc, "%d_tab" % (i + 2))
	# bấm chuột thật vào ô Tab rồi ô Q
	var hud: Control = nv.tran.bang
	for nut: Button in [hud.nut_doi, hud.nut_bo]:
		var cu: Node3D = nv.khoa
		var cho: Vector2 = root.get_final_transform() * nut.get_global_rect().get_center()
		var di := InputEventMouseMotion.new()
		di.position = cho
		di.global_position = cho
		Input.parse_input_event(di)
		await _cho(4)
		for bam in [true, false]:
			var e := InputEventMouseButton.new()
			e.button_index = MOUSE_BUTTON_LEFT
			e.button_mask = MOUSE_BUTTON_MASK_LEFT if bam else 0
			e.pressed = bam
			e.position = cho
			e.global_position = cho
			Input.parse_input_event(e)
			await _cho(4)
		print("chuột bấm ", nut.tooltip_text, ": đổi = ", nv.khoa != cu, ", còn khoá = ", nv.khoa != null)
		await _cho(30)
		await _luu(thu_muc, "chuot_" + ("tab" if nut == hud.nut_doi else "q"))
