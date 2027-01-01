extends Control
## Bản đồ thế giới (Lệnh 5): nền giấy cổ PixelLab (ui/ban_do/nen.png 688x384, phương án A) vẽ x2 đầy màn hình,
## trôi nhẹ theo chuột. Rê chuột vào vùng: vùng sáng lên, viền vàng, bảng giới thiệu bên trái.
## Dấu "Bạn đang ở đây" nhấp nháy ở vùng đang đứng (hud.vung). M mở / đóng, Esc đóng. Mở thì game tạm dừng.
## Chế độ đi xa (nói chuyện với Phu Xe, canh/phu_xe/): bấm vào vùng để đi; phím mũi tên / 1-7 chọn vùng, Enter đi, Esc thôi.
## Đồ khung dùng lại bộ đồ đã có: biển tên (hoi_thoai, tui_do), khung chú thích, nút đóng (tui_do).

const D := "res://ui/ban_do/"
const BEN := preload("res://canh/phu_xe/ben.gd")
const CO := Vector2(688, 384)
const VANG := Color(1.0, 0.9, 0.62)
## [tên nước, hệ, màu chữ, chỗ đặt biển tên (toạ độ ảnh 688x384), mô tả, cấp]
const VUNG := {
	1: ["Trung Châu", "Trung Lập", Color(1.0, 0.93, 0.78), Vector2(345, 240), "Kinh đô buôn bán, chốn hoà hiếu của năm nước. Mọi con đường đều đi qua đây.", "Cấp 1 – 15"],
	2: ["Vân Thủy Quốc", "Thủy", Color(0.6, 0.82, 1.0), Vector2(345, 34), "Thủy đô kênh rạch, hồ sen, quần đảo và thủy cung dưới đáy hồ.", "Cấp 15 – 30"],
	3: ["Thanh Lâm Quốc", "Mộc", Color(0.62, 0.95, 0.55), Vector2(218, 70), "Rừng thiên niên, làng trúc, linh mộc cấm địa.", "Cấp 15 – 30"],
	4: ["Xích Sa Quốc", "Hỏa", Color(1.0, 0.62, 0.4), Vector2(478, 72), "Thành đá đỏ giữa sa mạc, hẻm núi, ốc đảo; dung nham chỉ ở hang sâu.", "Cấp 25 – 40"],
	5: ["Bạch Kim Quốc", "Kim", Color(1.0, 0.95, 0.7), Vector2(205, 198), "Thành bạch ngọc trên núi tuyết, hồ băng, kiếm trủng.", "Cấp 25 – 40"],
	6: ["Hoàng Thổ Quốc", "Thổ", Color(0.98, 0.78, 0.45), Vector2(492, 198), "Thành núi, đồi bậc thang, mỏ đá, sơn tự.", "Cấp 30 – 45"],
	7: ["Hắc Vực", "Hắc Ám", Color(0.82, 0.62, 1.0), Vector2(345, 334), "Đất chết giữa Kim và Thổ: ma thành, vực thẳm. Nơi nguy hiểm nhất đại lục.", "Cấp 45 – 60"],
}
const TAM := {1: Vector2(345, 190), 2: Vector2(345, 64), 3: Vector2(235, 127), 4: Vector2(455, 127),
		5: Vector2(235, 253), 6: Vector2(455, 253), 7: Vector2(345, 316)}
## Chỗ cắm dấu "Bạn đang ở đây" ở mỗi vùng, tránh biển tên của vùng.
const CHO_DUNG := {1: Vector2(345, 186), 2: Vector2(345, 92), 3: Vector2(235, 133), 4: Vector2(455, 133), 5: Vector2(235, 259), 6: Vector2(455, 259), 7: Vector2(345, 306)}

