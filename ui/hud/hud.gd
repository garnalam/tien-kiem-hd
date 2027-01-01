extends Control
## HUD khi chơi (14/12/2026), theo bản phác gen_ai/dau_vao/ui/hud_1.png, khung do PixelLab vẽ (ui/hud, ui/bo_khung).
## Trên trái: ảnh mặt, tên, cảnh giới, máu, chân khí, kiếm khí.   Trên giữa: máu yêu thú đang đánh.
## Trên phải: bản đồ nhỏ (máy quay nhìn thẳng xuống), tên bản đồ, nhiệm vụ.
## Dưới: tin hệ thống + kinh nghiệm (trái), khay chiêu J K | 1 2 3 4 5 | L N U I (giữa), 4 nút trình đơn (phải).
## Mọi thứ đều động: thanh trượt mượt + vệt trắng tụt chậm, vệt sáng quét, ô hồi chiêu đếm ngược rồi loé,
## máu thấp thì khung mặt đập đỏ, tin mới trượt vào, nhiệm vụ tăng thì nháy vàng, dấu trên bản đồ nhỏ phập phồng.

var nguoi: CharacterBody3D
var tui: Control                    # cửa sổ Nhân vật + Túi đồ (phím B) / Tiềm Năng (phím C)
var hoi: Control                    # hộp thoại NPC (phím E khi đứng gần)
var the_gioi: Control                # bản đồ thế giới (phím M)
var ban_do_map: Control              # bản đồ của map đang đứng (bấm vào bản đồ nhỏ)
var nut_nho: Button                  # vùng bấm trên bản đồ nhỏ
var cay: Control                     # cây kỹ năng (phím T)
var nut_doi: Button                  # vùng bấm ô "Đổi mục tiêu" (phím Tab), cạnh thanh máu yêu thú
var nut_bo: Button                   # vùng bấm ô "Bỏ khoá" (phím Q)
var hien_doi := 0.0                  # 0..1 hai ô ấy hiện khi quanh đây có yêu thú
var quai_cu: Node3D                  # con đang hiện trên thanh máu

const D := "res://ui/hud/"
const K := "res://ui/bo_khung/"
const KN := preload("res://chien_dau/ky_nang.gd")
const TEN_BAN_DO := {
	"bai_san_ho": "Bãi San Hô", "quang_truong": "Quảng Trường", "cho_dong": "Chợ Đông", "pho_tay": "Phố Tây", "hau_uyen": "Hậu Uyển",
	"dich_tram": "Dịch Trạm", "ngu_hanh_dien": "Ngũ Hành Điện", "thien_co_cac": "Thiên Cơ Các", "trung_chau": "Trung Châu",
	"kiem_trung_dinh": "Kiếm Trủng: Đảo Đá Cao Nhất", "dai_tuyen_nguoi": "Đài Tuyển Người", "thung_lung_hoa": "Thung Lũng Hoa", "vach_day_leo": "Vách Dây Leo", "kim_dien": "Kim Điện", "pho_ren_kiem": "Phố Rèn Kiếm", "cho_tuyet": "Chợ Tuyết", "dong_tuyet": "Đồng Tuyết Trắng", "thanh_luy_hac_bien": "Thành Lũy Hắc Biên", "thap_thiet_ve": "Tháp Thiết Vệ", "thap_thiet_ve_2": "Tháp Thiết Vệ, tầng hai", "thap_thiet_ve_3": "Tháp Thiết Vệ, tầng ba", "doanh_trai": "Doanh Trại Thiên Cương Môn", "chien_truong_co": "Chiến Trường Cổ", "rung_truc_xanh": "Rừng Trúc Xanh", "thien_nien_lam": "Thiên Niên Lâm", "kiem_trung_chan_nui": "Kiếm Trủng: Chân Núi", "lang_tho_mo": "Làng Thợ Mỏ Bạc", "vo_duong": "Võ Đường Kiếm Tông",
	"cong_chinh": "Cổng Chính", "dai_tuyen_moc": "Đài Tuyển Người", "hoa_vien_cung": "Hoa Viên Cung", "cho_thao_duoc": "Chợ Thảo Dược", "thu_oc": "Thụ Ốc", "rung_tro": "Rừng Tro",
	"ben_cang": "Bến Cảng", "dai_tuyen_thuy": "Đài Tuyển Người", "pho_kenh": "Phố Kênh", "cho_noi": "Chợ Nổi", "lien_hoa_trach": "Liên Hoa Trạch", "lien_hoa_tran": "Liên Hoa trấn", "rung_ngap_man": "Rừng Ngập Mặn", "bien_lua": "Biển Lửa", "luc_chau": "Ốc đảo Lục Châu", "oc_dao_tran": "Ốc Đảo trấn", "con_cat_hat": "Cồn Cát Hát", "phe_tich_co_quoc": "Phế Tích Cổ Quốc", "bang_ho": "Băng Hồ", "tuyet_linh": "Tuyết Lĩnh", "van_thuy_cung": "Vân Thủy Cung", "van_dao": "Vân Đảo",
	"dau_truong": "Đấu Trường", "pho_da_do": "Phố Đá Đỏ", "cho_sa_mac": "Chợ Sa Mạc", "hoang_sa": "Hoàng Sa", "hoa_vuong_cung": "Hỏa Vương Cung", "phuong_hoang_son": "Phượng Hoàng Sơn", "xich_viem_giao": "Xích Viêm Giáo",
	"dai_tuyen_tho": "Đài Tuyển Người",
	"thach_son_phai": "Thạch Sơn Phái",
	"cao_nguyen_gio": "Cao Nguyên Gió", "dong_co": "Đồng Cỏ Chăn Thả", "doi_bac_thang": "Đồi Bậc Thang", "rung_thong_nui": "Rừng Thông Núi",
	"pho_bac_thang": "Phố Bậc Thang", "cho_gom": "Chợ Gốm", "hoang_tho_cung": "Hoàng Thổ Cung", "cong_do": "Cổng Đổ", "pho_ma": "Phố Ma", "te_dan": "Tế Đàn", "tien_dien": "Tiền Điện", "huyet_hoa": "Đồng Huyết Hoa", "trai_luu_day": "Trại Lưu Đày", "dam_doc": "Đầm Độc",
}
## Thư mục bản đồ (canh/<tên>/...) -> số vùng trên bản đồ thế giới (ui/ban_do/ban_do.gd).
const VUNG_THU_MUC := {"trung_chau": 1, "thuy": 2, "moc": 3, "hoa": 4, "kim": 5, "tho": 6, "hac_vuc": 7}
const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const DX := preload("res://ui/hoi_thoai/di_xe.gd")
const KINH_THANH := ["quang_truong", "cho_dong", "pho_tay", "hau_uyen", "dich_tram", "ngu_hanh_dien", "thien_co_cac"]
const TEN_QUAI := {"nv_cong_tu": "Công Tử Họ Kim", "nv_thien_cuong": "Lính Thiên Cương Môn", "nv_van_kiem": "Đệ Tử Vạn Kiếm Tông", "nv_ma_cung": "Lính Hắc Vực", "nv_dong_vu": "Đồng Vũ", "nv_thanh_loan": "Cố Thanh Loan", "ma": "Ma Ảnh", "khi": "Hầu Yêu", "hau_dau_dan": "Hầu Yêu Đầu Đàn", "ran_truc": "Rắn Trúc", "coc": "Thiềm Yêu", "soi": "Sói Tuyết", "soi_co": "Sói Hoang", "bo_hoang": "Bò Hoang", "gau_tuyet": "Gấu Tuyết", "trum_gau": "Gấu Tuyết Bị Quỷ Nhập", "tinh_linh_bang": "Tinh Linh Băng", "chim_ung": "Chim Ưng", "quy": "Quỷ Nhỏ", "xuong_quy": "Xương Quỷ", "bong_kiem": "Bóng Kiếm Hóa Điên", "yeu_moc": "Yêu Mộc", "yeu_moc_nho": "Yêu Mộc Con", "moc_tich": "Mộc Tích", "yeu_moc_rung": "Yêu Mộc Rừng", "huou_trang": "Hươu Trắng", "nhong_den": "Kỳ Nhông Đen", "cua_da": "Cua Đá", "cua_dong": "Cua Đồng", "ech_dong": "Ếch Đồng", "yeu_ngu": "Yêu Ngư", "ca_sau": "Cá Sấu", "ca_sau_nuoc": "Cá Sấu", "cua_bun": "Cua Bùn", "lau_dao": "Kẻ Buôn Lậu", "lau_no": "Tay Nỏ Buôn Lậu", "ran_nuoc": "Rắn Nước", "thiem_yeu": "Thiềm Yêu", "thiem_vuong": "Thiềm Vương", "bo_cap": "Bọ Cạp Cát", "cuop": "Cướp Sa Mạc", "than_lan_lua": "Thằn Lằn Lửa", "bo_cap_do": "Bọ Cạp Đỏ", "bo_lua": "Bọ Lửa", "linh_cau": "Linh Cẩu", "ran_ho": "Rắn Hổ Cát", "cuop_nuoc": "Cướp Nước", "cuop_cung": "Tay Cung Cướp Nước", "thay_gay": "Thầy Kiếm Gãy", "thay_manh": "Thầy Kiếm Mảnh", "thay_song": "Thầy Song Kiếm", "thay_lua": "Thầy Kiếm Lụa", "trum_bong": "Cái Bóng Trên Đảo Cao Nhất", "hon_linh_co": "Hồn Lính Cổ", "sau_cat": "Sâu Cát", "dai_bang": "Đại Bàng", "dau_linh_cuop": "Đầu Lĩnh Cướp", "bu_nhin": "Bù Nhìn Quỷ Nhập", "lon_rung": "Lợn Rừng", "chuot_dong": "Chuột Đồng", "ho_nui": "Hổ Núi", "tinh_re": "Tinh Rễ Thông", "yeu_thu": "Yêu Thú Leo Tường", "linh_hac": "Lính Hắc Vực", "hinh_nhan": "Hình Nhân Rơm", "giap_trong": "Giáp Trống", "thiet_ve": "Thiết Vệ Giáp"}
const QUAI_CAN := 10

