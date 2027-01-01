extends Control
## Cây kỹ năng (18/12/2026). Mở/đóng: phím T (khi game không tạm dừng), Esc hoặc nút X. Mở thì game tạm dừng.
## Cơ chế: docs/co_che_cay_ky_nang.md. Thiết kế + nguồn hình: gen_ai/CAY_KY_NANG_BAN_2.md; bản chạy thử gốc:
## gen_ai/ui/cay_ky_nang/demo_nguon.html (mọi chuyển động ở đây chép theo bản đó). Hình chép vào bằng
## tools/dua_cay_ky_nang_vao_game.py.
## Bố cục: cây ở giữa nền đêm theo nước (trái); bảng giấy da mái đỏ, biển tên đỏ, nút đỏ viền vàng giống màn chọn nhân vật
## và túi đồ (phải); dưới cây là hai thanh hướng và ấn Khai Danh (cấp 30 chọn class, mở cây nâng cao 30-55).
## Lớp vẽ: nền (nearest) -> lop_cay (ô kỹ năng thu nhỏ mượt) -> lop_tren (bảng, đầu trang, Khai Danh; trong có
## lop_xem cắt khung xem chiêu) -> lop_hat (hạt sáng, cộng màu).
## Trạng thái học giữ ở ChuyenCanh.ky_nang theo từng nhân vật. Cấp 23 + 6 điểm lúc đầu là giá trị thử
## (game chưa có cấp); F9 lên 1 cấp, Shift+F9 lên 5 cấp để thử Khai Danh và cây nâng cao.

const D := "res://ui/cay_ky_nang/"
const CHU := preload("res://ui/phong_chu/chu.gd")
const QUAY := preload("res://ui/cay_ky_nang/du_lieu_xem.gd")   # đoạn quay thật 5 chiêu (người + hiệu ứng), tools/quay_xem_chieu.gd
const CHIEU := preload("res://chien_dau/ky_nang.gd")            # tên 5 chiêu thật của từng nhân vật

const KEM := Color(0.98, 0.93, 0.82)
const NAU := Color(0.32, 0.14, 0.08)
const NAU_NHAT := Color(0.5, 0.3, 0.18)
const VIEN := Color(0.12, 0.04, 0.03)
const VANG := Color("f3c45c")
const NGA := Color("f2e6c8")
const MO := Color("a5a1c4")
const TOI := Color("77739c")
const DEM := Color("06060e")
const DAY_TOI := Color("34324f")

# 10 phái: [tên tông, vũ khí, nước (nền), 5 chiêu chính (tên chung, xem _ten5), class trái, class phải]; class = [tên, một câu, màu]
const PHAI := {
	"kiem": ["Vạn Kiếm Tông", "Kiếm", "kim", ["Kim Quang Nhất Thiểm", "Mai Hoa Kiếm Vũ", "Kiếm Khí Trảm", "Ngự Kiếm Phi Tiên", "Vạn Kiếm Quy Tông"], ["Ảnh Kiếm", "Nhanh tới mức một người thành nhiều người.", "a98bff"], ["Kiếm Tiên", "Không cần lại gần ai nữa.", "f3c45c"]],
	"thuong": ["Thiên Cương Môn", "Thương", "kim", ["Long Thương Xuyên Vân", "Bách Điểm Thương Ảnh", "Phi Long Hồi Thương", "Thiên Thương Trụy", "Kim Long Phá Thiên"], ["Long Kỵ", "Xông thẳng vào giữa trận, không ai cản nổi.", "5fb4ff"], ["Thần Thương", "Chỉ cần một mũi là đủ.", "f3c45c"]],
	"cung": ["Truy Phong Trại", "Cung", "moc", ["Truy Hồn Tiễn", "Liên Châu Tiễn", "Trúc Lâm Tiễn", "Linh Lộc Tiễn", "Vạn Tiễn Xuyên Vân"], ["Thần Xạ", "Một mũi tên quyết định cả trận.", "f3c45c"], ["Độc Tiễn", "Trúng một mũi rồi, cứ để độc làm nốt.", "8be04a"]],
	"con": ["Bách Thảo Cốc", "Côn", "moc", ["Bàn Căn Tảo Địa", "Phong Ba Loạn Côn", "Thăng Long Côn", "Thanh Long Bật Côn", "Vạn Mộc Hồi Xuân"], ["Cuồng Côn", "Đánh dồn dập, không cho địch kịp thở.", "ff8050"], ["Phi Côn", "Côn rời tay mà vẫn đánh trúng.", "4fd6a0"]],
	"truong": ["Bích Thủy Cung", "Trượng", "thuy", ["Thủy Tiễn", "Băng Lăng Thứ", "Thủy Lao Thăng", "Thủy Kính Hộ Thể", "Đại Hải Triều Âm"], ["Băng Sư", "Chạm vào là đóng băng.", "cfe6ff"], ["Hải Vương", "Thả cả biển ra, cuốn đi tất cả.", "4a90ff"]],
	"quat": ["Băng Tâm Các", "Quạt", "thuy", ["Phong Diệp Trảm", "Tán Hoa Phiến Vũ", "Phiến Phong Lãng", "Toàn Phong Phiến", "Băng Phong Quyển"], ["Vũ Phiến", "Múa giữa vòng vây, không ai chạm tới được.", "ff8ac6"], ["Phong Sư", "Đứng thật xa mà gọi gió.", "3fd6c4"]],
	"dao": ["Phượng Hoàng Sơn", "Đao", "hoa", ["Huyền Hỏa Đao", "Phần Giáp", "Liệt Diễm Thăng Long", "Thiên Hỏa Lạc", "Tam Muội Chân Hỏa"], ["Cuồng Đao", "Càng đau càng mạnh.", "ff5560"], ["Hỏa Đao", "Chém một nhát, lửa cháy mãi.", "ffb347"]],
	"tieu": ["Xích Viêm Giáo", "Phi tiêu", "hoa", ["Hỏa Tiêu", "Liệt Hỏa Phần Kim", "Liệt Hỏa Phần Tâm", "Truy Phong Hỏa Tiêu", "Vạn Thiên Kiếp Hỏa"], ["Ám Ảnh", "Ẩn trong bóng tối, chỉ ra tay một lần.", "a878ff"], ["Hồi Tiêu", "Ném đi bao nhiêu, gọi về bấy nhiêu.", "ffa03c"]],
	"riu": ["Thạch Sơn Phái", "Rìu", "tho", ["Khai Sơn Liệt Địa", "Hồi Toàn Phi Phủ", "Chấn Địa Liệt Thạch", "Bá Vương Hoành Tảo", "Khai Thiên Phá Thạch"], ["Bá Phủ", "Dồn hết sức vào một nhát.", "ffd766"], ["Địa Chấn", "Cả mặt đất cùng đánh với mình.", "d08c50"]],
	"dan": ["Thiên Âm Môn", "Đàn", "tho", ["Cầm Âm Trảm", "Liên Huyền Khúc", "Thạch Âm Chấn", "Sơn Hà Chấn", "Thiên Âm Quy Tông"], ["Âm Sát", "Tiếng đàn biến thành lưỡi dao.", "a9ccff"], ["Ma Cầm", "Nghe hết một khúc là rối loạn tâm trí.", "b36bff"]],
}
# bộ hình nhân vật -> [phái, giới 0 nam 1 nữ]
const BO := {"kim_kiem_nam": ["kiem", 0], "kim_kiem": ["kiem", 1], "kim_giao": ["thuong", 0], "kim_giao_nu": ["thuong", 1],
	"moc_cung": ["cung", 0], "moc_cung_nu": ["cung", 1], "moc_gay_nam": ["con", 0], "moc_gay": ["con", 1],
	"thuy_truong": ["truong", 0], "thuy_truong_nu": ["truong", 1], "thuy_quat_nam": ["quat", 0], "thuy_quat": ["quat", 1],
	"hoa_dai_dao": ["dao", 0], "hoa_dai_dao_nu": ["dao", 1], "hoa_tieu4_nam": ["tieu", 0], "hoa_tieu4": ["tieu", 1],
	"tho_riu": ["riu", 0], "tho_riu_nu": ["riu", 1], "tho_dan_nam": ["dan", 0], "tho_dan_nu": ["dan", 1]}
const GIOI := ["nam", "nu"]
const CAP := [1, 5, 10, 16, 24]
const CAP_TOI := 55
# ký hiệu chung trong ky_hieu.png (lưới 6 cột)
const GL := {"canh": 0, "kiem": 1, "tim": 2, "sao": 3, "khien": 4, "giot": 5, "mat": 6, "chan": 7, "gio": 8, "set": 9, "sen": 10,
	"trang": 11, "duong": 12, "nui": 13, "may": 14, "lua": 15, "cat": 16, "xich": 17, "ngoc": 18, "chuong": 19, "guong": 20,
	"vuong": 21, "cuon": 22, "tinh": 23}
# khung ô trong khung.png theo loại
const KR := {"chinh": Rect2i(7, 11, 96, 96), "bien": Rect2i(121, 19, 80, 80), "noi": Rect2i(213, 20, 78, 78),
	"phu": Rect2i(300, 19, 74, 80), "noi2": Rect2i(377, 20, 76, 76)}
const BK := {"chinh": 47.0, "bien": 38.0, "noi": 37.0, "phu": 38.0, "noi2": 36.0, "chi": 20.0}     # bán kính ô
const TRG := {"chinh": 33.0, "bien": 33.0, "noi": 27.0, "phu": 31.0, "noi2": 27.0, "chi": 18.0}    # bán kính hình bên trong
const LOAI := {"bien": "Biến chiêu", "noi": "Nội tại", "phu": "Chiêu phụ", "noi2": "Ô nối", "chi": "Chỉ số", "chinh": "Chiêu chính"}
const MOTA := {"bien": "Đổi cách đánh của chiêu gốc. Mỗi chiêu chỉ chọn một trong hai kiểu.",
	"noi": "Luôn có tác dụng, không cần bấm phím.", "phu": "Thêm một cách dùng mới cho chiêu này.",
	"noi2": "Nối hai hướng với nhau. Cần 6 điểm ở mỗi bên.", "chi": "Tăng thẳng chỉ số, tối đa 3 bậc.",
	"chinh": "Chiêu chính, tự mở khi đủ cấp và không tốn điểm."}
const DA_HOC := {"1A": 1, "1nL": 1, "0cL": 3, "1cL": 3, "2B": 1, "2nR": 1, "0cR": 2}     # giá trị thử lúc đầu
# Cửa sổ ghép từ khung túi đồ (cua_so.png, vẽ x2): trái là trang giấy ghi thông tin, phải là ô gỗ chứa cây.
const O := Vector2(9, 4)                    # góc cửa sổ trên màn
const GO := Rect2(457, 128, 702, 548)       # lòng ô gỗ: tranh đêm + cây
const GIAY := Rect2(109, 120, 304, 564)     # lòng trang giấy
const CX := 808.0                           # thân cây
const X0 := 125.0                           # lề chữ trên trang giấy
const PW := 272.0
const XEM := Rect2(125, 196, 272, 132)      # khung xem chiêu
const KHAI := Vector2(808, 620)             # ấn Khai Danh
const BIEN_TRAI := Vector2(261, 91)         # giữa biển đỏ trên trang giấy
const BIEN_PHAI := Vector2(808, 91)         # giữa biển đỏ trên ô gỗ
const NUT_X := Rect2(1157, 68, 44, 44)      # nút X có sẵn trên khung
const NHAN_X := 474.0                       # cột chữ "Cấp N"

