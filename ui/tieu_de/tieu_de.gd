extends Control
## Màn hình tiêu đề. Nền Ngũ Hành Đại Lục sống động (nen.gdshader), hoa đào rơi, đốm sáng bay,
## logo hiện ra rồi lơ lửng có vệt sáng quét, nút trượt vào lần lượt.
## Bố cục C (14/12/2026): logo + nút bên trái, giữ ấn ngũ hành và kinh thành ở giữa.

const CANH_DAU := "res://ui/chon_nv/chon_nv.tscn"   # Bắt đầu -> chọn nhân vật -> Kinh thành
const NUT := ["Bắt đầu", "Tiếp tục", "Cài đặt", "Thoát"]
const KHOA := ["Tiếp tục"]                     # chưa có lưu game
const LOGO_O := Vector2(17, 173)          # logo cắt rộng (926x390) để đủ chuôi kiếm, chóp mái
const LOGO_RONG := 526.0
const MENU_O := Vector2(160, 410)
const CO_NUT := Vector2(240, 46)

var nen: TextureRect
var logo: TextureRect
var nut: Array[Button] = []
var man_den: ColorRect
var gio := 0.0
var dang_di := false


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	_tao_nen()
	_tao_hoa_roi()
	_tao_dom_sang()
	_tao_logo()
	_tao_menu()
	var ban := Label.new()
	ban.text = "ver 0.1.0"
	ban.add_theme_font_size_override("font_size", 12)
	ban.add_theme_color_override("font_color", Color(1, 0.93, 0.8, 0.8))
	ban.add_theme_color_override("font_outline_color", Color(0.15, 0.05, 0.1))
	ban.add_theme_constant_override("outline_size", 4)
	ban.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	ban.position = Vector2(-90, -30)
	add_child(ban)
	man_den = ColorRect.new()
	man_den.color = Color.BLACK
	man_den.mouse_filter = Control.MOUSE_FILTER_IGNORE
	man_den.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(man_den)
	_mo_man()


func _tao_nen() -> void:
	nen = TextureRect.new()
	nen.texture = load("res://ui/tieu_de/nen.png")
	nen.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	nen.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	nen.set_anchors_preset(Control.PRESET_FULL_RECT)
	nen.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	var m := ShaderMaterial.new()
	m.shader = load("res://ui/tieu_de/nen.gdshader")
	m.set_shader_parameter("mat_na_gan", load("res://ui/tieu_de/mat_na_gan.png"))
	nen.material = m
	add_child(nen)
	nen.pivot_offset = Vector2(640, 360)
	# máy quay chậm rãi tiến lùi (ken burns)
	var tw := create_tween().set_loops()
	tw.tween_property(nen, "scale", Vector2.ONE * 1.045, 14.0).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	tw.tween_property(nen, "scale", Vector2.ONE * 1.005, 14.0).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)


func _hoa(tex: String, o: Vector2, khung: Vector2, so: int, huong: Vector2, toc: Vector2) -> void:
	var h := CPUParticles2D.new()
	h.texture = load(tex)
	h.amount = so
	h.lifetime = 11.0
	h.preprocess = 11.0
	h.position = o
	h.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	h.emission_rect_extents = khung
	h.direction = huong
	h.spread = 25.0
	h.initial_velocity_min = toc.x
	h.initial_velocity_max = toc.y
	h.gravity = Vector2(6, 14)
	h.angular_velocity_min = -120.0
	h.angular_velocity_max = 120.0
	h.angle_min = 0.0
	h.angle_max = 360.0
	h.scale_amount_min = 0.7
	h.scale_amount_max = 1.25
	h.orbit_velocity_min = 0.0
	h.tangential_accel_min = -6.0
	h.tangential_accel_max = 6.0
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 0))
	g.add_point(0.08, Color(1, 1, 1, 1))
	g.add_point(0.8, Color(1, 1, 1, 0.9))
	g.set_color(g.get_point_count() - 1, Color(1, 1, 1, 0))
	h.color_ramp = g
	h.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(h)


func _tao_hoa_roi() -> void:
	# cây đào trên trái, dưới trái, dưới phải thả cánh hoa bay sang phải theo gió
	_hoa("res://ui/tieu_de/canh_hoa_0.png", Vector2(180, 80), Vector2(180, 70), 22, Vector2(1, 0.5), Vector2(25, 55))
	_hoa("res://ui/tieu_de/canh_hoa_1.png", Vector2(640, -20), Vector2(700, 10), 18, Vector2(0.6, 1), Vector2(15, 35))
	_hoa("res://ui/tieu_de/canh_hoa_2.png", Vector2(150, 520), Vector2(150, 60), 14, Vector2(1, 0.3), Vector2(20, 45))
	_hoa("res://ui/tieu_de/canh_hoa_3.png", Vector2(1180, 560), Vector2(100, 50), 10, Vector2(-1, 0.4), Vector2(15, 35))


