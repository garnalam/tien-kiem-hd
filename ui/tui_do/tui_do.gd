extends Control
## Cửa sổ Nhân vật + Túi đồ (14/12/2026), theo bản phác gen_ai/dau_vao/ui/nhan_vat_tui_do_1.png (Lệnh 4).
## Mở/đóng: phím B hoặc nút túi (trang phải là túi đồ), phím C hoặc nút nhân vật (trang phải là điểm Tiềm Năng); Esc hoặc nút X để đóng. Mở thì game tạm dừng.
## Trang trái: nhân vật đang chơi (cử động, xoay), 6 ô trang bị, tên, cảnh giới, tu vi, 6 chỉ số.
## Trang phải: 5 thẻ lọc, lưới 5x6 vật phẩm (nhiều hơn thì sang trang), tiền vàng.
## Trang bị (29/12, trang_bi/trang_bi.gd): bấm món trong túi để mặc, bấm ô đang mặc để tháo; vũ khí, mũ, giáp khác bộ mặc lẫn được.
## Rê chuột hiện bảng thông tin: hình to, tên, kiểu, cấp, chỉ số so với món đang mặc.
## Đồ vẽ: PixelLab (tools/ui_tui_do.py, cắt bằng tools/ui_cat_tui_do.py). Khung cửa sổ phóng x2, kéo dài theo chiều dọc
## ở dải trơn giữa trang (tex y 128..144) nên mái, góc, tua không méo.