var nguoi: Node
var hud: Node
var mo := false
var hien := 0.0
var font: Font
var ma := "thuong"
var gt := 0
var bo_hinh := ""
var tim_m := Color.WHITE       # màu class trái
var van_m := Color.WHITE       # màu class phải
var tx := {}
var anh := {}
var kho := {}
var hop := {}
var lop_cay: Control
var lop_tren: Control
var lop_xem: Control
var lop_hat: Control
var cv: CanvasItem
var ga := 1.0
# cây
var cay_goc: Array = []
var cay_nang: Array = []
var hang: Array = []
var idx := {}
# hiệu ứng
var hat: Array = []
var song: Array = []
var bay: Array = []
var hen: Array = []
var chuot := Vector2(-1, -1)
# trạng thái
var t := 0.0              # giây từ lúc cây hiện (ô bật lên lần lượt)
var t_mo := 0.0           # giây từ lúc mở cửa sổ
var gio := 0.0
var cap := 23
var diem := 6
var tay := 3
var lop := 0              # class đã chọn: -1 trái, 1 phải, 0 chưa
var the := 0              # đang xem: 0 cây gốc, 1 nâng cao trái, 2 nâng cao phải
var canh := "cay"         # "cay" hoặc "khai"
var chon := "0M"
var hov := ""
var tro := ""
var xem_t := 0.0
var rung := 0.0
var loe := 0.0
var loe_mau := Color.WHITE
var hien_t := [0.0, 0.0]
var giat_t := [0.0, 0.0]
var khai_bao := 0.0       # bấm ấn Khai Danh khi chưa đủ điều kiện: hiện bảng lý do (giây còn lại)
var khai_lac := 0.0       # ấn rung lắc khi bị từ chối
var khai_t := 0.0
var chon_class := 0
var chon_t := 0.0
var da_dong := false
var no := false
var sang := [0.0, 0.0]
var lan_cuoi := -9.0
var nut := {}             # vùng bấm: hoc, tay, khai, dong, the0..2


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	texture_filter = TEXTURE_FILTER_NEAREST
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	visible = false
	font = get_theme_default_font()
	for n in ["khung", "ky_hieu", "nen_kim", "nen_moc", "nen_thuy", "nen_hoa", "nen_tho", "cua_so"]:
		tx[n] = load(D + n + ".png")
	for i in 17:
		tx["an%d" % i] = load(D + "an/%02d.png" % i)
	for n in ["khung_lon", "nut_nut", "nut_hover", "nut_pressed", "nut_disabled", "bang_cuon", "gach_ngang"]:
		tx[n] = load("res://ui/bo_khung/%s.png" % n)
	for n in ["tab", "tab_chon", "o_do", "dong", "thanh_tu_vi"]:
		tx[n] = load("res://ui/tui_do/%s.png" % n)
	tx.bien_ten = load("res://ui/hud/bien_ten.png")
	hop.khung = _hop(tx.khung_lon, 40, 40, 44, 26)
	hop.cuon = _hop(tx.bang_cuon, 30, 30, 14, 14)
	hop.bien = _hop(tx.bien_ten, 26, 26, 8, 8)
	hop.nut = _hop(tx.nut_nut, 14, 14, 10, 10)
	hop.nut_sang = _hop(tx.nut_hover, 14, 14, 10, 10)
	hop.nut_bam = _hop(tx.nut_pressed, 14, 14, 10, 10)
	hop.nut_tat = _hop(tx.nut_disabled, 14, 14, 10, 10)
	hop.tab = _hop(tx.tab, 8, 8, 8, 8)
	hop.tab_chon = _hop(tx.tab_chon, 8, 8, 8, 8)
	hop.o = _hop(tx.o_do, 8, 8, 8, 8, false)
	hop.thanh = _hop(tx.thanh_tu_vi, 8, 8, 6, 6)
	anh.khung = _img(tx.khung)
	anh.kh = _img(tx.ky_hieu)
	var sao: Image = anh.kh.get_region(Rect2i(380, 193, 74, 62))      # ngôi sao vàng: biểu tượng điểm kỹ năng
	sao.resize(32, 27, Image.INTERPOLATE_LANCZOS)
	tx.sao = ImageTexture.create_from_image(sao)
	tx.mo_ngang = _mo_thang(Vector2(1, 0))
	tx.mo_doc = _mo_thang(Vector2(0, 1))
	tx.quang = _tron_mo(128, [0.0, 0.34, 1.0], [1.0, 1.0, 0.0])
	tx.mem = _tron_mo(64, [0.0, 1.0], [1.0, 0.0])
	tx.vanh = _tron_mo(256, [0.0, 0.79, 1.0], [0.0, 0.0, 1.0], DEM)
	var g := GradientTexture2D.new()
	g.width = 4
	g.height = 128
	g.fill_from = Vector2(0.5, 0.0)
	g.fill_to = Vector2(0.5, 1.0)
	var gr := Gradient.new()
	gr.offsets = PackedFloat32Array([0.0, 0.5, 1.0])
	gr.colors = PackedColorArray([Color(1, 1, 1, 0), Color(1, 1, 1, 1), Color(1, 1, 1, 0)])
	g.gradient = gr
	tx.doc = g
	var kep := Control.new()                # cây chỉ hiện trong lòng ô gỗ
	kep.mouse_filter = Control.MOUSE_FILTER_IGNORE
	kep.clip_contents = true
	kep.position = GO.position
	kep.size = GO.size
	add_child(kep)
	lop_cay = Control.new()
	lop_cay.mouse_filter = Control.MOUSE_FILTER_IGNORE
	lop_cay.texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	lop_cay.position = -GO.position
	lop_cay.size = Vector2(1280, 720)
	lop_cay.draw.connect(_ve_lop_cay)
	kep.add_child(lop_cay)
	pivot_offset = Vector2(640, 360)
	lop_tren = _lop(TEXTURE_FILTER_NEAREST, _ve_lop_tren)
	lop_xem = Control.new()
	lop_xem.mouse_filter = Control.MOUSE_FILTER_IGNORE
	lop_xem.clip_contents = true
	lop_xem.size = XEM.size
	lop_xem.position = XEM.position
	lop_xem.draw.connect(_ve_lop_xem)
	lop_tren.add_child(lop_xem)
	lop_hat = _lop(TEXTURE_FILTER_NEAREST, _ve_lop_hat)
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	lop_hat.material = m


func _lop(loc: CanvasItem.TextureFilter, ve: Callable) -> Control:
	var c := Control.new()
	c.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.texture_filter = loc
	c.draw.connect(ve)
	add_child(c)
	return c


func _hop(tex: Texture2D, l: int, r: int, tr: int, d: int, giua := true) -> StyleBoxTexture:
	var s := StyleBoxTexture.new()
	s.texture = tex
	s.texture_margin_left = l
	s.texture_margin_right = r
	s.texture_margin_top = tr
	s.texture_margin_bottom = d
	s.draw_center = giua
	return s


func _img(tex: Texture2D) -> Image:
	var i := tex.get_image()
	if i.is_compressed():
		i.decompress()
	i.convert(Image.FORMAT_RGBA8)
	return i


## Dải tối mờ dần (che mép vuông của tranh class).
func _mo_thang(h: Vector2) -> GradientTexture2D:
	var g := GradientTexture2D.new()
	g.width = 64 if h.x else 4
	g.height = 64 if h.y else 4
	g.fill_from = Vector2(0.5, 0.5) - h * 0.5
	g.fill_to = Vector2(0.5, 0.5) + h * 0.5
	var gr := Gradient.new()
	gr.colors = PackedColorArray([Color(DEM, 1.0), Color(DEM, 0.0)])
	g.gradient = gr
	return g


## Vòng tròn mờ dần (quầng sáng, chấm sáng, viền tối quanh tranh).
func _tron_mo(co: int, moc: Array, al: Array, mau := Color.WHITE) -> GradientTexture2D:
	var g := GradientTexture2D.new()
	g.width = co
	g.height = co
	g.fill = GradientTexture2D.FILL_RADIAL
	g.fill_from = Vector2(0.5, 0.5)
	g.fill_to = Vector2(1.0, 0.5)
	var gr := Gradient.new()
	var o := PackedFloat32Array()
	var c := PackedColorArray()
	for i in moc.size():
		o.append(moc[i])
		c.append(Color(mau, al[i]))
	gr.offsets = o
	gr.colors = c
	g.gradient = gr
	return g


# ---------------------------------------------------------------- dữ liệu

## Tên chiêu lấy đúng chiêu đang dùng trong game (nam nữ mỗi người một bộ); chưa có chiêu 1-5 mới dùng tên chung của phái.
func _ten5(i: int) -> String:
	var c: Array = CHIEU.chieu(bo_hinh)
	return c[i].ten if i < c.size() else PHAI[ma][3][i]


func _lop_cua(b: int) -> Array:
	return PHAI[ma][4 if b < 0 else 5]


func _o(d: Dictionary) -> Dictionary:
	d.merge({"doi": "", "toi": 0, "bac": 0, "so": 0, "hien": 0.0, "hoh": 0.0, "nay": 0.0, "choi": 0.0, "rung": 0.0,
		"day": 1.0, "gach": 1.0, "gach_chay": false, "ban": false, "nap": false, "h": 0})
	return d


func _tao_cay_goc() -> Array:
	var L := [["canh", "Tốc độ"], ["kiem", "Tấn công"], ["tim", "Sinh lực"], ["sao", "Bạo kích"], ["canh", "Tốc độ"]]
	var R := [["khien", "Phòng thủ"], ["giot", "Chân khí"], ["tim", "Sinh lực"], ["sao", "Bạo kích"], ["kiem", "Tấn công"]]
	var gL := ["", "mat", "chan", "trang", ""]
	var gR := ["", "sen", "khien", "gio", ""]
	var h := []
	for i in 5:
		var n := [_o({"id": "%dM" % i, "loai": "chinh", "dx": 0.0, "ic": "k%d" % (i + 1), "ten": _ten5(i), "so": i, "gia": 0, "ben": 0})]
		for s in [-1, 1]:
			var b := "A" if s < 0 else "B"
			var k := "L" if s < 0 else "R"
			var mid := i > 0 and i < 4
			var tb := "Liên Thiểm" if ma == "kiem" and i == 0 and b == "A" and not CHIEU.la_moi(bo_hinh) else "Biến chiêu %d%s" % [i + 1, b]
			n.append(_o({"id": "%d%s" % [i, b], "loai": "bien", "dx": s * 134.0, "ic": "v%d" % (i + (0 if s < 0 else 5)), "ten": tb,
				"ben": s, "doi": "%d%s" % [i, "B" if b == "A" else "A"], "gia": 2, "so": i}))
			if mid:
				n.append(_o({"id": "%dn%s" % [i, k], "loai": "phu" if i == 2 else "noi", "dx": s * 228.0, "ic": (gL if s < 0 else gR)[i],
					"ten": "Chiêu phụ" if i == 2 else "Nội tại", "ben": s, "gia": 2, "so": i}))
			var c: Array = (L if s < 0 else R)[i]
			n.append(_o({"id": "%dc%s" % [i, k], "loai": "chi", "dx": s * (310.0 if mid else 228.0), "ic": c[0], "ten": c[1],
				"ben": s, "gia": 1, "toi": 3, "so": i}))
		h.append({"cap": CAP[i], "nho": false, "phu": 0, "nodes": n})
		if i == 3:
			h.append({"cap": 20, "nho": true, "phu": 0, "nodes": [
				_o({"id": "x1", "loai": "noi2", "dx": -64.0, "ic": "xich", "ten": "Ô nối 1", "gia": 2, "ben": 0, "so": 3}),
				_o({"id": "x2", "loai": "noi2", "dx": 64.0, "ic": "ngoc", "ten": "Ô nối 2", "gia": 2, "ben": 0, "so": 3})]})
	return _xep(h)