func _tao_dom_sang() -> void:
	# đốm sáng vàng nhạt bay lên từ kinh thành và mặt hồ
	var tex := GradientTexture2D.new()
	tex.width = 12
	tex.height = 12
	tex.fill = GradientTexture2D.FILL_RADIAL
	tex.fill_from = Vector2(0.5, 0.5)
	tex.fill_to = Vector2(1.0, 0.5)
	var gg := Gradient.new()
	gg.set_color(0, Color(1, 1, 1, 1))
	gg.set_color(1, Color(1, 1, 1, 0))
	tex.gradient = gg
	var d := CPUParticles2D.new()
	d.texture = tex
	d.amount = 45
	d.lifetime = 7.0
	d.preprocess = 7.0
	d.position = Vector2(660, 420)
	d.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	d.emission_rect_extents = Vector2(330, 90)
	d.direction = Vector2(0, -1)
	d.spread = 20.0
	d.gravity = Vector2.ZERO
	d.initial_velocity_min = 6.0
	d.initial_velocity_max = 18.0
	d.tangential_accel_min = -4.0
	d.tangential_accel_max = 4.0
	d.scale_amount_min = 0.3
	d.scale_amount_max = 0.8
	var g := Gradient.new()
	g.set_color(0, Color(1.0, 0.85, 0.5, 0))
	g.add_point(0.3, Color(1.0, 0.85, 0.5, 0.9))
	g.add_point(0.6, Color(1.0, 0.9, 0.65, 0.4))
	g.set_color(g.get_point_count() - 1, Color(1.0, 0.85, 0.5, 0))
	d.color_ramp = g
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	d.material = m
	add_child(d)


func _tao_logo() -> void:
	logo = TextureRect.new()
	logo.texture = load("res://ui/tieu_de/logo.png")
	logo.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	logo.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT
	logo.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	var h := LOGO_RONG * logo.texture.get_height() / logo.texture.get_width()
	logo.size = Vector2(LOGO_RONG, h)
	logo.position = LOGO_O
	logo.pivot_offset = logo.size / 2.0
	var m := ShaderMaterial.new()
	m.shader = load("res://ui/tieu_de/logo.gdshader")
	logo.material = m
	logo.modulate.a = 0.0
	add_child(logo)


func _kieu(tex: String) -> StyleBoxTexture:
	var s := StyleBoxTexture.new()
	s.texture = load(tex)
	s.texture_margin_left = 14
	s.texture_margin_right = 14
	s.texture_margin_top = 10
	s.texture_margin_bottom = 10
	return s


func _tao_menu() -> void:
	var thuong := _kieu("res://ui/bo_khung/nut_nut.png")
	var re := _kieu("res://ui/bo_khung/nut_hover.png")
	var bam := _kieu("res://ui/bo_khung/nut_pressed.png")
	var khoa := _kieu("res://ui/bo_khung/nut_disabled.png")
	for i in NUT.size():
		var b := Button.new()
		b.text = NUT[i]
		b.size = CO_NUT
		b.pivot_offset = CO_NUT / 2.0
		b.position = MENU_O + Vector2(0, i * (CO_NUT.y + 8))
		b.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		b.add_theme_stylebox_override("normal", thuong)
		b.add_theme_stylebox_override("hover", re)
		b.add_theme_stylebox_override("focus", re)
		b.add_theme_stylebox_override("pressed", bam)
		b.add_theme_stylebox_override("disabled", khoa)
		b.add_theme_font_size_override("font_size", 24)
		b.add_theme_color_override("font_color", Color(0.98, 0.9, 0.75))
		b.add_theme_color_override("font_hover_color", Color(1, 0.97, 0.85))
		b.add_theme_color_override("font_focus_color", Color(1, 0.97, 0.85))
		b.add_theme_color_override("font_pressed_color", Color(0.95, 0.82, 0.6))
		b.add_theme_color_override("font_disabled_color", Color(0.75, 0.7, 0.65, 0.8))
		b.add_theme_color_override("font_outline_color", Color(0.22, 0.05, 0.03))
		b.add_theme_constant_override("outline_size", 6)
		b.disabled = NUT[i] in KHOA
		b.modulate.a = 0.0
		b.mouse_entered.connect(func(): if not b.disabled: b.grab_focus())
		b.pressed.connect(_bam.bind(NUT[i]))
		add_child(b)
		nut.append(b)


func _mo_man() -> void:
	var tw := create_tween()
	tw.tween_property(man_den, "color:a", 0.0, 1.4).set_trans(Tween.TRANS_SINE)
	# logo: hiện ra, thu nhỏ về đúng cỡ, loé sáng
	logo.scale = Vector2.ONE * 1.25
	var tl := create_tween().set_parallel()
	tl.tween_property(logo, "modulate:a", 1.0, 0.7).set_delay(0.6)
	tl.tween_property(logo, "scale", Vector2.ONE, 0.9).set_delay(0.6).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tl.tween_method(func(v: float): (logo.material as ShaderMaterial).set_shader_parameter("do_sang", v), 0.55, 0.0, 0.8).set_delay(1.2)
	# nút trượt vào lần lượt
	for i in nut.size():
		var b := nut[i]
		var den := b.position
		b.position.x -= 70
		var tb := create_tween().set_parallel()
		tb.tween_property(b, "position", den, 0.5).set_delay(1.5 + i * 0.12).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
		tb.tween_property(b, "modulate:a", 1.0, 0.4).set_delay(1.5 + i * 0.12)
	await get_tree().create_timer(1.5 + nut.size() * 0.12 + 0.3).timeout
	nut[0].grab_focus()


func _process(delta: float) -> void:
	gio += delta
	if logo.modulate.a > 0.99:
		logo.position.y = LOGO_O.y + sin(gio * 1.1) * 4.0
	# nút đang chọn phập phồng nhẹ
	for b in nut:
		var s := 1.0
		if b.has_focus():
			s = 1.04 + sin(gio * 4.0) * 0.015
		b.scale = b.scale.lerp(Vector2.ONE * s, minf(1.0, delta * 12.0))


func _bam(ten: String) -> void:
	if dang_di:
		return
	match ten:
		"Bắt đầu":
			dang_di = true
			var tw := create_tween()
			tw.tween_property(man_den, "color:a", 1.0, 0.8)
			await tw.finished
			get_tree().change_scene_to_file(CANH_DAU)
		"Cài đặt":
			ChuyenCanh.bao("Phần cài đặt đang làm")
		"Thoát":
			get_tree().quit()