const VANG := Color(1.0, 0.86, 0.5)
const KEM := Color(0.98, 0.93, 0.82)
const VIEN := Color(0.12, 0.04, 0.03)

var tx := {}
var hop := {}
var gio := 0.0
var mau_tre := 100.0
var mau_hien := 100.0
var luc_hien := 100.0      # chân khí
var quai_tre := 1.0
var quai_hien := 1.0
var kn_hien := 0.0         # phần đầy thanh kinh nghiệm đang vẽ
var cap_hien := 0
var cham_do: Control       # chấm đỏ số điểm tiềm năng chưa cộng, trên nút Nhân vật
var hien_quai := 0.0       # 0..1 thanh máu yêu thú hiện/ẩn
var ten_quai := ""
var loe := {}              # phím -> giây loé khi hồi xong
var hoi_cu := {}
var nhay_nv := [0.0, 0.0, 0.0]  # nhiệm vụ vừa tăng (dòng thứ ba: Hội Nhóc)
var dong_be: Array = []    # dòng Hội Nhóc trên bảng nhiệm vụ, rỗng = chưa mở tuyến
var ban_do: TextureRect
var cam_nho: Camera3D
var mat: TextureRect
var tren: Control
var ten_canh := ""
var vung := 1                      # vùng đang đứng, cho bản đồ thế giới
const LOP_MUI_TEN := 1 << 19        # lớp hiển thị của mũi tên ở cổng (canh/cong_canh.gd): các bản đồ không chụp lớp này
const HINH_MUI: Array[Vector2] = [Vector2(0, -7), Vector2(7, 1), Vector2(3, 1), Vector2(3, 6), Vector2(-3, 6), Vector2(-3, 1), Vector2(-7, 1)]
const MAU_MO := Color(1.0, 0.78, 0.25)
const MAU_KHOA := Color(0.72, 0.70, 0.76)
const R_DAU := 53.0                 # dấu cổng trên bản đồ nhỏ không ra quá vành này (điểm ảnh)
const PHONG := 1.2                  # vành bản đồ nhỏ phóng to bấy nhiêu lần so với ảnh gốc; biển tên giữ cỡ gốc cho chữ nét
const CO_BD := Vector2(162, 176)    # cả cụm biển tên + vành
const TAM_BD := Vector2(81, 100)    # tâm bản đồ tròn trong cụm
const RONG_NV := 245.0
var nv_hien := 1.0                  # 0..1 bảng nhiệm vụ đang trượt ra
var nut_nv: Button                  # tay nắm kéo ra, thu vào
var vanh: TextureRect
var goc_mui := 0.0                 # hướng mũi tên trên bản đồ nhỏ: 0 = lên (bắc), quay theo chiều kim đồng hồ
var dich_mui := 0.0


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST
	for n in ["o_mat", "bien_ten", "thanh_quai", "ban_do_nho", "bang_nhiem_vu", "bang_tin", "khay_chieu",
			"bt_j_chem", "bt_k_kiem", "bt_l_luot", "bt_n_ngua", "bt_thuoc_do", "bt_thuoc_xanh"]:
		tx[n] = load(D + n + ".png")
	for n in ["thanh_mau", "thanh_noi_luc", "thanh_kinh_nghiem", "o_chieu"]:
		tx[n] = load(K + n + ".png")
	hop.khay = _hop(tx.khay_chieu, 24, 24, 16, 16)
	hop.quai = _hop(tx.thanh_quai, 46, 20, 0, 0)
	hop.nv = _hop(tx.bang_nhiem_vu, 22, 22, 20, 20, false)
	hop.tin = _hop(tx.bang_tin, 10, 10, 10, 10, false)
	hop.kn = _hop(tx.thanh_kinh_nghiem, 14, 14, 0, 0)
	ten_canh = get_tree().current_scene.scene_file_path.get_file().get_basename() if get_tree().current_scene else ""
	vung = _vung_cua(get_tree().current_scene.scene_file_path) if get_tree().current_scene else 1
	dich_mui = _goc_huong(nguoi.nhin())
	goc_mui = dich_mui
	_tao_ban_do_nho()
	mat = TextureRect.new()
	mat.texture = load("res://chien_dau/mat.png")
	mat.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	mat.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	mat.position = Vector2(10 + 13, 8 + 16)
	mat.size = Vector2(74, 75)
	mat.material = _vong()
	mat.mouse_filter = MOUSE_FILTER_IGNORE
	add_child(mat)
	tren = Control.new()
	tren.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	tren.mouse_filter = MOUSE_FILTER_IGNORE
	tren.draw.connect(_ve_tren)
	add_child(tren)
	_tao_nut()
	# Nhiệm vụ + tin vào bản đồ
	var moi: bool = not ChuyenCanh.da_den.has(ten_canh)
	ChuyenCanh.da_den[ten_canh] = true
	if moi and ten_canh in KINH_THANH and ChuyenCanh.da_den.size() > 1 and not NV.co_tuyen(nguoi.bo_hinh):
		nhay_nv[0] = 1.2
	_tin("[Hệ thống] Đã vào %s." % ten_ban_do(), Color(1.0, 0.85, 0.45))
	mau_tre = nguoi.mau
	mau_hien = nguoi.mau
	hoi = preload("res://ui/hoi_thoai/hoi_thoai.gd").new()
	hoi.nguoi = nguoi
	hoi.hud = self
	get_parent().add_child.call_deferred(hoi)        # nằm cạnh HUD (HUD mờ đi khi nói chuyện)
	var be := preload("res://ui/than_mat/viec_be.gd").new()      # việc hằng ngày và giúp đỡ của các bé con
	be.nguoi = nguoi
	be.hud = self
	nguoi.get_parent().add_child.call_deferred(be)
	var viec_nv := preload("res://ui/nhiem_vu/viec_nv.gd").new()      # nhiệm vụ chính của nhân vật
	viec_nv.nguoi = nguoi
	viec_nv.hud = self
	nguoi.get_parent().add_child.call_deferred(viec_nv)
	var guc := preload("res://ui/than_mat/bang_hoi_sinh.gd").new()
	guc.nguoi = nguoi
	guc.hoi = hoi
	get_parent().add_child.call_deferred(guc)        # sau hộp thoại: nhận phím trước
	the_gioi = preload("res://ui/ban_do/ban_do.gd").new()
	the_gioi.hud = self
	tui = preload("res://ui/tui_do/tui_do.gd").new()
	tui.nguoi = nguoi
	add_child(tui)
	add_child(the_gioi)                  # sau túi đồ: nằm trên cùng, nhận phím trước
	cay = preload("res://ui/cay_ky_nang/cay_ky_nang.gd").new()
	cay.nguoi = nguoi
	cay.hud = self
	add_child(cay)
	ban_do_map = preload("res://ui/ban_do/ban_do_map.gd").new()
	ban_do_map.hud = self
	ban_do_map.nguoi = nguoi
	add_child(ban_do_map)                # trên cùng, nhận phím và chuột trước