func _tao_cay_nang(ak: bool) -> Array:
	var b := -1 if ak else 1
	var v := 0 if ak else 5
	var c := 0 if ak else 4
	var kk := ma == "kiem" and ak
	var ds := [
		[30, 0, [{"loai": "chinh", "dx": 0.0, "ic": "c%d" % c, "ten": "Luật riêng của " + _lop_cua(b)[0], "bac": 1}]],
		[31, 0, [{"loai": "chi", "dx": -118.0, "ic": "canh", "ten": "Tốc độ", "gia": 1, "toi": 3},
			{"loai": "chi", "dx": 0.0, "ic": "kiem", "ten": "Tấn công", "gia": 1, "toi": 3},
			{"loai": "chi", "dx": 118.0, "ic": "sao", "ten": "Bạo kích", "gia": 1, "toi": 3}]],
		[35, 0, [{"loai": "bien", "dx": 0.0, "ic": "c%d" % (c + 1), "ten": "Chiêu mới 1", "so": 2}]],
		[40, 0, [{"loai": "noi", "dx": -118.0, "ic": "mat", "ten": "Nội tại 1"}, {"loai": "noi", "dx": 0.0, "ic": "guong", "ten": "Nội tại 2"},
			{"loai": "noi", "dx": 118.0, "ic": "trang", "ten": "Nội tại 3"}]],
		[40, 5, [-2, -1, 0, 1, 2].map(func(i): return {"loai": "bien", "dx": i * 104.0, "ic": "v%d" % (v + i + 2), "ten": "Nâng chiêu %d" % (i + 3)})],
		[45, 0, [{"loai": "phu", "dx": -118.0, "ic": "guong", "ten": "Một bóng mạnh" if kk else "Ngã rẽ 1", "doi": "45_01"},
			{"loai": "phu", "dx": 118.0, "ic": "tinh", "ten": "Nhiều bóng yếu" if kk else "Ngã rẽ 2", "doi": "45_00"}]],
		[50, 0, [{"loai": "bien", "dx": 0.0, "ic": "c%d" % (c + 2), "ten": "Chiêu mới 2", "so": 3}]],
		[55, 0, [{"loai": "chinh", "dx": 0.0, "ic": "c%d" % (c + 3), "ten": "Tuyệt chiêu", "so": 4}]]]
	var h := []
	for r in ds:
		var nodes := []
		for i in r[2].size():
			var n: Dictionary = {"gia": 2, "ben": b, "so": mini(4, i), "bac": 0}
			n.merge(r[2][i], true)
			n.id = "%d_%d%d" % [r[0], r[1], i]
			nodes.append(_o(n))
		h.append({"cap": r[0], "nho": false, "phu": r[1], "nodes": nodes})
	return _xep(h)


func _xep(h: Array) -> Array:
	for i in h.size():
		var r: Dictionary = h[i]
		r.merge({"y": 360.0, "vy": 0.0, "f": 0.0, "vf": 0.0, "dy": 360.0, "df": 0.0})
		for n in r.nodes:
			n.h = i
	return h


func _dung(cay: Array) -> void:
	hang = cay
	idx.clear()
	for r in hang:
		for n in r.nodes:
			idx[n.id] = n


func _tim(id: String) -> Dictionary:
	return idx.get(id, {})


func _hang(n: Dictionary) -> Dictionary:
	return hang[n.h]


func _mau_ben(n: Dictionary) -> Color:
	return tim_m if n.ben < 0 else (van_m if n.ben > 0 else NGA)


func _diem_ben(b: int) -> int:
	var s := 0
	for r in cay_goc:
		for n in r.nodes:
			if n.ben == b:
				s += n.bac * n.gia
	return s


func _chan(n: Dictionary) -> bool:
	if n.doi == "":
		return false
	var d := _tim(n.doi)
	return not d.is_empty() and d.bac > 0


func _thieu_noi(n: Dictionary) -> bool:
	return n.loai == "noi2" and (_diem_ben(-1) < 6 or _diem_ben(1) < 6)


func _trang_thai(n: Dictionary) -> String:
	if n.bac > 0:
		return "hoc"
	if _chan(n):
		return "chan"
	if _hang(n).cap > cap or _thieu_noi(n):
		return "khoa"
	return "duoc"


# ---------------------------------------------------------------- xếp hàng: tầng đang xem mở rộng, tầng khác thu lại

func _dich() -> Array:
	var fr: Dictionary = _hang(_tim(chon))
	var cao := 440.0 if the else 382.0
	var mr := 140.0
	var nho := 0
	for r in hang:
		if r.nho and not is_same(r, fr):
			nho += 1
	var y := 184.0
	var thu := (cao - mr - nho * 34.0) / (hang.size() - 1 - nho)
	var o := []
	for r in hang:
		var f := is_same(r, fr)
		var h: float = mr if f else (34.0 if r.nho else thu)
		o.append(Vector2(y + h / 2.0 - (10.0 if f else 0.0), 1.0 if f else 0.0))
		y += h
	return o


func _dat_hang(ngay := false) -> void:
	var d := _dich()
	for i in hang.size():
		var r: Dictionary = hang[i]
		r.dy = d[i].x
		r.df = d[i].y
		if ngay:
			r.y = r.dy
			r.f = r.df
			r.vy = 0.0
			r.vf = 0.0


## Toạ độ ô: x, y, cỡ.
func _vt(n: Dictionary) -> Vector3:
	var r: Dictionary = hang[n.h]
	var nho := 0.5 if n.loai == "chinh" or n.loai == "noi2" else (0.56 if n.loai == "chi" else 0.42)
	return Vector3(CX + n.dx * lerpf(0.56, 1.0, r.f), r.y, lerpf(nho, 1.0, r.f))


# ---------------------------------------------------------------- mở / đóng, lưu

func bat_tat() -> void:
	if mo:
		dong()
	else:
		mo_ra()


func mo_ra() -> void:
	if mo:
		return
	if hud:
		for w in [hud.get("tui"), hud.get("the_gioi")]:
			if w and w.get("mo"):
				w.dong()
	mo = true
	visible = true
	mouse_filter = Control.MOUSE_FILTER_STOP
	get_tree().paused = true
	_nap()
	t = 0.0
	t_mo = 0.0
	canh = "cay"
	hat.clear()
	song.clear()
	bay.clear()
	hen.clear()
	tro = ""
	hov = ""
	var tw := create_tween()
	tw.tween_property(self, "hien", 1.0, 0.3).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)


func dong() -> void:
	if not mo:
		return
	if canh == "khai" and chon_class != 0:
		return              # đang chọn class: chờ hiệu ứng xong
	mo = false
	canh = "cay"
	get_viewport().disable_3d = false
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	mouse_default_cursor_shape = Control.CURSOR_ARROW
	_luu()
	var tw := create_tween()
	tw.tween_property(self, "hien", 0.0, 0.2).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN)
	tw.tween_callback(func():
		visible = false
		position = Vector2.ZERO
		get_tree().paused = false)


func _nap() -> void:
	var bo := ""
	if nguoi and nguoi.get("bo_hinh"):
		bo = nguoi.bo_hinh
	elif ChuyenCanh.bo_hinh != "":
		bo = ChuyenCanh.bo_hinh
	if not BO.has(bo):
		bo = "kim_giao"
	if bo != bo_hinh:
		bo_hinh = bo
		ma = BO[bo][0]
		gt = BO[bo][1]
		tim_m = Color(PHAI[ma][4][2])
		van_m = Color(PHAI[ma][5][2])
		kho.clear()
		tx.o = load(D + "o/o_%s.png" % ma)
		anh.o = _img(tx.o)
		for b in ["trai", "phai"]:
			var ten := "%s_%s_%s" % [ma, b, GIOI[gt]]
			tx["tr_" + b] = load(D + "tranh/%s.png" % ten)
			var dong_k := []
			if ResourceLoader.exists(D + "dong/%s_0.png" % ten):
				for i in 8:
					dong_k.append(load(D + "dong/%s_%d.png" % [ten, i]))
			tx["dong_" + b] = dong_k
		for i in 5:
			var p := D + "xem/%s_%d.png" % [bo, i]
			tx["q%d" % i] = load(p) if QUAY.XEM.has(bo) and not CHIEU.la_moi(bo) and ResourceLoader.exists(p) else null
	var l: Dictionary = ChuyenCanh.ky_nang.get(bo_hinh, {})
	cap = l.get("cap", 23)
	diem = l.get("diem", 6)
	tay = l.get("tay", 3)
	lop = l.get("lop", 0)
	cay_goc = _tao_cay_goc()
	var goc: Dictionary = l.get("goc", DA_HOC)
	for r in cay_goc:
		for n in r.nodes:
			n.bac = (1 if r.cap <= cap else 0) if n.loai == "chinh" else goc.get(n.id, 0)
	cay_nang = []
	if lop != 0:
		cay_nang = _tao_cay_nang(lop < 0)
		var nang: Dictionary = l.get("nang", {})
		for r in cay_nang:
			for n in r.nodes:
				if nang.has(n.id):
					n.bac = nang[n.id]
	the = l.get("the", 0) if lop != 0 else 0
	_dung(cay_nang if the else cay_goc)
	chon = l.get("chon", "0M")
	if _tim(chon).is_empty():
		chon = "30_00" if the else "0M"
	hien_t = [float(_diem_ben(-1)), float(_diem_ben(1))]
	giat_t = [0.0, 0.0]
	_dat_hang(true)


func _luu() -> void:
	if bo_hinh == "":
		return
	var goc := {}
	for r in cay_goc:
		for n in r.nodes:
			if n.loai != "chinh" and n.bac > 0:
				goc[n.id] = n.bac
	var nang := {}
	for r in cay_nang:
		for n in r.nodes:
			if n.bac > 0:
				nang[n.id] = n.bac
	ChuyenCanh.ky_nang[bo_hinh] = {"cap": cap, "diem": diem, "tay": tay, "lop": lop, "the": the, "chon": chon, "goc": goc, "nang": nang}


func _exit_tree() -> void:
	if get_viewport():
		get_viewport().disable_3d = false
	if mo:
		_luu()
		get_tree().paused = false


# ---------------------------------------------------------------- hành động

func _sau(giay: float, f: Callable) -> void:
	hen.append([gio + giay, f])


func _phun(x: float, y: float, so: int, mau: Color, v := 120.0, g := 60.0, d := 0.7) -> void:
	for i in so:
		var a := randf() * TAU
		var k := v * (0.3 + randf() * 0.8)
		hat.append({"x": x, "y": y, "vx": cos(a) * k, "vy": sin(a) * k, "g": g, "t": 0.0, "d": d * (0.5 + randf() * 0.7),
			"m": Color.WHITE if randf() < 0.3 else mau, "c": 2 if randf() < 0.35 else 1, "hut": false})


func _hut(x: float, y: float, mau: Color, so := 26, d := 0.42) -> void:
	for i in so:
		var a := randf() * TAU
		var r := 60.0 + randf() * 70.0
		hat.append({"hx": x, "hy": y, "dx": cos(a) * r, "dy": sin(a) * r, "x": x, "y": y, "t": -randf() * 0.16, "d": d, "m": mau, "c": 1, "hut": true})


func _vong(x: float, y: float, m: Color, R := 90.0, d := 0.55) -> void:
	song.append({"x": x, "y": y, "m": m, "R": R, "d": d, "t": 0.0})


func _chon_o(id: String) -> void:
	if chon != id and not _tim(id).is_empty():
		chon = id
		xem_t = 0.0
		_dat_hang()


func _hoc(id: String) -> void:
	var n := _tim(id)
	if n.is_empty() or n.ban:
		return
	var st := _trang_thai(n)
	if st == "khoa" or st == "chan" or diem < n.gia or n.bac >= maxi(n.toi, 1) or (n.loai == "chinh" and the == 0):
		n.rung = 1.0
		return
	_chon_o(id)
	n.ban = true
	n.nap = true
	diem -= n.gia
	var m := _mau_ben(n)
	_sau(0.12, func():
		var p := _vt(n)
		_hut(p.x, p.y, m))
	_sau(0.6, func():
		var p := _vt(n)
		n.bac += 1
		n.ban = false
		n.nap = false
		n.choi = 1.0
		n.nay = 0.28
		rung = 1.0
		_vong(p.x, p.y, m, 100.0)
		_vong(p.x, p.y, Color.WHITE, 60.0, 0.35)
		_phun(p.x, p.y, 46, m, 150.0)
		n.day = 1.0 if n.bac > 1 else 0.0
		var d := _tim(n.doi) if n.doi != "" else {}
		if not d.is_empty():
			d.gach = 0.0
			d.gach_chay = true
			d.rung = 0.8
		if the == 0 and n.ben != 0:
			for i in 9:
				bay.append({"x0": p.x, "y0": p.y, "x1": CX + n.ben * (90.0 + randf() * 60.0), "y1": KHAI.y, "t": -i * 0.035, "d": 0.6,
					"m": m, "b": n.ben, "cx": p.x + n.ben * (60.0 + i * 14.0), "cy": p.y + 40.0})
		xem_t = 0.0
		_luu())


