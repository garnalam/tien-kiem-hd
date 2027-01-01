extends Control
## Hộp thoại NPC (bản phác gen_ai/dau_vao/ui/hoi_thoai_1.png). Đồ vẽ PixelLab ở ui/hoi_thoai/, vẽ x2.
## Đến gần người trong chợ: hiện biển "E  Nói chuyện" trên đầu; bấm E hoặc Enter (hoặc bấm chuột vào người) để nói chuyện.
## Trong hộp thoại: E / Space / Enter / chuột trái sang trang (đang chạy chữ thì hiện hết ngay);
## lựa chọn: W/S hoặc mũi tên, 1-4, rê chuột; Esc đóng.

const D := "res://ui/hoi_thoai/"
const LOI := preload("res://ui/hoi_thoai/loi_thoai.gd")
const HN := preload("res://ui/than_mat/hoi_nhoc.gd")      # Hội Nhóc: thêm câu cho các bé con; câu "hn:<k>" do nó xử lý
const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")    # nhiệm vụ chính của nhân vật; câu "nv:<k>" do nó xử lý
const DX := preload("res://ui/hoi_thoai/di_xe.gd")        # đi xe sang vùng khác; câu "xe:<k>"
const KHUNG := Vector2(32, 506)            # góc khung trên màn hình 1280x720 (khung 608x104 vẽ x2)
const CHU_X := 400.0                       # chữ thoại bắt đầu sau chân dung
const RONG_CHU := 760.0
const TOC_CHU := 42.0                      # chữ mỗi giây
const GAN := 2.4                           # đứng trong khoảng này thì nói chuyện được
const KEM := Color(0.36, 0.2, 0.12)        # màu chữ trên giấy
const VANG := Color(1.0, 0.9, 0.62)

var nguoi: Node3D                          # nhân vật chính
var hud: CanvasItem                        # HUD: mờ đi khi đang nói chuyện
var tx := {}
var hop := {}
var npc: Node3D                            # người đang nói chuyện
var gan_nhat: Node3D                       # người đứng gần (hiện biển E)
var bien_hien := 0.0
var du_lieu: Dictionary
var doan: Dictionary
var trang := 0
var chu_hien := 0.0
var hien := 0.0                            # 0 = đóng, 1 = mở hẳn
var mo := false
var chon := 0
var chon_hien := 0.0                       # các nút trả lời trượt vào
var gio := 0.0
var cd: Texture2D
## Chân dung bè ngang (đeo đàn, cầm giáo) lùi sang trái để không đè lên tên.
var cd_lui := 0.0
var ten_noi := ""                          # người đang nói ở trang này (hai người nói qua lại trong một đoạn)
var cd_goc: Texture2D                      # chân dung của người mình bắt chuyện
static var _cd_nv := {}


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST
	process_mode = Node.PROCESS_MODE_ALWAYS
	for n in ["khung", "nut", "nut_chon", "bien_ten", "mui_ten", "may"]:
		tx[n] = load(D + n + ".png")
	for n in ["tui_tien", "noi_chuyen", "tam_biet", "nhiem_vu", "ti_thi", "tang_qua", "hoi", "nau_an"]:
		tx["bt_" + n] = load(D + "bt_" + n + ".png")
	hop.nut = _hop(tx.nut, 14, 7)
	hop.nut_chon = _hop(tx.nut_chon, 14, 8)
	hop.bien = _hop(tx.bien_ten, 12, 6)


func _hop(t: Texture2D, ngang: int, doc: int) -> StyleBoxTexture:
	var h := StyleBoxTexture.new()
	h.texture = t
	h.texture_margin_left = ngang
	h.texture_margin_right = ngang
	h.texture_margin_top = doc
	h.texture_margin_bottom = doc
	return h


func dang_mo() -> bool:
	return mo or hien > 0.0


## Bắt chuyện với một người trong chợ.
func noi(ai: Node3D) -> void:
	if mo or get_tree().paused:
		return
	if ai.has_method("bam_e"):      # vật bấm E để dùng (khánh đá), không phải người
		ai.bam_e(nguoi)
		return
	mo_thoai(ai, NV.loi(ai, HN.loi(ai, DX.loi(ai, LOI.cua(ai.get_meta("hn_goc", ai))))))      # bé đang trốn thì lấy lời của bé thật


## Mở hộp thoại với lời cho sẵn {ten, cd, goc: đoạn thoại, ...}.
func mo_thoai(ai: Node3D, dl: Dictionary) -> void:
	npc = ai
	du_lieu = dl
	cd_goc = HN.chan_dung(ai, _anh_cd(str(dl.cd)))
	mo = true
	if nguoi:
		nguoi.set_meta("dang_noi", true)
	if ai.has_method("bat_dau_noi") and nguoi:
		ai.bat_dau_noi(nguoi.global_position)
	_sang_doan("goc")


