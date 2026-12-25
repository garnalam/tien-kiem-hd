extends Control
## Bản đồ của map đang đứng: bấm vào bản đồ nhỏ thì mở. Ảnh chụp thẳng từ cảnh 3D bằng một máy quay nhìn chếch từ trên cao,
## chỉ vẽ một lần lúc mở, nên map mới tự có, không cần vẽ ảnh riêng. Mở thì game tạm dừng.
## Dấu trên bản đồ: vòng sáng = chỗ mình đứng; mũi tên vàng / xám + tên = cổng đi được / chưa mở; chấm trắng = người, rê chuột xem tên.
## Bấm ra ngoài, nút đóng, Esc: đóng. M: sang bản đồ thế giới.

const KHUNG := Vector2(1168, 624)
const LE := 20.0                     # khung ăn vào mỗi bên
const CHECH := -52.0                 # góc máy quay chụp
const VANG := Color(1.0, 0.9, 0.62)
const LOI := preload("res://ui/hoi_thoai/loi_thoai.gd")

var hud: Node
var nguoi: Node3D
var sv: SubViewport
var cam: Camera3D
var anh: TextureRect
var tx := {}
var hop_khung: StyleBoxTexture
var hop_bien: StyleBoxTexture
var hop_ten: StyleBoxTexture
var tren: Control                    # lớp dấu, nằm trên ảnh
var mo := false
var hien := 0.0
var gio := 0.0
var chuot := Vector2(-99, -99)


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST
	process_mode = Node.PROCESS_MODE_ALWAYS
	visible = false
	tx.dong = load("res://ui/tui_do/dong.png")
	hop_khung = _hop(_khung_rong(load("res://ui/tui_do/chu_thich.png")), 37, 24)
	hop_bien = _hop(load("res://ui/tui_do/bien_ten.png"), 22, 9)
	hop_ten = _hop(load("res://ui/hoi_thoai/bien_ten.png"), 12, 6)
	anh = TextureRect.new()
	anh.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	anh.texture_filter = TEXTURE_FILTER_LINEAR
	anh.mouse_filter = MOUSE_FILTER_IGNORE
	add_child(anh)
	tren = Control.new()
	tren.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	tren.mouse_filter = MOUSE_FILTER_IGNORE
	tren.draw.connect(_ve_tren)
	add_child(tren)


func _hop(t: Texture2D, ngang: int, doc: int) -> StyleBoxTexture:
	var h := StyleBoxTexture.new()
	h.texture = t
	h.texture_margin_left = ngang
	h.texture_margin_right = ngang
	h.texture_margin_top = doc
	h.texture_margin_bottom = doc
	return h


## Khung chú thích bỏ phần nền bên trong, chỉ còn viền và mây ở bốn góc, để ảnh bản đồ hiện sát viền.
func _khung_rong(t: Texture2D) -> Texture2D:
	var a := t.get_image()
	if a == null or a.is_empty():
		return t
	a = a.duplicate()
	if a.is_compressed():
		a.decompress()
	a.convert(Image.FORMAT_RGBA8)
	var nen := a.get_pixelv(a.get_size() / 2)
	for y in range(10, a.get_height() - 10):
		for x in range(11, a.get_width() - 11):
			var c := a.get_pixel(x, y)
			if absf(c.r - nen.r) + absf(c.g - nen.g) + absf(c.b - nen.b) < 0.16:
				a.set_pixel(x, y, Color(0, 0, 0, 0))
	return ImageTexture.create_from_image(a)


func _o_khung() -> Rect2:
	return Rect2(((size - KHUNG) * 0.5 + Vector2(0, 14)).round(), KHUNG)


func _o_anh() -> Rect2:
	return _o_khung().grow(-LE)


func _o_dong() -> Rect2:
	var k := _o_khung()
	return Rect2(k.end.x - 50, k.position.y - 24, 74, 74)