var hud: Node                               # để lấy tên bản đồ đang đứng
var tx := {}
var hop := {}
var giay: TextureRect
var vl: ShaderMaterial
var mo := false
var hien := 0.0
var gio := 0.0
var chon := 0                               # vùng đang rê chuột
var mat_na: Image
var chon_cu := 0
var sang := 0.0
var troi := Vector2(-48, -24)               # chỗ đặt ảnh (ảnh x2 rộng hơn màn hình 96x48)
var chuot := Vector2(640, 360)
var dong_tro := false
var di_xa := false                          # đang chọn nơi đến với Phu Xe
var phim := 0                               # vùng chọn bằng phím (0 = theo chuột)
var da_re := false                         # chưa rê chuột từ lúc mở: bảng nói về vùng đang đứng


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST
	process_mode = Node.PROCESS_MODE_ALWAYS
	visible = false
	tx.bien = load("res://ui/hoi_thoai/bien_ten.png")
	tx.bien_lon = load("res://ui/tui_do/bien_ten.png")
	tx.chu_thich = load("res://ui/tui_do/chu_thich.png")
	tx.dong = load("res://ui/tui_do/dong.png")
	tx.mui_ten = load("res://ui/hoi_thoai/mui_ten.png")
	tx.may = load("res://ui/hoi_thoai/may.png")
	hop.bien = _hop(tx.bien, 12, 6)
	hop.bien_lon = _hop(tx.bien_lon, 22, 9)
	hop.chu_thich = _hop(tx.chu_thich, 24, 24)
	var vung_tx: Texture2D = load(D + "vung.png")
	mat_na = vung_tx.get_image()            # chạy ngầm (không có card đồ hoạ) thì rỗng: dùng hình lục giác
	giay = TextureRect.new()
	giay.texture = load(D + "nen.png")
	giay.size = CO
	giay.scale = Vector2(2, 2)
	giay.texture_filter = TEXTURE_FILTER_NEAREST
	giay.mouse_filter = MOUSE_FILTER_IGNORE
	giay.show_behind_parent = true
	vl = ShaderMaterial.new()
	vl.shader = load(D + "ban_do.gdshader")
	vl.set_shader_parameter("vung", vung_tx)
	giay.material = vl
	add_child(giay)


func _hop(t: Texture2D, ngang: int, doc: int) -> StyleBoxTexture:
	var h := StyleBoxTexture.new()
	h.texture = t
	h.texture_margin_left = ngang
	h.texture_margin_right = ngang
	h.texture_margin_top = doc
	h.texture_margin_bottom = doc
	return h


func mo_ra() -> void:
	if mo:
		return
	mo = true
	visible = true
	hien = 0.0
	chon = 0
	da_re = false
	phim = 0
	di_xa = false
	get_tree().paused = true
	ChuyenCanh.chu.visible = false       # câu giới thiệu map đang hiện thì cất đi, khỏi đè lên bản đồ


## Mở để chọn nơi đến (Phu Xe gọi).
func mo_di_xa() -> void:
	mo_ra()
	di_xa = true


## Lên đường sang vùng đang chọn.
func _di() -> void:
	if chon == 0 or chon == _vung_dung() or hien < 0.6 or ChuyenCanh.dang:
		return
	var v := chon
	dong()
	BEN.di(v)


## Phím mũi tên: sang vùng nằm gần nhất theo hướng đó.
func _doi_vung(huong: Vector2) -> void:
	var tu := chon if chon > 0 else _vung_dung()
	var tot := 1e9
	for k: int in TAM:
		var d: Vector2 = TAM[k] - TAM[tu]
		var doc := d.dot(huong)
		if k == tu or doc < 20.0:
			continue
		var diem := doc + absf(d.dot(huong.orthogonal())) * 1.5
		if diem < tot:
			tot = diem
			phim = k


func dong() -> void:
	if not mo:
		return
	mo = false
	get_tree().paused = false


func bat_tat() -> void:
	if mo:
		dong()
	else:
		mo_ra()


