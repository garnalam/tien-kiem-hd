extends Control
## Cửa sổ Nhân vật + Túi đồ (14/12/2026), theo bản phác gen_ai/dau_vao/ui/nhan_vat_tui_do_1.png (Lệnh 4).
## Mở/đóng: phím B, nút túi/nhân vật trên HUD; Esc hoặc nút X để đóng. Mở thì game tạm dừng.
## Trang trái: nhân vật đang chơi (cử động, xoay), 6 ô trang bị, tên, cảnh giới, tu vi, 6 chỉ số.
## Trang phải: 5 thẻ lọc, lưới 5x6 vật phẩm, rê chuột hiện bảng chú thích, tiền vàng.
## Đồ vẽ: PixelLab (tools/ui_tui_do.py, cắt bằng tools/ui_cat_tui_do.py). Khung cửa sổ phóng x2, kéo dài theo chiều dọc
## ở dải trơn giữa trang (tex y 128..144) nên mái, góc, tua không méo.

const D := "res://ui/tui_do/"
const CHU := preload("res://ui/phong_chu/chu.gd")
const CHON := preload("res://ui/chon_nv/chon_nv.gd")
const KEM := Color(0.98, 0.93, 0.82)
const NAU := Color(0.32, 0.14, 0.08)
const VIEN := Color(0.12, 0.04, 0.03)
const VANG := Color(1.0, 0.86, 0.5)
# màu phẩm cấp
const PHAM := {"thuong": [Color(0.9, 0.9, 0.88), "Thường"], "tot": [Color(0.45, 0.95, 0.45), "Tốt"],
	"hiem": [Color(0.45, 0.7, 1.0), "Hiếm"], "quy": [Color(0.85, 0.5, 1.0), "Quý"], "than": [Color(1.0, 0.65, 0.25), "Thần phẩm"]}
const THE := [["tat_ca", "Tất cả"], ["trang_bi", "Trang bị"], ["dan_duoc", "Đan dược"], ["nguyen_lieu", "Vật liệu"], ["nhiem_vu", "Nhiệm vụ"]]
# túi đồ ban đầu: [biểu tượng, tên, số, loại, phẩm, 3 dòng]
const TUI := [
	["thuoc_do", "Hồi Huyết Đan", 10, "dan_duoc", "thuong", ["Hồi 50 sinh lực", "Dùng nhanh: phím U", "Chờ 10 giây giữa hai lần"]],
	["thuoc_xanh", "Hồi Linh Đan", 10, "dan_duoc", "thuong", ["Hồi 30 nội lực", "Dùng nhanh: phím I", "Chờ 10 giây giữa hai lần"]],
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
	["kiem", "Thanh Phong Kiếm", 1, "trang_bi", "quy", ["Tấn công +18", "Bạo kích +5%", "Tăng 10% sát thương kiếm khí"]],
	["riu", "Phá Sơn Phủ", 1, "trang_bi", "hiem", ["Tấn công +24", "Tốc độ -5", "Đòn nặng làm choáng"]],
	["giap", "Thiết Giáp", 1, "trang_bi", "thuong", ["Phòng thủ +10", "Giáp sắt rèn thô", "Hơi nặng"]],
	["ngoc_boi", "Ngọc Bội Bình An", 1, "trang_bi", "hiem", ["Sinh lực +40", "Giảm 5% sát thương nhận vào", "Quà của sư phụ"]],
	["nhan", "Ngân Giới", 1, "trang_bi", "tot", ["Nội lực +20", "Nhẫn bạc khắc phù văn", "Hồi nội lực nhanh hơn"]],
	["giay", "Đạp Vân Hài", 1, "trang_bi", "hiem", ["Tốc độ +12", "Lướt xa hơn", "Nhẹ như mây"]],
	["sach_lam", "Cơ Bản Tâm Pháp", 1, "nhiem_vu", "tot", ["Bí kíp nhập môn", "Đọc để mở chiêu U", "Nhiệm vụ: Thiên Cơ Các"]],
	["sach_tim", "Kiếm Phổ Tàn Quyển", 1, "nhiem_vu", "quy", ["Nửa cuốn kiếm phổ cổ", "Tìm nửa còn lại", "Nhiệm vụ: Kiếm Trủng"]],
	["thu_tin", "Thư Tiến Cử", 1, "nhiem_vu", "thuong", ["Thư của chưởng quầy", "Đưa cho Các chủ", "Thiên Cơ Các"]],
	["ban_do", "Bản Đồ Kinh Thành", 1, "nhiem_vu", "thuong", ["Vẽ 7 khu Kinh Thành", "Mở bản đồ: phím M", "Quà của lính gác"]],
]
# 6 ô trang bị đang mặc: [ô, biểu tượng, tên, phẩm, 3 dòng]; vũ khí theo phái
const MAC := [
	["vu_khi", "", "", "tot", []],
	["mu", "mu", "Đồng Khôi", "thuong", ["Phòng thủ +4", "Mũ đồng có chóp đỏ", "Trang bị nhập môn"]],
	["giap", "giap", "Kim Lân Giáp", "hiem", ["Phòng thủ +14", "Sinh lực +30", "Vảy vàng xếp lớp"]],
	["ngoc", "ngoc_boi", "Thanh Ngọc Bội", "tot", ["Nội lực +15", "Ngọc bích đeo thắt lưng", "Giữ tâm bình tĩnh"]],
	["giay", "giay", "Bố Hài", "thuong", ["Tốc độ +4", "Giày vải bền chắc", "Trang bị nhập môn"]],
	["dai", "dai_lung", "Đai Da Ngọc", "tot", ["Sinh lực +20", "Đai da khảm ngọc", "Đeo thêm túi nhỏ"]],
]
const VK := {"kim_giao": "thuong", "kim_kiem": "kiem", "moc_cung": "cung", "moc_gay": "gay", "thuy_truong": "truong_thuy",
	"thuy_quat": "quat", "hoa_dai_dao": "dai_dao", "hoa_tieu4": "tieu_4", "tho_riu": "riu", "tho_dan": "dan_tranh"}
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
var ds: Array = []       # vật phẩm đang hiện theo thẻ
var hien_o: Array = []   # 0..1 từng ô bật lên
var tro := ""            # thứ đang rê chuột: "o3", "mac2", "the1", "dong"
var tro_gio := 0.0
var vang_hien := 0.0
var hinh: AnimatedSprite2D
var hat: CPUParticles2D
var mac: Array = []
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