func mo_ra() -> void:
	if mo or get_tree().paused or get_tree().current_scene == null:
		return
	mo = true
	visible = true
	hien = 0.0
	chuot = Vector2(-99, -99)
	get_tree().paused = true
	ChuyenCanh.chu.visible = false       # câu giới thiệu map đang hiện thì cất đi, khỏi đè lên bản đồ
	_chup()


func dong() -> void:
	if not mo:
		return
	mo = false
	get_tree().paused = false


## Chụp cả map: máy quay thẳng góc, chếch từ phía nam, vừa khít vùng đi lại và mọi cổng.
func _chup() -> void:
	var r := _o_anh()
	if sv == null:
		sv = SubViewport.new()
		sv.positional_shadow_atlas_size = 0
		sv.render_target_update_mode = SubViewport.UPDATE_DISABLED
		add_child(sv)
		cam = Camera3D.new()
		cam.projection = Camera3D.PROJECTION_ORTHOGONAL
		cam.far = 320.0
		cam.rotation_degrees = Vector3(CHECH, 0, 0)
		cam.attributes = CameraAttributesPractical.new()
		cam.environment = hud.cam_nho.environment         # đã bỏ sương, bỏ loá
		cam.cull_mask &= ~hud.LOP_MUI_TEN                 # mũi tên ở cổng đã có dấu riêng trên bản đồ
		sv.add_child(cam)
		cam.current = true
		anh.texture = sv.get_texture()
	sv.size = Vector2i(r.size) * 2
	var a := Vector2(nguoi.gioi_han_min)
	var b := Vector2(nguoi.gioi_han_max)
	var diem: Array[Vector3] = [Vector3(a.x, 0, a.y), Vector3(b.x, 0, a.y), Vector3(a.x, 0, b.y), Vector3(b.x, 0, b.y)]
	for c: Node3D in _cong():
		diem.append(c.global_position + Vector3(0, 2, 0))
	var ngang := cam.basis.x
	var doc := cam.basis.y
	var x0 := INF
	var x1 := -INF
	var y0 := INF
	var y1 := -INF
	for p in diem:
		x0 = minf(x0, p.dot(ngang))
		x1 = maxf(x1, p.dot(ngang))
		y0 = minf(y0, p.dot(doc))
		y1 = maxf(y1, p.dot(doc))
	cam.size = maxf(y1 - y0 + 3.0, (x1 - x0 + 2.0) * r.size.y / r.size.x)
	cam.global_position = ngang * (x0 + x1) * 0.5 + doc * (y0 + y1) * 0.5 + cam.basis.z * 140.0
	sv.render_target_update_mode = SubViewport.UPDATE_ONCE


func _cong() -> Array:
	var goc := get_tree().current_scene.get_node_or_null("Cong")
	return goc.get_children().filter(func(c): return "mui" in c and c.mui != null) if goc else []


## Chỗ trong map -> chỗ trên màn hình.
func cho_tren_ban_do(p: Vector3) -> Vector2:
	var r := _o_anh()
	return r.position + cam.unproject_position(p) / Vector2(sv.size) * r.size


func _process(delta: float) -> void:
	gio += delta
	hien = move_toward(hien, 1.0 if mo else 0.0, delta * (4.0 if mo else 6.0))
	if not mo and hien <= 0.0:
		visible = false
		return
	modulate.a = ease(hien, -2.0)
	var r := _o_anh()
	anh.position = r.position
	anh.size = r.size
	queue_redraw()
	tren.queue_redraw()


func _input(e: InputEvent) -> void:
	if not mo:
		return
	if e is InputEventKey:
		if e.pressed and not e.echo:
			if e.physical_keycode == KEY_ESCAPE:
				dong()
			elif e.physical_keycode == KEY_M:
				_sang_the_gioi()
		get_viewport().set_input_as_handled()
	elif e is InputEventMouseMotion:
		chuot = e.position
	elif e is InputEventMouseButton:
		if e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
			chuot = e.position
			if _o_the_gioi().has_point(e.position):
				_sang_the_gioi()
			elif _o_dong().has_point(e.position) or not _o_khung().has_point(e.position):
				dong()
		get_viewport().set_input_as_handled()