func _process(delta: float) -> void:
	gio += delta
	hien = move_toward(hien, 1.0 if mo else 0.0, delta * (3.0 if mo else 5.0))
	if not mo and hien <= 0.0:
		visible = false
		return
	modulate.a = ease(hien, -2.0)
	# ảnh trôi nhẹ theo chuột + lắc rất chậm
	var dich := Vector2(-48, -24) - (chuot / Vector2(1280, 720) - Vector2(0.5, 0.5)) * Vector2(80, 40)
	dich += Vector2(sin(gio * 0.4) * 4.0, cos(gio * 0.33) * 3.0)
	troi = troi.lerp(dich, minf(delta * 3.0, 1.0))
	giay.position = troi.round() + Vector2(0, (1.0 - ease(hien, -2.0)) * 24.0).round()
	# vùng dưới chuột
	var o := ((chuot - troi) / 2.0).floor()
	var moi := 0
	if da_re and not _tren_bang(chuot):
		moi = _vung_tai(o)
	if phim > 0:
		moi = phim
	if moi != chon:
		if moi > 0:
			chon_cu = moi
		chon = moi
	sang = move_toward(sang, 1.0 if chon > 0 else 0.0, delta * 6.0)
	vl.set_shader_parameter("chon", chon_cu)
	vl.set_shader_parameter("sang", sang)
	queue_redraw()


## Vùng ở toạ độ ảnh: lục giác đầu bằng gần tâm nhất (cùng cách tools/ui_cat_ban_do.py làm mặt nạ).
func _vung_tai(o: Vector2) -> int:
	if mat_na and not mat_na.is_empty():
		if o.x < 0 or o.y < 0 or o.x >= CO.x or o.y >= CO.y:
			return 0
		return int(mat_na.get_pixel(int(o.x), int(o.y)).r8 / 32.0 + 0.5)
	var tot := 1e9
	var k := 0
	for i: int in TAM:
		var d: Vector2 = (o - TAM[i]).abs()
		var x := maxf(d.y / (sqrt(3.0) / 2.0), d.x + d.y / sqrt(3.0))
		if x < tot:
			tot = x
			k = i
	return k if tot < 73.0 * 1.15 else 0


func _tren_bang(p: Vector2) -> bool:
	return _o_bang().has_point(p) or _o_dong().has_point(p)


func _o_bang() -> Rect2:
	return Rect2(8, 546, 268, 166)        # nép góc dưới trái, không che Bạch Kim Quốc


func _o_dong() -> Rect2:
	return Rect2(1196, 12, 74, 74)


func _man(p: Vector2) -> Vector2:          # toạ độ ảnh -> màn hình
	return giay.position + p * 2.0


func _input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo:
		if not mo:
			if e.physical_keycode == KEY_M and not get_tree().paused:
				mo_ra()
				get_viewport().set_input_as_handled()
			return
		if e.physical_keycode in [KEY_M, KEY_ESCAPE]:
			dong()
		elif di_xa:
			match e.physical_keycode:
				KEY_UP, KEY_W: _doi_vung(Vector2.UP)
				KEY_DOWN, KEY_S: _doi_vung(Vector2.DOWN)
				KEY_LEFT, KEY_A: _doi_vung(Vector2.LEFT)
				KEY_RIGHT, KEY_D: _doi_vung(Vector2.RIGHT)
				KEY_1, KEY_2, KEY_3, KEY_4, KEY_5, KEY_6, KEY_7: phim = e.physical_keycode - KEY_0
				KEY_ENTER, KEY_KP_ENTER, KEY_SPACE, KEY_E: _di()
		get_viewport().set_input_as_handled()
	elif mo and e is InputEventMouseMotion:
		phim = 0
		chuot = e.position.clamp(Vector2.ZERO, Vector2(1280, 720))
		da_re = true
		dong_tro = _o_dong().has_point(e.position)
	elif mo and e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		if _o_dong().has_point(e.position):
			dong()
		elif di_xa:
			chuot = e.position
			phim = 0
			chon = 0 if _tren_bang(e.position) else _vung_tai(((e.position - troi) / 2.0).floor())
			_di()
		get_viewport().set_input_as_handled()


# ---------------- vẽ ----------------