## Tên bản đồ đang đứng. Bản đồ mới phải thêm vào TEN_BAN_DO (tools/_thu_ban_do_nho.gd báo bản đồ nào còn thiếu).
func ten_ban_do() -> String:
	return TEN_BAN_DO.get(ten_canh, ten_canh.capitalize())


static func _vung_cua(duong: String) -> int:
	for k: String in VUNG_THU_MUC:
		if duong.begins_with("res://canh/" + k + "/"):
			return VUNG_THU_MUC[k]
	return 1


## Góc của một hướng trên mặt đất, nhìn từ trên xuống (bắc = -z ở phía trên).
static func _goc_huong(v: Vector3) -> float:
	return atan2(v.x, -v.z)


## Mũi tên bản đồ nhỏ: đang đi thì theo hướng đi (đủ tám hướng); đứng yên thì giữ hướng vừa đi,
## chỉ quay lại khi nhân vật tự xoay người sang phía khác (ra đòn, nói chuyện).
func _quay_mui(delta: float) -> void:
	var v: Vector3 = nguoi.van
	if Vector2(v.x, v.z).length() > 0.7:
		dich_mui = _goc_huong(v)
	else:
		var n := _goc_huong(nguoi.nhin())
		if absf(angle_difference(dich_mui, n)) > deg_to_rad(60.0):
			dich_mui = n
	goc_mui = wrapf(lerp_angle(goc_mui, dich_mui, 1.0 - exp(-16.0 * delta)), -PI, PI)


func _hop(t: Texture2D, l: int, r: int, tr: int, d: int, giua := true) -> StyleBoxTexture:
	var s := StyleBoxTexture.new()
	s.texture = t
	s.texture_margin_left = l
	s.texture_margin_right = r
	s.texture_margin_top = tr
	s.texture_margin_bottom = d
	s.draw_center = giua
	return s


func _vong() -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = load(D + "tron.gdshader")
	return m