const D := "res://ui/tui_do/"
const CHU := preload("res://ui/phong_chu/chu.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const CHON := preload("res://ui/chon_nv/chon_nv.gd")
const TB := preload("res://trang_bi/trang_bi.gd")
const KEM := Color(0.98, 0.93, 0.82)
const NAU := Color(0.32, 0.14, 0.08)
const VIEN := Color(0.12, 0.04, 0.03)
const VANG := Color(1.0, 0.86, 0.5)
const DO := Color(0.55, 0.2, 0.1)
const XANH := Color(0.1, 0.42, 0.12)
enum { TUI_DO, TIEM_NANG }                 # trang bên phải: túi đồ (B) hay điểm tiềm năng (C)
const DONG := [["kiem_cheo", "Ngoại lực", "+3 Công vật lí"], ["sach_tim", "Nội lực", "+3 Công phép"],
	["canh", "Thân pháp", "Bạo kích, đánh nhanh"], ["tim", "Thể chất", "+40 Sinh lực"]]
# màu phẩm cấp
const PHAM := {"thuong": [Color(0.9, 0.9, 0.88), "Thường"], "tot": [Color(0.45, 0.95, 0.45), "Tốt"],
	"hiem": [Color(0.45, 0.7, 1.0), "Hiếm"], "quy": [Color(0.85, 0.5, 1.0), "Quý"], "than": [Color(1.0, 0.65, 0.25), "Thần phẩm"]}
const THE := [["tat_ca", "Tất cả"], ["trang_bi", "Trang bị"], ["dan_duoc", "Đan dược"], ["nguyen_lieu", "Vật liệu"], ["nhiem_vu", "Nhiệm vụ"]]
# túi đồ ban đầu: [biểu tượng, tên, số, loại, phẩm, 3 dòng]
const TUI := [
	["thuoc_do", "Hồi Huyết Đan", 10, "dan_duoc", "thuong", ["Hồi 500 sinh lực", "Dùng nhanh: phím U", "Chờ 10 giây giữa hai lần"]],
	["thuoc_xanh", "Hồi Linh Đan", 10, "dan_duoc", "thuong", ["Hồi 30 chân khí", "Dùng nhanh: phím I", "Chờ 10 giây giữa hai lần"]],
	["thuoc_tim", "Tử Linh Dịch", 3, "dan_duoc", "hiem", ["Tấn công +20% trong 60 giây", "Luyện từ Tử Tinh", "Không dùng chung với rượu"]],
	["giay_vang", "Bùa Truyền Tống", 2, "dan_duoc", "tot", ["Về ngay Quảng trường", "Kinh Thành", "Không dùng khi đang đánh"]],
	["la_thuoc", "Bách Thảo", 20, "nguyen_lieu", "thuong", ["Thảo dược thường gặp", "Dùng luyện Hồi Huyết Đan", "Mọc ven đường Kinh Thành"]],
	["qua_do", "Hồng Quả", 15, "nguyen_lieu", "thuong", ["Quả chín đỏ, vị ngọt", "Dùng luyện đan", "Bán ở chợ Đông"]],
	["nhan_sam", "Nhân Sâm Trăm Năm", 6, "nguyen_lieu", "quy", ["Linh dược quý hiếm", "Tăng tu vi khi luyện đan", "Đào ở núi sâu Mộc Quốc"]],
	["quang_lam", "Lam Tinh Thạch", 12, "nguyen_lieu", "tot", ["Đá chứa thủy khí", "Rèn vũ khí hệ Thủy", "Khai thác ở Thủy Quốc"]],
	["quang_sat", "Huyền Thiết", 30, "nguyen_lieu", "thuong", ["Sắt đen cứng chắc", "Vật liệu rèn cơ bản", "Thợ rèn thu mua"]],
	["quang_vang", "Kim Khoáng", 8, "nguyen_lieu", "tot", ["Quặng vàng lẫn đá", "Rèn trang bị hệ Kim", "Nung chảy ra vàng"]],
	["thach_anh_tim", "Tử Tinh", 4, "nguyen_lieu", "quy", ["Tinh thể tím đầy linh khí", "Luyện Tử Linh Dịch", "Rất hiếm gặp"]],
	["ngoc_bich", "Bích Ngọc", 3, "nguyen_lieu", "hiem", ["Ngọc xanh trong vắt", "Khảm vào trang bị", "Tăng phòng thủ"]],
	["linh_thach", "Linh Thạch", 25, "nguyen_lieu", "hiem", ["Đá chứa linh khí tinh khiết", "Dùng để đột phá cảnh giới", "Tiền của người tu tiên"]],
	["sach_lam", "Cơ Bản Tâm Pháp", 1, "nhiem_vu", "tot", ["Bí kíp nhập môn", "Đọc để mở chiêu U", "Nhiệm vụ: Thiên Cơ Các"]],
	["sach_tim", "Kiếm Phổ Tàn Quyển", 1, "nhiem_vu", "quy", ["Nửa cuốn kiếm phổ cổ", "Tìm nửa còn lại", "Nhiệm vụ: Kiếm Trủng"]],
	["thu_tin", "Thư Tiến Cử", 1, "nhiem_vu", "thuong", ["Thư của chưởng quầy", "Đưa cho Các chủ", "Thiên Cơ Các"]],
	["ban_do", "Bản Đồ Kinh Thành", 1, "nhiem_vu", "thuong", ["Vẽ 7 khu Kinh Thành", "Mở bản đồ: phím M", "Quà của lính gác"]],
]
# 6 ô trang bị đang mặc, thứ tự trên màn hình
const O_MAC := ["vu_khi", "mu", "giap", "ngoc", "giay", "dai"]
const BT_O := {"mu": "mu", "giap": "giap", "ngoc": "ngoc_boi", "giay": "giay", "dai": "dai_lung"}      # hình mờ khi ô trống
# khung cửa sổ: ảnh 423x238, phóng x2, kéo dọc thành CAO điểm ảnh
const CAO := 325.0
const GOC := Vector2(217, 35)
const TRAI := Rect2(325, 153, 292, 492)     # trang trái (toạ độ màn hình)
const PHAI := Rect2(665, 161, 286, 480)     # trang phải
const O := 57.0                             # bước ô túi đồ

var nguoi: Node
var mo := false
var hien := 0.0          # 0..1 mở cửa sổ
var gio := 0.0
var tx := {}
var hop := {}
var the := 0
var trang := TUI_DO
var thu := {"ngoai": 0, "noi": 0, "than": 0, "the": 0}      # điểm đang thử, bấm Xác nhận mới tính
var hoi_tay := 0.0       # đang hỏi lại "Chắc chưa?" trước khi tẩy điểm
var ds: Array = []       # vật phẩm đang hiện theo thẻ
var hien_o: Array = []   # 0..1 từng ô bật lên
var tro := ""            # thứ đang rê chuột: "o3", "mac2", "the1", "dong"
var tro_gio := 0.0
var vang_hien := 0.0
var hinh: AnimatedSprite2D
var co_nv := 2.0      # cỡ hiện của nhân vật (2 x CO_NGUOI)
var hat: CPUParticles2D
var mac: Array = []       # 6 món đang mặc (từ điển như trang_bi.gd mon()), ô trống = {}
var trang_tui := 0        # trang túi đang xem
var sang := 0.0           # vừa thay đồ: đĩa ngọc và người loé sáng
var loi := ""             # dòng chữ bay lên khi thay đồ
var nay := {}             # ô đang mặc vừa đổi: nảy một cái
var doi_cs := {}          # chỉ số vừa tăng giảm bao nhiêu, hiện một lúc cạnh số
var gio_cs := 0.0
var lop_tren: Control     # lớp vẽ bảng chú thích, nằm trên cả hình nhân vật


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	texture_filter = TEXTURE_FILTER_NEAREST
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	visible = false
	for n in ["cua_so", "o_trang_bi", "o_do", "o_do_chon", "tab", "tab_chon", "vang", "chu_thich", "bien_ten",
			"bien_canh_gioi", "dong", "khung_chi_so", "thanh_tu_vi", "be_nguoi"]:
		tx[n] = load(D + n + ".png")
	for f in DirAccess.get_files_at(D):
		f = f.trim_suffix(".import").trim_suffix(".remap")     # bản xuất game chỉ còn tệp .import
		if f.begins_with("bt_") and f.ends_with(".png") and not tx.has(f.get_basename()):
			tx[f.get_basename()] = load(D + f)
	var c := StyleBoxTexture.new()
	c.texture = tx.cua_so
	c.texture_margin_left = 211
	c.texture_margin_right = 212
	c.texture_margin_top = 128
	c.texture_margin_bottom = 94
	c.axis_stretch_vertical = StyleBoxTexture.AXIS_STRETCH_MODE_TILE_FIT
	hop.cua_so = c
	hop.o = _hop(tx.o_do, 8)
	hop.o_chon = _hop(tx.o_do_chon, 8)
	hop.tab = _hop(tx.tab, 8)
	hop.tab_chon = _hop(tx.tab_chon, 8)
	hop.chu_thich = _hop(tx.chu_thich, 22)
	hop.bien_ten = _hop(tx.bien_ten, 22)
	hop.canh_gioi = _hop(tx.bien_canh_gioi, 40)
	hop.chi_so = _hop(tx.khung_chi_so, 12)
	hop.tu_vi = _hop(tx.thanh_tu_vi, 8)
	hop.vang = _hop(tx.vang, 30)
	hinh = AnimatedSprite2D.new()
	hinh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	hinh.scale = Vector2(2, 2)
	hinh.offset = Vector2(0, -32)
	hinh.position = Vector2(TRAI.position.x + 146, TRAI.position.y + 196)
	add_child(hinh)
	hat = CPUParticles2D.new()
	hat.amount = 18
	hat.lifetime = 1.8
	hat.position = hinh.position
	hat.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	hat.emission_rect_extents = Vector2(60, 8)
	hat.direction = Vector2(0, -1)
	hat.spread = 10.0
	hat.gravity = Vector2.ZERO
	hat.initial_velocity_min = 18.0
	hat.initial_velocity_max = 40.0
	hat.scale_amount_min = 1.0
	hat.scale_amount_max = 2.0
	hat.color = Color(1.0, 0.85, 0.45, 0.8)
	var g := GradientTexture2D.new()
	g.width = 6
	g.height = 6
	g.fill = GradientTexture2D.FILL_RADIAL
	g.fill_from = Vector2(0.5, 0.5)
	g.fill_to = Vector2(1.0, 0.5)
	var gr := Gradient.new()
	gr.set_color(0, Color(1, 1, 1, 1))
	gr.set_color(1, Color(1, 1, 1, 0))
	g.gradient = gr
	hat.texture = g
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	hat.material = m
	hat.show_behind_parent = true
	add_child(hat)
	lop_tren = Control.new()
	lop_tren.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	lop_tren.mouse_filter = Control.MOUSE_FILTER_IGNORE
	lop_tren.texture_filter = TEXTURE_FILTER_NEAREST
	lop_tren.draw.connect(func(): _ve_chu_thich(lop_tren))
	add_child(lop_tren)


func _hop(t: Texture2D, l: int) -> StyleBoxTexture:
	var s := StyleBoxTexture.new()
	s.texture = t
	var d := mini(l, int(t.get_height() / 2.0) - 1)
	s.texture_margin_left = l
	s.texture_margin_right = l
	s.texture_margin_top = d
	s.texture_margin_bottom = d
	return s


# ---------------------------------------------------------------- mở / đóng

## Đang mở trang này thì đóng; đang mở trang kia thì chuyển sang.
func bat_tat(tr := TUI_DO) -> void:
	if mo and trang == tr:
		dong()
	else:
		mo_ra(tr)


func mo_ra(tr := TUI_DO) -> void:
	if trang != tr:
		trang = tr
		tro = ""
	_bo_thu()
	if mo:
		return
	mo = true
	visible = true
	mouse_filter = Control.MOUSE_FILTER_STOP
	get_tree().paused = true
	_nap_nguoi()
	_loc(the)
	vang_hien = 0.0
	var tw := create_tween()
	tw.tween_property(self, "hien", 1.0, 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	hat.emitting = true


func dong() -> void:
	if not mo:
		return
	mo = false
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	hat.emitting = false
	var tw := create_tween()
	tw.tween_property(self, "hien", 0.0, 0.2).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN)
	tw.tween_callback(func():
		visible = false
		get_tree().paused = false)


func _bo() -> String:
	return nguoi.bo_hinh if nguoi and nguoi.get("bo_hinh") else "kim_giao"


## Hình nhân vật: đúng tấm đang dùng ngoài game, nên mặc gì thấy nấy.
func _nap_nguoi() -> void:
	var bo := _bo()
	if nguoi:
		hinh.sprite_frames = nguoi.hinh.sprite_frames
	co_nv = 2.0 * load("res://nhan_vat/nhan_vat.gd").get_script_constant_map().CO_NGUOI.get(bo, 1.0)      # ai cũng cao như nhau, đúng như trong game
	for h in CHON.HE:
		for p in h.phai:
			if p.nam == bo or p.nu == bo:
				hat.color = Color(h.mau, 0.8)
	mac = []
	var d := TB.dang_mac(bo)
	for o: String in O_MAC:
		mac.append(TB.mon(bo, d[o]) if d[o] != "" else {})


func _loc(i: int) -> void:
	the = i
	trang_tui = 0
	_xep()
	hien_o.clear()
	for k in 30:
		hien_o.append(-0.05 * k)    # bật lên lần lượt


## Xếp lại túi: đồ chưa mặc đứng trước, rồi đan dược, vật liệu, đồ nhiệm vụ.
func _xep() -> void:
	ds = []
	var bo := _bo()
	var d := TB.dang_mac(bo).values()
	if THE[the][0] in ["tat_ca", "trang_bi"]:
		for ma: String in TB.kho(bo):
			if not ma in d:
				ds.append(TB.mon(bo, ma))
	for v: Array in TUI:
		if THE[the][0] == "tat_ca" or v[3] == THE[the][0]:
			ds.append({"anh": tx["bt_" + v[0]], "ten": v[1], "so": v[2], "loai": v[3], "pham": v[4], "dong": v[5]})
	trang_tui = clampi(trang_tui, 0, _so_trang() - 1)


func _so_trang() -> int:
	return maxi(1, ceili(ds.size() / 30.0))


func _sang_trang(b: int) -> void:
	var t := clampi(trang_tui + b, 0, _so_trang() - 1)
	if t != trang_tui:
		trang_tui = t
		for k in 30:
			hien_o[k] = -0.02 * k


## Chỉ số thật lúc này, để biết thay đồ xong tăng giảm bao nhiêu.
func _so_that() -> Dictionary:
	var c := TV.chi_so()
	var d: Dictionary = TB.tong(_bo())
	return {"mau": c.mau, "vat_li": c.vat_li, "phep": c.phep, "luc": d.luc, "thu": d.thu, "toc": d.toc}


## Mặc món ma, hoặc tháo ô o khi ma rỗng.
func _thay(o: String, ma: String) -> void:
	var bo := _bo()
	var cu := _so_that()
	var cu_ma: String = TB.dang_mac(bo)[o]
	if ma != "":
		TB.mac(bo, ma)
	else:
		TB.thao(bo, o)
	if nguoi:
		nguoi.doi_do()
	var sau := _so_that()
	doi_cs = {}
	for k: String in sau:
		doi_cs[k] = sau[k] - cu[k]
	gio_cs = 2.5
	var dt := hinh.animation
	var kh := hinh.frame
	_nap_nguoi()
	if hinh.sprite_frames.has_animation(dt):
		hinh.play(dt)
		hinh.frame = kh
	_xep()
	nay[o] = 1.0
	sang = 1.0
	loi = ("Đã cầm " if o == "vu_khi" else "Đã mặc ") + TB.mon(bo, ma).ten if ma != "" else ("Đã cất " if o == "vu_khi" else "Đã tháo ") + TB.mon(bo, cu_ma).ten
	tro_gio = 0.0


# ---------------------------------------------------------------- cập nhật

func _process(delta: float) -> void:
	if not visible:
		return
	gio += delta
	tro_gio += delta
	hoi_tay = maxf(hoi_tay - delta, 0.0)
	for k in hien_o.size():
		hien_o[k] = minf(hien_o[k] + delta * 5.0, 1.0)
	vang_hien = move_toward(vang_hien, 1250.0, delta * 2500.0)
	sang = move_toward(sang, 0.0, delta * 1.4)
	gio_cs = maxf(gio_cs - delta, 0.0)
	for k: String in nay:
		nay[k] = move_toward(nay[k], 0.0, delta * 3.0)
	# nhân vật xoay một vòng cho thấy đủ các phía của bộ đồ, vòng đứng xen vòng đi bộ
	var vong := int(gio / 7.2)
	var buoc := fmod(gio, 7.2)
	var nhip := 0 if buoc < 1.6 else mini(1 + int((buoc - 1.6) / 0.8), 7)
	var h: String = ("dung_" if vong % 2 == 0 else "di_") + ["xuong", "cheo_xuong", "trai", "cheo_len", "len", "cheo_len", "trai", "cheo_xuong"][nhip]
	var bf := hinh.sprite_frames
	if bf and not bf.has_animation(h):
		h = h.replace("cheo_xuong", "trai").replace("cheo_len", "trai")
	if bf and bf.has_animation(h) and (hinh.animation != h or not hinh.is_playing()):
		var k := hinh.frame
		hinh.play(h)
		hinh.frame = k
	hinh.flip_h = nhip >= 5
	hinh.self_modulate = Color(1, 1, 1).lerp(Color(2.2, 2.0, 1.6), sang * sang)
	var s := lerpf(0.9, 1.0, hien)
	modulate.a = clampf(hien, 0.0, 1.0)
	hinh.scale = Vector2(co_nv, co_nv)
	hinh.position = _dat(Vector2(TRAI.position.x + 146, TRAI.position.y + 196), s)
	hat.position = hinh.position
	queue_redraw()
	lop_tren.queue_redraw()


## Toạ độ khi cửa sổ đang phóng to dần quanh tâm màn hình.
func _dat(p: Vector2, s: float) -> Vector2:
	var t := Vector2(640, 360)
	return t + (p - t) * s


func _o_tui(k: int) -> Rect2:
	k %= 30
	return Rect2(PHAI.position + Vector2(1 + (k % 5) * O, 44 + (k / 5) * O), Vector2(O - 2, O - 2))


## Nút lật trang: 0 lùi, 1 tới.
func _o_lat(i: int) -> Rect2:
	return Rect2(Vector2(PHAI.position.x + 2 + i * 96, PHAI.end.y - 36), Vector2(28, 30))


func _o_mac(i: int) -> Rect2:
	var x := 10.0 if i < 3 else 230.0
	return Rect2(TRAI.position + Vector2(x, 14 + (i % 3) * 64), Vector2(52, 52))


func _o_the(i: int) -> Rect2:
	var x := PHAI.position.x
	for k in i:
		x += _rong_the(k) + 1
	return Rect2(Vector2(x, PHAI.position.y + 4), Vector2(_rong_the(i), 30))


func _rong_the(i: int) -> float:
	var f := get_theme_default_font()
	return f.get_string_size(THE[i][1], HORIZONTAL_ALIGNMENT_LEFT, -1, 12).x + 12


# ---------------------------------------------------------------- vẽ

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, size), Color(0.02, 0.01, 0.03, 0.6 * hien))
	if hien <= 0.01:
		return
	var s := lerpf(0.9, 1.0, hien)
	var t := Vector2(640, 360)
	draw_set_transform(t - t * s, 0.0, Vector2(s, s))
	# khung cửa sổ x2
	draw_set_transform(t - t * s + GOC * s, 0.0, Vector2(2, 2) * s)
	draw_style_box(hop.cua_so, Rect2(0, 0, 423, CAO))
	draw_set_transform(t - t * s, 0.0, Vector2(s, s))
	_chu(Vector2(325, 130), "Nhân Vật", 24, KEM, 292, 0)
	_chu(Vector2(665, 130), "Túi Đồ" if trang == TUI_DO else "Tiềm Năng", 24, KEM, 286, 0)
	if tro == "dong":
		draw_circle(Vector2(971, 121), 18, Color(1, 0.8, 0.4, 0.3))
	_ve_trai()
	if trang == TUI_DO:
		_ve_phai()
	else:
		_ve_tiem_nang()