func _draw() -> void:
	var e := ease(hien, -2.0)
	# viền tối quanh mép cho ảnh giấy chìm vào
	for i in 6:
		var a := 0.07 * (6 - i)
		draw_rect(Rect2(0, i * 6, 1280, 6), Color(0.1, 0.05, 0.02, a))
		draw_rect(Rect2(0, 714 - i * 6, 1280, 6), Color(0.1, 0.05, 0.02, a))
		draw_rect(Rect2(i * 6, 0, 6, 720), Color(0.1, 0.05, 0.02, a))
		draw_rect(Rect2(1274 - i * 6, 0, 6, 720), Color(0.1, 0.05, 0.02, a))
	# mây vàng trôi ngang góc trên trái
	var mx := fmod(gio * 14.0, 1500.0) - 180.0
	draw_set_transform(Vector2(mx, 92 + sin(gio * 0.8) * 4.0), 0, Vector2(2, 2))
	draw_texture(tx.may, Vector2.ZERO, Color(1, 1, 1, 0.55))
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	if di_xa:
		_ve_duong_di()
	_ve_dang_o()
	var i := 0
	for k: int in VUNG:
		_ve_ten(k, i)
		i += 1
	# tiêu đề
	var t := Rect2(20, 14 - (1.0 - e) * 30.0, 320, 58)      # góc trên trái: không che tên Vân Thủy Quốc
	_hop_x2(hop.bien_lon, t, Color.WHITE)
	_chu(t.position + Vector2(0, 39), "Chọn nơi muốn đến" if di_xa else "Ngũ Hành Đại Lục", 24, VANG, t.size.x, HORIZONTAL_ALIGNMENT_CENTER)
	# nút đóng
	var d := _o_dong()
	var phong := 1.1 if dong_tro else 1.0
	draw_set_transform(d.get_center(), 0, Vector2(2, 2) * phong)
	draw_texture(tx.dong, -tx.dong.get_size() / 2.0)
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	_ve_bang()
	_chu(Vector2(30, 92), "Bấm vào vùng để đi   ·   Esc: thôi" if di_xa else "Rê chuột: xem vùng   ·   M / Esc: đóng", 12, Color(0.3, 0.18, 0.1, 0.9 * e), 300, HORIZONTAL_ALIGNMENT_LEFT, false)


func _hop_x2(h: StyleBoxTexture, r: Rect2, mau: Color) -> void:
	draw_set_transform(r.position, 0, Vector2(2, 2))
	h.modulate_color = mau
	draw_style_box(h, Rect2(Vector2.ZERO, r.size / 2.0))
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)