func bat_tat() -> void:
	if mo:
		dong()
	else:
		mo_ra()


func mo_ra() -> void:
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


func _nap_nguoi() -> void:
	var bo: String = nguoi.bo_hinh if nguoi and nguoi.get("bo_hinh") else "kim_giao"
	var anh: Texture2D = load("res://nhan_vat/%s_di_chuyen.png" % bo)
	var o: int = anh.get_height() / 9
	var so: int = anh.get_width() / o
	var f := SpriteFrames.new()
	f.remove_animation("default")
	for h in 3:
		var ten: String = ["len", "xuong", "trai"][h]
		f.add_animation(ten)
		f.set_animation_speed(ten, 6.0 * so / 8.0)
		for i in so:
			var a := AtlasTexture.new()
			a.atlas = anh
			a.region = Rect2(i * o, h * o, o, o)
			f.add_frame(ten, a)
	hinh.sprite_frames = f
	hinh.play("xuong")
	# vũ khí đang cầm theo phái
	var goc := bo.trim_suffix("_nam").trim_suffix("_nu")
	var vk := ""
	for h in CHON.HE:
		for p in h.phai:
			if p.nam == bo or p.nu == bo:
				vk = p.vk
				hat.color = Color(h.mau, 0.8)
	mac = MAC.duplicate(true)
	mac[0] = ["vu_khi", VK.get(goc, "kiem"), vk if vk != "" else "Vũ khí", "tot", ["Tấn công +12", "Vũ khí của môn phái", "Rèn lại ở thợ rèn để mạnh hơn"]]


func _loc(i: int) -> void:
	the = i
	ds = TUI.filter(func(v): return THE[i][0] == "tat_ca" or v[3] == THE[i][0])
	hien_o.clear()
	for k in 30:
		hien_o.append(-0.05 * k)    # bật lên lần lượt


# ---------------------------------------------------------------- cập nhật

func _process(delta: float) -> void:
	if not visible:
		return
	gio += delta
	tro_gio += delta
	for k in hien_o.size():
		hien_o[k] = minf(hien_o[k] + delta * 5.0, 1.0)
	vang_hien = move_toward(vang_hien, 1250.0, delta * 2500.0)
	# nhân vật quay đầu nhìn quanh: xuống -> trái -> xuống -> phải
	var nhip := int(gio / 2.5) % 4
	var h: String = ["xuong", "trai", "xuong", "trai"][nhip]
	if hinh.animation != h:
		var k := hinh.frame
		hinh.play(h)
		hinh.frame = k
	hinh.flip_h = nhip == 3
	var s := lerpf(0.9, 1.0, hien)
	modulate.a = clampf(hien, 0.0, 1.0)
	hinh.scale = Vector2(2, 2)
	hinh.position = _dat(Vector2(TRAI.position.x + 146, TRAI.position.y + 196), s)
	hat.position = hinh.position
	queue_redraw()
	lop_tren.queue_redraw()