func _ve_trai() -> void:
	var p := TRAI.position
	# đĩa ngọc sau lưng nhân vật, sáng thở
	var be: Texture2D = tx.be_nguoi
	draw_texture_rect(be, Rect2(p + Vector2(146 - 63, 116 - 62), Vector2(126, 124)), false, Color(1.0 + sang, 1.0 + sang, 1.0 + sang * 0.6, 0.28 + 0.1 * sin(gio * 1.6) + 0.6 * sang))
	# 6 ô trang bị
	for i in 6:
		var r := _o_mac(i)
		draw_texture(tx.o_trang_bi, r.position)
		var c := r.get_center()
		if mac[i].is_empty():
			draw_texture_rect(tx["bt_" + BT_O[O_MAC[i]]], Rect2(c - Vector2(20, 20), Vector2(40, 40)), false, Color(0.25, 0.2, 0.2, 0.35))
		else:
			_ve_mon(self, mac[i], c, 1.0 + (0.06 if tro == "mac%d" % i else 0.0) + 0.35 * nay.get(O_MAC[i], 0.0))
			if mac[i].pham in ["hiem", "quy", "than"]:
				draw_rect(r.grow(-3), Color(PHAM[mac[i].pham][0], 0.55 + 0.25 * sin(gio * 2.4 + i)), false, 1.0)
		# ánh lướt qua từng ô một
		var lu := fmod(gio * 0.6 + i * 0.17, 1.0)
		if lu < 0.15:
			draw_rect(Rect2(r.position + Vector2(4 + lu / 0.15 * 40, 4), Vector2(4, 44)), Color(1, 1, 0.9, 0.25))
		if tro == "mac%d" % i:
			draw_rect(r.grow(2), Color(1, 0.85, 0.4, 0.6 + 0.3 * sin(gio * 6.0)), false, 2.0)
	# tên, cảnh giới, tu vi
	var ten := "Thiếu Hiệp"
	draw_style_box(hop.bien_ten, Rect2(p + Vector2(56, 210), Vector2(180, 30)))
	_chu(p + Vector2(56, 233), ten, 24, KEM, 180, 0)
	draw_style_box(hop.canh_gioi, Rect2(p + Vector2(4, 248), Vector2(284, 32)))
	_chu(p + Vector2(4, 272), TV.canh_gioi(), 24, KEM, 284, 0)
	var tv := Rect2(p + Vector2(16, 290), Vector2(260, 18))
	draw_style_box(hop.tu_vi, tv)
	var dien := TV.phan() * hien
	var trong := Rect2(tv.position + Vector2(5, 5), Vector2((tv.size.x - 10) * dien, tv.size.y - 10))
	draw_rect(trong, Color(0.35, 0.85, 0.35))
	var lu2 := fmod(gio * 0.5, 1.0) * trong.size.x
	draw_rect(Rect2(trong.position + Vector2(lu2, 0), Vector2(3, trong.size.y)), Color(1, 1, 1, 0.5))
	_chu(tv.position + Vector2(0, 14), "Cấp %d  -  cao nhất" % TV.cap if TV.cap >= TV.CAP_TOI else "Cấp %d  -  Kinh nghiệm %s / %s" % [TV.cap, _so(TV.kn), _so(TV.can(TV.cap))], 12, KEM, tv.size.x, 0)
	# 6 chỉ số thật; đang thử điểm thì hiện số sau khi cộng, chữ xanh
	var k := Rect2(p + Vector2(8, 316), Vector2(276, 170))
	draw_style_box(hop.chi_so, k)
	var cs := TV.chi_so()
	var moi := TV.chi_so(thu) if trang == TIEM_NANG else cs
	var mau: float = nguoi.mau if nguoi else float(cs.mau)
	var do_: Dictionary = TB.tong(_bo())
	var dong_cs := [["tim", "Sinh lực", "%d / %d" % [ceili(mau), moi.mau], moi.mau != cs.mau, "mau"], ["kiem_cheo", "Công vật lí", str(moi.vat_li), moi.vat_li != cs.vat_li, "vat_li"],
		["giot_nuoc", "Chân khí", "%d / %d" % [nguoi.noi_luc, nguoi.noi_luc_toi_da] if nguoi else "100 / 100", false, "luc"], ["sach_tim", "Công phép", str(moi.phep), moi.phep != cs.phep, "phep"],
		["bao_kich", "Bạo kích", "%d (%s)" % [moi.bao, _phan_tram(moi.bao)], moi.bao != cs.bao, ""], ["canh", "Nhanh nhẹn", "%d (%s)" % [moi.nhanh, _phan_tram(moi.nhanh)], moi.nhanh != cs.nhanh, ""],
		["khien", "Phòng thủ", str(do_.thu), false, "thu"], ["giay", "Tốc độ", "+%d%%" % do_.toc, false, "toc"]]
	for i in 8:
		var o := k.position + Vector2(14 + (i % 2) * 134, 10 + (i / 2) * 39)
		draw_texture_rect(tx["bt_" + dong_cs[i][0]], Rect2(o, Vector2(26, 26)), false)
		_chu(o + Vector2(30, 12), dong_cs[i][1], 12, NAU, 90, 1)
		_chu(o + Vector2(30, 28), dong_cs[i][2], 12, XANH if dong_cs[i][3] else DO, 98, 1)
		var dc: int = doi_cs.get(dong_cs[i][4], 0)
		if gio_cs > 0.0 and dc != 0:      # chỉ số vừa đổi
			_chu(o + Vector2(94, 12 - 6.0 * clampf(2.5 - gio_cs, 0.0, 1.0)), ("▲%d" if dc > 0 else "▼%d") % absi(dc), 12, Color(0.1, 0.5, 0.15, minf(gio_cs, 1.0)) if dc > 0 else Color(0.75, 0.12, 0.1, minf(gio_cs, 1.0)), 60, 1)
	if sang > 0.0 and loi != "":
		_chu(p + Vector2(0, 40 - 24.0 * (1.0 - sang)), loi, 12, Color(VANG, minf(sang * 2.0, 1.0)), TRAI.size.x, 0)