func _sang_the_gioi() -> void:
	dong()
	hien = 0.0
	hud.the_gioi.mo_ra()


func _o_the_gioi() -> Rect2:
	var k := _o_khung()
	return Rect2(k.end.x - 262, k.end.y - 50, 232, 36)


# ---------------- vẽ ----------------

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, size), Color(0.04, 0.02, 0.04, 0.72))
	draw_rect(_o_anh(), Color(0.10, 0.05, 0.05))


func _hop_x2(h: StyleBoxTexture, r: Rect2, mau := Color.WHITE) -> void:
	tren.draw_set_transform(r.position, 0, Vector2(2, 2))
	h.modulate_color = mau
	tren.draw_style_box(h, Rect2(Vector2.ZERO, r.size / 2.0))
	tren.draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)


func _ve_tren() -> void:
	if cam == null:
		return
	var k := _o_khung()
	var r := _o_anh()
	# Trung Châu: ngoài tường thành chỉ là nền cỏ trống hoặc map bên cạnh, che đi
	if hud.vung == 1:
		var x0 := clampf(cho_tren_ban_do(Vector3(nguoi.gioi_han_min.x - 2.6, 0, 0)).x, r.position.x, r.end.x)
		var x1 := clampf(cho_tren_ban_do(Vector3(nguoi.gioi_han_max.x + 2.6, 0, 0)).x, r.position.x, r.end.x)
		tren.draw_rect(Rect2(r.position, Vector2(x0 - r.position.x, r.size.y)), Color(0.10, 0.05, 0.05))
		tren.draw_rect(Rect2(x1, r.position.y, r.end.x - x1, r.size.y), Color(0.10, 0.05, 0.05))
	# người trong map
	var ten_tro := ""
	var cho_tro := Vector2.ZERO
	var gan := 16.0
	for n: Node3D in get_tree().get_nodes_in_group("nguoi_cho"):
		if not n.is_visible_in_tree():
			continue
		var p := cho_tren_ban_do(n.global_position + Vector3(0, 2.6, 0))
		if not r.grow(-8).has_point(p):
			continue
		tren.draw_circle(p, 4.5, Color(0.12, 0.05, 0.05, 0.9))
		tren.draw_circle(p, 3.0, Color(1.0, 0.97, 0.88))
		if p.distance_to(chuot) < gan:
			gan = p.distance_to(chuot)
			ten_tro = str(LOI.cua(n).get("ten", ""))
			cho_tro = p
	# cổng: mũi tên + tên map
	var c0 := cho_tren_ban_do(nguoi.global_position)
	var da := [Rect2(c0 - Vector2(18, 18), Vector2(36, 34))]      # chỗ đã có dấu: tên cổng tránh ra
	var cong := _cong()
	cong.sort_custom(func(x, y): return x.khoa == "" and y.khoa != "")
	for c: Node3D in cong:
		var mo_duoc: bool = c.khoa == ""
		var p := cho_tren_ban_do(c.global_position)
		p = p.clamp(r.position + Vector2(18, 20), r.end - Vector2(18, 20))
		var s := (1.5 + 0.14 * sin(gio * 4.0)) if mo_duoc else 1.3
		var pts := PackedVector2Array()
		var goc: float = hud._goc_huong(c.ra)
		for q: Vector2 in hud.HINH_MUI:
			pts.append(p + q.rotated(goc) * s)
		tren.draw_polyline(pts + PackedVector2Array([pts[0]]), hud.VIEN, 5.0)
		tren.draw_colored_polygon(pts, hud.MAU_MO if mo_duoc else hud.MAU_KHOA)
		# tên đặt về phía trong map, không ra ngoài khung, không đè lên tên khác
		var w := _rong(c.chu.text) + 32.0
		var o := Rect2(p.x - w * 0.5, p.y - 48.0 if c.ra.z > 0.0 else p.y + 16.0, w, 32)
		if c.ra.x != 0.0:
			o.position.y = p.y + 16.0
		o.position.x = clampf(o.position.x, r.position.x + 4, r.end.x - w - 4)
		for lan in 2:
			for v: Rect2 in da:
				if v.grow(2).intersects(o):
					o.position.y = v.position.y - 36.0 if c.ra.z > 0.0 else v.end.y + 4.0
		o.position = o.position.round()
		da.append(o)
		_hop_x2(hop_ten, o, Color.WHITE if mo_duoc else Color(0.72, 0.70, 0.76))
		_chu(o.position + Vector2(0, 21), c.chu.text, VANG if mo_duoc else Color(0.86, 0.84, 0.9), w)
	# mình đang đứng
	var c := cho_tren_ban_do(nguoi.global_position)
	for j in 2:
		var t := fmod(gio * 0.8 + j / 2.0, 1.0)
		tren.draw_arc(c, 8.0 + t * 24.0, 0, TAU, 32, Color(1.0, 0.85, 0.35, (1.0 - t) * 0.9), 3.0)
	var pts := PackedVector2Array()
	for q: Vector2 in [Vector2(0, -9), Vector2(6, 6), Vector2(0, 2.5), Vector2(-6, 6)]:
		pts.append(c + q.rotated(hud.goc_mui) * 1.6)
	tren.draw_polyline(pts + PackedVector2Array([pts[0]]), hud.VIEN, 5.0)
	tren.draw_colored_polygon(pts, Color(1.0, 0.36, 0.22))
	if ten_tro != "":
		var w := _rong(ten_tro) + 32.0
		var o := Rect2((cho_tro + Vector2(-w * 0.5, -42)).round(), Vector2(w, 32))
		o.position = o.position.clamp(r.position, r.end - o.size)
		_hop_x2(hop_ten, o)
		_chu(o.position + Vector2(0, 21), ten_tro, Color(1.0, 0.97, 0.88), w)
	# khung, biển tên, nút
	hop_khung.draw_center = false
	_hop_x2(hop_khung, k)
	var ten: String = hud.ten_ban_do()
	var wt := maxf(_rong(ten, 24) + 110.0, 260.0)
	var bt := Rect2(Vector2(k.get_center().x - wt * 0.5, k.position.y - 34).round(), Vector2(wt, 58))
	_hop_x2(hop_bien, bt)
	_chu(bt.position + Vector2(0, 38), ten, VANG, wt, 24)
	var d := _o_dong()
	tren.draw_set_transform(d.get_center(), 0, Vector2(2, 2) * (1.1 if d.has_point(chuot) else 1.0))
	tren.draw_texture(tx.dong, -tx.dong.get_size() / 2.0)
	tren.draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	var g := _o_the_gioi()
	_hop_x2(hop_ten, g, Color(1.25, 1.2, 1.05) if g.has_point(chuot) else Color.WHITE)
	_chu(g.position + Vector2(0, 23), "Bản đồ thế giới (M)", VANG, g.size.x)


func _co(co: int) -> int:
	return preload("res://ui/phong_chu/chu.gd").co(co)


func _rong(t: String, co := 14) -> float:
	return ceilf(get_theme_default_font().get_string_size(t, HORIZONTAL_ALIGNMENT_LEFT, -1, _co(co)).x / 2.0) * 2.0


func _chu(p: Vector2, t: String, mau: Color, rong: float, co := 14) -> void:
	var f := get_theme_default_font()
	tren.draw_string_outline(f, p, t, HORIZONTAL_ALIGNMENT_CENTER, rong, _co(co), 6, Color(0.22, 0.06, 0.04))
	tren.draw_string(f, p, t, HORIZONTAL_ALIGNMENT_CENTER, rong, _co(co), mau)
