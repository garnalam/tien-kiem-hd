extends Control
## Bảng kỹ năng (phím B): các nhánh của nước, nâng bậc bằng điểm kỹ năng, chọn chiêu đặt lên thanh 1..5.
## Mở bảng thì game tạm dừng.
## Phím: mũi tên / WASD chọn chiêu, Enter / Space / J nâng bậc, 1..5 đặt chiêu đang chọn vào ô, Delete gỡ khỏi thanh,
## B / Esc đóng. Chuột: bấm chọn chiêu, bấm đúp nâng bậc.

const DL := preload("res://ky_nang/du_lieu.gd")
const SO_TAY := preload("res://ky_nang/so_tay.gd")
const RONG := Vector2(980, 640)   # cao đủ cho nhánh 6 chiêu (Đao Hỏa)
const O := Vector2(270, 60)       # cỡ một ô chiêu
const CACH := 8.0

var nguoi: CharacterBody3D
var mo := false
var cot := 0        # nhánh đang chọn
var dong := 0       # chiêu trong nhánh
var bao := ""       # dòng báo ngắn ở đáy bảng
var gio_bao := 0.0
var o_chieu := {}   # Rect2 -> [cot, dong], để bấm chuột


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	process_mode = Node.PROCESS_MODE_ALWAYS
	mouse_filter = MOUSE_FILTER_IGNORE
	visible = false


func _process(delta: float) -> void:
	gio_bao = maxf(gio_bao - delta, 0.0)
	if mo:
		queue_redraw()


func _bat_tat() -> void:
	mo = not mo
	visible = mo
	mouse_filter = MOUSE_FILTER_STOP if mo else MOUSE_FILTER_IGNORE
	get_tree().paused = mo
	if mo:
		cot = 0
		dong = 0
		bao = ""
		queue_redraw()


func _so_tay():
	return nguoi.kn


func _nhanh() -> Array:
	return DL.thu_tu_nhanh(nguoi.bo_hinh)


func _id_chon() -> String:
	var ds := _nhanh()
	if ds.is_empty():
		return ""
	var ch: Array = DL.nhanh_cua(nguoi.bo_hinh)[ds[cot]].chieu
	return ch[clampi(dong, 0, ch.size() - 1)]


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo:
		return
	var k: int = e.physical_keycode
	if k == KEY_B:
		_bat_tat()
		get_viewport().set_input_as_handled()
		return
	if not mo:
		return
	get_viewport().set_input_as_handled()
	var ds := _nhanh()
	match k:
		KEY_ESCAPE:
			_bat_tat()
		KEY_LEFT, KEY_A:
			_chon(cot - 1, dong)
		KEY_RIGHT, KEY_D:
			_chon(cot + 1, dong)
		KEY_UP, KEY_W:
			_chon(cot, dong - 1)
		KEY_DOWN, KEY_S:
			_chon(cot, dong + 1)
		KEY_ENTER, KEY_KP_ENTER, KEY_SPACE, KEY_J:
			_nang()
		KEY_DELETE, KEY_BACKSPACE:
			if not ds.is_empty():
				_so_tay().go_o(_id_chon())
		KEY_1, KEY_2, KEY_3, KEY_4, KEY_5:
			_dat(k - KEY_1)
	queue_redraw()


func _gui_input(e: InputEvent) -> void:
	if not (e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT):
		return
	for r: Rect2 in o_chieu:
		if r.has_point(e.position):
			_chon(o_chieu[r][0], o_chieu[r][1])
			if e.double_click:
				_nang()
			queue_redraw()
			return


func _chon(c: int, d: int) -> void:
	var ds := _nhanh()
	if ds.is_empty():
		return
	cot = clampi(c, 0, ds.size() - 1)
	var n: int = DL.nhanh_cua(nguoi.bo_hinh)[ds[cot]].chieu.size()
	dong = clampi(d, 0, n - 1)