## Toạ độ khi cửa sổ đang phóng to dần quanh tâm màn hình.
func _dat(p: Vector2, s: float) -> Vector2:
	var t := Vector2(640, 360)
	return t + (p - t) * s


func _o_tui(k: int) -> Rect2:
	return Rect2(PHAI.position + Vector2(1 + (k % 5) * O, 44 + (k / 5) * O), Vector2(O - 2, O - 2))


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
	_chu(Vector2(665, 130), "Túi Đồ", 24, KEM, 286, 0)
	if tro == "dong":
		draw_circle(Vector2(971, 121), 18, Color(1, 0.8, 0.4, 0.3))
	_ve_trai()
	_ve_phai()


func _ve_trai() -> void:
	var p := TRAI.position
	# đĩa ngọc sau lưng nhân vật, sáng thở
	var be: Texture2D = tx.be_nguoi
	draw_texture_rect(be, Rect2(p + Vector2(146 - 63, 116 - 62), Vector2(126, 124)), false, Color(1, 1, 1, 0.28 + 0.1 * sin(gio * 1.6)))
	# 6 ô trang bị
	for i in 6:
		var r := _o_mac(i)
		draw_texture(tx.o_trang_bi, r.position)
		var bt: Texture2D = tx["bt_" + mac[i][1]]
		var nay := 1.0 + (0.06 if tro == "mac%d" % i else 0.0)
		var c := r.get_center()
		draw_texture_rect(bt, Rect2(c - Vector2(22, 22) * nay, Vector2(44, 44) * nay), false)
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
	_chu(p + Vector2(4, 272), "Luyện Khí tầng 1", 24, KEM, 284, 0)
	var tv := Rect2(p + Vector2(16, 290), Vector2(260, 18))
	draw_style_box(hop.tu_vi, tv)
	var dien := 0.12 * hien
	var trong := Rect2(tv.position + Vector2(5, 5), Vector2((tv.size.x - 10) * dien, tv.size.y - 10))
	draw_rect(trong, Color(0.35, 0.85, 0.35))
	var lu2 := fmod(gio * 0.5, 1.0) * trong.size.x
	draw_rect(Rect2(trong.position + Vector2(lu2, 0), Vector2(3, trong.size.y)), Color(1, 1, 1, 0.5))
	_chu(tv.position + Vector2(0, 14), "Tu vi 120 / 1.000", 12, KEM, tv.size.x, 0)
	# 6 chỉ số
	var k := Rect2(p + Vector2(8, 316), Vector2(276, 170))
	draw_style_box(hop.chi_so, k)
	var mau: float = nguoi.mau if nguoi else 100.0
	var mau_max: float = nguoi.mau_toi_da if nguoi else 100.0
	var cs := _chi_so()
	var dong_cs := [["tim", "Sinh lực", "%d / %d" % [mau, mau_max]], ["khien", "Phòng thủ", str(cs[1])],
		["giot_nuoc", "Nội lực", "%d / %d" % [nguoi.noi_luc, nguoi.noi_luc_toi_da] if nguoi else "100 / 100"], ["bao_kich", "Bạo kích", "%d%%" % cs[2]],
		["kiem_cheo", "Tấn công", str(cs[0])], ["canh", "Tốc độ", str(cs[3])]]
	for i in 6:
		var o := k.position + Vector2(14 + (i % 2) * 134, 16 + (i / 2) * 50)
		draw_texture_rect(tx["bt_" + dong_cs[i][0]], Rect2(o, Vector2(26, 26)), false)
		_chu(o + Vector2(30, 12), dong_cs[i][1], 12, NAU, 90, 1)
		_chu(o + Vector2(30, 28), dong_cs[i][2], 12, Color(0.55, 0.2, 0.1), 90, 1)