func _tay_diem() -> void:
	if canh != "cay" or the != 0 or tay <= 0:
		return
	var k := 0
	var ds := []
	for r in hang:
		for n in r.nodes:
			ds.push_front(n)
	for n in ds:
		if n.loai == "chinh" or n.bac == 0:
			continue
		_sau(k * 0.05, func():
			var p := _vt(n)
			diem += n.bac * n.gia
			n.bac = 0
			n.nay = -0.2
			_phun(p.x, p.y, 12, _mau_ben(n), 60.0, -40.0, 0.9))
		k += 1
	if k > 0:
		tay -= 1
		_sau(k * 0.05 + 0.1, _luu)


func _len_cap(c: int) -> void:
	c = mini(c, CAP_TOI)
	if c <= cap or canh != "cay":
		return
	var cu := cap
	diem += c - cap
	cap = c
	loe = 0.35
	loe_mau = Color(1.0, 0.96, 0.86)
	for r in cay_goc:
		for n in r.nodes:
			if n.loai == "chinh":
				n.bac = 1 if r.cap <= cap else 0
	var dau := ""
	for r in hang:
		if r.cap > cu and r.cap <= c:
			for n in r.nodes:
				var p := _vt(n)
				n.choi = 1.0
				n.nay = 0.25
				_phun(p.x, p.y, 16, Color("ffe9b0"), 110.0)
				if dau == "":
					dau = n.id
			_vong(CX, r.y, VANG, 160.0, 0.8)
	if dau != "":
		chon = dau
	_dat_hang()
	xem_t = 0.0
	_luu()


func _du_khai() -> bool:
	return cap >= 30 and lop == 0 and (hien_t[0] >= 11.95 or hien_t[1] >= 11.95)


func _khai_danh() -> void:
	if canh != "cay" or the != 0 or not _du_khai():
		return
	canh = "khai"
	khai_t = 0.0
	no = false
	chon_class = 0
	chon_t = 0.0
	da_dong = false
	sang = [0.0, 0.0]
	hat.clear()
	_hut(KHAI.x, KHAI.y, VANG, 60, 0.8)


func _chon_lop(c: int) -> void:
	if chon_class != 0 or khai_t < 3.3:
		return
	chon_class = c
	chon_t = 0.0
	loe = 0.8
	var m := tim_m if c < 0 else van_m
	loe_mau = Color(0.61 + 0.39 * m.r, 0.61 + 0.39 * m.g, 0.61 + 0.39 * m.b)
	rung = 1.6


func _mo_nang(c: int) -> void:
	canh = "cay"
	lop = c
	cay_nang = _tao_cay_nang(c < 0)
	_xem_cay(1 if c < 0 else 2)
	_luu()


func _xem_cay(k: int) -> void:
	if canh != "cay":
		return
	if k == the:
		return
	if k > 0 and (lop == 0 or (k == 1) != (lop < 0)):
		return
	while hen.size() > 0:
		var f: Callable = hen.pop_front()[1]
		f.call()
	the = k
	_dung(cay_nang if k else cay_goc)
	chon = "30_00" if k else "0M"
	t = 0.0
	xem_t = 0.0
	hat.clear()
	_dat_hang(true)


# ---------------------------------------------------------------- cập nhật

func _ez(x: float) -> float:
	return 1.0 - pow(1.0 - clampf(x, 0.0, 1.0), 3.0)


func _tron(x: float) -> float:
	x = clampf(x, 0.0, 1.0)
	return x * x * (3.0 - 2.0 * x)


func _back(x: float) -> float:
	x = clampf(x, 0.0, 1.0)
	return 1.0 + 2.9 * pow(x - 1.0, 3.0) + 1.9 * pow(x - 1.0, 2.0)


func _lo(x: float, k: float, v: float, d: float, dt: float) -> Vector2:
	v += ((d - x) * k * k - 2.0 * k * v) * dt
	return Vector2(x + v * dt, v)


func _process(delta: float) -> void:
	if not visible:
		return
	var dt := minf(delta, 0.05)
	while dt > 0.0:
		_buoc(minf(dt, 1.0 / 60.0))
		dt -= 1.0 / 60.0
	modulate.a = clampf(hien, 0.0, 1.0)
	var tat_3d := mo and hien >= 0.999          # màn che kín: khỏi vẽ thế giới 3D phía sau
	if get_viewport().disable_3d != tat_3d:
		get_viewport().disable_3d = tat_3d
	lop_xem.position = XEM.position
	var sc := lerpf(0.95, 1.0, _ez(hien))
	if scale.x != sc:
		scale = Vector2(sc, sc)
	position = Vector2(roundf((randf() - 0.5) * 7.0 * rung), roundf((randf() - 0.5) * 7.0 * rung)) if rung > 0.0 else Vector2.ZERO
	_tro_chuot()
	queue_redraw()
	lop_cay.queue_redraw()
	lop_tren.queue_redraw()
	lop_xem.queue_redraw()
	lop_hat.queue_redraw()


func _buoc(dt: float) -> void:
	t += dt
	t_mo += dt
	gio += dt
	xem_t += dt
	for i in range(hen.size() - 1, -1, -1):
		if i < hen.size() and hen[i][0] <= gio:
			var f: Callable = hen[i][1]
			hen.remove_at(i)
			f.call()
	rung = maxf(0.0, rung - dt * 4.0)
	khai_bao = maxf(0.0, khai_bao - dt)
	khai_lac = maxf(0.0, khai_lac - dt * 2.5)
	loe = maxf(0.0, loe - dt * 1.5)
	for i in hang.size():
		var r: Dictionary = hang[i]
		var a := _lo(r.y, 13.0, r.vy, r.dy, dt)
		r.y = a.x
		r.vy = a.y
		var b := _lo(r.f, 13.0, r.vf, r.df, dt)
		r.f = clampf(b.x, 0.0, 1.0)
		r.vf = b.y
		for n in r.nodes:
			n.hien = maxf(0.0, _back((t - 0.15 - i * 0.05 - absf(n.dx) / 1400.0) / 0.34))
			n.hoh = lerpf(n.hoh, 1.0 if hov == n.id else 0.0, 1.0 - exp(-dt * 14.0))
			n.nay = n.nay * exp(-dt * 7.0)
			n.choi = maxf(0.0, n.choi - dt * 3.2)
			n.rung = maxf(0.0, n.rung - dt * 2.6)
			n.day = clampf(n.day + dt * 3.5, 0.0, 1.0)
			if n.gach_chay:
				n.gach = clampf(n.gach + dt * 4.0, 0.0, 1.0)
				if n.gach >= 1.0:
					n.gach_chay = false
			if n.nap:
				n.nay = lerpf(n.nay, -0.14, 0.12)
	for h in hat:
		h.t += dt
		if h.hut:
			var k := clampf(h.t / h.d, 0.0, 1.0)
			var e := 1.0 - k * k
			var c := cos(k * 1.4)
			var s := sin(k * 1.4)
			h.x = h.hx + (h.dx * c - h.dy * s) * e
			h.y = h.hy + (h.dx * s + h.dy * c) * e
		else:
			var q := exp(-dt * 2.2)
			h.vx *= q
			h.vy = h.vy * q + h.g * dt
			h.x += h.vx * dt
			h.y += h.vy * dt
	hat = hat.filter(func(h): return h.t < h.d)
	for s in song:
		s.t += dt
	song = song.filter(func(s): return s.t < s.d)
	for b in bay:
		b.t += dt
		if b.t >= b.d:
			giat_t[0 if b.b < 0 else 1] = 1.0
	bay = bay.filter(func(b): return b.t < b.d)
	for i in 2:
		var bb := -1 if i == 0 else 1
		var cho := false
		for q in bay:
			if q.b == bb and q.t < q.d * 0.9 and giat_t[i] == 0.0:
				cho = true
		if not cho:
			hien_t[i] += (_diem_ben(bb) - hien_t[i]) * (1.0 - exp(-dt * 6.0))
		giat_t[i] = maxf(0.0, giat_t[i] - dt * 2.5)
	if canh == "khai":
		khai_t += dt
		if khai_t > 0.3 and khai_t < 1.8 and randf() < dt * 24.0:
			_hut(640, 330, tim_m if randf() < 0.5 else van_m, 4, 0.7)
		if khai_t > 1.95 and not no:
			no = true
			loe = 1.1
			loe_mau = Color(1.0, 0.965, 0.84)
			rung = 2.4
			_phun(640, 330, 160, VANG, 420.0, 60.0, 1.3)
			_vong(640, 330, VANG, 420.0, 1.0)
			_vong(640, 330, Color.WHITE, 260.0, 0.7)
		if khai_t > 3.0:
			var h := chon_class
			if h == 0 and khai_t > 3.3 and tro.begins_with("lop"):
				h = -1 if tro == "lop-1" else 1
			for i in 2:
				sang[i] = lerpf(sang[i], 1.0 if h == (1 if i else -1) else 0.0, 1.0 - exp(-dt * 7.0))
		if chon_class != 0:
			chon_t += dt
			if chon_t > 0.83 and not da_dong:
				da_dong = true
				rung = 2.0
				loe = 0.4
				var m := tim_m if chon_class < 0 else van_m
				_phun(640, 590, 90, m, 320.0)
				_vong(640, 590, m, 320.0, 0.8)
			if chon_t > 2.6:
				_mo_nang(chon_class)


# ---------------------------------------------------------------- điều khiển

func _input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed:
		if not mo:
			if e.physical_keycode == KEY_T and not e.echo and not get_tree().paused:
				mo_ra()
				get_viewport().set_input_as_handled()
			return
		get_viewport().set_input_as_handled()
		_phim(e.physical_keycode, e.shift_pressed, e.echo)
		return
	if not mo:
		return
	if e is InputEventMouseMotion:
		chuot = e.position - position
	elif e is InputEventMouseButton and e.pressed:
		chuot = e.position - position
		_tro_chuot()             # tính lại ô/nút dưới chuột ngay lúc nhấp
		get_viewport().set_input_as_handled()
		if e.button_index == MOUSE_BUTTON_LEFT:
			_bam(e.double_click)
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN or e.button_index == MOUSE_BUTTON_WHEEL_UP:
			_doi_tang(1 if e.button_index == MOUSE_BUTTON_WHEEL_DOWN else -1)


func _phim(k: Key, shift: bool, lap: bool) -> void:
	if canh == "khai":
		if chon_class != 0 or khai_t < 3.3:
			return
		match k:
			KEY_ESCAPE:
				canh = "cay"
				t = 0.6
			KEY_LEFT, KEY_A:
				tro = "lop-1"
			KEY_RIGHT, KEY_D:
				tro = "lop1"
			KEY_ENTER, KEY_KP_ENTER, KEY_SPACE:
				if tro.begins_with("lop"):
					_chon_lop(-1 if tro == "lop-1" else 1)
		return
	match k:
		KEY_T, KEY_ESCAPE:
			if not lap:
				dong()
		KEY_UP, KEY_W:
			_doi_tang(-1)
		KEY_DOWN, KEY_S:
			_doi_tang(1)
		KEY_LEFT, KEY_A:
			_doi_ngang(-1)
		KEY_RIGHT, KEY_D:
			_doi_ngang(1)
		KEY_ENTER, KEY_KP_ENTER, KEY_SPACE:
			if not lap:
				_hoc(chon)
		KEY_1, KEY_2, KEY_3:
			if not lap:
				_xem_cay(k - KEY_1)
		KEY_F9:
			if not lap:
				_len_cap(cap + (5 if shift else 1))


func _doi_tang(b: int) -> void:
	if canh != "cay" or gio - lan_cuoi < 0.12:
		return
	lan_cuoi = gio
	var n := _tim(chon)
	var i: int = n.h + b
	if i < 0 or i >= hang.size():
		return
	var r: Dictionary = hang[i]
	var g: Dictionary = r.nodes[0]
	for q in r.nodes:          # ô gần cột đang đứng nhất
		if absf(q.dx - n.dx * 0.5) < absf(g.dx - n.dx * 0.5):
			g = q
	_chon_o(g.id)