func _nang() -> void:
	var id := _id_chon()
	if id == "":
		return
	var st = _so_tay()
	var ly: String = st.ly_do_khong_nang(id)
	if ly != "":
		_bao(ly)
		return
	st.nang(id)
	_bao("%s lên bậc %d" % [DL.CHIEU[id].ten, st.bac(id)])


func _dat(o: int) -> void:
	var id := _id_chon()
	if id == "":
		return
	var st = _so_tay()
	if not SO_TAY.la_chu_dong(id):
		_bao("Nội tại luôn có tác dụng, không cần đặt lên thanh")
	elif st.bac(id) <= 0:
		_bao("Chưa học chiêu này")
	elif st.dat_o(id, o):
		_bao("Đặt %s vào ô %d" % [DL.CHIEU[id].ten, o + 1])


func _bao(chu: String) -> void:
	bao = chu
	gio_bao = 2.5


func _draw() -> void:
	if not mo:
		return
	o_chieu.clear()
	draw_rect(Rect2(Vector2.ZERO, size), Color(0, 0, 0, 0.55))
	var g := (size - RONG) * 0.5
	_khung(Rect2(g, RONG))
	var st = _so_tay()
	var ds := _nhanh()
	if ds.is_empty():
		_chu(g + Vector2(0, RONG.y * 0.5), "Nhân vật này chưa có bộ kỹ năng (F2 đổi sang nhân vật Hỏa)", 20, Color(0.85, 0.85, 0.9), RONG.x)
		_chu(g + Vector2(0, RONG.y - 20), "B / Esc: đóng", 14, Color(0.7, 0.7, 0.75), RONG.x)
		return
	var he: String = DL.NHAN_VAT[nguoi.bo_hinh][0]
	var mau_he: Color = DL.MAU_HE[he]
	_chu(g + Vector2(24, 38), "Kỹ năng nước %s" % DL.TEN_HE[he], 24, mau_he, 400, HORIZONTAL_ALIGNMENT_LEFT)
	_chu(g + Vector2(RONG.x - 524, 38), "Cấp %d   Kinh nghiệm %d/%d   Điểm kỹ năng: %d" % [st.cap, st.kinh_nghiem, st.can_len_cap(), st.diem],
		16, Color(1.0, 0.85, 0.45) if st.diem > 0 else Color(0.85, 0.85, 0.9), 500, HORIZONTAL_ALIGNMENT_RIGHT)
	var cay := DL.nhanh_cua(nguoi.bo_hinh)
	var vk: String = DL.NHAN_VAT[nguoi.bo_hinh][1]
	var x0 := g.x + (RONG.x - ds.size() * O.x - (ds.size() - 1) * 40.0) * 0.5
	for c in ds.size():
		var nh: Dictionary = cay[ds[c]]
		var x := x0 + c * (O.x + 40.0)
		var tieu_de: String = nh.ten + ("  (vũ khí chính)" if ds[c] == vk else "")
		_chu(Vector2(x, g.y + 76), tieu_de, 16, Color(1.0, 0.92, 0.7), O.x)
		for d in nh.chieu.size():
			var id: String = nh.chieu[d]
			var r := Rect2(Vector2(x, g.y + 88 + d * (O.y + CACH)), O)
			o_chieu[r] = [c, d]
			if d > 0 and ds[c] != "chung":
				draw_line(Vector2(x + O.x * 0.5, r.position.y - CACH), Vector2(x + O.x * 0.5, r.position.y), Color(0.6, 0.5, 0.3), 2.0)
			_o_chieu(r, id, st, c == cot and d == dong)
	_mo_ta(Rect2(g + Vector2(24, RONG.y - 120), Vector2(RONG.x - 48 - 340, 100)), _id_chon(), st)
	_thanh(Rect2(g + Vector2(RONG.x - 24 - 330, RONG.y - 120), Vector2(330, 100)), st)
	var chu := bao if gio_bao > 0.0 else "Mũi tên: chọn   Enter/Space: nâng bậc   1-5: đặt lên ô   Delete: gỡ   B/Esc: đóng"
	_chu(g + Vector2(0, RONG.y - 4), chu, 14, Color(1.0, 0.85, 0.4) if gio_bao > 0.0 else Color(0.7, 0.7, 0.75), RONG.x)