## Một món nằm giữa ô: hình đồ mới ô 64 vẽ đúng cỡ, biểu tượng cũ thu về 44.
func _ve_mon(cv: CanvasItem, v: Dictionary, c: Vector2, to := 1.0, mo_ta := Color.WHITE) -> void:
	var a: Texture2D = v.anh
	var co := (Vector2(64, 64) if a.get_width() == 64 else Vector2(44, 44)) * to
	cv.draw_texture_rect(a, Rect2((c - co / 2.0).round(), co), false, mo_ta)




## 10 điểm Bạo kích / Nhanh nhẹn = 1%.
func _phan_tram(n: int) -> String:
	return (str(n / 10) if n % 10 == 0 else "%d,%d" % [n / 10, n % 10]) + "%"


# ---------------------------------------------------------------- trang Tiềm Năng

func _o_dong(i: int) -> Rect2:
	return Rect2(PHAI.position + Vector2(1, 50 + i * 84), Vector2(284, 78))


## k = 0 nút trừ, 1 nút cộng.
func _o_nut(i: int, k: int) -> Rect2:
	return Rect2(_o_dong(i).position + Vector2(202 + k * 36, 36), Vector2(30, 28))


func _o_lenh(i: int) -> Rect2:
	return Rect2(PHAI.position + Vector2([1, 82, 177][i], 396), Vector2([78, 92, 108][i], 34))