func dong() -> void:
	if not mo:
		return
	mo = false
	if npc and npc.has_method("het_noi"):
		npc.het_noi()
	if nguoi:
		nguoi.remove_meta("dang_noi")


func _sang_doan(k: String) -> void:
	if k.begins_with("@"):               # việc phải làm chứ không phải đoạn thoại (Phu Xe: "@di_xa", "@ve")
		var ai := npc
		dong()
		if ai and ai.has_method("lam"):
			ai.lam(k, hud)
		return
	var xu_ly: GDScript = {"hn:": HN, "nv:": NV, "xe:": DX}.get(k.left(3))
	if xu_ly:
		var d: Dictionary = xu_ly.doan(k.substr(3), npc)
		if d.is_empty():
			dong()
			return
		doan = d
	elif k == "" or not du_lieu.has(k):
		dong()
		return
	else:
		doan = du_lieu[k]
	trang = 0
	chu_hien = 0.0
	chon = 0
	chon_hien = 0.0
	_doi_vai()


## Trang là chữ (người mình bắt chuyện nói) hoặc [tên, chữ] (người khác nói, thường là nhân vật chính).
func _cau() -> String:
	var t: Variant = doan.loi[trang]
	return str(t[1]) if t is Array else str(t)


func _doi_vai() -> void:
	var t: Variant = doan.loi[trang]
	ten_noi = str(t[0]) if t is Array else str(du_lieu.ten)
	var c := cd_goc
	if t is Array and ten_noi != str(du_lieu.ten):
		var k: String = NV.vai().get(ten_noi, "")
		c = _anh_cd(k) if k != "" else null
	if c != cd:
		cd = c
		cd_lui = 28.0 if cd and cd.get_image().get_used_rect().end.x >= 156 else 0.0


## Chân dung theo khoá; "@<bộ hình>" = cắt nửa người từ hình nhân vật chơi được (chưa có chân dung vẽ riêng), phóng gấp ba.
func _anh_cd(k: String) -> Texture2D:
	if not k.begins_with("@"):
		return load(D + "cd_" + k + ".png")
	if not _cd_nv.has(k):
		var a: Image = load("res://nhan_vat/%s_di_chuyen.png" % k.substr(1)).get_image()
		if a.is_compressed():
			a.decompress()
		a.convert(Image.FORMAT_RGBA8)
		var o := a.get_height() / 9
		var than := a.get_region(Rect2i(0, o, o, o))      # khung đầu của hàng đứng nhìn xuống
		var dau_y := than.get_region(Rect2i(o / 2 - 8, 0, 16, o)).get_used_rect().position.y      # đỉnh đầu, không tính vũ khí nhô cao hơn đầu
		var m := than.get_region(Rect2i(o / 2 - 26, maxi(dau_y - 2, 0), 53, 46))
		m.resize(159, 138, Image.INTERPOLATE_NEAREST)
		var ra := Image.create(160, 140, false, Image.FORMAT_RGBA8)
		ra.blit_rect(m, Rect2i(0, 0, 159, 138), Vector2i(0, 2))
		_cd_nv[k] = ImageTexture.create_from_image(ra)
	return _cd_nv[k]


func _trang_cuoi() -> bool:
	return trang >= doan.loi.size() - 1


func _het_chu() -> bool:
	return chu_hien >= _cau().length()


func _bam_tiep() -> void:
	if not _het_chu():
		chu_hien = 9999.0
	elif not _trang_cuoi():
		trang += 1
		chu_hien = 0.0
		_doi_vai()
	elif doan.chon.size() > 0:
		_tra_loi(chon)
	else:
		_sang_doan(str(doan.get("sau", "")))      # "" = đóng


func _tra_loi(i: int) -> void:
	if not _het_chu() or not _trang_cuoi() or i >= doan.chon.size():
		return
	_sang_doan(String(doan.chon[i][2]))


func _process(delta: float) -> void:
	gio += delta
	hien = move_toward(hien, 1.0 if mo else 0.0, delta * 4.0)
	if hud:
		hud.modulate.a = 1.0 - hien * 0.85
	var mq := get_viewport().get_camera_3d()
	if mq and mq.get("nut") is CanvasItem:
		mq.nut.modulate.a = 1.0 - hien          # nút góc nhìn cũng ẩn khi nói chuyện
	if mo:
		var cu := int(chu_hien)
		chu_hien += delta * TOC_CHU
		if _het_chu() and _trang_cuoi():
			chon_hien += delta
		if int(chu_hien) != cu:
			pass
	_tim_nguoi_gan(delta)
	queue_redraw()