func _o_chieu(r: Rect2, id: String, st, chon: bool) -> void:
	var du: Dictionary = DL.CHIEU[id]
	var bac: int = st.bac(id)
	var mo_khoa: bool = st.mo_khoa(id)
	var mau_he: Color = DL.MAU_HE.get(du.he, Color.WHITE)
	draw_rect(r, Color(1.0, 0.85, 0.35) if chon else Color(0.78, 0.62, 0.32) if mo_khoa else Color(0.35, 0.32, 0.3))
	draw_rect(r.grow(-3), Color(0.1, 0.09, 0.14) if bac > 0 else Color(0.07, 0.07, 0.09))
	if bac > 0:
		draw_rect(r.grow(-3), Color(mau_he, 0.18))
	var mau_ten := Color(1.0, 0.95, 0.85) if bac > 0 else Color(0.8, 0.78, 0.75) if mo_khoa else Color(0.45, 0.45, 0.48)
	_chu(r.position + Vector2(10, 24), du.ten, 17, mau_ten, r.size.x - 20, HORIZONTAL_ALIGNMENT_LEFT)
	_chu(r.position + Vector2(10, 46), _ten_loai(du.loai), 12, Color(0.7, 0.7, 0.75), 120, HORIZONTAL_ALIGNMENT_LEFT)
	# Bậc: 5 chấm
	for i in DL.BAC_TOI_DA:
		var c := r.position + Vector2(r.size.x - 70 + i * 12, 44)
		draw_rect(Rect2(c, Vector2(8, 8)), mau_he if i < bac else Color(0.25, 0.25, 0.28))
	var o: int = st.thanh.find(id)
	if o >= 0:
		_chu(r.position + Vector2(r.size.x - 44, 24), "[%d]" % (o + 1), 14, Color(1.0, 0.85, 0.4), 40, HORIZONTAL_ALIGNMENT_RIGHT)
	elif not mo_khoa:
		_chu(r.position + Vector2(r.size.x - 64, 24), "khoá", 12, Color(0.5, 0.5, 0.55), 60, HORIZONTAL_ALIGNMENT_RIGHT)


func _ten_loai(loai: String) -> String:
	return {"don": "Đánh 1 con", "nhieu": "Nhiều con", "buff": "Buff bản thân", "tuyet": "Tuyệt kỹ", "noi_tai": "Nội tại"}.get(loai, loai)


## Mô tả chiêu đang chọn: số liệu bậc hiện tại và bậc kế.
func _mo_ta(r: Rect2, id: String, st) -> void:
	_khung(r)
	if id == "":
		return
	var du: Dictionary = DL.CHIEU[id]
	var bac: int = st.bac(id)
	_chu(r.position + Vector2(12, 24), "%s  (bậc %d/%d)" % [du.ten, bac, DL.BAC_TOI_DA], 17, DL.MAU_HE.get(du.he, Color.WHITE), r.size.x - 24, HORIZONTAL_ALIGNMENT_LEFT)
	var f := get_theme_default_font()
	draw_string(f, r.position + Vector2(12, 46), du.mo_ta, HORIZONTAL_ALIGNMENT_LEFT, r.size.x - 24, 14, Color(0.85, 0.85, 0.9))
	var y := 68.0
	if bac > 0:
		_chu(r.position + Vector2(12, y), "Hiện tại: " + _so_lieu(du, bac), 13, Color(0.8, 0.95, 0.8), r.size.x - 24, HORIZONTAL_ALIGNMENT_LEFT)
		y += 20.0
	if bac < DL.BAC_TOI_DA:
		var ly: String = st.ly_do_khong_nang(id)
		var them := "" if ly == "" else "   (%s)" % ly
		_chu(r.position + Vector2(12, y), "Bậc %d: %s%s" % [bac + 1, _so_lieu(du, bac + 1), them], 13,
			Color(1.0, 0.85, 0.5) if ly == "" else Color(0.65, 0.6, 0.55), r.size.x - 24, HORIZONTAL_ALIGNMENT_LEFT)