func _tao_ban_do_nho() -> void:
	var sv := SubViewport.new()
	sv.size = Vector2i(134, 134)
	sv.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	sv.positional_shadow_atlas_size = 0
	add_child(sv)
	cam_nho = Camera3D.new()
	cam_nho.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam_nho.size = 42.0
	cam_nho.far = 200.0
	cam_nho.cull_mask &= ~LOP_MUI_TEN
	cam_nho.rotation_degrees = Vector3(-90, 0, 0)
	cam_nho.attributes = CameraAttributesPractical.new()   # không làm mờ xa như máy quay chính
	var we := get_tree().current_scene.find_children("*", "WorldEnvironment", true, false) if get_tree().current_scene else []
	if not we.is_empty() and we[0].environment:
		var e: Environment = we[0].environment.duplicate()
		e.fog_enabled = false
		e.volumetric_fog_enabled = false
		e.ssao_enabled = false
		e.glow_enabled = false
		cam_nho.environment = e
	sv.add_child(cam_nho)
	cam_nho.current = true
	ban_do = TextureRect.new()
	ban_do.texture = sv.get_texture()
	ban_do.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	ban_do.size = Vector2(133, 133)
	ban_do.material = _vong()
	ban_do.mouse_filter = MOUSE_FILTER_IGNORE
	ban_do.texture_filter = TEXTURE_FILTER_LINEAR
	add_child(ban_do)
	# vành: phóng 4 lần không làm mờ rồi thu lại, để điểm ảnh đều nhau ở cỡ lẻ
	var a: Image = tx.ban_do_nho.get_image()
	a.decompress()
	a = a.get_region(Rect2i(0, 29, 135, 122))
	a.resize(135 * 4, 122 * 4, Image.INTERPOLATE_NEAREST)
	a.generate_mipmaps()
	vanh = TextureRect.new()
	vanh.texture = ImageTexture.create_from_image(a)
	vanh.texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	vanh.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	vanh.size = Vector2(135, 122) * PHONG
	vanh.mouse_filter = MOUSE_FILTER_IGNORE
	add_child(vanh)
	nut_nho = Button.new()
	nut_nho.flat = true
	nut_nho.focus_mode = Control.FOCUS_NONE
	nut_nho.size = CO_BD
	nut_nho.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	nut_nho.tooltip_text = "Bấm để xem bản đồ"
	for k in ["normal", "hover", "pressed", "focus", "disabled"]:
		nut_nho.add_theme_stylebox_override(k, StyleBoxEmpty.new())
	nut_nho.pressed.connect(func(): ban_do_map.mo_ra())
	add_child(nut_nho)
	nut_nv = Button.new()
	nut_nv.flat = true
	nut_nv.focus_mode = Control.FOCUS_NONE
	nut_nv.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	for k in ["normal", "hover", "pressed", "focus", "disabled"]:
		nut_nv.add_theme_stylebox_override(k, StyleBoxEmpty.new())
	nut_nv.pressed.connect(func(): ChuyenCanh.nv_mo = not ChuyenCanh.nv_mo)
	add_child(nut_nv)
	nv_hien = 1.0 if ChuyenCanh.nv_mo else 0.0
	_dat_goc_phai()


func _o_ban_do() -> Vector2:
	return Vector2(size.x - CO_BD.x - 10, 6)


## Bảng nhiệm vụ: kéo ra thì nằm sát mép phải, thu vào thì trượt hẳn ra ngoài, chỉ còn tay nắm.
func _o_nv() -> Rect2:
	return Rect2(size.x - (RONG_NV + 8.0) * ease(nv_hien, -2.0), 220, RONG_NV, 112 if dong_be.is_empty() else 156)


## Tay nắm ở mép trái bảng; thu vào thì dài ra cho đủ chữ "Nhiệm vụ".
func _o_nam() -> Rect2:
	var w := lerpf(104.0, 24.0, ease(nv_hien, -2.0))
	return Rect2(_o_nv().position.x - w + 3.0 * nv_hien - 6.0 * (1.0 - nv_hien), 220 + 6.0 * nv_hien, w, 30)


func _dat_goc_phai() -> void:
	var o := _o_ban_do()
	ban_do.position = o + TAM_BD - ban_do.size * 0.5
	vanh.position = o + Vector2(0, 29.5)
	nut_nho.position = o
	var n := _o_nam()
	nut_nv.position = n.position
	nut_nv.size = n.size


func _tao_nut() -> void:
	# nut_ky_nang.png: PixelLab vẽ từ nut_nguoi (tools/ve_nut_ky_nang.py). 5 nút xếp sát (bước 43) để không chạm khay chiêu.
	var ten := [["nut_tui", "Túi đồ (B)"], ["nut_nguoi", "Nhân vật (C)"], ["nut_ky_nang", "Kỹ năng (T)"], ["nut_ban_do", "Bản đồ thế giới (M)"], ["nut_cai_dat", "Cài đặt"]]
	for i in ten.size():
		var b := TextureButton.new()
		b.texture_normal = load(D + ten[i][0] + ".png")
		b.focus_mode = Control.FOCUS_NONE
		b.anchor_left = 1.0
		b.anchor_right = 1.0
		b.anchor_top = 1.0
		b.anchor_bottom = 1.0
		b.offset_left = -6 - 41 - (ten.size() - 1 - i) * 43
		b.offset_top = -52
		b.offset_right = b.offset_left + 41
		b.offset_bottom = b.offset_top + 41
		b.pivot_offset = Vector2(20.5, 20.5)
		b.tooltip_text = ten[i][1]
		b.mouse_entered.connect(func(): create_tween().tween_property(b, "scale", Vector2.ONE * 1.18, 0.12).set_trans(Tween.TRANS_BACK))
		b.mouse_exited.connect(func(): create_tween().tween_property(b, "scale", Vector2.ONE, 0.12))
		if i < 2:
			b.pressed.connect(func(): tui.mo_ra(i))      # túi đồ / nhân vật: cùng một cửa sổ, khác trang bên phải
		elif i == 2:
			b.pressed.connect(func(): cay.mo_ra())
		elif i == 3:
			b.pressed.connect(func(): the_gioi.mo_ra())
		else:
			b.pressed.connect(func(): ChuyenCanh.bao(ten[i][1] + ": đang làm"))
		add_child(b)
		if i == 1:
			cham_do = Control.new()
			cham_do.position = Vector2(33, 8)
			cham_do.mouse_filter = MOUSE_FILTER_IGNORE
			cham_do.draw.connect(_ve_cham_do)
			b.add_child(cham_do)
	nut_doi = _vung_bam("Đổi mục tiêu (Tab)", func(): nguoi.doi_muc_tieu())
	nut_bo = _vung_bam("Bỏ khoá mục tiêu (Q)", func(): nguoi.bo_khoa())


## Vùng bấm trong suốt đặt lên một ô do _draw vẽ.
func _vung_bam(chu: String, lam: Callable) -> Button:
	var b := Button.new()
	b.flat = true
	b.focus_mode = Control.FOCUS_NONE
	b.size = Vector2(53, 53)
	b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	b.tooltip_text = chu
	for k in ["normal", "hover", "pressed", "focus", "disabled"]:
		b.add_theme_stylebox_override(k, StyleBoxEmpty.new())
	b.pressed.connect(lam)
	b.visible = false
	add_child(b)
	return b


func _tin(chu: String, mau := KEM) -> void:
	ChuyenCanh.tin.append({chu = chu, mau = mau, t = Time.get_ticks_msec() / 1000.0})
	if ChuyenCanh.tin.size() > 20:
		ChuyenCanh.tin.pop_front()