func _doi_ngang(b: int) -> void:
	if canh != "cay":
		return
	var n := _tim(chon)
	var r: Dictionary = _hang(n)
	var g := {}
	for q in r.nodes:
		if (q.dx - n.dx) * b > 0 and (g.is_empty() or absf(q.dx - n.dx) < absf(g.dx - n.dx)):
			g = q
	if not g.is_empty():
		_chon_o(g.id)


func _duoi() -> String:
	if canh != "cay" or t < 0.3:
		return ""
	var g := ""
	var d := 1e9
	for r in hang:
		for n in r.nodes:
			var p := _vt(n)
			var q := Vector2(p.x, p.y).distance_to(chuot)
			if q < maxf(16.0, BK[n.loai] * p.z + 3.0) and q < d:
				g = n.id
				d = q
	return g


func _tro_chuot() -> void:
	tro = "" if canh == "cay" or not tro.begins_with("lop") else tro
	if canh == "khai":
		if khai_t > 3.3 and chon_class == 0 and chuot.y > 0 and chuot.x >= 0:
			if chuot.distance_to(Vector2(640 - 320, 330)) < 300 or chuot.distance_to(Vector2(640 + 320, 330)) < 300:
				tro = "lop-1" if chuot.x < 640 else "lop1"
		mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND if tro != "" else Control.CURSOR_ARROW
		return
	hov = _duoi()
	for k in nut:
		var r: Rect2 = nut[k]
		if r.has_point(chuot):
			tro = k
	mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND if hov != "" or tro != "" else Control.CURSOR_ARROW


func _bam(doi: bool) -> void:
	if canh == "khai":
		if tro.begins_with("lop"):
			_chon_lop(-1 if tro == "lop-1" else 1)
		return
	match tro:
		"dong":
			dong()
			return
		"hoc":
			_hoc(chon)
			return
		"tay":
			_tay_diem()
			return
		"khai":
			if lop != 0:
				_xem_cay(1 if lop < 0 else 2)
			elif _du_khai():
				_khai_danh()
			else:
				khai_bao = 3.0
				khai_lac = 1.0
			return
		"the0", "the1", "the2":
			_xem_cay(int(tro[3]))
			return
	if hov != "":
		_chon_o(hov)
		if doi:
			_hoc(hov)


# ---------------------------------------------------------------- vẽ: tiện ích

func _c(m: Color, a := 1.0) -> Color:
	return Color(m.r, m.g, m.b, m.a * a * ga)


## Chữ: p.y là giữa dòng; can 0 trái, 1 giữa, 2 phải; viền tối 1 điểm ảnh (2 với cỡ 36).
func _chu(p: Vector2, s: String, co := 12, mau := NGA, can := 0, al := 1.0, vien := true) -> void:
	if s == "" or al * ga <= 0.005:
		return
	var w := font.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, co).x
	var x := roundf(p.x - w * [0.0, 0.5, 1.0][can])
	var y := roundf(p.y + (font.get_ascent(co) - font.get_descent(co)) / 2.0)
	if vien:
		var k := 2.0 if co > 30 else 1.0
		var vm := _c(Color("07070f") if mau.v > 0.45 else Color(0, 0, 0, 0), al)
		if vm.a > 0.0:
			for o in [Vector2(-k, 0), Vector2(k, 0), Vector2(0, k), Vector2(0, -k)]:
				cv.draw_string(font, Vector2(x, y) + o, s, HORIZONTAL_ALIGNMENT_LEFT, -1, co, vm)
	cv.draw_string(font, Vector2(x, y), s, HORIZONTAL_ALIGNMENT_LEFT, -1, co, _c(mau, al))


func _rong(s: String, co := 12) -> float:
	return font.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, co).x


## Đoạn chữ tự xuống dòng, trả về y dòng kế tiếp.
func _doan(s: String, p: Vector2, w: float, co: int, mau: Color, buoc: float, can := 0, vien := false) -> float:
	var d := ""
	var y := p.y
	var x := p.x + (w / 2.0 if can == 1 else 0.0)
	for tu in s.split(" "):
		if d != "" and _rong(d + " " + tu, co) > w:
			_chu(Vector2(x, y), d, co, mau, can, 1.0, vien)
			y += buoc
			d = ""
		d = tu if d == "" else d + " " + tu
	_chu(Vector2(x, y), d, co, mau, can, 1.0, vien)
	return y + buoc


func _hop_ve(h: StyleBoxTexture, r: Rect2, a := 1.0) -> void:
	h.modulate_color = Color(1, 1, 1, a * ga)
	cv.draw_style_box(h, r)


## Hình viền của ô theo loại (để vẽ viền sáng, chớp trắng).
func _mep(loai: String, r: float) -> PackedVector2Array:
	var k := "%s%d" % [loai, int(r * 10)]
	if kho.has(k):
		return kho[k]
	var p := PackedVector2Array()
	match loai:
		"bien":
			var bo := 5.0
			for g in 4:
				var c := Vector2([1, -1, -1, 1][g] * (r - bo), [1, 1, -1, -1][g] * (r - bo))
				for i in 4:
					var a := g * PI / 2.0 + i * PI / 6.0
					p.append(c + Vector2(cos(a), sin(a)) * bo)
		"phu":
			for i in 6:
				p.append(Vector2(r * sin(i * PI / 3.0), r * cos(i * PI / 3.0)))
		"noi2":
			p = PackedVector2Array([Vector2(0, -r), Vector2(r, 0), Vector2(0, r), Vector2(-r, 0)])
		_:
			for i in 40:
				p.append(Vector2(cos(i * TAU / 40.0), sin(i * TAU / 40.0)) * r)
	kho[k] = p
	return p


func _trong(loai: String, x: float, y: float, r: float) -> bool:
	match loai:
		"bien":
			var bo := 5.0
			var qx := maxf(absf(x) - (r - bo), 0.0)
			var qy := maxf(absf(y) - (r - bo), 0.0)
			return absf(x) <= r and absf(y) <= r and qx * qx + qy * qy <= bo * bo
		"phu":
			var ax := absf(x)
			return ax <= r * 0.866 and absf(y) <= r - ax / 1.732
		"noi2":
			return absf(x) + absf(y) <= r
	return x * x + y * y <= r * r


## Mặt nạ hình (alpha) cùng cỡ ảnh biểu tượng.
func _mat_na(loai: String, w: int, h: int, r: float) -> Image:
	var k := "mn%s%d_%d_%d" % [loai, w, h, int(r)]
	if kho.has(k):
		return kho[k]
	var m := Image.create(w, h, false, Image.FORMAT_RGBA8)
	for y in h:
		for x in w:
			if _trong(loai, x + 0.5 - w / 2.0, y + 0.5 - h / 2.0, r):
				m.set_pixel(x, y, Color.WHITE)
	kho[k] = m
	return m


## Hình ô chiêu chính: đúng hình ở thanh phím 1-5 (ui/hud/kn_*.png, 40x40) phóng lên, đặt giữa ô 68x68 cùng màu nền.
func _anh_chieu(ten: String) -> Image:
	var im := _img(load("res://ui/hud/%s.png" % ten))
	var o := Image.create(68, 68, false, Image.FORMAT_RGBA8)
	o.fill(im.get_pixel(0, 0))
	im.resize(60, 60, Image.INTERPOLATE_NEAREST)
	o.blend_rect(im, Rect2i(0, 0, 60, 60), Vector2i(4, 4))
	return o


func _anh_ic(ic: String) -> Image:
	var k := "ic" + ic
	if kho.has(k):
		return kho[k]
	var i: Image
	var bo_chieu: Array = CHIEU.chieu(bo_hinh)
	if ic.length() == 2 and ic[0] == "k" and int(ic[1]) <= bo_chieu.size():
		i = _anh_chieu(bo_chieu[int(ic[1]) - 1].anh)
	elif ic.length() == 2 and ic[0] in ["k", "v", "c"] and ic[1].is_valid_int():
		var s := int(ic[1])
		var o := Vector2i(s - 1, gt) if ic[0] == "k" else (Vector2i(s % 5, 2 + s / 5) if ic[0] == "v" else Vector2i(s % 4, 4 + s / 4))
		i = anh.o.get_region(Rect2i(o * 68, Vector2i(68, 68)))
	else:
		var g: int = GL.get(ic, 0)
		i = Image.create(76, 64, false, Image.FORMAT_RGBA8)
		i.blit_rect(anh.kh, Rect2i(int((g % 6) * 75.6 + 2), int((g / 6) * 63.5 + 3), 74, 62), Vector2i(1, 1))
	kho[k] = i
	return i


## Ô ghép sẵn 120x120: khung + biểu tượng cắt theo hình. toi = ô bị khóa/chặn (tối, bớt màu).
## nho = bản thu nửa (60x60, thu bằng Lanczos) cho tầng đang thu gọn: nét hơn để card tự thu nhỏ.
func _anh_o(n: Dictionary, toi: bool, nho := false) -> Texture2D:
	var k := "o%s%s%s%s" % [n.loai, n.ic, toi, nho]
	if kho.has(k):
		return kho[k]
	if nho:
		var lon: Image = (_anh_o(n, toi) as ImageTexture).get_image()
		var i := lon.duplicate() as Image
		i.clear_mipmaps()
		i.resize(60, 60, Image.INTERPOLATE_LANCZOS)
		var tn := ImageTexture.create_from_image(i)
		kho[k] = tn
		return tn
	var img := Image.create(120, 120, false, Image.FORMAT_RGBA8)
	var nen := Color("12111f")
	if n.loai == "chi" or n.loai == "noi":
		var rn := 19.0 if n.loai == "chi" else 31.0
		var mn := _mat_na("tron", 120, 120, rn)
		var dac := Image.create(120, 120, false, Image.FORMAT_RGBA8)
		dac.fill(nen)
		img.blit_rect_mask(dac, mn, Rect2i(0, 0, 120, 120), Vector2i.ZERO)
	if n.loai != "chi":
		var kr: Rect2i = KR[n.loai]
		img.blend_rect(anh.khung, kr, Vector2i(60 - kr.size.x / 2, 60 - kr.size.y / 2))
	var ic: Image = _anh_ic(n.ic).duplicate()
	var co := 0.4 if n.loai == "chi" else (0.64 if ic.get_width() == 76 else 1.0)
	if co != 1.0:
		ic.resize(int(ic.get_width() * co), int(ic.get_height() * co), Image.INTERPOLATE_LANCZOS)
	if toi:
		ic.adjust_bcs(0.42, 0.9, 0.25)
	var w := ic.get_width()
	var h := ic.get_height()
	var cat := Image.create(w, h, false, Image.FORMAT_RGBA8)
	cat.blit_rect_mask(ic, _mat_na(n.loai, w, h, TRG[n.loai]), Rect2i(0, 0, w, h), Vector2i.ZERO)
	img.blend_rect(cat, Rect2i(0, 0, w, h), Vector2i(60 - w / 2, 60 - h / 2))
	img.generate_mipmaps()
	var tex := ImageTexture.create_from_image(img)
	kho[k] = tex
	return tex


# ---------------------------------------------------------------- vẽ: nền