func _dang_thu() -> int:
	return thu.ngoai + thu.noi + thu.than + thu.the


## Lệnh thứ i có bấm được lúc này không.
func _lenh_duoc(i: int) -> bool:
	return [TV.con_lai() - _dang_thu() > 0, TV.da_cong() > 0, _dang_thu() > 0][i]


func _ve_tiem_nang() -> void:
	var p := PHAI.position
	var con := TV.con_lai() - _dang_thu()
	draw_style_box(hop.canh_gioi, Rect2(p + Vector2(2, 6), Vector2(282, 34)))
	_chu(p + Vector2(2, 28), "Còn %d điểm" % con + ("    Đang thử %d điểm" % _dang_thu() if _dang_thu() > 0 else ""), 12, VANG if con > 0 else KEM, 282, 0)
	var cs := TV.chi_so()
	var moi := TV.chi_so(thu)
	var so := [[cs.vat_li, moi.vat_li], [cs.phep, moi.phep], [_phan_tram(cs.bao) + ", " + _phan_tram(cs.nhanh), _phan_tram(moi.bao) + ", " + _phan_tram(moi.nhanh)], [cs.mau, moi.mau]]
	for i in 4:
		var l: String = TV.LOAI[i]
		var r := _o_dong(i)
		draw_style_box(hop.chi_so, r)
		draw_style_box(hop.o, Rect2(r.position + Vector2(10, 14), Vector2(50, 50)))
		draw_texture_rect(tx["bt_" + DONG[i][0]], Rect2(r.position + Vector2(15, 19), Vector2(40, 40)), false)
		_chu(r.position + Vector2(68, 27), DONG[i][1] + (" (chính)" if TV.chinh(_bo()) == l else ""), 12, NAU, 130, 1)
		_chu(r.position + Vector2(68, 45), DONG[i][2], 12, Color(0.45, 0.28, 0.16), 134, 1)
		var doi: bool = thu[l] > 0
		_chu(r.position + Vector2(68, 63), str(so[i][1]) if i == 2 and doi else "%s thành %s" % so[i] if doi else str(so[i][0]), 12, XANH if doi else DO, 134, 1)
		_chu(r.position + Vector2(200, 28), str(TV.cong[l] + thu[l]), 24, XANH if doi else NAU, 70, 0)
		for k in 2:
			var b := _o_nut(i, k)
			var duoc: bool = con > 0 if k == 1 else doi
			var tr := tro == "%s%d" % [["tru", "cong"][k], i] and duoc
			draw_style_box(hop.tab_chon if duoc else hop.tab, b.grow(1) if tr else b)
			_chu(b.position + Vector2(0, 22), ["-", "+"][k], 24, (VANG if tr else KEM) if duoc else Color(0.6, 0.5, 0.42), 30, 0)
	for i in 3:
		var b := _o_lenh(i)
		var duoc := _lenh_duoc(i)
		var tr := tro == "lenh%d" % i and duoc
		draw_style_box(hop.tab_chon if duoc and (i == 2 or tr) else hop.tab, b)
		_chu(b.position + Vector2(0, 22), "Chắc chưa?" if i == 1 and hoi_tay > 0.0 else ["Gợi ý", "Tẩy điểm", "Xác nhận"][i], 12, KEM if duoc else Color(0.6, 0.5, 0.42), b.size.x, 0)
	_chu(p + Vector2(0, 450), "Giữ Shift khi bấm: 10 điểm một lần", 12, KEM, 286, 0)
	var mien := maxi(TV.TAY_MIEN_PHI - TV.da_tay, 0)
	_chu(p + Vector2(0, 470), "Tẩy miễn phí còn %d lần" % mien if mien > 0 else "Hết lượt miễn phí, tạm thời chưa thu bạc", 12, Color(0.85, 0.75, 0.62), 286, 0)