## Biển tên mỗi nước: bật ra lần lượt khi mở, nhún nhẹ; vùng đang chọn thì nổi lên.
func _ve_ten(k: int, i: int) -> void:
	var v: Array = VUNG[k]
	var t := clampf((hien - 0.3 - i * 0.07) * 4.0, 0.0, 1.0)
	if t <= 0.0:
		return
	var f := get_theme_default_font()
	var ten: String = v[0]
	var w := f.get_string_size(ten, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x + 44.0
	w = ceilf(w / 2.0) * 2.0
	var dang := k == chon
	var p := _man(v[3]) + Vector2(-w / 2.0, -18 + sin(gio * 1.6 + i) * 2.0 - (6.0 if dang else 0.0) + (1.0 - t) * 12.0)
	p = p.round()
	var r := Rect2(p, Vector2(w, 36))
	_hop_x2(hop.bien, r, Color(1.2, 1.15, 1.0, t) if dang else Color(1, 1, 1, t))
	_chu(r.position + Vector2(0, 26), ten, 24, Color(v[2], t), w, HORIZONTAL_ALIGNMENT_CENTER)


## Vùng đang đứng.
func _vung_dung() -> int:
	return hud.vung if hud else 1


## Dấu "Bạn đang ở đây": vòng sáng lan ra ở vùng đang đứng, mũi tên nhún.
func _ve_dang_o() -> void:
	var c := _man(CHO_DUNG[_vung_dung()])
	for j in 3:
		var t := fmod(gio * 0.7 + j / 3.0, 1.0)
		var r := 10.0 + t * 46.0
		draw_arc(c, r, 0, TAU, 48, Color(1.0, 0.85, 0.35, (1.0 - t) * 0.8 * hien), 3.0)
	draw_circle(c, 6.0 + sin(gio * 5.0) * 1.5, Color(1.0, 0.3, 0.2, hien))
	draw_circle(c, 3.0, Color(1.0, 0.95, 0.8, hien))
	var y := c.y - 46.0 - absf(sin(gio * 3.5)) * 8.0
	draw_set_transform(Vector2(c.x - 15, y), 0, Vector2(2, 2))
	draw_texture(tx.mui_ten, Vector2.ZERO, Color(1, 1, 1, hien))
	draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
	var ten := "Bạn đang ở đây"
	var f := get_theme_default_font()
	var w := ceilf((f.get_string_size(ten, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x + 40.0) / 2.0) * 2.0
	var r := Rect2(Vector2(c.x - w / 2.0, y - 42).round(), Vector2(w, 36))
	_hop_x2(hop.bien, r, Color(1, 1, 1, hien))
	_chu(r.position + Vector2(0, 26), ten, 24, Color(VANG, hien), w, HORIZONTAL_ALIGNMENT_CENTER)


## Đường xe chạy từ vùng đang đứng tới vùng đang chọn: các chấm vàng nối nhau chạy về nơi đến.
func _ve_duong_di() -> void:
	if chon == 0 or chon == _vung_dung():
		return
	var a := _man(CHO_DUNG[_vung_dung()])
	var b := _man(CHO_DUNG[chon])
	var so := int(a.distance_to(b) / 22.0)
	for i in so:
		var t := (i + fmod(gio * 1.6, 1.0)) / so
		var p := a.lerp(b, t).round()
		var mo_dan := minf(minf(t, 1.0 - t) * 8.0, 1.0) * sang * hien
		draw_circle(p, 6.0, Color(0.28, 0.1, 0.05, mo_dan))
		draw_circle(p, 4.0, Color(1.0, 0.85, 0.35, mo_dan))


## Bảng giới thiệu vùng (góc dưới trái): vùng đang rê chuột, không thì vùng đang đứng.
func _ve_bang() -> void:
	var k := chon if chon > 0 else _vung_dung()
	var v: Array = VUNG[k]
	var o := _o_bang()
	o.position.x -= (1.0 - ease(hien, -2.0)) * 60.0
	_hop_x2(hop.chu_thich, o, Color(1, 1, 1, 0.97))
	var x := o.position.x + 30
	var rong := o.size.x - 56
	_chu(Vector2(x, o.position.y + 49), str(v[0]), 24, v[2], rong)
	_chu(Vector2(x, o.position.y + 68), "Hệ %s   ·   %s" % [v[1], v[5]], 12, Color(0.85, 0.78, 0.65), rong)
	var f := get_theme_default_font()
	draw_multiline_string(f, Vector2(x, o.position.y + 88), str(v[4]), HORIZONTAL_ALIGNMENT_LEFT, rong, 12, 3,
			Color(1.0, 0.95, 0.85), TextServer.BREAK_MANDATORY | TextServer.BREAK_WORD_BOUND)
	var noi := ""
	var mau := Color(0.6, 1.0, 0.6)
	if k == _vung_dung():
		noi = "Đang ở: " + (hud.ten_ban_do() if hud else "")
	else:
		noi = ("Bấm để đi: " if di_xa else "Đi xe tới: ") + str(BEN.BEN[k][0])
		mau = Color(1.0, 0.9, 0.5)
	_chu(Vector2(x + 24, o.end.y - 19), noi, 12, mau, o.size.x - 104)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := HORIZONTAL_ALIGNMENT_LEFT, vien := true) -> void:
	var f := get_theme_default_font()
	var c := co
	while c > 12 and f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, c).x > rong:
		c -= 12
	if vien:
		draw_string_outline(f, p, chu, can, rong, c, 6, Color(0.22, 0.06, 0.04, mau.a))
	draw_string(f, p, chu, can, rong, c, mau)