func _draw() -> void:
	cv = self
	ga = 1.0
	if canh == "khai" and khai_t >= 1.95:
		draw_rect(Rect2(-20, -20, 1320, 760), DEM)
		return
	var nuoc: String = PHAI[ma][2]
	var nen: Texture2D = tx["nen_" + nuoc]
	# ngoài cửa sổ (chỉ lộ quanh mái, tua và mép): màu đêm tối, khỏi tô cả màn cho nhẹ máy
	for r in [Rect2(-20, -20, 1320, 92), Rect2(-20, 0, 78, 740), Rect2(1222, 0, 78, 740), Rect2(-20, 712, 1320, 28)]:
		draw_rect(r, Color(0.035, 0.03, 0.06))
	# trong ô gỗ: tranh đêm của nước, x2, sát đáy cho thấy núi; trăng đặt ở góc trên
	var toi := Color(0.8, 0.8, 0.86)
	draw_texture_rect_region(nen, GO, Rect2(289, 86, 351, 274), toi)
	var tr_x := 318.0 if nuoc == "kim" else 402.0
	draw_texture_rect_region(nen, Rect2(GO.end.x - 168, GO.position.y + 40, 128, 128), Rect2(tr_x - 32, 10, 64, 64), toi)
	# sương trôi dưới chân
	for i in 5:
		var x := fmod(i * 331.0 + gio * (9.0 + i * 3.0), 1500.0) - 300.0
		_cat(tx.mem, Rect2(x, GO.end.y - 190 + i * 24, 560, 96), Color(0.55, 0.59, 0.78, 0.1))
	# đốm sáng bay lên
	for i in 30:
		var x := GO.position.x + fmod(i * 197.3 + gio * (4.0 + (i % 5) * 2.0), GO.size.x)
		var y := GO.end.y - fmod(i * 83.7 + gio * (6.0 + (i % 7) * 2.0), GO.size.y)
		var a := 0.1 + 0.28 * (0.5 + 0.5 * sin(gio * 1.3 + i * 2.0))
		draw_rect(Rect2(floorf(x / 2.0) * 2.0, floorf(y / 2.0) * 2.0, 2, 2), Color(van_m if i % 3 else tim_m, a))
	# mép ô tối dần cho tranh chìm vào khung đồng
	for k in 4:
		var d := 26.0
		var r: Rect2 = [Rect2(GO.position, Vector2(d, GO.size.y)), Rect2(GO.end.x - d, GO.position.y, d, GO.size.y),
			Rect2(GO.position, Vector2(GO.size.x, d)), Rect2(GO.position.x, GO.end.y - d, GO.size.x, d)][k]
		var tex: Texture2D = tx.mo_ngang if k < 2 else tx.mo_doc
		if k == 1 or k == 3:
			draw_set_transform(r.end, PI, Vector2.ONE)
			draw_texture_rect(tex, Rect2(Vector2.ZERO, r.size), false, Color(1, 1, 1, 0.55))
			draw_set_transform(Vector2.ZERO)
		else:
			draw_texture_rect(tex, r, false, Color(1, 1, 1, 0.55))
	# khung cửa sổ x2
	draw_texture_rect(tx.cua_so, Rect2(O, tx.cua_so.get_size() * 2.0), false)


## Vẽ hình kéo giãn vào r nhưng chỉ phần nằm trong lòng ô gỗ.
func _cat(tex: Texture2D, r: Rect2, m: Color) -> void:
	var c := r.intersection(GO)
	if c.size.x <= 0.0 or c.size.y <= 0.0:
		return
	var ts := tex.get_size()
	var src := Rect2((c.position - r.position) / r.size * ts, c.size / r.size * ts)
	draw_texture_rect_region(tex, c, src, m)


# ---------------------------------------------------------------- vẽ: cây

func _ve_lop_cay() -> void:
	cv = lop_cay
	ga = 1.0
	if canh == "khai" and khai_t >= 1.95:
		return
	var len := _tron((t - 0.25) / 0.7)
	var r0: Dictionary = hang[0]
	var cuoi: float = hang[hang.size() - 1].y if the else KHAI.y - 46.0
	var yt: float = r0.y
	for r in hang:
		if r.nho or r.cap > cap:
			continue
		if the:
			var co := false
			for n in r.nodes:
				if n.bac > 0:
					co = true
			if not co:
				continue
		yt = r.y
	_day(CX, r0.y, CX, lerpf(r0.y, cuoi, len), 0.0, NGA)
	if len > 0.0:
		_day(CX, r0.y, CX, yt, len, NGA)
	var hien_chu := clampf((t - 0.5) / 0.4, 0.0, 1.0)
	for r in hang:
		var al := lerpf(0.5, 1.0, r.f) * hien_chu
		for b in [-1, 1]:
			var px := CX
			var ben: Array = r.nodes.filter(func(q): return q.dx * b > 0)
			ben.sort_custom(func(a, c): return absf(a.dx) < absf(c.dx))
			for n in ben:
				var p := _vt(n)
				_day(px, r.y, p.x, r.y, n.day if n.bac > 0 else 0.0, _mau_ben(n) if n.ben else NGA, al * (0.45 if _chan(n) else 1.0))
				px = p.x
		if r.phu == 0:
			_chu(Vector2(NHAN_X, r.y - 40.0 * r.f), "Cấp %d" % r.cap, 12, Color.WHITE if r.f > 0.5 else (MO if r.cap <= cap else TOI), 0, hien_chu)
	var xep := hang.duplicate()
	xep.sort_custom(func(a, c): return a.f < c.f)
	for r in xep:
		for n in r.nodes:
			_ve_o(n, r)
	if the == 0:
		_can_bang()
	else:
		var L := _lop_cua(-1 if the == 1 else 1)
		ga = clampf((t - 0.4) / 0.5, 0.0, 1.0)
		_chu(Vector2(CX, 640), L[0], 24, tim_m if the == 1 else van_m, 1)
		_chu(Vector2(CX, 662), L[1], 12, MO, 1)
		ga = 1.0


func _day(x1: float, y1: float, x2: float, y2: float, on: float, mau: Color, al := 1.0) -> void:
	var a := Vector2(x1, y1)
	var b := Vector2(x2, y2)
	cv.draw_line(a, b, _c(DAY_TOI, al), 2.0)
	var p := clampf(on, 0.0, 1.0)
	if p <= 0.0:
		return
	var c := a.lerp(b, p)
	cv.draw_line(a, c, _c(mau, 0.2 * al), 8.0)
	cv.draw_line(a, c, _c(mau, al), 2.0)
	if p >= 1.0:
		var d := a.distance_to(b)
		if d > 1.0:
			var k := fmod(gio * 90.0, d + 140.0) / d
			if k < 1.0:
				var q := a.lerp(b, k)
				cv.draw_texture_rect(tx.mem, Rect2(q - Vector2(9, 9), Vector2(18, 18)), false, _c(mau, al))
				cv.draw_texture_rect(tx.mem, Rect2(q - Vector2(4, 4), Vector2(8, 8)), false, _c(Color.WHITE, al))


func _ve_o(n: Dictionary, r: Dictionary) -> void:
	var p := _vt(n)
	var st := _trang_thai(n)
	var m := _mau_ben(n)
	var s: float = p.z * n.hien * (1.0 + 0.07 * n.hoh) * (1.0 + n.nay)
	if s <= 0.02:
		return
	var al: float = {"hoc": 1.0, "duoc": 0.92, "khoa": 0.62, "chan": 0.45}[st] * lerpf(0.92 if st == "hoc" else 0.6, 1.0, r.f)
	var R: float = BK[n.loai] * s
	var tr: float = TRG[n.loai]
	var c := Vector2(p.x + n.rung * sin(gio * 80.0) * 3.0, p.y)
	if st == "hoc" or (st == "duoc" and r.f > 0.5):
		var tho := 0.36 if st == "hoc" else 0.16 + 0.12 * sin(gio * 2.6 + n.dx)
		cv.draw_texture_rect(tx.quang, Rect2(c - Vector2(R, R) * 1.65, Vector2(R, R) * 3.3), false, _c(m, al * tho * (0.6 + 0.4 * r.f)))
	cv.draw_set_transform(c, 0.0, Vector2(s, s))
	var nho := s < 0.72
	if n.loai == "chi":
		cv.draw_texture_rect(_anh_o(n, st == "khoa" or st == "chan", nho), Rect2(-60, -60, 120, 120), false, _c(Color.WHITE, al))
		var vm := m if st == "hoc" else (Color("8c7a52") if st == "duoc" else Color("3d3a58"))
		cv.draw_arc(Vector2.ZERO, 19.0, 0.0, TAU, 40, _c(vm, al), 2.0)
		for k in 3:
			var a := PI / 2.0 + (1 - k) * 0.62
			cv.draw_arc(Vector2.ZERO, 25.0, a - 0.24, a + 0.24, 8, _c(m if k < n.bac else Color("3a3753"), al), 4.0)
	else:
		cv.draw_texture_rect(_anh_o(n, st == "khoa" or st == "chan", nho), Rect2(-60, -60, 120, 120), false, _c(Color.WHITE, al))
		if st == "hoc":
			var vp := _mep(n.loai, tr + 3.0)
			var dv := vp.duplicate()
			dv.append(vp[0])
			cv.draw_polyline(dv, _c(m, al * (0.75 + 0.25 * sin(gio * 2.0 + n.dx))), 2.0 / maxf(s, 0.6))
	if st == "chan":
		var q: float = tr * n.gach
		cv.draw_line(Vector2(-tr, -tr), Vector2(-tr + 2.0 * q, -tr + 2.0 * q), _c(Color("c0607a"), 0.9), 3.0)
	if n.choi > 0.0:
		cv.draw_colored_polygon(_mep(n.loai if n.loai != "chi" else "tron", tr + 6.0), _c(Color.WHITE, n.choi))
	cv.draw_set_transform(Vector2.ZERO)
	if chon == n.id and r.f > 0.6:
		var q: float = BK[n.loai] * s + 9.0 + 2.0 * sin(gio * 4.0)
		var l := 9.0
		var mg := _c(Color.WHITE, (r.f - 0.6) / 0.4)
		for g in [Vector2(-1, -1), Vector2(1, -1), Vector2(-1, 1), Vector2(1, 1)]:
			cv.draw_polyline(PackedVector2Array([p_xy(p) + Vector2(g.x * q, g.y * (q - l)), p_xy(p) + g * q, p_xy(p) + Vector2(g.x * (q - l), g.y * q)]), mg, 2.0)
	var hc := clampf((r.f - 0.35) / 0.65, 0.0, 1.0) * clampf(n.hien, 0.0, 1.0)
	if hc <= 0.0:
		return
	var yy := p.y + lerpf(20.0, 63.0, r.f)
	if n.dx == 0.0:
		var w := _rong(n.ten) / 2.0 + 18.0
		cv.draw_rect(Rect2(p.x - w * 0.6, yy - 10, w * 1.2, 20), _c(Color(0.04, 0.04, 0.09, 0.9), hc))
		for k in 6:
			cv.draw_rect(Rect2(p.x - w + k * w * 0.4 / 6.0, yy - 10, w * 0.4 / 6.0 + 1, 20), _c(Color(0.04, 0.04, 0.09, 0.9 * k / 6.0), hc))
			cv.draw_rect(Rect2(p.x + w - (k + 1) * w * 0.4 / 6.0, yy - 10, w * 0.4 / 6.0 + 1, 20), _c(Color(0.04, 0.04, 0.09, 0.9 * k / 6.0), hc))
	var mc := Color.WHITE if chon == n.id else (NGA if n.loai == "chinh" else Color("c9c2dc"))
	_chu(Vector2(p.x, yy), n.ten, 12, mc, 1, hc * (0.55 if st == "chan" or st == "khoa" else 1.0))


func p_xy(p: Vector3) -> Vector2:
	return Vector2(p.x, p.y)