func _bo_thu() -> void:
	thu = {"ngoai": 0, "noi": 0, "than": 0, "the": 0}
	hoi_tay = 0.0


func _bam_tiem_nang(k: String, nhieu: bool) -> void:
	var i := int(k.right(1))
	var n := 10 if nhieu else 1
	if k.begins_with("cong"):
		thu[TV.LOAI[i]] += mini(n, TV.con_lai() - _dang_thu())
	elif k.begins_with("tru"):
		thu[TV.LOAI[i]] -= mini(n, thu[TV.LOAI[i]])
	elif k.begins_with("lenh") and _lenh_duoc(i):
		match i:
			0:
				var them := TV.goi_y(_bo(), TV.con_lai() - _dang_thu())
				for l: String in TV.LOAI:
					thu[l] += them[l]
			1:
				if hoi_tay <= 0.0:                # bấm lần nữa mới tẩy thật
					hoi_tay = 3.0
					return
				TV.tay()
				_bo_thu()
				if nguoi:
					nguoi.tinh_chi_so()
			2:
				TV.xac_nhan(thu)
				_bo_thu()
				if nguoi:
					nguoi.tinh_chi_so()
	hoi_tay = 0.0


func _ve_phai() -> void:
	# thẻ lọc
	for i in THE.size():
		var r := _o_the(i)
		draw_style_box(hop.tab_chon if i == the else hop.tab, r)
		_chu(r.position + Vector2(0, 20), THE[i][1], 12, KEM if i == the or tro == "the%d" % i else Color(0.85, 0.75, 0.62), r.size.x, 0)
	# lưới 5x6
	for o in 30:
		var k := trang_tui * 30 + o
		var r := _o_tui(k)
		var ho: float = clampf(hien_o[o] if o < hien_o.size() else 1.0, 0.0, 1.0)
		var chon := tro == "o%d" % k and k < ds.size()
		draw_style_box(hop.o_chon if chon else hop.o, r)
		if k >= ds.size() or ho <= 0.0:
			continue
		var v: Dictionary = ds[k]
		_ve_mon(self, v, r.get_center() + Vector2(0, -2.0 * sin(gio * 5.0) if chon else 0.0), ease(ho, -2.4) * (1.08 if chon else 1.0))
		# viền màu phẩm cấp
		if v.pham != "thuong":
			var pm: Color = PHAM[v.pham][0]
			draw_rect(Rect2(r.position + Vector2(4, 4), Vector2(6, 6)), Color(pm, 0.9))
			if v.has("ma") and v.pham in ["quy", "than"]:
				draw_rect(r.grow(-2), Color(pm, 0.4 + 0.25 * sin(gio * 2.4 + o)), false, 1.0)
		if v.get("so", 1) > 1:
			_chu(r.position + Vector2(0, r.size.y - 4), str(v.so), 12, KEM, r.size.x - 6, 2)
	# lật trang
	if _so_trang() > 1:
		for i in 2:
			var r := _o_lat(i)
			var duoc := trang_tui > 0 if i == 0 else trang_tui < _so_trang() - 1
			draw_style_box(hop.tab_chon if duoc and tro == "lat%d" % i else hop.tab, r)
			_chu(r.position + Vector2(0, 20), ["◀", "▶"][i], 12, KEM if duoc else Color(0.5, 0.42, 0.36), r.size.x, 0)
		_chu(_o_lat(0).position + Vector2(30, 20), "Trang %d/%d" % [trang_tui + 1, _so_trang()], 12, NAU, 64, 0)
	# tiền
	var vg := Rect2(PHAI.end - Vector2(150, 36), Vector2(146, 30))
	draw_style_box(hop.vang, vg)
	_chu(vg.position + Vector2(30, 21), _so(int(vang_hien)) + " lượng", 12, VANG, vg.size.x - 38, 2)