## chien_dau.gd gọi khi một yêu thú gục.
func ha_quai(q: Node3D) -> void:
	ChuyenCanh.so_quai += 1
	if ChuyenCanh.so_quai <= QUAI_CAN:
		nhay_nv[1] = 1.2
	_tin("[Hệ thống] Hạ %s." % TEN_QUAI.get(q.loai, "yêu thú") + (" +%d kinh nghiệm" % TV.kn_quai(q.so) if TV.cap < TV.CAP_TOI else ""), Color(0.75, 0.9, 1.0))
	NV.ha(q.loai, get_tree().current_scene.scene_file_path if get_tree().current_scene else "")
	if ChuyenCanh.so_quai == QUAI_CAN:
		_tin("[Nhiệm vụ] Hoàn thành: Trừ yêu thú!", VANG)


## nhan_vat.gd gọi khi vừa lên cấp.
func len_cap() -> void:
	_tin("[Hệ thống] Lên cấp %d! Còn %d điểm, bấm C để cộng." % [TV.cap, TV.con_lai()], VANG)


func _ve_cham_do() -> void:
	var n := TV.con_lai()
	if n <= 0:
		return
	var r := 9.0 + sin(gio * 4.0)
	cham_do.draw_circle(Vector2.ZERO, r + 2.0, VIEN)
	cham_do.draw_circle(Vector2.ZERO, r, Color(0.85, 0.15, 0.1))
	cham_do.draw_string(get_theme_default_font(), Vector2(-14, 5), str(n), HORIZONTAL_ALIGNMENT_CENTER, 28, 12, Color.WHITE)


func _process(delta: float) -> void:
	gio += delta
	cham_do.queue_redraw()
	kn_hien = TV.phan() if TV.cap != cap_hien else move_toward(kn_hien, TV.phan(), 0.6 * delta)
	cap_hien = TV.cap
	mau_hien = move_toward(mau_hien, nguoi.mau, maxf(absf(nguoi.mau - mau_hien) * 10.0, 300.0) * delta)
	mau_tre = maxf(move_toward(mau_tre, nguoi.mau, 400.0 * delta), nguoi.mau)
	luc_hien = lerpf(luc_hien, nguoi.noi_luc, 1.0 - exp(-12.0 * delta))
	nhay_nv[0] = maxf(nhay_nv[0] - delta, 0.0)
	nhay_nv[1] = maxf(nhay_nv[1] - delta, 0.0)
	nhay_nv[2] = maxf(nhay_nv[2] - delta, 0.0)
	dong_be = HN.dong_hud(HN.canh_nay(self))
	# yêu thú đang đánh
	var tran = nguoi.get("tran")
	var q: Node3D = tran.quai_dang_danh if tran and is_instance_valid(tran.quai_dang_danh) else null
	var dang_khoa: bool = is_instance_valid(nguoi.khoa)
	if dang_khoa:
		q = nguoi.khoa                # đang khoá con nào thì hiện máu con đó
	var co_quai: bool = q != null and (dang_khoa or tran.gio_danh > 0.0)
	hien_doi = move_toward(hien_doi, 1.0 if dang_khoa or not nguoi.quai_gan().is_empty() else 0.0, 5.0 * delta)
	nut_doi.visible = hien_doi > 0.5
	nut_doi.position = _o_doi()
	nut_bo.visible = dang_khoa
	nut_bo.position = _o_doi() + Vector2(58, 0)
	if co_quai:
		ten_quai = q.so.get("ten", TEN_QUAI.get(q.loai, "Yêu thú"))
		var ti: float = clampf(q.mau / q.so.mau, 0.0, 1.0)
		if hien_quai < 0.05 or not is_instance_valid(quai_cu) or quai_cu != q:
			quai_cu = q
			quai_hien = ti
			quai_tre = ti
		quai_hien = move_toward(quai_hien, ti, 3.0 * delta)
		quai_tre = maxf(move_toward(quai_tre, ti, 0.5 * delta), quai_hien)
	hien_quai = move_toward(hien_quai, 1.0 if co_quai else 0.0, 4.0 * delta)
	# ô hồi xong thì loé
	for k in ["K", "L", "1", "2", "3", "4", "5"]:
		var h := _hoi(k)
		if hoi_cu.get(k, 0.0) > 0.0 and h <= 0.0:
			loe[k] = 0.35
		hoi_cu[k] = h
	for k in loe.keys():
		loe[k] = maxf(loe[k] - delta, 0.0)
	# máy quay bản đồ nhỏ đi theo người; khung bản đồ bám góc phải kể cả khi cửa sổ đổi cỡ
	nv_hien = move_toward(nv_hien, 1.0 if ChuyenCanh.nv_mo else 0.0, 4.5 * delta)
	_dat_goc_phai()
	ban_do.modulate = Color(1.18, 1.16, 1.1) if nut_nho.is_hovered() else Color.WHITE
	cam_nho.global_position = nguoi.global_position + Vector3(0, 60, 0)
	_quay_mui(delta)
	queue_redraw()
	tren.queue_redraw()


func _hoi(k: String) -> float:
	match k:
		"K":
			return nguoi.hoi_chieu / nguoi.cho_chieu
		"L":
			return nguoi.hoi_luot / nguoi.cho_luot
		"1", "2", "3", "4", "5":
			var c := _chieu(k)
			if is_instance_valid(nguoi.cho_lai.get(int(k) - 1)):      # đang bấm lần nữa được: ô sáng lên
				return 0.0
			return nguoi.hoi_kn[nguoi.bo_hinh][int(k) - 1] / c.hoi if not c.is_empty() else 0.0
	return 0.0


## Chiêu ở ô 1-5 của nhân vật đang chơi (chien_dau/ky_nang.gd); rỗng = nhân vật chưa có bộ chiêu.
func _chieu(phim: String) -> Dictionary:
	var ds: Array = KN.chieu(nguoi.bo_hinh)
	return ds[int(phim) - 1] if phim in ["1", "2", "3", "4", "5"] and not ds.is_empty() else {}


func _anh_chieu(phim: String) -> Texture2D:
	var c := _chieu(phim)
	if c.is_empty():
		return null
	if not tx.has(c.anh):
		tx[c.anh] = load(D + c.anh + ".png")
	return tx[c.anh]


# ---------------------------------------------------------------- vẽ

func _draw() -> void:
	_ve_tren_trai()
	_ve_quai()
	_ve_doi()
	_ve_tren_phai()
	_ve_duoi_trai()
	_ve_khay()
	if nguoi.mau <= 0.0 and not (is_instance_valid(nguoi.bang_hoi_sinh) and nguoi.bang_hoi_sinh.hien > 0.0):      # bảng chọn hồi sinh hiện thì thôi
		_chu(Vector2(0, size.y * 0.42), "BẠI TRẬN", 56, Color(0.95, 0.25, 0.25), size.x)


