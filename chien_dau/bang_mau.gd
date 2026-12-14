extends Control
## Mặt nhân vật, thanh máu, kiếm khí, MP, cấp, ô phím J K L và thanh kỹ năng 1..5.

var nguoi: CharacterBody3D
var mau_tre := 100.0   # vệt trắng tụt chậm theo sau thanh máu
const MAT := preload("res://chien_dau/mat.png")
const KN := preload("res://ky_nang/du_lieu.gd")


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
	_thanh_mp(Rect2(g + Vector2(92, 70), Vector2(260, 14)))
	_cap(g)
	_buff(g + Vector2(92, -10))
	_thanh_ky_nang()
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
	draw_string_outline(f, p, chu, HORIZONTAL_ALIGNMENT_CENTER, rong, co, 6, Color.BLACK)
	draw_string(f, p, chu, HORIZONTAL_ALIGNMENT_CENTER, rong, co, mau)


func _thanh_mp(r: Rect2) -> void:
	_khung(r)
	var t := r.grow(-3)
	var d := Rect2(t.position, Vector2(t.size.x * nguoi.mp / nguoi.mp_toi_da, t.size.y))
	draw_rect(d, Color(0.25, 0.45, 0.95))
	draw_rect(Rect2(d.position, Vector2(d.size.x, d.size.y * 0.4)), Color(0.5, 0.7, 1.0))
	_chu(r.position + Vector2(r.size.x + 6, 12), "MP %d" % floori(nguoi.mp), 13, Color(0.6, 0.78, 1.0), 60)


## Cấp và vạch kinh nghiệm dưới mặt nhân vật.
func _cap(g: Vector2) -> void:
	var kn = nguoi.kn
	if kn == null or not kn.co_ky_nang():
		return
	_chu(g + Vector2(0, -6), "Cấp %d" % kn.cap, 16, Color(1.0, 0.85, 0.45), 84)
	var r := Rect2(g + Vector2(0, 86), Vector2(84, 5))
	draw_rect(r, Color(0.1, 0.09, 0.14))
	draw_rect(Rect2(r.position, Vector2(r.size.x * kn.kinh_nghiem / kn.can_len_cap(), r.size.y)), Color(1.0, 0.85, 0.4))


func _buff(p: Vector2) -> void:
	var x := 0.0
	for id: String in nguoi.buff:
		var b: Dictionary = nguoi.buff[id]
		var chu := "%s %ds" % [KN.CHIEU[id].ten, ceili(b.con)]
		_chu(p + Vector2(x, 0), chu, 14, b.mau.lightened(0.3), 170)
		x += 175.0


## Thanh 5 ô kỹ năng giữa đáy màn hình: ô đang hồi tối lại và hiện số giây, thiếu MP thì chữ xanh mờ.
func _thanh_ky_nang() -> void:
	var kn = nguoi.kn
	if kn == null:
		return
	var o := 62.0
	var p := Vector2(size.x * 0.5 - o * KN.SO_O * 0.5, size.y - 80)
	if not kn.co_ky_nang():
		_chu(Vector2(0, size.y - 30), "Nhân vật này chưa có bộ kỹ năng", 14, Color(0.7, 0.7, 0.75), size.x)
		return
	for i in KN.SO_O:
		var q := p + Vector2(i * o, 0)
		var r := Rect2(q, Vector2(56, 56))
		var id: String = kn.thanh[i]
		_khung(r)
		_chu(q + Vector2(4, 16), str(i + 1), 14, Color(1.0, 0.92, 0.7), 14)
		if id == "":
			continue
		var du: Dictionary = KN.CHIEU[id]
		var bac: int = kn.bac(id)
		var thieu: bool = nguoi.mp < KN.theo_bac(du.mp, bac)
		var mau_he: Color = KN.MAU_HE.get(du.he, Color.WHITE)
		draw_rect(r.grow(-4), Color(mau_he, 0.22))
		if du.loai == "tuyet":
			draw_rect(r.grow(-1), Color(1.0, 0.8, 0.3, 0.6), false, 2.0)
		var f := get_theme_default_font()
		var mau_chu := Color(0.5, 0.6, 1.0) if thieu else Color(1.0, 0.95, 0.85)
		draw_multiline_string_outline(f, q + Vector2(2, 28), du.ten, HORIZONTAL_ALIGNMENT_CENTER, 52, 11, 2, 4, Color.BLACK)
		draw_multiline_string(f, q + Vector2(2, 28), du.ten, HORIZONTAL_ALIGNMENT_CENTER, 52, 11, 2, mau_chu)
		if kn.hoi.has(id):
			var con: float = kn.hoi[id]
			var tong: float = KN.theo_bac(du.hoi, bac)
			var h := 50.0 * clampf(con / tong, 0.0, 1.0)
			draw_rect(Rect2(q + Vector2(3, 53 - h), Vector2(50, h)), Color(0, 0, 0, 0.65))
			_chu(q + Vector2(0, 38), str(ceili(con)), 20, Color.WHITE, 56)
	var hint := "B: Bảng kỹ năng"
	var mau_hint := Color(0.75, 0.75, 0.8)
	if kn.diem > 0:
		hint = "Có %d điểm kỹ năng: bấm B" % kn.diem
		mau_hint = Color(1.0, 0.85, 0.35, 0.6 + 0.4 * absf(sin(Time.get_ticks_msec() * 0.005)))
	_chu(Vector2(p.x, size.y - 88), hint, 14, mau_hint, o * KN.SO_O)