func _so(n: int) -> String:
	var s := str(n)
	var r := ""
	while s.length() > 3:
		r = "." + s.right(3) + r
		s = s.left(s.length() - 3)
	return s + r


## Món đang rê chuột: [từ điển món, ô trên màn hình, đang mặc không]; không có = [].
func _dang_tro() -> Array:
	if tro.begins_with("o"):
		var k := int(tro.substr(1))
		if k < ds.size():
			return [ds[k], _o_tui(k), false]
	elif tro.begins_with("mac"):
		var i := int(tro.substr(3))
		return [mac[i], _o_mac(i), true]
	return []


func _ve_chu_thich(cv: CanvasItem) -> void:
	var t := _dang_tro() if hien >= 0.95 else []
	if t.is_empty():
		return
	var v: Dictionary = t[0]
	var a := clampf(tro_gio * 6.0, 0.0, 1.0)
	if v.is_empty():
		_bang_nho(cv, t[1], "Ô %s đang trống" % TB.O_CHU[O_MAC[int(tro.substr(3))]].to_lower(), ["Bấm một món trong túi để mặc vào"], null, "thuong", a)
	elif v.has("cs"):
		_bang_do(cv, v, t[1], t[2], a)
	else:
		_bang_nho(cv, t[1], v.ten, v.dong, v.anh, v.pham, a)


## Đan dược, vật liệu, đồ nhiệm vụ, ô trống: bảng nhỏ.
func _bang_nho(cv: CanvasItem, r: Rect2, ten: String, dong_chu: Array, anh: Texture2D, pham: String, a: float) -> void:
	var w := 260.0
	var h := 80.0 + dong_chu.size() * 16 if anh else 62.0
	var p := _cho_bang(r, w, h, a)
	cv.draw_style_box(hop.chu_thich, Rect2(p, Vector2(w, h)))
	if anh == null:
		_chu(p + Vector2(20, 26), ten, 12, Color(VANG, a), w - 36, 1, cv)
		_chu(p + Vector2(20, 44), dong_chu[0], 12, Color(KEM, a), w - 36, 1, cv)
		return
	cv.draw_texture_rect(anh, Rect2(p + Vector2(14, 12), Vector2(40, 40)), false, Color(1, 1, 1, a))
	var pm: Array = PHAM[pham]
	_chu(p + Vector2(62, 30), ten, 12, Color(pm[0], a), w - 70, 1, cv)
	_chu(p + Vector2(62, 46), pm[1], 12, Color(0.8, 0.75, 0.65, a), w - 70, 1, cv)
	for i in dong_chu.size():
		_chu(p + Vector2(20, 76 + i * 16), "· " + dong_chu[i], 12, Color(KEM, a), w - 30, 1, cv)


## Bảng đứng cạnh ô, không che ô, không tràn màn hình.
func _cho_bang(r: Rect2, w: float, h: float, a: float) -> Vector2:
	var p := Vector2(r.end.x + 6, r.position.y)
	if r.position.x < TRAI.position.x + 60 or p.x + w > 1274:
		p.x = r.position.x - w - 6
	p.y = clampf(p.y, 10, 710 - h) + (1.0 - a) * 8.0
	return p