func _ve_tren_trai() -> void:
	draw_texture(tx.bien_ten, Vector2(100, 12))
	draw_texture(tx.o_mat, Vector2(10, 8))
	_chu(Vector2(100 + 14, 35), "Thiếu Hiệp", 17, KEM, 150)
	_chu(Vector2(124, 56), TV.canh_gioi(), 14, VANG, 200, HORIZONTAL_ALIGNMENT_LEFT)
	# máu: vệt trắng tụt chậm theo sau, máu thấp thì đỏ đập
	var tm: float = nguoi.mau_toi_da
	_thanh(tx.thanh_mau, Vector2(110, 64), Rect2(17, 4, 238, 10), mau_hien / tm, mau_tre / tm, 0.0)
	if nguoi.khien > 0.0:      # lớp khiên: vạch vàng đè lên thanh máu, dài theo phần máu nó đỡ được
		draw_rect(Rect2(127, 67, 238.0 * clampf(nguoi.khien / tm, 0.0, 1.0), 4), Color(1.0, 0.85, 0.4, 0.95))
	_chu(Vector2(110, 79), "%d / %d" % [ceili(nguoi.mau), tm], 13, Color.WHITE, 272)
	_thanh(tx.thanh_noi_luc, Vector2(110, 84), Rect2(17, 5, 238, 9), luc_hien / nguoi.noi_luc_toi_da, luc_hien / nguoi.noi_luc_toi_da, 1.7)
	_chu(Vector2(110, 99), "%d / %d" % [floori(nguoi.noi_luc), nguoi.noi_luc_toi_da], 13, Color.WHITE, 272)
	if nguoi.mau < nguoi.mau_toi_da * 0.3 and nguoi.mau > 0.0:
		var a := 0.35 + 0.3 * sin(gio * 8.0)
		draw_circle(Vector2(59.5, 61), 41, Color(1, 0.1, 0.1, a * 0.5), false, 4.0)


## Thanh có sẵn màu đầy trong ảnh: phủ phần trống, phần vừa mất hiện vệt trắng, vệt sáng quét qua.
func _thanh(t: Texture2D, p: Vector2, ruot: Rect2, ti: float, tre: float, lech: float) -> void:
	draw_texture(t, p)
	var r := Rect2(p + ruot.position, ruot.size)
	var x := r.size.x * clampf(ti, 0.0, 1.0)
	var xt := r.size.x * clampf(tre, 0.0, 1.0)
	draw_rect(Rect2(r.position.x + x, r.position.y, r.size.x - x, r.size.y), Color(0.12, 0.06, 0.05, 0.95))
	if xt > x:
		draw_rect(Rect2(r.position.x + x, r.position.y, xt - x, r.size.y), Color(1, 0.95, 0.85, 0.85))
	var s := fmod(gio * 0.35 + lech, 1.6) - 0.3
	if s > 0.0 and s < 1.0 and s * r.size.x < x:
		draw_rect(Rect2(r.position.x + s * r.size.x, r.position.y, 6, r.size.y), Color(1, 1, 1, 0.3))


## Ô "Đổi mục tiêu", bên phải thanh máu yêu thú.
func _o_doi() -> Vector2:
	return Vector2(size.x * 0.5 + 216.0, 22.0)


func _ve_doi() -> void:
	if hien_doi <= 0.0:
		return
	var khoa: bool = is_instance_valid(nguoi.khoa)
	_o_ngam(_o_doi(), "Tab", nut_doi.is_hovered(), khoa)
	if khoa:
		_o_ngam(_o_doi() + Vector2(58, 0), "Q", nut_bo.is_hovered(), false)


## Một ô có hình tâm ngắm (Tab) hoặc dấu gạch chéo (Q).
func _o_ngam(p: Vector2, phim: String, re: bool, khoa: bool) -> void:
	var mau := Color(1.0, 0.42, 0.3, hien_doi) if khoa else Color(VANG, hien_doi)
	draw_texture(tx.o_chieu, p, Color(1, 1, 1, hien_doi))
	draw_rect(Rect2(p + Vector2(6.5, 6.5), Vector2(40, 40)), Color(0.3, 0.18, 0.1, 0.7 * hien_doi) if re else Color(0.05, 0.03, 0.03, 0.6 * hien_doi))
	var g := p + Vector2(27, 29)
	if phim == "Q":
		for h: Vector2 in [Vector2(1, 1), Vector2(1, -1)]:
			draw_line(g - h * 8.0, g + h * 8.0, mau, 3.0)
	else:
		draw_arc(g, 10.0, 0.0, TAU, 32, mau, 2.0)
		draw_rect(Rect2(g - Vector2(1.5, 1.5), Vector2(3, 3)), mau)
		for h: Vector2 in [Vector2.UP, Vector2.DOWN, Vector2.LEFT, Vector2.RIGHT]:
			draw_line(g + h * 7.0, g + h * 14.0, mau, 2.0)
	var w := 26.0 if phim == "Tab" else 15.0
	draw_rect(Rect2(p + Vector2(2, 2), Vector2(w, 16)), Color(0.08, 0.04, 0.03, 0.9 * hien_doi))
	_chu(p + Vector2(2, 15), phim, 13, Color(VANG, hien_doi), w)


func _ve_quai() -> void:
	if hien_quai <= 0.0:
		return
	var a := hien_quai
	var w := 420.0
	var p := Vector2((size.x - w) * 0.5, 22 - (1.0 - a) * 12.0)
	draw_style_box(hop.quai, Rect2(p, Vector2(w, 53)))
	var r := Rect2(p.x + 45, p.y + 23, w - 224 + 205 - 45 + 1, 9)
	var x := r.size.x * quai_hien
	var xt := r.size.x * quai_tre
	draw_rect(Rect2(r.position.x + x, r.position.y, r.size.x - x, r.size.y), Color(0.12, 0.06, 0.05, 0.95 * a))
	if xt > x:
		draw_rect(Rect2(r.position.x + x, r.position.y, xt - x, r.size.y), Color(1, 0.9, 0.6, 0.85 * a))
	_chu(Vector2(p.x, p.y + 4), ten_quai, 17, Color(KEM, a), w)


