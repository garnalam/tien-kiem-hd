extends RefCounted
## Số sát thương trên đầu quái (người dùng chốt 31/12/2026): đòn thường VÀNG; chí mạng ĐỎ, số nảy to, chùm gai nổ sau lưng số; sát thương chuẩn TRẮNG, tấm giáp sau lưng số nứt làm đôi.
## Sát thương theo giây (độc, cháy, dòng nước) vẫn giữ màu riêng: quai.gd hut_mau().
enum { THUONG, CHI, CHUAN }
const MAU := [Color(1.0, 0.83, 0.2), Color(1.0, 0.1, 0.07), Color.WHITE]
const VIEN := [Color(0.24, 0.12, 0.02), Color(0.13, 0.0, 0.02), Color(0.09, 0.12, 0.36)]
## Chỗ tránh nhau: số mới đè lên số vừa hiện thì dạt sang một trong các chỗ này (ngang, cao).
const DAT := [Vector2(0, 0), Vector2(0.5, 0.35), Vector2(-0.5, 0.35), Vector2(0, 0.7), Vector2(1.0, 0.1), Vector2(-1.0, 0.1), Vector2(0.9, 0.75), Vector2(-0.9, 0.75), Vector2(0.4, 1.15), Vector2(-0.4, 1.15), Vector2(1.5, 0.45), Vector2(-1.5, 0.45), Vector2(1.2, 1.3), Vector2(-1.2, 1.3), Vector2(0, 1.6)]
static var vua_hien: Array = []      # [chỗ trên màn hình, cỡ một nửa, lúc, có hình sau lưng không]


## Dạt số mới khỏi các số còn đang hiện.
static func _tranh(p: Vector3, nua: Vector2, luc: int) -> Vector3:
	vua_hien = vua_hien.filter(func(x: Array) -> bool: return luc - x[2] < 700 and luc >= x[2])
	for d: Vector2 in DAT:
		var q := p + Vector3(d.x, d.y, 0)
		var m := _man(q)
		if vua_hien.all(func(x: Array) -> bool: return absf(x[0].x - m.x) > x[1].x + nua.x or absf(x[0].y - m.y) > x[1].y + nua.y):
			return q
	return p + Vector3(randf_range(-0.8, 0.8), randf_range(0, 1.0), 0)


static func _man(p: Vector3) -> Vector2:
	return Vector2(p.x, p.y * 0.838 - p.z * 0.5456)


## nang: đòn nặng, số to hơn. nhe: nhát nhỏ trong chuỗi, chỉ đổi màu, không kèm hiệu ứng.
static func hien(tran: Node3D, cho: Vector3, luong: float, kieu: int, nang := false, nhe := false) -> void:
	var co: float = (0.85 if nhe else 1.4 if nang else 1.0) * [1.0, 1.2 if nhe else 1.45, 1.15][kieu]
	var g := Node3D.new()
	g.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var chu := str(roundi(luong)) + ("!" if kieu == CHI else "")
	var luc := int(Engine.get_physics_frames() * 1000.0 / Engine.physics_ticks_per_second)
	var nua := Vector2(chu.length() * 0.15, 0.23) * co
	g.position = _tranh(cho + Vector3(randf_range(-0.15, 0.15), 2.4, 0.2), nua, luc)
	var man := _man(g.position)
	var co_hinh := kieu != THUONG and not nhe and vua_hien.all(func(x: Array) -> bool: return not x[3] or luc - x[2] > 120 or man.distance_to(x[0]) > 0.75)
	vua_hien.append([man, nua, luc, co_hinh])
	tran.add_child(g)
	var l := Label3D.new()
	l.text = chu
	l.modulate = MAU[kieu]
	l.outline_modulate = VIEN[kieu]
	l.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	l.font_size = 48
	l.outline_size = 14 if kieu != THUONG else 12
	l.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	l.pixel_size = 0.01133 * co
	l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.no_depth_test = true
	l.render_priority = 10 + kieu
	l.outline_render_priority = 9 + kieu
	g.add_child(l)
	var dam: Label3D
	if kieu == CHI:      # nét đỏ đậm: thêm một lớp chữ viền cùng màu đè lên lớp viền tối
		dam = l.duplicate()
		dam.outline_modulate = MAU[CHI]
		dam.outline_size = 3
		dam.render_priority += 2
		dam.outline_render_priority += 2
		l.outline_size = 18
		l.add_child(dam)
	var giay: float = [0.5, 0.62, 0.62][kieu]
	var tw := g.create_tween()
	tw.tween_property(g, "position:y", g.position.y + (0.9 if kieu != CHI else 0.6), giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	tw.tween_property(l, "modulate:a", 0.0, 0.2)
	tw.parallel().tween_property(l, "outline_modulate:a", 0.0, 0.2)
	if dam:
		tw.parallel().tween_property(dam, "modulate:a", 0.0, 0.2)
		tw.parallel().tween_property(dam, "outline_modulate:a", 0.0, 0.2)
	tw.tween_callback(g.queue_free)
	if kieu == THUONG or nhe:
		return
	var ps := l.pixel_size
	var nay := l.create_tween()      # số nảy ra to rồi thu về
	l.pixel_size = ps * (1.75 if kieu == CHI else 1.35)
	var co_lai := func(v: float) -> void:
		l.pixel_size = v
		if dam:
			dam.pixel_size = v
	nay.tween_method(co_lai, l.pixel_size, ps * 0.92, 0.09)
	nay.tween_method(co_lai, ps * 0.92, ps, 0.07)
	if kieu == CHI:
		for i in 5:
			nay.tween_property(l, "position", Vector3([0.08, -0.07, 0.05, -0.03, 0][i], [-0.03, 0.04, -0.02, 0.01, 0][i], 0), 0.03)
	if not co_hinh:
		return
	var m := MeshInstance3D.new()
	var hinh := QuadMesh.new()
	hinh.size = Vector2(3.52, 2.2) * (0.62 + 0.3 * co)
	m.mesh = hinh
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://chien_dau/so_sat_thuong.gdshader")
	vl.render_priority = 7 + kieu
	vl.set_shader_parameter("chuan", kieu == CHUAN)
	vl.set_shader_parameter("gieo", randf() * 50.0)
	m.material_override = vl
	g.add_child(m)
	g.move_child(m, 0)
	var hu := m.create_tween()
	hu.tween_method(func(k: float) -> void: vl.set_shader_parameter("k", k), 0.0, 1.0, 0.46 if kieu == CHI else 0.55)
	hu.tween_callback(m.queue_free)