func _tim_nguoi_gan(delta: float) -> void:
	var gan: Node3D = null
	if nguoi and not mo and not get_tree().paused and is_instance_valid(nguoi):
		var nho := GAN
		for n: Node3D in get_tree().get_nodes_in_group("nguoi_cho"):
			var d := n.global_position - nguoi.global_position
			if absf(d.y) > 3.0:      # người đứng dưới chân tường, mình ở trên mặt tường
				continue
			d.y = 0.0
			var them: Variant = n.get("xa_them")
			var xa: float = d.length() - (float(them) if them != null else 0.0)
			if xa < nho:
				nho = xa
				gan = n
	if gan != gan_nhat and gan != null:
		bien_hien = 0.0
	if gan:
		gan_nhat = gan
	bien_hien = move_toward(bien_hien, 1.0 if gan else 0.0, delta * 5.0)


func _input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo:
		var k: int = e.physical_keycode
		if not mo:
			if k in [KEY_E, KEY_ENTER, KEY_KP_ENTER] and bien_hien > 0.3 and gan_nhat and not get_tree().paused and not nguoi.has_meta("dang_noi") and not nguoi.has_meta("giu_e"):      # phím E đang dành cho việc khác (cõng người), đang xem cảnh dựng sẵn, đang đếm vào trận thì thôi
				noi(gan_nhat)
				get_viewport().set_input_as_handled()
			return
		var co_chon: bool = _het_chu() and _trang_cuoi() and doan.chon.size() > 0
		match k:
			KEY_E, KEY_SPACE, KEY_ENTER, KEY_KP_ENTER:
				_bam_tiep()
			KEY_ESCAPE:
				dong()
			KEY_W, KEY_UP:
				if co_chon:
					chon = (chon - 1 + doan.chon.size()) % doan.chon.size()
			KEY_S, KEY_DOWN:
				if co_chon:
					chon = (chon + 1) % doan.chon.size()
			KEY_1, KEY_2, KEY_3, KEY_4:
				if co_chon:
					_tra_loi(k - KEY_1)
		get_viewport().set_input_as_handled()      # đang nói chuyện: không cho nhân vật chạy / đánh
	elif e is InputEventMouseMotion and mo:
		var i := _nut_duoi(e.position)
		if i >= 0:
			chon = i
	elif e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		if mo:
			var i := _nut_duoi(e.position)
			if i >= 0:
				_tra_loi(i)
			else:
				_bam_tiep()
			get_viewport().set_input_as_handled()
		elif bien_hien > 0.3 and gan_nhat and _o_bien().has_point(e.position):
			noi(gan_nhat)
			get_viewport().set_input_as_handled()


# ---------------- vẽ ----------------

func _o_nut(i: int) -> Rect2:
	var n: int = doan.chon.size()
	return Rect2(Vector2(856, KHUNG.y - 14 - (n - i) * 54), Vector2(384, 46))


func _nut_duoi(p: Vector2) -> int:
	if not mo or not (_het_chu() and _trang_cuoi()):
		return -1
	for i in doan.chon.size():
		if _o_nut(i).has_point(p):
			return i
	return -1


func _o_bien() -> Rect2:
	if not gan_nhat:
		return Rect2()
	var mq := get_viewport().get_camera_3d()
	if not mq:
		return Rect2()
	var cao: Variant = gan_nhat.get("cao_bien")
	var p := mq.unproject_position(gan_nhat.global_position + Vector3(0, float(cao) if cao != null else 3.3, 0))
	return Rect2(p - Vector2(110, 40), Vector2(220, 36))