func _so_lieu(du: Dictionary, bac: int) -> String:
	var ds := []
	if du.has("sat"):
		ds.append("sát thương x%.1f" % DL.theo_bac(du.sat, bac))
	if du.has("so") and du.loai != "tuyet":
		var so: int = DL.theo_bac(du.so, bac)
		if so > 1:
			ds.append("%d mục tiêu" % so)
	if du.has("hieu_ung"):
		var hu: Dictionary = du.hieu_ung
		ds.append("%s %ds" % [DL.TEN_HIEU_UNG.get(hu.loai, hu.loai), DL.theo_bac(hu.giay, bac)])
		if hu.has("kem"):
			ds.append(DL.TEN_HIEU_UNG.get(hu.kem.loai, hu.kem.loai))
	if du.has("buff"):
		var b: Dictionary = du.buff
		if b.has("giam_sat"):
			ds.append("giảm %d%% sát thương nhận" % roundi(DL.theo_bac(b.giam_sat, bac) * 100))
		if b.has("tang_cong"):
			ds.append("+%d%% sát thương" % roundi(DL.theo_bac(b.tang_cong, bac) * 100))
		if b.has("hut_mau"):
			ds.append("hút %d%% máu" % roundi(DL.theo_bac(b.hut_mau, bac) * 100))
		ds.append("%ds" % DL.theo_bac(b.giay, bac))
	if du.has("noi_tai"):
		var nt: Dictionary = du.noi_tai
		if nt.has("ti_le"):
			ds.append("%d%% đốt khi đánh trúng" % roundi(DL.theo_bac(nt.ti_le, bac) * 100))
		if nt.has("tang"):
			ds.append("+%d%% sát thương lên quái đang cháy" % roundi(DL.theo_bac(nt.tang, bac) * 100))
	if du.has("mp"):
		ds.append("MP %d" % DL.theo_bac(du.mp, bac))
		ds.append("hồi %.1fs" % DL.theo_bac(du.hoi, bac))
	return ", ".join(ds)


## Thanh 5 ô như trong trận, để xem chiêu nào đang ở đâu.
func _thanh(r: Rect2, st) -> void:
	_khung(r)
	_chu(r.position + Vector2(0, 22), "Thanh kỹ năng", 15, Color(1.0, 0.92, 0.7), r.size.x)
	for i in DL.SO_O:
		var q := r.position + Vector2(12 + i * 62, 32)
		_khung(Rect2(q, Vector2(56, 56)))
		_chu(q + Vector2(4, 16), str(i + 1), 13, Color(1.0, 0.92, 0.7), 14)
		var id: String = st.thanh[i]
		if id != "":
			var f := get_theme_default_font()
			draw_multiline_string(f, q + Vector2(2, 30), DL.CHIEU[id].ten, HORIZONTAL_ALIGNMENT_CENTER, 52, 11, 2, Color(1.0, 0.95, 0.85))


func _khung(r: Rect2) -> void:
	draw_rect(r, Color(0.78, 0.62, 0.32))
	draw_rect(r.grow(-3), Color(0.1, 0.09, 0.14, 0.97))


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := HORIZONTAL_ALIGNMENT_CENTER) -> void:
	var f := get_theme_default_font()
	draw_string_outline(f, p, chu, can, rong, co, 5, Color.BLACK)
	draw_string(f, p, chu, can, rong, co, mau)
