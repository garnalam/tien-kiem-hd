extends Control
## Bảng chọn hồi sinh, hiện khi nhân vật gục (HUD tạo, nhan_vat.gd thấy có bảng thì không tự đứng dậy nữa).
## 1: nơi sinh ra. 2: tại chỗ. 3: bên bé con đã nhờ trước (mốc 1 của Hội Nhóc, ui/than_mat/hoi_nhoc.gd).
## Phím 1-3, W/S rồi E / Space / Enter, hoặc bấm chuột.

const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const QUE := preload("res://nhan_vat/que.gd")
const D := "res://ui/hoi_thoai/"
const CHO := 1.1               # nằm xuống bấy nhiêu giây rồi bảng mới hiện
const GIA_TAI_CHO := 0         # chi phí hồi sinh tại chỗ: sau này thêm, khi đó trừ tiền ở _chon()
const MAU_NOI_SINH := 1.0      # phần máu có lại theo từng cách
const MAU_TAI_CHO := 1.0
const MAU_BE := 1.0
const VANG := Color(1.0, 0.9, 0.62)
const KEM := Color(0.96, 0.88, 0.74)

var nguoi: CharacterBody3D
var hoi: Control               # hộp thoại: gục giữa chừng thì đóng lại
var tx := {}
var hop := {}
var hien := 0.0
var chon := 0
var da_chon := false
var gio := 0.0


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST
	for n in ["nut", "nut_chon", "bt_hoi", "bt_ti_thi", "bt_tang_qua"]:
		tx[n] = load(D + n + ".png")
	hop.nut = _hop(tx.nut, 14, 7)
	hop.nut_chon = _hop(tx.nut_chon, 14, 8)
	nguoi.bang_hoi_sinh = self


func _hop(t: Texture2D, ngang: int, doc: int) -> StyleBoxTexture:
	var h := StyleBoxTexture.new()
	h.texture = t
	h.texture_margin_left = ngang
	h.texture_margin_right = ngang
	h.texture_margin_top = doc
	h.texture_margin_bottom = doc
	return h


func dang_guc() -> bool:
	return is_instance_valid(nguoi) and nguoi.trang_thai == nguoi.CHET


func mo() -> bool:
	return dang_guc() and not da_chon and nguoi.dong_ho > CHO


## [việc, biểu tượng, tên, dòng nhỏ]
func cac_cach() -> Array:
	var ds := [["noi_sinh", "bt_hoi", "Hồi sinh tại nơi sinh ra", "Về " + HN.ten_ban_do(QUE.cua(nguoi.bo_hinh)[0])],
			["tai_cho", "bt_ti_thi", "Hồi sinh tại chỗ", "Miễn phí" if GIA_TAI_CHO == 0 else "Tốn %d" % GIA_TAI_CHO]]
	if HN.bac() >= 1 and not HN.neo.is_empty():
		ds.append(["be", "bt_tang_qua", "Nhờ bé gọi dậy", "%s, %s" % [HN.neo.ten, HN.ten_ban_do(HN.neo.canh)]])
	return ds


func _chon(i: int) -> void:
	var ds := cac_cach()
	if not mo() or i < 0 or i >= ds.size():
		return
	match ds[i][0]:
		"noi_sinh":
			if ChuyenCanh.dang:
				return
			da_chon = true
			ChuyenCanh.bo_hinh = nguoi.bo_hinh
			ChuyenCanh.ve_que(MAU_NOI_SINH)
		"tai_cho":
			da_chon = true
			nguoi.song_lai(nguoi.position, MAU_TAI_CHO)
		"be":
			if ChuyenCanh.dang:
				return
			da_chon = true
			ChuyenCanh.hoi_sinh_ben_be(HN.neo.canh, HN.neo.nut, MAU_BE)


func _process(delta: float) -> void:
	gio += delta
	if not dang_guc():
		da_chon = false
		chon = 0
	elif hoi and hoi.mo:
		hoi.dong()
	hien = move_toward(hien, 1.0 if mo() else 0.0, delta * 4.0)
	visible = hien > 0.0
	if visible:
		queue_redraw()


func _input(e: InputEvent) -> void:
	if not dang_guc():
		return
	if e is InputEventKey:
		if e.pressed and not e.echo and mo():
			var n := cac_cach().size()
			match e.physical_keycode:
				KEY_W, KEY_UP: chon = (chon - 1 + n) % n
				KEY_S, KEY_DOWN: chon = (chon + 1) % n
				KEY_E, KEY_SPACE, KEY_ENTER, KEY_KP_ENTER: _chon(chon)
				KEY_1, KEY_2, KEY_3: _chon(e.physical_keycode - KEY_1)
		get_viewport().set_input_as_handled()      # đang gục: không mở túi, bản đồ, hộp thoại
	elif e is InputEventMouseMotion and mo():
		var i := _o_duoi(e.position)
		if i >= 0:
			chon = i
	elif e is InputEventMouseButton:
		if e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
			_chon(_o_duoi(e.position))
		get_viewport().set_input_as_handled()


# ---------------- vẽ ----------------

func _o(i: int) -> Rect2:
	return Rect2(Vector2(size.x * 0.5 - 230.0, 300.0 + i * 78.0), Vector2(460, 66))


func _o_duoi(p: Vector2) -> int:
	for i in cac_cach().size():
		if _o(i).has_point(p):
			return i
	return -1


func _draw() -> void:
	var a := ease(hien, -2.0)
	draw_rect(Rect2(Vector2.ZERO, size), Color(0.05, 0.02, 0.03, 0.62 * a))
	_chu(Vector2(0, 226 - (1.0 - a) * 20.0), "Bạn đã gục ngã", 48, Color(1.0, 0.45, 0.38, a), size.x)
	_chu(Vector2(0, 268), "Chọn cách hồi sinh", 24, Color(KEM, a), size.x)
	var ds := cac_cach()
	for i in ds.size():
		var o := _o(i)
		o.position.y += (1.0 - a) * 30.0
		var dang := i == chon
		draw_set_transform(o.position, 0, Vector2(2, 2))
		var h: StyleBoxTexture = hop.nut_chon if dang else hop.nut
		h.modulate_color = Color(1, 1, 1, a)
		draw_style_box(h, Rect2(Vector2.ZERO, o.size / 2.0))
		draw_texture(tx[ds[i][1]], Vector2(13, 6.5 + (sin(gio * 6.0) if dang else 0.0)), Color(1, 1, 1, a))
		draw_set_transform(Vector2.ZERO, 0, Vector2.ONE)
		_chu(o.position + Vector2(84, 32), "%d. %s" % [i + 1, ds[i][2]], 24, Color(VANG if dang else KEM, a), 364, HORIZONTAL_ALIGNMENT_LEFT)
		_chu(o.position + Vector2(84, 53), ds[i][3], 12, Color(KEM, a * 0.9), 364, HORIZONTAL_ALIGNMENT_LEFT)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := HORIZONTAL_ALIGNMENT_CENTER) -> void:
	var f := get_theme_default_font()
	var c := co
	while c > 12 and f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, c).x > rong:
		c -= 12
	draw_string_outline(f, p, chu, can, rong, c, 6, Color(0.24, 0.06, 0.04, mau.a))
	draw_string(f, p, chu, can, rong, c, mau)