func _can_bang() -> void:
	var v := _ez((t - 0.7) / 0.6)
	var y := KHAI.y
	ga = v
	for i in 2:
		var b := -1 if i == 0 else 1
		var L := _lop_cua(b)
		var m := tim_m if b < 0 else van_m
		var gl: float = giat_t[i]
		var w := 186.0
		var x0 := CX + b * 74.0
		var o := Rect2(x0 if b > 0 else x0 - w, y - 9, w, 18)
		_hop_ve(hop.thanh, o)
		var d := clampf(hien_t[i] / 12.0, 0.0, 1.0) * v * (w - 10.0)
		var fr := Rect2(o.position.x + 5 if b > 0 else o.end.x - 5 - d, y - 4, d, 8)
		cv.draw_rect(fr.grow(2.0 + gl * 3.0), _c(m, 0.22 + gl * 0.3))
		cv.draw_rect(fr, _c(m))
		cv.draw_rect(Rect2(fr.position.x, fr.position.y, fr.size.x, 2), _c(Color.WHITE, 0.35))
		var dau := fr.end.x if b > 0 else fr.position.x
		cv.draw_rect(Rect2(dau - 1, y - 6 - gl * 2.0, 2, 12 + gl * 4.0), _c(Color.WHITE))
		var ax := o.end.x if b > 0 else o.position.x
		_chu(Vector2(ax, y - 26), L[0], 24, m, 2 if b > 0 else 0)
		var du12: bool = hien_t[i] >= 11.95
		_chu(Vector2(ax, y + 22), "%d / 12" % roundi(hien_t[i]), 12, Color.WHITE if du12 else MO, 2 if b > 0 else 0)
	var du := _du_khai()
	var da := lop != 0
	var s := 0.72 * (1.0 + (0.03 * sin(gio * 3.0) if du else 0.0))
	if du or da:
		var a := 0.7 + 0.3 * sin(gio * 3.0)
		cv.draw_texture_rect(tx.quang, Rect2(KHAI - Vector2(84, 84), Vector2(168, 168)), false, _c(Color(1.0, 0.88, 0.6), 0.5 * a))
	var an: Texture2D = tx.an7 if du or da else tx.an0
	var lac := Vector2(sin(gio * 45.0) * 5.0 * khai_lac, 0.0)
	cv.draw_texture_rect(an, Rect2(KHAI + lac - Vector2(64, 64) * s, Vector2(128, 128) * s), false, _c(Color.WHITE))
	var nhan: String = "Cấp 30" if not (du or da) else ("Khai Danh" if du else _lop_cua(lop)[0])
	_chu(Vector2(NHAN_X, y), nhan, 12, VANG if du else (Color.WHITE if da else MO), 0)
	nut.khai = Rect2(CX - 48, y - 48, 96, 96)
	if tro == "khai":
		cv.draw_arc(KHAI, 50.0 + 2.0 * sin(gio * 5.0), 0.0, TAU, 48, _c(VANG if du or da else MO, 0.7), 2.0)
	ga = 1.0
	if not (du or da) and (tro == "khai" or khai_bao > 0.0):
		_ly_do_khai(1.0 if tro == "khai" else clampf(khai_bao / 0.4, 0.0, 1.0))


## Bảng nhỏ trên ấn Khai Danh: điều kiện nào đã đủ, điều kiện nào còn thiếu.
func _ly_do_khai(al: float) -> void:
	var dat := Color("9fe08a")
	var thieu := Color("ff8a78")
	var day := maxf(hien_t[0], hien_t[1])
	var thu := OS.is_debug_build() and cap < 30     # game chưa có kinh nghiệm thật: bản thử lên cấp bằng F9
	var r := Rect2(CX - 150, KHAI.y - (172 if thu else 150), 300, 114 if thu else 92)
	cv.draw_rect(r, _c(Color(0.03, 0.03, 0.08, 0.94), al))
	cv.draw_rect(r, _c(VANG, 0.55 * al), false, 2.0)
	_chu(Vector2(CX, r.position.y + 18), "Chưa thể Khai Danh", 16, _c(VANG, al), 1)
	var ok1 := cap >= 30
	var ok2 := day >= 11.95
	_chu(Vector2(CX, r.position.y + 46), "Đạt cấp 30  (đang cấp %d)" % cap, 12, _c(dat if ok1 else thieu, al), 1)
	_chu(Vector2(CX, r.position.y + 68), "Một hướng đầy 12 / 12  (nhiều nhất %d / 12)" % roundi(day), 12, _c(dat if ok2 else thieu, al), 1)
	if thu:
		_chu(Vector2(CX, r.position.y + 92), "Bản thử: F9 lên 1 cấp, Shift + F9 lên 5 cấp", 12, _c(MO, al), 1)


# ---------------------------------------------------------------- vẽ: bảng, đầu trang, Khai Danh

func _ve_lop_tren() -> void:
	cv = lop_tren
	ga = 1.0
	var phu := 0.0                 # màn Khai Danh che lên
	if canh == "khai":
		phu = _tron(khai_t / 0.7) * 0.96 if khai_t < 1.95 else 1.0
	if phu < 1.0:
		_dau_trang()
		_bang()
		_goi_y()
	lop_xem.visible = phu < 0.99 and not _tim(chon).is_empty()
	lop_xem.modulate.a = 1.0 - phu
	if canh == "khai":
		_khai(phu)


func _dau_trang() -> void:
	ga = 1.0
	# chữ trên hai biển đỏ có sẵn của khung
	_chu(BIEN_TRAI, "Chi Tiết", 24, KEM, 1)
	_chu(BIEN_PHAI, "Cây Kỹ Năng", 24, KEM, 1)
	# thẻ cây: tông, class trái, class phải (trong ô gỗ, góc trên trái)
	var x := GO.position.x + 48.0
	var ten := [PHAI[ma][0], _lop_cua(-1)[0], _lop_cua(1)[0]]
	for i in 3:
		var w := _rong(ten[i]) + 30.0
		var r := Rect2(x, GO.position.y + 8, w, 30)
		var duoc := i == 0 or lop == (-1 if i == 1 else 1)
		_hop_ve(hop.tab_chon if i == the else hop.tab, r, 1.0 if duoc or i == the else 0.55)
		var mc := KEM if i == the or (tro == "the%d" % i and duoc) else (Color(0.85, 0.75, 0.62) if duoc else Color(0.55, 0.47, 0.42))
		_chu(r.get_center(), ten[i], 12, mc, 1, 1.0, i == the)
		if i > 0:
			cv.draw_rect(Rect2(r.position.x + 9, r.end.y - 7, 5, 2), _c(tim_m if i == 1 else van_m, 1.0 if duoc else 0.5))
		if duoc:
			nut["the%d" % i] = r
		else:
			nut.erase("the%d" % i)
		x += w + 6.0
	# cấp và điểm (góc trên phải)
	var cd := 24 if diem < 100 else 12
	var pw := maxf(146.0, _rong("%d điểm" % diem, cd) + 70.0)
	var pr := Rect2(GO.end.x - 48 - pw, GO.position.y + 5, pw, 36)
	_chu(Vector2(pr.position.x - 10, pr.get_center().y), "Cấp %d" % cap, 12, KEM, 2)
	_hop_ve(hop.bien, pr)
	cv.draw_texture(tx.sao, pr.position + Vector2(14, 5), _c(Color.WHITE))
	_chu(Vector2(pr.end.x - 18, pr.get_center().y), "%d điểm" % diem, cd, VANG, 2)
	# nút X có sẵn trên khung: sáng lên khi rê chuột
	if tro == "dong":
		cv.draw_texture_rect(tx.quang, NUT_X.grow(12), false, _c(Color(1, 0.8, 0.4), 0.55))
	nut.dong = NUT_X


func _bang() -> void:
	var n := _tim(chon)
	if n.is_empty():
		return
	var m := _mau_ben(n)
	var st := _trang_thai(n)
	var cap_o: int = _hang(n).cap
	ga = _ez(xem_t / 0.3)
	var x := X0
	var gx := GIAY.get_center().x
	var co := CHU.vua(font, n.ten, 24, PW - 40.0)
	var bw := clampf(_rong(n.ten, co) + 76.0, 200.0, PW + 16.0)
	var bt := Rect2(gx - bw / 2.0, GIAY.position.y + 14, bw, 34)
	_hop_ve(hop.bien, bt)
	_chu(bt.get_center() + Vector2(0, -1), n.ten, co, KEM, 1)
	var dong1: String = LOAI[n.loai] + "  ·  Cấp %d" % cap_o
	_chu(Vector2(gx, 184), dong1, 12, NAU, 1, 1.0, false)
	# khung xem chiêu vẽ ở lop_xem
	cv.draw_texture(tx.gach_ngang, Vector2(gx - 125, XEM.end.y + 8))
	var mo_ta: String = MOTA[n.loai]
	if ma == "kiem" and n.id == "0A" and the == 0 and not CHIEU.la_moi(bo_hinh):
		mo_ta = "Đổi cách đánh của Kim Quang Nhất Thiểm: giờ lướt được hai lần liền."
	if n.loai == "chinh" and the and n.id == "30_00":
		mo_ta = "Mở khi Khai Danh. Đổi cách cả phái đánh theo hướng " + _lop_cua(n.ben)[0] + "."
	var y := _doan(mo_ta, Vector2(x, 380), PW, 24, NAU, 28.0, 1)
	y = maxf(y, 468.0) - 4.0
	if n.ben != 0:
		y = _dong_tt(x, y, "Hướng", _lop_cua(n.ben)[0], m, true)
	if n.toi > 0:
		y = _dong_tt(x, y, "Bậc", "%d / %d" % [n.bac, n.toi], NAU, false)
	if n.doi != "":
		y = _dong_tt(x, y, "Chọn ô này sẽ khóa", _tim(n.doi).ten, NAU, false)
	if n.loai == "chinh" and the == 0:
		y = _dong_tt(x, y, "Dùng bằng phím", "%d" % (n.so + 1), NAU, false)
	if n.loai == "noi2":
		y = _dong_tt(x, y, "Điểm mỗi hướng", "%d  ·  %d  (cần 6)" % [_diem_ben(-1), _diem_ben(1)], NAU, false)
	var het: bool = n.bac >= maxi(n.toi, 1)
	var mo_duoc := st == "duoc" or (st == "hoc" and not het)
	var bat: bool = mo_duoc and diem >= n.gia and not n.ban and not (n.loai == "chinh" and the == 0)
	var chu_nut := "Học  ·  %d điểm" % n.gia
	if n.ban:
		chu_nut = "Đang học…"
	elif het:
		chu_nut = "Đã học"
	elif st == "khoa":
		chu_nut = "Mở ở cấp %d" % cap_o if cap_o > cap else "Cần 6 điểm mỗi bên"
	elif st == "chan":
		chu_nut = "Đã chọn kiểu kia"
	elif not bat:
		chu_nut = "Chưa đủ điểm"
	var nr := Rect2(x + 14, 554, PW - 28, 42)
	var hb: StyleBoxTexture = hop.nut_tat
	if bat:
		hb = hop.nut_bam if tro == "hoc" and Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT) else (hop.nut_sang if tro == "hoc" else hop.nut)
	_hop_ve(hb, nr)
	if bat:
		nut.hoc = nr
		var q := fmod(gio * 0.35, 1.0) * (nr.size.x + 120.0) - 60.0
		var x1 := clampf(nr.position.x + q, nr.position.x + 8, nr.end.x - 8)
		var x2 := clampf(nr.position.x + q + 26, nr.position.x + 8, nr.end.x - 8)
		if x2 > x1:
			cv.draw_rect(Rect2(x1, nr.position.y + 7, x2 - x1, nr.size.y - 14), _c(Color.WHITE, 0.12))
		_chu(nr.get_center(), chu_nut, 24, KEM, 1)
	else:
		nut.erase("hoc")
		_chu(nr.get_center(), chu_nut, 12 if _rong(chu_nut, 24) > nr.size.x - 30 else 24, Color(0.85, 0.78, 0.7), 1, 0.8)
	nut.erase("tay")
	if the == 0:
		var tt := "Tẩy điểm  ·  còn %d lần miễn phí" % tay if tay > 0 else "Đã hết lượt tẩy điểm miễn phí"
		var tr := Rect2(gx - _rong(tt) / 2.0 - 8, 602, _rong(tt) + 16, 24)
		var sang_tay := tro == "tay" and tay > 0
		_chu(tr.get_center(), tt, 12, NAU if sang_tay else NAU_NHAT, 1, 1.0 if tay > 0 else 0.6, false)
		if sang_tay:
			cv.draw_rect(Rect2(tr.position.x + 8, tr.get_center().y + 8, tr.size.x - 16, 1), _c(NAU))
		if tay > 0:
			nut.tay = tr
	ga = 1.0


func _dong_tt(x: float, y: float, a: String, b: String, c: Color, chip: bool) -> float:
	_chu(Vector2(x + 6, y), a, 12, NAU_NHAT, 0, 1.0, false)
	if chip:
		var w := _rong(b) + 20.0
		_hop_ve(hop.tab, Rect2(x + PW - 6 - w, y - 12, w, 24))
		_chu(Vector2(x + PW - 16, y), b, 12, c.lerp(Color.WHITE, 0.3), 2)
	else:
		_chu(Vector2(x + PW - 6, y), b, 12, c, 2, 1.0, false)
	cv.draw_rect(Rect2(x, y + 13, PW, 1), _c(NAU, 0.22))
	return y + 26.0