func _draw() -> void:
	_ve_bien()
	if hien <= 0.0 or doan.is_empty():
		return
	var e := ease(hien, -2.0)
	# nền tối dần ở nửa dưới cho chữ nổi
	for i in 12:
		draw_rect(Rect2(0, 420 + i * 25, 1280, 25), Color(0, 0, 0, 0.035 * i * e))
	var lech := Vector2(0, (1.0 - e) * 70.0)
	var mau := Color(1, 1, 1, e)
	# mây vàng phía sau chân dung, trôi nhẹ
	var m: Texture2D = tx.may
	draw_set_transform(Vector2(6 + sin(gio * 0.7) * 4.0, 430 + sin(gio * 1.3) * 3.0) + lech, 0, Vector2(2, 2))
	draw_texture(m, Vector2.ZERO, Color(1, 1, 1, 0.9 * e))
	# khung
	draw_set_transform(KHUNG + lech, 0, Vector2(2, 2))
	draw_texture(tx.khung, Vector2.ZERO, mau)
	# chân dung: trượt từ trái, thở nhẹ; đang nói thì nhún theo chữ
	if cd:
		var dang_noi := not _het_chu()
		var nhun := sin(gio * 2.2) * 1.0 + (absf(sin(gio * 14.0)) * 1.0 if dang_noi else 0.0)
		var cp := Vector2(36 - cd_lui - (1.0 - e) * 120.0, 412 - nhun * 2.0) + Vector2(0, lech.y * 0.4)
		draw_set_transform(cp, 0, Vector2(2, 2))
		draw_texture_rect_region(cd, Rect2(0, 0, 160, 140 + nhun), Rect2(0, 0, 160, 140 + nhun), mau)
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	# tên trên biển đỏ của khung
	_chu(KHUNG + lech + Vector2(270, 41), ten_noi, 24, Color(VANG, e), 236, HORIZONTAL_ALIGNMENT_CENTER, true)
	# chữ thoại chạy dần
	var loi := _cau()
	var f := get_theme_default_font()
	var so := mini(int(chu_hien), loi.length())
	draw_multiline_string(f, Vector2(CHU_X, 590) + lech, loi.substr(0, so), HORIZONTAL_ALIGNMENT_LEFT, RONG_CHU, 24, 3,
			Color(KEM, e), TextServer.BREAK_MANDATORY | TextServer.BREAK_WORD_BOUND)
	# mũi tên nhún: còn trang sau hoặc chờ bấm
	if _het_chu() and not (_trang_cuoi() and doan.chon.size() > 0):
		var y := 664.0 + absf(sin(gio * 4.0)) * 6.0
		draw_set_transform(Vector2(1146, y) + lech, 0, Vector2(2, 2))
		draw_texture(tx.mui_ten, Vector2.ZERO, mau)
		draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	# các câu trả lời
	if _het_chu() and _trang_cuoi():
		for i in doan.chon.size():
			_ve_nut(i, e)


func _ve_nut(i: int, e: float) -> void:
	var c: Array = doan.chon[i]
	var t := clampf((chon_hien - i * 0.08) * 5.0, 0.0, 1.0)
	if t <= 0.0:
		return
	var t2 := ease(t, -2.0)
	var o := _o_nut(i)
	o.position.x += (1.0 - t2) * 140.0
	var dang := i == chon
	if dang:
		o.position.x -= 10.0
	var a := t2 * e
	draw_set_transform(o.position, 0, Vector2(2, 2))
	var h: StyleBoxTexture = hop.nut_chon if dang else hop.nut
	h.modulate_color = Color(1, 1, 1, a) * (Color(1.0 + 0.15 * sin(gio * 5.0), 1.0, 1.0, 1.0) if dang else Color.WHITE)
	draw_style_box(h, Rect2(Vector2.ZERO, o.size / 2.0))
	var bt: Texture2D = tx.get("bt_" + str(c[0]), tx.bt_noi_chuyen)
	var nhay := sin(gio * 6.0) * 1.0 if dang else 0.0
	draw_texture(bt, Vector2(12, 1.5 + nhay), Color(1, 1, 1, a))
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	_chu(o.position + Vector2(96, 31), str(c[1]), 24, Color(VANG if dang else Color(0.96, 0.88, 0.74), a), 270,
			HORIZONTAL_ALIGNMENT_LEFT, true)
	# lấp lánh chạy qua nút đang chọn
	if dang:
		var x := fmod(gio * 260.0, o.size.x + 120.0) - 60.0
		for k in 3:
			var xx := o.position.x + x - k * 6.0
			if xx > o.position.x + 14 and xx < o.end.x - 14:
				draw_line(Vector2(xx, o.position.y + 8), Vector2(xx - 10, o.end.y - 8), Color(1, 0.95, 0.7, 0.35 * a / (k + 1)), 3.0)


## Biển "E  Nói chuyện" trên đầu người đứng gần.
func _ve_bien() -> void:
	if bien_hien <= 0.0 or not gan_nhat or not is_instance_valid(gan_nhat):
		return
	var r := _o_bien()
	if r.size == Vector2.ZERO:
		return
	var a := ease(bien_hien, -2.0)
	r.position.y += sin(gio * 3.0) * 3.0 + (1.0 - a) * 10.0
	draw_set_transform(r.position, 0, Vector2(2, 2))
	var h: StyleBoxTexture = hop.bien
	h.modulate_color = Color(1, 1, 1, a)
	draw_style_box(h, Rect2(Vector2.ZERO, r.size / 2.0))
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	var chu: Variant = gan_nhat.get("chu_bien")
	_chu(r.position + Vector2(0, 25), String(chu) if chu != null else "E  Nói chuyện", 24, Color(VANG, a), r.size.x, HORIZONTAL_ALIGNMENT_CENTER, true)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := HORIZONTAL_ALIGNMENT_LEFT, vien := false) -> void:
	var f := get_theme_default_font()
	var c := co
	while c > 12 and f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, c).x > rong:
		c -= 12
	if vien:
		draw_string_outline(f, p, chu, can, rong, c, 6, Color(0.24, 0.06, 0.04, mau.a))
	draw_string(f, p, chu, can, rong, c, mau)