## Công, Thủ, Bạo kích, Tốc độ tính từ chỉ số phái (0..4) + trang bị đang mặc.
func _chi_so() -> Array:
	var bo: String = nguoi.bo_hinh if nguoi and nguoi.get("bo_hinh") else "kim_giao"
	var c := [3, 3, 2, 3]
	for h in CHON.HE:
		for p in h.phai:
			if p.nam == bo or p.nu == bo:
				c = p.chi
	return [20 + c[0] * 6 + 12, 8 + c[1] * 4 + 18, 5 + c[2] * 2, 80 + c[2] * 8 + 4]


func _ve_phai() -> void:
	# thẻ lọc
	for i in THE.size():
		var r := _o_the(i)
		draw_style_box(hop.tab_chon if i == the else hop.tab, r)
		_chu(r.position + Vector2(0, 20), THE[i][1], 12, KEM if i == the or tro == "the%d" % i else Color(0.85, 0.75, 0.62), r.size.x, 0)
	# lưới 5x6
	for k in 30:
		var r := _o_tui(k)
		var ho: float = clampf(hien_o[k] if k < hien_o.size() else 1.0, 0.0, 1.0)
		var chon := tro == "o%d" % k and k < ds.size()
		draw_style_box(hop.o_chon if chon else hop.o, r)
		if k >= ds.size() or ho <= 0.0:
			continue
		var v: Array = ds[k]
		var bt: Texture2D = tx["bt_" + v[0]]
		var nay := ease(ho, -2.4) * (1.08 if chon else 1.0)
		var c := r.get_center() + Vector2(0, -2.0 * sin(gio * 5.0) if chon else 0.0)
		draw_texture_rect(bt, Rect2(c - Vector2(24, 24) * nay, Vector2(48, 48) * nay), false)
		# viền màu phẩm cấp ở góc trên
		var pm: Color = PHAM[v[4]][0]
		if v[4] != "thuong":
			draw_rect(Rect2(r.position + Vector2(4, 4), Vector2(6, 6)), Color(pm, 0.9))
		if v[2] > 1:
			_chu(r.position + Vector2(0, r.size.y - 4), str(v[2]), 12, KEM, r.size.x - 6, 2)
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


func _ve_chu_thich(cv: CanvasItem) -> void:
	if hien < 0.95:
		return
	var v: Array = []
	var r: Rect2
	if tro.begins_with("o"):
		var k := int(tro.substr(1))
		if k < ds.size():
			var d: Array = ds[k]
			v = [d[0], d[1], d[4], d[5], d[3]]
			r = _o_tui(k)
	elif tro.begins_with("mac"):
		var i := int(tro.substr(3))
		v = [mac[i][1], mac[i][2], mac[i][3], mac[i][4], "dang_mac"]
		r = _o_mac(i)
	if v.is_empty():
		return
	var a := clampf(tro_gio * 6.0, 0.0, 1.0)
	var w := 260.0
	var h := 128.0
	var p := Vector2(r.end.x + 6, r.position.y)
	if p.x + w > 1270:
		p.x = r.position.x - w - 6
	p.y = clampf(p.y, 10, 710 - h) + (1.0 - a) * 8.0
	var mo_ta := Color(1, 1, 1, a)
	cv.draw_style_box(hop.chu_thich, Rect2(p, Vector2(w, h)))
	cv.draw_texture_rect(tx["bt_" + v[0]], Rect2(p + Vector2(14, 12), Vector2(40, 40)), false, mo_ta)
	var pm: Array = PHAM[v[2]]
	_chu(p + Vector2(62, 30), v[1], 12, Color(pm[0], a), w - 70, 1, cv)
	_chu(p + Vector2(62, 46), pm[1] + (" · đang mặc" if v[4] == "dang_mac" else ""), 12, Color(0.8, 0.75, 0.65, a), w - 70, 1, cv)
	for i in v[3].size():
		_chu(p + Vector2(20, 76 + i * 16), "· " + v[3][i], 12, Color(KEM, a), w - 30, 1, cv)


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
		if e.physical_keycode == KEY_B:
			bat_tat()
			get_viewport().set_input_as_handled()
		elif e.physical_keycode == KEY_ESCAPE and mo:
			dong()
			get_viewport().set_input_as_handled()
		elif mo and e.physical_keycode >= KEY_1 and e.physical_keycode <= KEY_5:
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
	accept_event()


func _tim(p: Vector2) -> String:
	if Rect2(951, 101, 40, 40).has_point(p):
		return "dong"
	for i in THE.size():
		if _o_the(i).has_point(p):
			return "the%d" % i
	for k in 30:
		if _o_tui(k).has_point(p):
			return "o%d" % k
	for i in 6:
		if _o_mac(i).has_point(p):
			return "mac%d" % i
	return ""