func _goi_y() -> void:
	ga = 0.8
	var x := GIAY.get_center().x
	cv.draw_rect(Rect2(x - 110, 634, 220, 1), _c(NAU, 0.25))
	_chu(Vector2(x, 648), "Nhấp: xem  ·  Nhấp đúp, Enter: học", 12, NAU_NHAT, 1, 1.0, false)
	_chu(Vector2(x, 664), "Lăn chuột, mũi tên: đổi ô  ·  Esc: đóng", 12, NAU_NHAT, 1, 1.0, false)
	ga = 1.0


## Khung xem chiêu: nền nước + nhân vật múa chiêu (có bóng mờ màu hướng nếu ô thuộc một hướng).
func _ve_lop_xem() -> void:
	cv = lop_xem
	var n := _tim(chon)
	if n.is_empty():
		return
	ga = _ez(xem_t / 0.3)
	var w := XEM.size.x
	var h := XEM.size.y
	var nen: Texture2D = tx["nen_" + PHAI[ma][2]]
	cv.draw_texture_rect_region(nen, Rect2(0, 0, w, h), Rect2(234, 258, w / 2.0, h / 2.0))
	cv.draw_rect(Rect2(0, 0, w, h), Color(0.02, 0.02, 0.06, 0.35))
	var so: int = n.so
	if tx.get("q%d" % so) != null:
		# Đoạn quay thật trong game: người cùng mọi hiệu ứng chiêu, đã vừa khung; ô thuộc một hướng thì có thêm bóng mờ màu hướng.
		var q: Dictionary = QUAY.XEM[bo_hinh][so]
		var vt := Vector2(roundf((w - q.w) / 2.0), roundf((h - q.h) / 2.0))
		if n.ben != 0:
			for i in range(2, 0, -1):
				_hinh_quay(so, q, xem_t - i * 0.07, vt, _c(_mau_ben(n), 0.3 / i))
		_hinh_quay(so, q, xem_t, vt, _c(Color.WHITE))
		ga = 1.0
		cv.draw_style_box(hop.o, Rect2(Vector2.ZERO, XEM.size))
		return
	# Chỉ chiêu phím 1-5 mới có hoạt ảnh xem trước; phái chưa có chiêu 1-5 thì để trống, có rồi thì thêm dần.
	_chu(Vector2(w / 2.0, h / 2.0 - 9), "Chiêu đang thử" if CHIEU.la_moi(bo_hinh) else "Chưa có hoạt ảnh chiêu", 16, Color(KEM, 0.75), 1, 1.0, false)
	_chu(Vector2(w / 2.0, h / 2.0 + 13), "Chưa có hoạt ảnh xem trước" if CHIEU.la_moi(bo_hinh) else "Sẽ thêm khi phái có chiêu 1 - 5", 12, Color(KEM, 0.45), 1, 1.0, false)
	ga = 1.0
	cv.draw_style_box(hop.o, Rect2(Vector2.ZERO, XEM.size))


## Một khung của đoạn quay: chạy hết chiêu rồi đứng nghỉ 0,5 giây mới lặp lại.
func _hinh_quay(so: int, q: Dictionary, t: float, vt: Vector2, mau: Color) -> void:
	if t < 0.0:
		return
	var n: int = q.n
	var f := mini(int(fposmod(t, n / QUAY.HINH_GIAY + 0.5) * QUAY.HINH_GIAY), n - 1)
	var w: int = q.w
	var h: int = q.h
	cv.draw_texture_rect_region(tx["q%d" % so], Rect2(vt, Vector2(w, h)), Rect2((f % int(q.cot)) * w, (f / int(q.cot)) * h, w, h), mau)


func _khai(phu: float) -> void:
	var tk := khai_t
	if tk < 1.95:
		cv.draw_rect(Rect2(-20, -20, 1320, 760), Color(DEM, phu))
		var k := _tron(tk / 0.8)
		var p := KHAI.lerp(Vector2(640, 330), k)
		var s := lerpf(0.78, 3.0, k)
		var f := int(clampf(tk / 0.8, 0.0, 1.0) * 5.0) if tk < 0.8 else mini(12, 5 + int((tk - 0.8) / 1.1 * 8.0))
		var q := 0.1 + 0.6 * clampf((tk - 0.8) / 1.1, 0.0, 1.0)
		cv.draw_texture_rect(tx.quang, Rect2(p - Vector2(330, 330), Vector2(660, 660)), false, Color(1.0, 0.88, 0.6, q * k))
		var ru := clampf((tk - 0.9) / 1.0, 0.0, 1.0) * 6.0
		var lech := Vector2((randf() - 0.5) * ru, (randf() - 0.5) * ru)
		cv.draw_texture_rect(tx["an%d" % f], Rect2(p - Vector2(64, 64) * s + lech, Vector2(128, 128) * s), false)
		return
	cv.draw_rect(Rect2(-20, -20, 1320, 760), DEM)
	var v := _ez((tk - 1.95) / 1.0)
	var c := chon_class
	var ct := chon_t if c != 0 else 0.0
	var e := _tron(ct / 0.8)
	var thu_tu := [1, 0] if c < 0 else [0, 1]      # tranh được chọn vẽ sau cùng
	for i in thu_tu:
		var b := -1 if i == 0 else 1
		var L := _lop_cua(b)
		var m := tim_m if b < 0 else van_m
		var h: float = sang[i]
		var la := c == b
		var q := e if la else 0.0
		var al: float = v * ((1.0 - e) if c != 0 and not la else 1.0) * (1.0 - 0.55 * sang[1 - i] * (0.0 if c != 0 else 1.0))
		if al <= 0.01:
			continue
		var cx := lerpf(640.0 + b * 320.0, 640.0, q) + b * (1.0 - v) * 120.0
		var s := 2.0 * (1.0 + 0.06 * h + 0.14 * q)
		var ben := "trai" if b < 0 else "phai"
		var dk: Array = tx["dong_" + ben]
		var tr: Texture2D = dk[int(gio * 9.0) % 8] if dk.size() == 8 else tx["tr_" + ben]
		var tho := 0.0 if dk.size() == 8 else roundf(3.0 * sin(gio * 1.5 + b))
		var w := 128.0 * s
		ga = al
		cv.draw_texture_rect(tr, Rect2(cx - w, 290 - w + tho, w * 2.0, w * 2.0), false, _c(Color.WHITE))
		if not (ma == "kiem" and gt == 0):
			var r := 230.0 * s / 2.0
			cv.draw_texture_rect(tx.quang, Rect2(cx - r, 290 - r, r * 2, r * 2), false, _c(m, 0.1 + 0.07 * sin(gio * 2.1 + b) + 0.12 * h))
			for j in 26:
				var u := fmod(gio * (0.16 + (j % 5) * 0.04) + j * 0.37, 1.0)
				var a := j * 2.4
				var z := 4.0 if j % 3 == 0 else 2.0
				var px := cx + cos(a) * (60 + j * 6) + 10.0 * sin(gio + j)
				var py := 480.0 - u * (230.0 + (j % 7) * 26.0)
				cv.draw_rect(Rect2(floorf(px / 2.0) * 2.0, floorf(py / 2.0) * 2.0, z, z), _c(m if j % 4 else Color.WHITE, sin(u * PI) * (0.35 + 0.4 * h)))
		# mép vuông + viền tròn tối cho tranh hòa vào nền
		var y0 := 290.0 - w
		cv.draw_texture_rect(tx.mo_ngang, Rect2(cx - w - 2, y0 - 6, 72, w * 2.0 + 12), false)
		cv.draw_texture_rect(tx.mo_doc, Rect2(cx - w - 2, y0 - 6, w * 2.0 + 4, 66), false)
		cv.draw_set_transform(Vector2(cx * 2.0, 0), 0.0, Vector2(-1, 1))
		cv.draw_texture_rect(tx.mo_ngang, Rect2(cx - w - 2, y0 - 6, 72, w * 2.0 + 12), false)
		cv.draw_set_transform(Vector2(0, 580.0), 0.0, Vector2(1, -1))
		cv.draw_texture_rect(tx.mo_doc, Rect2(cx - w - 2, y0 - 6, w * 2.0 + 4, 76), false)
		cv.draw_set_transform(Vector2.ZERO)
		cv.draw_texture_rect(tx.vanh, Rect2(cx - w * 1.24, 290 - w * 1.24, w * 2.48, w * 2.48), false, Color(1, 1, 1, al))
		if c == 0 or ct < 0.3:
			ga = al * ((1.0 - ct / 0.3) if c != 0 else 1.0)
			_chu(Vector2(cx, 566), L[0], 36, Color.WHITE if h > 0.5 else m, 1)
			_chu(Vector2(cx, 604), L[1], 12, Color("cfc8dd"), 1)
			cv.draw_texture(tx.gach_ngang, Vector2(cx - 125, 616), _c(Color.WHITE, 0.5 + 0.5 * h))
			_chu(Vector2(cx, 654), "Bấm để chọn", 12, m, 1, h)
		ga = 1.0
	if tk < 2.5:
		var z := 3.0 + (tk - 1.95) * 3.0
		cv.draw_texture_rect(tx["an%d" % mini(16, 13 + int((tk - 1.95) * 7.0))], Rect2(Vector2(640, 330) - Vector2(64, 64) * z, Vector2(128, 128) * z), false, Color(1, 1, 1, 1.0 - (tk - 1.95) / 0.55))
	if c == 0:
		cv.draw_texture_rect(tx.doc, Rect2(639, 60, 2, 600), false, Color(VANG, v * 0.5))
		ga = v
		_hop_ve(hop.cuon, Rect2(640 - 110, 10, 220, 52))
		_chu(Vector2(640, 37), "Khai Danh", 24, NAU, 1, 1.0, false)
		ga = 1.0
	if ct > 0.55:
		var q := clampf((ct - 0.55) / 0.28, 0.0, 1.0)
		var z := lerpf(3.2, 1.0, _ez(q))
		cv.draw_set_transform(Vector2(640, 610), 0.0, Vector2(z, z))
		ga = q
		_chu(Vector2.ZERO, _lop_cua(c)[0], 36, Color.WHITE, 1)
		ga = 1.0
		cv.draw_set_transform(Vector2.ZERO)
	if ct > 2.1:
		cv.draw_rect(Rect2(-20, -20, 1320, 760), Color(Color("07070d"), clampf((ct - 2.1) / 0.45, 0.0, 1.0)))


# ---------------------------------------------------------------- vẽ: hạt sáng (cộng màu, ô 2 điểm ảnh như game)

func _ve_lop_hat() -> void:
	cv = lop_hat
	ga = 1.0
	for h in hat:
		if h.t < 0.0:
			continue
		var a: float = clampf(h.t * 8.0, 0.0, 1.0) if h.hut else clampf(1.6 * (1.0 - h.t / h.d), 0.0, 1.0)
		var z: float = h.c * 2.0
		cv.draw_rect(Rect2(floorf(h.x / 2.0) * 2.0, floorf(h.y / 2.0) * 2.0, z, z), Color(h.m, a))
	for s in song:
		var k: float = s.t / s.d
		var r: float = s.R * _ez(k) / 2.0
		var so := maxi(24, int(r * 6.3))
		var z := 4.0 if k < 0.5 else 2.0
		var mc := Color(s.m, 1.0 - k)
		for i in so:
			var a := i * TAU / so
			cv.draw_rect(Rect2(floorf(s.x / 2.0 + cos(a) * r) * 2.0, floorf(s.y / 2.0 + sin(a) * r) * 2.0, z, z), mc)
	for b in bay:
		if b.t < 0.0:
			continue
		for j in 6:
			var e := _tron(b.t / b.d - j * 0.03)
			var u := 1.0 - e
			var x: float = u * u * b.x0 + 2.0 * u * e * b.cx + e * e * b.x1
			var y: float = u * u * b.y0 + 2.0 * u * e * b.cy + e * e * b.y1
			var z := 4.0 if j < 2 else 2.0
			cv.draw_rect(Rect2(floorf(x / 2.0) * 2.0, floorf(y / 2.0) * 2.0, z, z), Color(Color.WHITE if j == 0 else b.m, 1.0 - j / 6.0))
	if loe > 0.0:
		cv.draw_rect(Rect2(-20, -20, 1320, 760), Color(loe_mau, clampf(loe, 0.0, 1.0) * 0.8))