func _ve_tren_phai() -> void:
	var o := _o_ban_do()
	var bx := roundf(o.x + (CO_BD.x - 135) * 0.5)
	draw_texture_rect_region(tx.ban_do_nho, Rect2(bx, o.y, 135, 29), Rect2(0, 0, 135, 29))
	_chu(Vector2(bx + 5, o.y + 19), ten_ban_do(), 14, KEM, 125)
	_ve_tay_nam()
	# nhiệm vụ
	if nv_hien <= 0.0:
		return
	var r := _o_nv()
	draw_rect(r.grow(-6), Color(0.1, 0.05, 0.04, 0.7))
	draw_style_box(hop.nv, r)
	var den := 0
	for k in KINH_THANH:
		if ChuyenCanh.da_den.has(k):
			den += 1
	var chinh := NV.dong_hud()           # nhân vật chưa có tuyến riêng thì giữ việc khám phá
	if chinh.is_empty():
		chinh = ["Chính: Khám phá Kinh Thành", "Đã đến %d/%d khu" % [den, KINH_THANH.size()], den >= KINH_THANH.size()]
		var xe := DX.huong_dan(get_tree().current_scene.scene_file_path, "trung_chau") if get_tree().current_scene else ""
		if xe != "" and not chinh[2]:
			chinh[1] = xe
	var nv := [chinh,
			["Phụ: Trừ yêu thú", "Hạ yêu thú (%d/%d)" % [mini(ChuyenCanh.so_quai, QUAI_CAN), QUAI_CAN], ChuyenCanh.so_quai >= QUAI_CAN]]
	if not dong_be.is_empty():
		nv.append(dong_be)
	for i in nv.size():
		var y := r.position.y + 30 + i * 44
		var bob := sin(gio * 3.0 + i) * 1.5
		var mau_dau := Color(1.0, 0.8, 0.25) if i == 0 else Color(0.5, 0.8, 1.0) if i == 1 else Color(1.0, 0.65, 0.75)
		draw_circle(Vector2(r.position.x + 22, y - 6 + bob), 8, mau_dau)
		_chu(Vector2(r.position.x + 14, y - 1 + bob), "!", 14, VIEN, 16)
		var n: float = nhay_nv[i]
		var c_ten: Color = Color(0.6, 1.0, 0.6) if nv[i][2] else mau_dau.lerp(Color.WHITE, n)
		_chu(Vector2(r.position.x + 36, y), nv[i][0], 14, c_ten, 200, HORIZONTAL_ALIGNMENT_LEFT)
		_chu(Vector2(r.position.x + 36, y + 18), nv[i][1], 13, KEM.lerp(VANG, n), 200, HORIZONTAL_ALIGNMENT_LEFT)


## Tay nắm bảng nhiệm vụ: mũi tên chỉ phía bảng sẽ trượt; bảng đang thu mà nhiệm vụ tăng thì nháy vàng.
func _ve_tay_nam() -> void:
	var n := _o_nam()
	var bao: float = nhay_nv.max() * (0.5 + 0.5 * sin(gio * 12.0)) * (1.0 - nv_hien)
	var sang := 0.12 if nut_nv.is_hovered() else 0.0
	draw_rect(n, VIEN)
	draw_rect(n.grow(-1), Color(0.78, 0.55, 0.22).lerp(Color(1, 0.95, 0.6), maxf(bao, sang * 3.0)))
	draw_rect(n.grow(-3), Color(0.45 + sang, 0.09 + sang * 0.5, 0.08).lerp(Color(0.8, 0.55, 0.2), clampf(bao, 0.0, 1.0)))
	var c := Vector2(n.position.x + 12, n.get_center().y)
	var h := 1.0 if ChuyenCanh.nv_mo else -1.0
	draw_colored_polygon(PackedVector2Array([c + Vector2(4 * h, 0), c + Vector2(-3 * h, -6), c + Vector2(-3 * h, 6)]), VANG)
	if nv_hien < 0.4:
		_chu(Vector2(n.position.x + 24, n.position.y + 19), "Nhiệm vụ", 14, Color(KEM, 1.0 - nv_hien * 2.5), 76)


func _ve_duoi_trai() -> void:
	var r := Rect2(8, size.y - 128, 345, 88)
	draw_rect(r.grow(-4), Color(0.06, 0.04, 0.04, 0.55))
	draw_style_box(hop.tin, r)
	var bay := Time.get_ticks_msec() / 1000.0
	var ds: Array = ChuyenCanh.tin.slice(maxi(0, ChuyenCanh.tin.size() - 3))
	for i in ds.size():
		var m: Dictionary = ds[i]
		var tuoi: float = bay - m.t
		var vao := clampf(tuoi / 0.35, 0.0, 1.0)
		var a := (1.0 if tuoi < 12.0 else 0.55) * vao
		var c: Color = m.mau
		_chu(Vector2(r.position.x + 12 - (1.0 - vao) * 20.0, r.position.y + 26 + i * 22), m.chu, 14, Color(c, a), 320, HORIZONTAL_ALIGNMENT_LEFT)
	# kinh nghiệm
	_chu(Vector2(10, size.y - 13), "Lv. %d" % TV.cap, 15, VANG, 50, HORIZONTAL_ALIGNMENT_LEFT)
	var kr := Rect2(56, size.y - 28, 297, 13)
	draw_style_box(hop.kn, kr)
	var ti := kn_hien
	var ruot := Rect2(kr.position.x + 14, kr.position.y + 4, kr.size.x - 28, 5)
	draw_rect(Rect2(ruot.position.x + 1, ruot.position.y, ruot.size.x - 1, ruot.size.y), Color(0.12, 0.06, 0.05, 0.95))
	if ti > 0.0:
		draw_rect(Rect2(ruot.position, Vector2(ruot.size.x * ti, ruot.size.y)), Color(0.4, 0.85, 0.35))


func _ve_khay() -> void:
	var w := 698.0
	var p := Vector2(maxf((size.x - w) * 0.5, 361.0), size.y - 84)       # chừa bảng tin bên trái
	draw_style_box(hop.khay, Rect2(p, Vector2(w, 80)))
	var o := [["J", tx.bt_j_chem], ["K", tx.bt_k_kiem], ["1", _anh_chieu("1")], ["2", _anh_chieu("2")], ["3", _anh_chieu("3")],
			["4", _anh_chieu("4")], ["5", _anh_chieu("5")], ["L", tx.bt_l_luot], ["N", tx.bt_n_ngua], ["U", tx.bt_thuoc_do], ["I", tx.bt_thuoc_xanh]]
	var x := p.x + 18
	for i in o.size():
		if i == 2 or i == 7:
			x += 12
		_o(Vector2(x, p.y + 13), o[i][0], o[i][1])
		x += 58


