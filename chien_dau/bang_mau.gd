extends Control
## Mặt nhân vật, thanh máu, kiếm khí và ô phím J K L.

var nguoi: CharacterBody3D
var mau_tre := 100.0   # vệt trắng tụt chậm theo sau thanh máu
const MAT := preload("res://chien_dau/mat.png")


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST


func _process(delta: float) -> void:
	mau_tre = maxf(move_toward(mau_tre, nguoi.mau, 40.0 * delta), nguoi.mau)
	queue_redraw()


func _draw() -> void:
	var g := Vector2(20, size.y - 104)
	_khung(Rect2(g, Vector2(84, 84)))
	draw_texture_rect(MAT, Rect2(g + Vector2(6, 8), MAT.get_size() * 3.0), false)
	_thanh(Rect2(g + Vector2(92, 12), Vector2(260, 26)), nguoi.mau, nguoi.mau_toi_da, mau_tre, Color(0.85, 0.16, 0.2))
	_kiem_khi(g + Vector2(92, 46))
	var p := Vector2(size.x - 250, size.y - 92)
	if nguoi.phan_cong > 0.0:
		# Được phản công: ô J sáng vàng, viền tụt dần theo thời gian còn lại
		var con: float = nguoi.phan_cong / nguoi.gio_phan_cong
		draw_rect(Rect2(p - Vector2(5, 5), Vector2(74, 74)), Color(1.0, 0.85, 0.3, 0.5 + 0.5 * absf(sin(Time.get_ticks_msec() * 0.012))))
		_o(p, "J", "Phản!", 0.0)
		draw_rect(Rect2(p + Vector2(3, 58), Vector2(58.0 * con, 3)), Color(1.0, 0.85, 0.3))
	elif nguoi.trang_thai == nguoi.GONG:
		_o(p, "J", ["Gồng", "Thả!", "Thả!!"][nguoi.muc], 0.0)
	else:
		_o(p, "J", "Chém", 0.0)
	if nguoi.sap_hat():
		_o(p + Vector2(78, 0), "K", "Hất!", 0.0)
	else:
		_o(p + Vector2(78, 0), "K", "Kiếm", nguoi.hoi_chieu / nguoi.cho_chieu, nguoi.kiem_khi < nguoi.kiem_khi_chieu)
	if nguoi.trang_thai == nguoi.LUOT and nguoi.phan_cong <= 0.0:
		_o(p, "J", "Đâm!", 0.0)
	_o(p + Vector2(156, 0), "L", "Lướt", nguoi.hoi_luot / nguoi.cho_luot)
	if nguoi.mau <= 0.0:
		_chu(Vector2(0, size.y * 0.42), "BẠI TRẬN", 56, Color(0.95, 0.25, 0.25), size.x)


func _khung(r: Rect2) -> void:
	draw_rect(r, Color(0.78, 0.62, 0.32))
	draw_rect(r.grow(-3), Color(0.1, 0.09, 0.14))


## Mỗi ô đầy là một lần tung chiêu; ô đang dở thì mờ.
func _kiem_khi(p: Vector2) -> void:
	var o: int = roundi(nguoi.kiem_khi_toi_da / nguoi.kiem_khi_chieu)
	for i in o:
		var r := Rect2(p + Vector2(i * 54, 0), Vector2(50, 18))
		_khung(r)
		var t: float = clampf(nguoi.kiem_khi / nguoi.kiem_khi_chieu - i, 0.0, 1.0)
		var mau := Color(0.45, 0.9, 1.0) if t >= 1.0 else Color(0.16, 0.36, 0.62)
		var b := r.grow(-4)
		b.size.x *= t
		draw_rect(b, mau)
		draw_rect(Rect2(b.position, Vector2(b.size.x, b.size.y * 0.4)), mau.lightened(0.35))


func _thanh(r: Rect2, v: float, m: float, tre: float, mau: Color) -> void:
	_khung(r)
	var t := r.grow(-5)
	draw_rect(Rect2(t.position, Vector2(t.size.x * tre / m, t.size.y)), Color(0.95, 0.9, 0.8))
	var d := Rect2(t.position, Vector2(t.size.x * v / m, t.size.y))
	draw_rect(d, mau)
	draw_rect(Rect2(d.position, Vector2(d.size.x, d.size.y * 0.35)), mau.lightened(0.3))
	_chu(Vector2(r.position.x, r.position.y + r.size.y * 0.5 + 6), "%d / %d" % [ceili(v), m], 16, Color.WHITE, r.size.x)


func _o(p: Vector2, phim: String, ten: String, hoi: float, mo := false) -> void:
	_khung(Rect2(p, Vector2(64, 64)))
	_chu(p + Vector2(0, 36), phim, 28, Color(0.45, 0.45, 0.5) if mo else Color(1.0, 0.92, 0.7), 64)
	_chu(p + Vector2(0, 56), ten, 14, Color(0.8, 0.8, 0.85), 64)
	if hoi > 0.0:
		var h := 58.0 * clampf(hoi, 0.0, 1.0)
		draw_rect(Rect2(p + Vector2(3, 61 - h), Vector2(58, h)), Color(0, 0, 0, 0.65))


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float) -> void:
	var f := get_theme_default_font()
	var c: int = preload("res://ui/phong_chu/chu.gd").co(co)
	draw_string_outline(f, p, chu, HORIZONTAL_ALIGNMENT_CENTER, rong, c, 6, Color.BLACK)
	draw_string(f, p, chu, HORIZONTAL_ALIGNMENT_CENTER, rong, c, mau)