## Thông tin chi tiết một món trang bị.
func _bang_do(cv: CanvasItem, v: Dictionary, r: Rect2, dang: bool, a: float) -> void:
	var f := get_theme_default_font()
	var w := 318.0
	var trong := w - 40.0
	var ss: Dictionary = {}      # món đang mặc cùng ô để so
	if not dang:
		ss = mac[O_MAC.find(v.o)]
	var cs := []
	for k: String in ["cong", "thu", "mau", "luc", "toc"]:
		var x: int = v.cs.get(k, 0)
		var y: int = ss.cs.get(k, 0) if not ss.is_empty() else 0
		if x != 0 or (not dang and y != 0):
			cs.append([TB.CS_CHU[k], x, x - y])
	var cao_ta := f.get_multiline_string_size(v.ta, HORIZONTAL_ALIGNMENT_LEFT, trong, 12).y
	var h := 168.0 + cs.size() * 20 + (18 if not dang else 0) + cao_ta + 40.0
	var p := _cho_bang(r, w, h, a)
	var pm: Array = PHAM[v.pham]
	cv.draw_style_box(hop.chu_thich, Rect2(p, Vector2(w, h)))
	_chu(p + Vector2(20, 36), v.ten, 24, Color(pm[0], a), trong, 1, cv)
	# hình món phóng 2 lần trên nền tối, viền màu phẩm cấp
	var kh := Rect2(p + Vector2(20, 48), Vector2(108, 108))
	cv.draw_rect(kh, Color(0.09, 0.05, 0.05, 0.75 * a))
	cv.draw_rect(kh, Color(pm[0], (0.6 + 0.25 * sin(gio * 2.4)) * a), false, 2.0)
	var anh: Texture2D = v.anh
	if anh is AtlasTexture:
		cv.draw_texture_rect_region(anh.atlas, kh.grow(-2), Rect2(anh.region.position + Vector2(6, 6), Vector2(52, 52)), Color(1, 1, 1, a))
	else:
		cv.draw_texture_rect(anh, kh.grow(-2), false, Color(1, 1, 1, a))
	var lu := fmod(gio * 0.45, 1.0)      # ánh lướt
	if lu < 0.3:
		cv.draw_rect(Rect2(kh.position + Vector2(2 + lu / 0.3 * 98, 2), Vector2(6, 104)), Color(1, 1, 0.9, 0.16 * a))
	var x0 := 140.0
	var xam := Color(0.8, 0.75, 0.65, a)
	var y0 := 64.0
	for d: Array in [[v.get("kieu", ""), Color(KEM, a)], ["Phẩm: " + pm[1], Color(pm[0], a)], ["Loại: " + TB.O_CHU[v.o], xam], ["Cấp %d" % v.cap, xam], ["Đang mặc" if dang else "", Color(0.55, 0.95, 0.5, a)]]:
		if d[0] != "":
			_chu(p + Vector2(x0, y0), d[0], 12, d[1], w - x0 - 16, 1, cv)
			y0 += 20
	var y := 178.0
	if not dang:
		_chu(p + Vector2(20, y), "So với " + (String(ss.ten) if not ss.is_empty() else "ô đang trống") + ":", 12, xam, trong, 1, cv)
		y += 18
	for c: Array in cs:
		_chu(p + Vector2(20, y), c[0], 12, Color(KEM, a), 120, 1, cv)
		_chu(p + Vector2(130, y), "+%d" % c[1] + ("%" if c[0] in ["Tốc độ", "Tấn công"] else ""), 12, Color(VANG, a), 60, 1, cv)
		if not dang and c[2] != 0:
			_chu(p + Vector2(190, y), ("▲ %d" if c[2] > 0 else "▼ %d") % absi(c[2]), 12, Color(0.45, 0.95, 0.4, a) if c[2] > 0 else Color(1.0, 0.45, 0.35, a), 90, 1, cv)
		y += 20
	cv.draw_multiline_string(f, p + Vector2(20, y + 4), v.ta, HORIZONTAL_ALIGNMENT_LEFT, trong, 12, -1, xam)
	if v.ma != "vu_khi0" or not dang:
		_chu(p + Vector2(20, h - 20), ("Bấm để cất đi, cầm vũ khí môn phái" if v.o == "vu_khi" else "Bấm để tháo ra") if dang else ("Bấm để mặc" if ss.is_empty() else ("Bấm để cầm, cây cũ về túi" if v.o == "vu_khi" else "Bấm để mặc, món cũ về túi")), 12, Color(VANG, a * (0.75 + 0.25 * sin(gio * 5.0))), trong, 0, cv)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := 0, cv: CanvasItem = null) -> void:
	var d: CanvasItem = cv if cv else self
	var f := get_theme_default_font()
	var cc: HorizontalAlignment = [HORIZONTAL_ALIGNMENT_CENTER, HORIZONTAL_ALIGNMENT_LEFT, HORIZONTAL_ALIGNMENT_RIGHT][can]
	var c := CHU.vua(f, chu, co, rong)
	if mau.r + mau.g > 1.0:
		d.draw_string_outline(f, p, chu, cc, rong, c, 4, Color(VIEN, mau.a))
	d.draw_string(f, p, chu, cc, rong, c, mau)


# ---------------------------------------------------------------- điều khiển

func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo:
		if e.physical_keycode in [KEY_B, KEY_C]:
			bat_tat(TUI_DO if e.physical_keycode == KEY_B else TIEM_NANG)
			get_viewport().set_input_as_handled()
		elif e.physical_keycode == KEY_ESCAPE and mo:
			dong()
			get_viewport().set_input_as_handled()
		elif mo and trang == TUI_DO and e.physical_keycode >= KEY_1 and e.physical_keycode <= KEY_5:
			_loc(e.physical_keycode - KEY_1)
			get_viewport().set_input_as_handled()


func _gui_input(e: InputEvent) -> void:
	if not mo:
		return
	if e is InputEventMouseMotion:
		var cu := tro
		tro = _tim(e.position)
		if tro != cu:
			tro_gio = 0.0
	if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		var k := _tim(e.position)
		if k == "dong":
			dong()
		elif k.begins_with("the"):
			_loc(int(k.substr(3)))
		elif k.begins_with("lat"):
			_sang_trang(1 if k == "lat1" else -1)
		elif trang == TIEM_NANG and not k.begins_with("mac"):
			if k != "":
				_bam_tiem_nang(k, e.shift_pressed)
		else:
			_bam(k)
	elif e is InputEventMouseButton and e.pressed and trang == TUI_DO and e.button_index in [MOUSE_BUTTON_WHEEL_DOWN, MOUSE_BUTTON_WHEEL_UP]:
		_sang_trang(1 if e.button_index == MOUSE_BUTTON_WHEEL_DOWN else -1)
	accept_event()


## Bấm món trong túi: mặc. Bấm ô đang mặc: tháo.
func _bam(k: String) -> void:
	if k.begins_with("mac"):
		var i := int(k.substr(3))
		if not mac[i].is_empty() and mac[i].ma != "vu_khi0":
			_thay(O_MAC[i], "")
	elif k.begins_with("o") and int(k.substr(1)) < ds.size() and ds[int(k.substr(1))].has("ma"):
		var v: Dictionary = ds[int(k.substr(1))]
		_thay(v.o, v.ma)


func _tim(p: Vector2) -> String:
	if Rect2(951, 101, 40, 40).has_point(p):
		return "dong"
	if trang == TIEM_NANG:
		for i in 4:
			for k in 2:
				if _o_nut(i, k).has_point(p):
					return "%s%d" % [["tru", "cong"][k], i]
		for i in 3:
			if _o_lenh(i).has_point(p):
				return "lenh%d" % i
	else:
		for i in THE.size():
			if _o_the(i).has_point(p):
				return "the%d" % i
		for k in 30:
			if _o_tui(k).has_point(p):
				return "o%d" % (trang_tui * 30 + k)
		if _so_trang() > 1:
			for i in 2:
				if _o_lat(i).has_point(p):
					return "lat%d" % i
	for i in 6:
		if _o_mac(i).has_point(p):
			return "mac%d" % i
	return ""