func _o(p: Vector2, phim: String, bt) -> void:
	draw_texture(tx.o_chieu, p)
	var ruot := Rect2(p + Vector2(6.5, 6.5), Vector2(40, 40))
	var khoa := bt == null
	var mo := false
	var nhan := ""
	if bt:
		draw_texture(bt, ruot.position, Color(1, 1, 1, 0.45) if phim in ["U", "I"] else Color.WHITE)
	else:
		draw_rect(ruot, Color(0.05, 0.03, 0.03, 0.6))
	match phim:
		"J":
			if nguoi.phan_cong > 0.0:
				nhan = "Phản!"
				var con: float = nguoi.phan_cong / nguoi.gio_phan_cong
				draw_rect(ruot.grow(3), Color(1.0, 0.85, 0.3, 0.4 + 0.4 * absf(sin(gio * 12.0))), false, 3.0)
				draw_rect(Rect2(ruot.position.x, ruot.end.y - 3, 40.0 * con, 3), Color(1.0, 0.85, 0.3))
			elif nguoi.trang_thai == nguoi.GONG:
				nhan = ["Gồng", "Thả!", "Thả!!"][nguoi.muc]
				draw_rect(ruot, Color(0.4, 0.8, 1.0, 0.2 + 0.2 * sin(gio * 10.0)))
			elif nguoi.trang_thai == nguoi.LUOT:
				nhan = "Đâm!"
		"K":
			if nguoi.sap_hat():
				nhan = "Hất!"
			mo = nguoi.noi_luc < nguoi.noi_luc_k
			if mo:
				draw_rect(ruot, Color(0, 0, 0, 0.45))
		"1", "2", "3", "4", "5":
			if bt:
				mo = nguoi.noi_luc < _chieu(phim).noi_luc        # thiếu chân khí: ô tối, ánh xanh
				if mo:
					draw_rect(ruot, Color(0.02, 0.05, 0.2, 0.6))
				if nguoi.trang_thai == nguoi.KY_NANG and is_instance_valid(nguoi.chieu_nay) and nguoi.chieu_nay.so == int(phim) - 1:
					draw_rect(ruot.grow(2), Color(1.0, 0.85, 0.4, 0.6 + 0.4 * sin(gio * 12.0)), false, 2.0)
		"N":
			if nguoi.get("cuoi"):
				draw_rect(ruot.grow(2), Color(1.0, 0.85, 0.4, 0.5 + 0.3 * sin(gio * 4.0)), false, 2.0)
	var h := _hoi(phim)
	if h > 0.0:
		var c := 40.0 * clampf(h, 0.0, 1.0)
		draw_rect(Rect2(ruot.position.x, ruot.end.y - c, 40, c), Color(0, 0, 0, 0.6))
		var giay: float = h * (nguoi.cho_chieu if phim == "K" else nguoi.cho_luot if phim == "L" else _chieu(phim).hoi)
		_chu(ruot.position + Vector2(0, 27), "%.1f" % giay if giay < 9.95 else str(ceili(giay)), 15, Color.WHITE, 40)
	if loe.get(phim, 0.0) > 0.0:
		var a: float = loe[phim] / 0.35
		draw_rect(ruot.grow(4.0 * (1.0 - a)), Color(1, 0.95, 0.7, a), false, 2.0)
		draw_rect(ruot, Color(1, 1, 1, 0.35 * a))
	if khoa:
		_chu(ruot.position + Vector2(0, 26), "—", 16, Color(0.6, 0.55, 0.5), 40)
	# phím ở góc trên trái
	draw_rect(Rect2(p + Vector2(2, 2), Vector2(15, 16)), Color(0.08, 0.04, 0.03, 0.9))
	_chu(p + Vector2(2, 15), phim, 13, Color(0.6, 0.55, 0.5) if khoa or mo else VANG, 15)
	if nhan != "":
		_chu(p + Vector2(-6, 66), nhan, 13, Color(1.0, 0.92, 0.6), 66)


## Dấu các cổng trên bản đồ nhỏ: vàng = đi được, xám = chưa mở. Cổng còn xa thì dấu nằm ở viền, chỉ về phía cổng;
## vào tầm bản đồ thì dấu nằm đúng chỗ cổng, chỉ hướng đi ra.
func _dau_cong() -> Array:
	var ds := []
	var goc := get_tree().current_scene.get_node_or_null("Cong") if get_tree().current_scene else null
	if goc == null:
		return ds
	for c in goc.get_children():
		if not "mui" in c or c.mui == null:
			continue
		var v := Vector2(c.global_position.x - nguoi.global_position.x, c.global_position.z - nguoi.global_position.z) * ban_do.size.x / cam_nho.size
		var xa := v.length() > R_DAU
		ds.append({"ten": String(c.name), "p": v.limit_length(R_DAU), "goc": _goc_huong(Vector3(v.x, 0, v.y) if xa else c.ra), "mo": c.khoa == "", "xa": xa})
	ds.sort_custom(func(x, y): return not x.mo and y.mo)      # cổng mở vẽ sau, nằm trên
	return ds


func _ve_dau_cong(o: Vector2) -> void:
	for d in _dau_cong():
		var s: float = (0.9 + 0.08 * sin(gio * 4.0)) if d.mo else 0.8
		var pts := PackedVector2Array()
		for q: Vector2 in HINH_MUI:
			pts.append(o + d.p + q.rotated(d.goc) * s)
		var vong := pts + PackedVector2Array([pts[0]])
		tren.draw_polyline(vong, VIEN, 3.0)
		tren.draw_colored_polygon(pts, MAU_MO if d.mo else MAU_KHOA)


## Món đang cần tìm của nhiệm vụ: chấm vàng, chỉ hiện khi đã ở trong tầm bản đồ nhỏ. Dấu ? và ! chỉ có trên đầu NPC.
func _ve_mon_nv(o: Vector2) -> void:
	if not is_instance_valid(nguoi.be):
		return
	for q: Sprite3D in nguoi.be.mon:
		var m := Vector2(q.global_position.x - nguoi.global_position.x, q.global_position.z - nguoi.global_position.z) * ban_do.size.x / cam_nho.size
		if m.length() < R_DAU:
			tren.draw_circle((o + m).round(), 4.0, VIEN)
			tren.draw_circle((o + m).round(), 2.5, Color(1.0, 0.82, 0.25))


func _ve_tren() -> void:
	# dấu người chơi ở giữa bản đồ nhỏ: mũi tên vàng phập phồng, chỉ theo hướng đang đi
	var o := _o_ban_do() + TAM_BD
	_ve_dau_cong(o)
	_ve_mon_nv(o)
	var s := 1.1 + 0.15 * sin(gio * 4.0)
	tren.draw_circle(o, 11 * s, Color(1, 0.85, 0.4, 0.25))
	var pts := PackedVector2Array()
	for q: Vector2 in [Vector2(0, -9), Vector2(6, 6), Vector2(0, 2.5), Vector2(-6, 6)]:
		pts.append(o + q.rotated(goc_mui) * s)
	tren.draw_colored_polygon(pts, Color(1, 0.88, 0.4))
	tren.draw_polyline(pts + PackedVector2Array([pts[0]]), VIEN, 1.0)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := HORIZONTAL_ALIGNMENT_CENTER) -> void:
	var f := get_theme_default_font()
	var c: int = preload("res://ui/phong_chu/chu.gd").co(co)
	draw_string_outline(f, p, chu, can, rong, c, 6, Color(VIEN, mau.a))
	draw_string(f, p, chu, can, rong, c, mau)
