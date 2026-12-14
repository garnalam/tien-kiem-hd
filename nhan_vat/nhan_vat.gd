extends CharacterBody3D
## Nhân vật chính: mũi tên/WASD đi, Shift chạy, J chém, K chiêu, L lướt né, 1..5 kỹ năng, B bảng kỹ năng.
## Giữ J gồng rồi thả ra kiếm khí; J-J-K hất tung quái; đang lướt bấm J thì đâm xuyên.

@export var toc_do_di := 3.5
@export var toc_do_chay := 6.5
## Giới hạn vùng được đi trên bản đồ (x, z).
@export var gioi_han_min := Vector2(-17, -12)
@export var gioi_han_max := Vector2(17, 12)
@export_group("Đánh nhau")
@export var mau_toi_da := 100.0
@export var kiem_khi_toi_da := 100.0
@export var kiem_khi_dau := 25.0      # có sẵn lúc vào trận
@export var sat_thuong := 12.0
@export var tam_chem := 2.8
@export var sat_thuong_chieu := 40.0
@export var kiem_khi_chieu := 25.0
@export var kiem_khi_chem := 4.0      # mỗi con trúng đòn 1, 2 (đòn 3 gấp đôi)
@export var kiem_khi_ne := 20.0       # né hoàn hảo
@export var cho_chieu := 1.2
@export var cho_luot := 0.8
@export var sat_kiem_khi := 24.0      # kiếm khí bay khi gồng vừa, gồng đầy gấp đôi
@export var nhan_hat := 1.5           # hất tung
@export var nhan_dam := 1.5           # lướt đâm
@export var nhan_phan_cong := 3.0     # phản công mạnh gấp mấy
@export var gio_phan_cong := 1.4      # né xong còn bao lâu để phản công
@export_group("Kỹ năng")
@export var mp_toi_da := 100.0
@export var mp_hoi := 4.0             # MP hồi mỗi giây

## Các nhân vật chơi được: [ảnh đi/đứng/chạy, bản đồ khối, tên ảnh đòn đánh trong chien_dau/].
## Bấm F2 trong game để đổi qua lại. Nhân vật mới từ kho: tools/nhan_vat_kho.py rồi thêm 1 dòng ở đây.
const BO_HINH := {
	"goc": ["res://nhan_vat/di_chuyen.png", "res://nhan_vat/di_chuyen_khoi.png", "combo"],
	"bach_y": ["res://nhan_vat/bach_y_di_chuyen.png", "res://nhan_vat/bach_y_di_chuyen_khoi.png", "bach_y_combo"],
	"nu_024": ["res://nhan_vat/nu_024_di_chuyen.png", "res://nhan_vat/nu_024_di_chuyen_khoi.png", "nu_024_combo"],
	"kim_giao": ["res://nhan_vat/kim_giao_di_chuyen.png", "res://nhan_vat/kim_giao_di_chuyen_khoi.png", "kim_giao_combo"],
	"kim_kiem": ["res://nhan_vat/kim_kiem_di_chuyen.png", "res://nhan_vat/kim_kiem_di_chuyen_khoi.png", "kim_kiem_combo"],
	"moc_cung": ["res://nhan_vat/moc_cung_di_chuyen.png", "res://nhan_vat/moc_cung_di_chuyen_khoi.png", "moc_cung_combo"],
	"moc_gay": ["res://nhan_vat/moc_gay_di_chuyen.png", "res://nhan_vat/moc_gay_di_chuyen_khoi.png", "moc_gay_combo"],
	"thuy_truong": ["res://nhan_vat/thuy_truong_di_chuyen.png", "res://nhan_vat/thuy_truong_di_chuyen_khoi.png", "thuy_truong_combo"],
	"thuy_quat": ["res://nhan_vat/thuy_quat_di_chuyen.png", "res://nhan_vat/thuy_quat_di_chuyen_khoi.png", "thuy_quat_combo"],
	# Hỏa (thiết kế lại 10/12): nam đại đao, nữ phi tiêu 4 cánh. Bộ Hỏa cũ (hoa_dao, hoa_tieu) vẫn còn tệp, bỏ khỏi danh sách.
	"hoa_dai_dao": ["res://nhan_vat/hoa_dai_dao_di_chuyen.png", "res://nhan_vat/hoa_dai_dao_di_chuyen_khoi.png", "hoa_dai_dao_combo"],
	"hoa_tieu4": ["res://nhan_vat/hoa_tieu4_di_chuyen.png", "res://nhan_vat/hoa_tieu4_di_chuyen_khoi.png", "hoa_tieu4_combo"],
	"tho_riu": ["res://nhan_vat/tho_riu_di_chuyen.png", "res://nhan_vat/tho_riu_di_chuyen_khoi.png", "tho_riu_combo"],
	# Thổ: nữ song đao đã thay bằng phái đàn tranh (10/12), cả nam và nữ đánh xa bằng sóng âm. tho_song_dao vẫn còn tệp.
	"tho_dan_nu": ["res://nhan_vat/tho_dan_nu_di_chuyen.png", "res://nhan_vat/tho_dan_nu_di_chuyen_khoi.png", "tho_dan_nu_combo"],
	"tho_dan_nam": ["res://nhan_vat/tho_dan_nam_di_chuyen.png", "res://nhan_vat/tho_dan_nam_di_chuyen_khoi.png", "tho_dan_nam_combo"],
	# 9 nhân vật mới (12/12/2026): mỗi phái đủ nam + nữ, J/JJ/JJJ riêng, K cùng hiệu ứng với bạn cùng phái (tools/bo_nv9.py).
	"kim_giao_nu": ["res://nhan_vat/kim_giao_nu_di_chuyen.png", "res://nhan_vat/kim_giao_nu_di_chuyen_khoi.png", "kim_giao_nu_combo"],
	"kim_kiem_nam": ["res://nhan_vat/kim_kiem_nam_di_chuyen.png", "res://nhan_vat/kim_kiem_nam_di_chuyen_khoi.png", "kim_kiem_nam_combo"],
	"moc_cung_nu": ["res://nhan_vat/moc_cung_nu_di_chuyen.png", "res://nhan_vat/moc_cung_nu_di_chuyen_khoi.png", "moc_cung_nu_combo"],
	"moc_gay_nam": ["res://nhan_vat/moc_gay_nam_di_chuyen.png", "res://nhan_vat/moc_gay_nam_di_chuyen_khoi.png", "moc_gay_nam_combo"],
	"thuy_truong_nu": ["res://nhan_vat/thuy_truong_nu_di_chuyen.png", "res://nhan_vat/thuy_truong_nu_di_chuyen_khoi.png", "thuy_truong_nu_combo"],
	"thuy_quat_nam": ["res://nhan_vat/thuy_quat_nam_di_chuyen.png", "res://nhan_vat/thuy_quat_nam_di_chuyen_khoi.png", "thuy_quat_nam_combo"],
	"hoa_dai_dao_nu": ["res://nhan_vat/hoa_dai_dao_nu_di_chuyen.png", "res://nhan_vat/hoa_dai_dao_nu_di_chuyen_khoi.png", "hoa_dai_dao_nu_combo"],
	"hoa_tieu4_nam": ["res://nhan_vat/hoa_tieu4_nam_di_chuyen.png", "res://nhan_vat/hoa_tieu4_nam_di_chuyen_khoi.png", "hoa_tieu4_nam_combo"],
	"tho_riu_nu": ["res://nhan_vat/tho_riu_nu_di_chuyen.png", "res://nhan_vat/tho_riu_nu_di_chuyen_khoi.png", "tho_riu_nu_combo"],
}
var bo_hinh := "goc"
## Tỉ lệ riêng từng nhân vật cho mọi người đứng cao, to đầu như nhau (11/12/2026).
## Kim, Mộc, Thủy làm trước nên vẽ nhỏ hơn Hỏa, Thổ khoảng 15%. Ai không có tên ở đây giữ 1.0.
const CO_NGUOI := {
	"kim_giao": 1.2, "kim_kiem": 1.15, "moc_cung": 1.22, "moc_gay": 1.18,
	"thuy_truong": 1.15, "thuy_quat": 1.17, "hoa_tieu4": 1.05, "tho_dan_nam": 0.95,
	# 9 nhân vật mới: so chiều cao bằng tools/xep_hang_nv.py
	"kim_kiem_nam": 1.03, "moc_gay_nam": 0.9, "thuy_truong_nu": 0.96, "thuy_quat_nam": 1.04,
	"hoa_tieu4_nam": 0.85, "tho_riu_nu": 1.08,
}
var co_nguoi := 1.0
const O := 72  # mỗi khung hình 72x72 pixel
const KIEU := ["dung", "di", "chay"]
const HUONG_TEN := ["len", "xuong", "trai"]
const SO_KHUNG := [8, 8, 8]
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const THE := {"trai": 0, "xuong": 1, "len": 2}
const GIO_LUOT := 0.26
const HANG_HAT := 12   # hàng hất tung trong combo.png
const HANG_DAM := 15   # hàng đâm
const GIO_GONG := [0.4, 1.0]  # gồng bao lâu thì lên mức 1, mức 2
const TOC_DAM := 26.0
const VANG := Color(1.0, 0.8, 0.3)
const CHO_NOI := 0.35  # nghỉ lâu hơn thế này thì combo về đòn 1
const KN := preload("res://ky_nang/du_lieu.gd")
const SO_TAY := preload("res://ky_nang/so_tay.gd")
const BONG_MO := preload("res://chien_dau/bong_mo.gdshader")
const PHIM_O := [KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]

enum { THUONG, CHEM, CHIEU, LUOT, DAU, CHET, GONG, DAM, KY_NANG }

var huong := "xuong"
var trang_thai := THUONG
var dong_ho := 0.0        # thời gian trong trạng thái hiện tại
var khung := 0
var van := Vector3.ZERO   # vận tốc đang có, đổi từ từ cho mượt
var dung := 0.0           # khựng khi chém trúng
var t_chieu := 0.0
var don := 0              # đòn thứ mấy trong combo: 0, 1 ngang; 2 nhảy bổ
var gio_noi := 0.0        # còn bao lâu để bấm nối đòn
var cho_bam := ""         # phím bấm sớm, làm ngay khi rảnh
var gio_bam := 0.0
var da_trung := false
var ngam := Vector3.BACK  # hướng đang nhắm đánh, góc nào cũng được
var dich: Node3D          # con quái đang nhắm
var phan_cong := 0.0      # còn bao lâu được phản công
var la_phan := false      # nhát đang chém là phản công
var giu_j := 0.0          # đã giữ phím J bao lâu
var muc := 0              # đang gồng tới mức mấy
var la_tha := 0           # nhát đang chém thả kiếm khí mức mấy
var da_dam := {}          # các con đã bị đâm trong lần này
var dau_dam := Vector3.ZERO
var t_dam := 0.0
var vet_dam: MeshInstance3D
var da_ne := false        # lần lướt này đã tính né hoàn hảo chưa
var huong_luot := Vector3.ZERO
var bong_mo := 0.0
var day := Vector3.ZERO   # bị đẩy lùi
var bat_tu := 0.0
var nhay := 0.0           # còn nhấp nháy bao lâu
var mau := 100.0
var kiem_khi := 0.0
var hoi_chieu := 0.0
var hoi_luot := 0.0
var cho_dau := Vector3.ZERO
var cb: Dictionary          # giờ từng khung các đòn của nhân vật đang chơi (chien_dau/<tên>.gd)
var ten_combo := "combo"
var chi_ngang := false      # đòn đánh chỉ vẽ góc ngang: đánh luôn quay ngang
var phep_jj := false        # thủy trượng: JJ là thi phép, bắn ba cầu nước hình quạt, đứng yên
var ban_xa := false         # cung thủ: J bắn tên, không lao tới chém
var anh_khi := "kiem_khi"   # hình luồng khí khi gồng xong thả J
var loai_roi := "kiem"      # chiêu K: kiem, ten (mưa tên), moc (cọc mộc), thuy (giọt nước), hoa (cầu lửa), tieu (mưa phi tiêu)
var kieu_dan := {}          # hình bay riêng cho đòn bắn xa (vd phi tiêu lửa): anh, anh_to, mau
var chieu_rieng := ""         # chiêu K riêng của phái (thuy_long, hoa_long, banh_lua); rỗng = thả vật từ trời (tha_kiem)
var tieu4 := false          # nữ phi tiêu 4 cánh: J ném phi tiêu bay như boomerang (chien_dau/tieu4_bay.gd)
var phi_tieu: Node3D        # phi tiêu của chiêu K đang bay, giữ dáng chờ nó về
var nhip_ao := 0.0          # chiêu K bách điểm: đếm giờ tới bóng giáo ảo kế tiếp
var so_ao := 0
var dan_tranh := ""         # phái đàn tranh: "nu" (sóng âm nặng, JJJ gai đất) / "nam" (sóng âm nhanh, JJJ xả liên hồi)
var mau_khi := Color(0.25, 0.75, 1.3)   # màu ánh lên người lúc gồng
var tran: Node3D          # chien_dau.gd tự gán
# Hệ thống kỹ năng (ky_nang/): MP, thanh 5 ô, buff đang có
var mp := 100.0
var ho_so := {}             # tên nhân vật -> sổ tay kỹ năng (ky_nang/so_tay.gd)
var kn: RefCounted          # sổ tay của nhân vật đang chơi
var kn_dang := ""           # chiêu đang ra
var kn_buoc := 0            # chiêu vũ khí (du_lieu.gd "chuoi"): đang múa bước thứ mấy
var kn_lap := 0.0           # bước có "lap": còn bao nhiêu giây múa lặp (lốc xoáy)
var kn_nhip := 0.0          # bước có "nhip": còn bao lâu tới nhát chém kế
var kn_goc := Vector3.ZERO  # bước có "qua": chỗ bắt đầu lướt xuyên (để chém dọc đường đã lướt)
var kn_diem := Vector3.ZERO # bước có "qua": chỗ lướt tới, ở sau lưng con đang nhắm
var kn_toc_lao := 0.0
# Liên hoàn: ra chiêu nối nhau trong GIO_LIEN giây (đánh trúng thì giữ cửa sổ) thì đếm lên, mỗi bậc thêm sát thương
const GIO_LIEN := 2.5
var luoi_sang: Sprite3D
var y_danh := -1.0   # độ cao gốc của lớp đòn (nhảy bổ nâng lên rồi hạ về đây)
var kn_lang := 0.0   # khoảng lặng: đứng yên giữ thế trước nhát quyết định
const CHUOI_DINH := ["huyen_hoa_dao", "liet_diem_thang_long", "thien_hoa_lac", "tam_muoi_chan_hoa"]
const CHUOI_DINH_TIEU := ["hoa_tieu", "liet_hoa_phan_tam", "truy_phong_tieu", "van_thien_kiep_hoa"]   # class Hỏa Tiêu
const CHUOI_DINH_KIEM := ["kim_quang_nhat_thiem", "kiem_khi_tram", "ngu_kiem_phi_tien", "van_kiem_quy_tong"]   # class Kim Kiếm
var lien_hoan := 0
var gio_lien := 0.0
var chuoi_lien: Array[String] = []
var mau_no_kn := Color(0, 0, 0, 0)   # đang ra chiêu vũ khí: tia trúng đòn trên quái mang màu chiêu
var kn_anh: Texture2D       # bước đang múa bằng dáng vẽ riêng (chien_dau/<combo>_<anh>.png), null = hàng combo
var anh_danh_goc: Texture2D # ảnh đòn đánh thường, trả lại khi múa xong
var buff := {}              # tên chiêu -> {con, giam_sat, tang_cong, hut_mau, mau}
var den_buff: OmniLight3D
var hinh_buff := {}         # tên chiêu buff -> [Sprite3D] hình aura lặp quanh người (du_lieu.gd "aura")

@onready var hinh: AnimatedSprite3D = $Hinh
var hinh_danh: Sprite3D
var vet: Sprite3D
var vl_danh: ShaderMaterial
var vl_vet: ShaderMaterial


func _ready() -> void:

	collision_layer = 2
	collision_mask = 1
	add_to_group("nhan_vat")
	cho_dau = position
	mau = mau_toi_da
	kiem_khi = kiem_khi_dau
	mp = mp_toi_da
	den_buff = OmniLight3D.new()
	den_buff.position = Vector3(0, 1.2, 0.5)
	den_buff.omni_range = 3.0
	den_buff.light_energy = 0.0
	add_child(den_buff)
	# Ô 150x150, chân ở (75, 112): cao 1.716 thì chân trùng với hình đi.
	hinh_danh = DUNG_HINH.tao("combo", 1, 1, true)
	hinh_danh.position.y = 1.716 * co_nguoi
	hinh_danh.visible = false
	add_child(hinh_danh)
	vl_danh = hinh_danh.material_override
	# Ánh lưỡi đao: mặt nạ lưỡi (<tấm>_luoi.png) vẽ cộng sáng đè lên đúng lưỡi đao lúc vung, cho nhát chém rõ
	luoi_sang = Sprite3D.new()
	luoi_sang.pixel_size = hinh_danh.pixel_size
	luoi_sang.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	luoi_sang.position.z = 0.02
	luoi_sang.visible = false
	var vl_luoi := ShaderMaterial.new()
	vl_luoi.shader = BONG_MO
	vl_luoi.set_shader_parameter("bong_mau", Color(1.0, 0.78, 0.45))
	vl_luoi.set_shader_parameter("mo", 0.85)
	luoi_sang.material_override = vl_luoi
	hinh_danh.add_child(luoi_sang)
	vet = DUNG_HINH.tao("combo_vet", 1, 1, false)
	vet.position.y = 1.716
	vet.visible = false
	add_child(vet)
	vl_vet = vet.material_override
	vl_vet.set_shader_parameter("phat", 1.15)
	_nap_hinh(bo_hinh)
	hinh.play("dung_xuong")


## Cắt ảnh thành 9 animation: dung_len, dung_xuong, dung_trai, di_len, ...
func _nap_hinh(ten_bo: String) -> void:
	bo_hinh = ten_bo
	var anh: Texture2D = load(BO_HINH[ten_bo][0])
	# Ô vuông, 9 hàng. Ô 72 (chân ở 36,68) hoặc ô to hơn với chân cách tâm ô đúng 32 pixel (ô 112: chân ở 56,88).
	var o: int = anh.get_height() / 9
	# Số khung mỗi hàng theo bề ngang ảnh (8 hoặc 16); nhiều khung thì chạy nhanh hơn cho cùng nhịp bước.
	var so: int = anh.get_width() / o
	var bo := SpriteFrames.new()
	for k in 3:
		for h in 3:
			var ten: String = KIEU[k] + "_" + HUONG_TEN[h]
			bo.add_animation(ten)
			bo.set_animation_speed(ten, [6.0, 12.0, 17.0][k] * so / 8.0)
			for i: int in so:
				var khung_anh := AtlasTexture.new()
				khung_anh.atlas = anh
				khung_anh.region = Rect2(i * o, (k * 3 + h) * o, o, o)
				bo.add_frame(ten, khung_anh)
	var dang := String(hinh.animation)
	var khung_cu := hinh.frame
	hinh.sprite_frames = bo
	var vl: ShaderMaterial = hinh.material_override
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", load(BO_HINH[ten_bo][1]))
	# Phóng to / thu nhỏ quanh chân (chân đứng ở mặt đất nên chỉ cần nhân độ cao tâm hình)
	co_nguoi = CO_NGUOI.get(ten_bo, 1.0)
	if not ho_so.has(ten_bo):
		ho_so[ten_bo] = SO_TAY.new(ten_bo)
	kn = ho_so[ten_bo]
	for sp: SpriteBase3D in [hinh, hinh_danh, vet]:
		sp.scale = Vector3(0.88, 1.05, 1.0) * co_nguoi
	hinh.position.y = 1.41 * co_nguoi
	hinh_danh.position.y = 1.716 * co_nguoi
	vet.position.y = 1.716 * co_nguoi
	# Bộ đòn đánh của nhân vật này
	ten_combo = BO_HINH[ten_bo][2]
	cb = load("res://chien_dau/%s.gd" % ten_combo).get_script_constant_map()
	chi_ngang = cb.get("CHI_NGANG", false)
	ban_xa = cb.get("BAN_XA", false)
	phep_jj = cb.get("PHEP_JJ", false)
	anh_khi = cb.get("KHI", "kiem_khi")
	loai_roi = cb.get("ROI", "kiem")
	kieu_dan = {"anh": "tieu_bay", "anh_to": "tieu_khi", "mau": Color(1.0, 0.55, 0.25)} if cb.get("TIEU", false) else {}
	chieu_rieng = cb.get("CHIEU", "")
	tieu4 = cb.get("TIEU4", false)
	dan_tranh = cb.get("DAN", "")
	mau_khi = cb.get("MAU", Color(0.25, 0.75, 1.3))
	var anh_danh: Texture2D = load("res://chien_dau/%s.png" % ten_combo)
	anh_danh_goc = anh_danh
	kn_anh = null
	hinh_danh.texture = anh_danh
	hinh_danh.hframes = cb.COT
	hinh_danh.vframes = cb.HANG
	vl_danh.set_shader_parameter("anh", anh_danh)
	vl_danh.set_shader_parameter("khoi", load("res://chien_dau/%s_khoi.png" % ten_combo))
	# Lớp hiệu ứng đòn: nhân vật có ảnh riêng <combo>_vet.png thì dùng, không thì dùng vệt chém chung.
	var p_vet := "res://chien_dau/%s_vet.png" % ten_combo
	var anh_vet: Texture2D = load(p_vet if ResourceLoader.exists(p_vet) else "res://chien_dau/combo_vet.png")
	vet.texture = anh_vet
	vl_vet.set_shader_parameter("anh", anh_vet)
	vet.hframes = cb.COT
	vet.vframes = cb.HANG_VET
	don = 0
	if bo.has_animation(dang):
		hinh.play(dang)
		hinh.frame = khung_cu


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo:
		return
	if e.physical_keycode == KEY_F2:
		if trang_thai != THUONG:
			return
		var ten: Array = BO_HINH.keys()
		_nap_hinh(ten[(ten.find(bo_hinh) + 1) % ten.size()])
		return
	match e.physical_keycode:
		KEY_J: cho_bam = "chem"
		KEY_K: cho_bam = "chieu"
		KEY_L: cho_bam = "luot"
		KEY_1, KEY_2, KEY_3, KEY_4, KEY_5: cho_bam = "o%d" % PHIM_O.find(e.physical_keycode)
		_: return
	gio_bam = 0.35


func _physics_process(delta: float) -> void:
	gio_bam -= delta
	if dung > 0.0:
		dung -= delta
		return
	dong_ho += delta
	if gio_bam <= 0.0:
		cho_bam = ""
	giu_j = giu_j + delta if Input.is_physical_key_pressed(KEY_J) else 0.0
	if trang_thai != CHEM:
		gio_noi -= delta
	bat_tu = maxf(bat_tu - delta, 0.0)
	nhay = maxf(nhay - delta, 0.0)
	hoi_chieu = maxf(hoi_chieu - delta, 0.0)
	hoi_luot = maxf(hoi_luot - delta, 0.0)
	phan_cong = maxf(phan_cong - delta, 0.0)
	if lien_hoan > 0 and trang_thai != KY_NANG:
		gio_lien -= delta
		if gio_lien <= 0.0:
			lien_hoan = 0
			chuoi_lien.clear()
	_dem_ky_nang(delta)
	day = day.move_toward(Vector3.ZERO, 40.0 * delta)

	var d := _doc_phim()
	_nhan_lenh(d)
	_thu_gong(d)
	match trang_thai:
		THUONG: _thuong(d, delta)
		CHEM: _chem(delta)
		CHIEU: _chieu(delta)
		LUOT: _luot(delta)
		GONG: _gong(d)
		DAM: _dam(delta)
		KY_NANG: _ky_nang(delta)
		DAU: _dau()
		CHET: _chet()
	velocity = van + day
	velocity.y = 0.0
	move_and_slide()
	position.x = clampf(position.x, gioi_han_min.x, gioi_han_max.x)
	position.z = clampf(position.z, gioi_han_min.y, gioi_han_max.y)
	position.y = 0.0
	hinh.material_override.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
	# Vừa bị đánh thì nhấp nháy, nhưng đang ra đòn thì luôn hiện rõ
	hinh.visible = nhay <= 0.0 or trang_thai != THUONG or int(nhay * 16.0) % 2 == 0
	hinh_danh.visible = trang_thai != THUONG
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if trang_thai == THUONG \
		else GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY


func _nhan_lenh(d: Vector2) -> void:
	if cho_bam == "" or trang_thai in [DAU, CHET]:
		return
	# Lướt cắt ngang được đòn chém; các lệnh khác phải đợi đòn gần xong.
	if cho_bam == "luot":
		if hoi_luot > 0.0 or trang_thai == LUOT:
			return
		cho_bam = ""
		if d != Vector2.ZERO:
			_quay(d)
		huong_luot = Vector3(d.x, 0, d.y).normalized() if d != Vector2.ZERO else nhin()
		hoi_luot = cho_luot
		bat_tu = maxf(bat_tu, 0.28)
		bong_mo = 0.0
		da_ne = false
		_doi(LUOT)
		tran.bui(position)
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			if q.sap_trung():
				_ne_hoan_hao(q)
				break
		return
	if cho_bam == "chem" and phan_cong > 0.0 and trang_thai != CHIEU and (trang_thai != LUOT or dong_ho > 0.08):
		if _phan_cong():
			return
	# Đang lướt mà bấm chém: đâm xuyên qua cả hàng quái
	if trang_thai == LUOT:
		if cho_bam == "chem" and dong_ho > 0.1:
			cho_bam = ""
			_vao_dam(d)
		return
	# J-J-K: hất tung, không tốn kiếm khí
	if cho_bam == "chieu" and sap_hat():
		if trang_thai == THUONG or khung > _don_nay().trung + 1:
			cho_bam = ""
			_ngam(d, 9.5 if ban_xa else 4.5)
			don = 3
			_doi(CHEM)
			_dat_khung(0)
		return
	if trang_thai != THUONG and not (trang_thai == CHEM and khung >= _don_nay().gio.size() - 3) \
			and not (trang_thai == DAM and t_dam > 0.26) and not _kn_huy_duoc():
		return
	if cho_bam == "chem":
		cho_bam = ""
		_ngam(d, 9.5 if ban_xa else 4.5)
		don = don + 1 if don < 2 and (trang_thai in [CHEM, DAM] or gio_noi > 0.0) else 0
		_doi(CHEM)
		_dat_khung(0)
	elif cho_bam == "chieu":
		if hoi_chieu > 0.0:
			return
		cho_bam = ""
		if kiem_khi < kiem_khi_chieu:
			tran.hien_so(position, "Thiếu kiếm khí", Color(0.5, 0.85, 1.0), 0.8)
			return
		_ngam(d, 11.0 if ban_xa else 7.5)
		kiem_khi -= kiem_khi_chieu
		hoi_chieu = cho_chieu
		_doi(CHIEU)
		khung = 0
		t_chieu = 0.0
		nhip_ao = 0.0
		so_ao = 0
		if chieu_rieng == "":
			tran.vong_phep(position, 3.4, 0.75, tran.mau_vong(loai_roi))
	elif cho_bam.begins_with("o"):
		_dung_o(int(cho_bam.substr(1)), d)


## Nhắm con quái hợp ý nhất: đang bấm hướng nào thì tìm phía đó, không bấm thì con gần nhất.
## Không có con nào thì đánh theo hướng bấm.
func _ngam(d: Vector2, tam: float) -> void:
	var muon := Vector3(d.x, 0, d.y).normalized() if d != Vector2.ZERO else nhin()
	dich = null
	ngam = muon
	var tot := INF
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		if not q.con_song() or xa > tam or xa < 0.05:
			continue
		var thang := v.normalized().dot(muon)
		if d != Vector2.ZERO and thang < 0.35:
			continue
		if xa - 1.5 * thang < tot:
			tot = xa - 1.5 * thang
			dich = q
			ngam = v.normalized()
	_quay_danh(Vector2(ngam.x, ngam.z))


func _con_dich() -> bool:
	return is_instance_valid(dich) and dich.con_song()


## Lướt đúng lúc quái chớp đỏ: quái chậm hẳn lại, được một nhát phản công.
func _ne_hoan_hao(q: Node3D) -> void:
	da_ne = true
	dich = q
	phan_cong = gio_phan_cong
	bat_tu = maxf(bat_tu, tran.GIO_CHAM)
	hoi_luot = minf(hoi_luot, 0.35)
	kiem_khi = minf(kiem_khi + kiem_khi_ne, kiem_khi_toi_da)
	dung = 0.06
	tran.lam_cham()
	tran.vong_phep(position, 2.8, 0.6)
	tran.hien_so(position, "Né hoàn hảo!", Color(1.0, 0.85, 0.35), 1.1)
	_khung_danh(cb.HANG_LUOT, THE[huong] * 4)
	_de_bong(0.7, 0.0, VANG)


## Áp sát con vừa né rồi bổ một nhát thật nặng. Không còn con nào gần thì thôi.
func _phan_cong() -> bool:
	if not _con_dich() or position.distance_to(dich.position) > 8.0:
		_ngam(Vector2.ZERO, 8.0)
	if not _con_dich():
		return false
	cho_bam = ""
	phan_cong = 0.0
	ngam = (dich.position - position).normalized()
	_quay_danh(Vector2(ngam.x, ngam.z))
	don = 2
	_doi(CHEM)
	la_phan = true
	bong_mo = 0.0
	bat_tu = maxf(bat_tu, 0.6)
	vl_vet.set_shader_parameter("bong", 0.8)
	vl_vet.set_shader_parameter("bong_mau", VANG)
	_dat_khung(_don_nay().vao_phan)
	return true


## Vừa chém xong nhát 2, bấm K lúc này là hất tung.
func sap_hat() -> bool:
	return don == 1 and la_tha == 0 and (trang_thai == CHEM or (trang_thai == THUONG and gio_noi > 0.0))


func them_kiem_khi(luong: float) -> void:
	kiem_khi = minf(kiem_khi + luong, kiem_khi_toi_da)


## Chém xong mà vẫn giữ J thì chuyển sang gồng.
func _thu_gong(d: Vector2) -> void:
	if cho_bam != "" or giu_j < 0.22:
		return
	if trang_thai == THUONG or (trang_thai == CHEM and not la_phan and khung >= _don_nay().gio.size() - 3):
		_ngam(d, 12.0)
		don = 0
		gio_noi = 0.0
		muc = 0
		bong_mo = 0.0
		_doi(GONG)


func _gong(d: Vector2) -> void:
	van = van.move_toward(Vector3.ZERO, 1.2)
	# Đứng yên, chỉ xoay hướng ngắm
	if d != Vector2.ZERO:
		_ngam(d, 12.0)
	elif _con_dich():
		ngam = (dich.position - position).normalized()
		_quay_danh(Vector2(ngam.x, ngam.z))
	_khung_danh(_hang_don(), _don_nay().gong[int(dong_ho * 8.0) % 2])
	for i in 2:
		if muc == i and dong_ho >= GIO_GONG[i]:
			muc = i + 1
			vl_danh.set_shader_parameter("trang", 0.75)
			create_tween().tween_method(DUNG_HINH.chinh.bind(vl_danh, "trang"), 0.75, 0.0, 0.2)
			if muc == 2:
				tran.vong_phep(position, 3.0, 0.7)
				tran.rung(0.12)
	var sang := (0.5 + 0.5 * sin(dong_ho * 22.0)) * (0.25 + 0.45 * muc)
	vl_danh.set_shader_parameter("nhuom", mau_khi * sang)
	hinh_danh.position.x = (0.025 if int(dong_ho * 30.0) % 2 == 0 else -0.025) if muc == 2 else 0.0
	bong_mo -= get_physics_process_delta_time()
	if bong_mo <= 0.0:
		bong_mo = 0.05 - 0.01 * muc
		tran.hut_khi(position + Vector3(0, 1.1, 0.1))
	if giu_j <= 0.0:
		if muc == 0:
			_doi(THUONG)
			return
		var m := muc
		don = 0
		_doi(CHEM)
		la_tha = m
		_dat_khung(_don_nay().vao_gong)


func _vao_dam(d: Vector2) -> void:
	var muon := d if d != Vector2.ZERO else Vector2(huong_luot.x, huong_luot.z)
	_ngam(muon, 6.5)
	# Quái sát người quá thì đâm thẳng theo hướng bấm, khỏi lệch sang bên
	if _con_dich() and position.distance_to(dich.position) < 1.5:
		ngam = Vector3(muon.x, 0, muon.y).normalized()
		_quay_danh(muon)
	don = 0
	_doi(DAM)
	khung = 0
	t_dam = 0.0
	bong_mo = 0.0
	da_dam.clear()
	dau_dam = position
	bat_tu = maxf(bat_tu, 0.32)
	vet_dam = tran.mat_phang("vet_dam", tran, ngam, Vector2(1.0, 1.1), 0.0)
	vet_dam.visible = false


func _dam(delta: float) -> void:
	t_dam += delta
	var dang_lao := t_dam > 0.04 and t_dam < 0.22
	if dang_lao:
		van = ngam * TOC_DAM
	else:
		van = van.move_toward(Vector3.ZERO, 200.0 * delta)
	if t_dam < 0.26:
		bong_mo -= delta
		if bong_mo <= 0.0:
			bong_mo = 0.05
			_de_bong(0.25, 0.1)
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if da_dam.has(q) or v.length() > 1.5:
				continue
			da_dam[q] = true
			if q.trung_don(sat_thuong * nhan_dam * randf_range(0.9, 1.15), ngam * 3.0, false):
				them_kiem_khi(kiem_khi_chem)
				tran.rung(0.15)
				dung = 0.03
	if is_instance_valid(vet_dam):
		var v := position - dau_dam
		v.y = 0.0
		if v.length() > 0.5:
			vet_dam.visible = true
			vet_dam.position = dau_dam + v * 0.5 + Vector3(0, 0.95, 0)
			vet_dam.scale.x = v.length() + 1.2
		if not dang_lao and t_dam > 0.1:
			_tan_vet_dam()
	var hang: int = HANG_DAM + THE[huong]
	var dn: Dictionary = cb.DON[hang]
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			gio_noi = CHO_NOI
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung)


func _tan_vet_dam() -> void:
	if not is_instance_valid(vet_dam):
		return
	var m := vet_dam
	vet_dam = null
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.25)
	tw.tween_callback(m.queue_free)


func _thuong(d: Vector2, delta: float) -> void:
	var chay := Input.is_physical_key_pressed(KEY_SHIFT)
	var muc := Vector3(d.x, 0, d.y) * (toc_do_chay if chay else toc_do_di)
	# Tăng tốc, phanh và đổi hướng trong khoảng 0,1 giây
	van = van.move_toward(muc, (65.0 if d != Vector2.ZERO else 45.0) * delta)
	if d != Vector2.ZERO:
		_quay(d)
	var nhanh := van.length()
	if nhanh < 0.7:
		_dien("dung", 1.0)
	elif nhanh > (toc_do_di + toc_do_chay) * 0.5:
		_dien("chay", nhanh / toc_do_chay)
	else:
		_dien("di", maxf(nhanh / toc_do_di, 0.5))


## Đổi animation mà giữ nhịp chân, để quay hướng hay đi sang chạy không bị khựng.
func _dien(kieu: String, nhip: float) -> void:
	hinh.speed_scale = nhip
	var ten := kieu + "_" + huong
	if hinh.animation == ten:
		return
	var cu := String(hinh.animation)
	var khung_cu := hinh.frame
	var le := hinh.frame_progress
	hinh.play(ten)
	if not cu.begins_with("dung") and kieu != "dung":
		hinh.set_frame_and_progress(khung_cu, le)


func _don_nay() -> Dictionary:
	return cb.DON[_hang_don()]


func _hang_don() -> int:
	if don == 3:
		return HANG_HAT + THE[huong]
	return THE[huong] * 3 + don


func _chem(delta: float) -> void:
	var dn := _don_nay()
	if la_phan and khung < dn.trung and not (ban_xa and phep_jj):   # thủy trượng phản công tại chỗ, không bay tới
		_ap_sat(dn, delta)
	else:
		# Lao tới lúc vung đao rồi hãm dần; đòn 3 lao suốt lúc nhảy.
		var lao := 0.0
		if ban_xa or (phep_jj and don == 1):
			lao = 0.0   # cung thủ / pháp sư đứng yên mà bắn
		elif don == 2:
			lao = 6.5 if khung >= 2 and khung <= dn.trung and not la_phan else 0.0
		elif la_tha == 0 and khung >= dn.trung - 3 and khung <= dn.trung + 1:
			lao = 9.0 if _con_dich() else 7.5
		# Tới sát quái thì dừng, không lao xuyên qua
		var sat := false
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if q.con_song() and v.length() < 1.5 and v.dot(ngam) > 0.0:
				sat = true
		if sat:
			lao = 0.0
		van = van.move_toward(ngam * lao, (300.0 if sat or la_phan else 110.0 if lao > 0.0 else 50.0) * delta)
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			# Đòn 3 xong thì combo về đầu
			gio_noi = CHO_NOI if don < 2 else 0.0
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		_dat_khung(khung + 1)
		if khung == dn.trung:
			_chem_trung()
			return


## Phản công: bay tới vừa kịp lúc đao bổ xuống.
func _ap_sat(dn: Dictionary, delta: float) -> void:
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		var con := -dong_ho
		for i in range(khung, dn.trung):
			con += dn.gio[i]
		ngam = v.normalized()
		van = ngam * clampf((v.length() - 1.4) / maxf(con, 0.02), 0.0, 36.0)
	bong_mo -= delta
	if bong_mo <= 0.0:
		bong_mo = 0.04
		_de_bong(0.35, 0.0, VANG)


func _dat_khung(k: int) -> void:
	khung = k
	var hang := _hang_don()
	_khung_danh(hang, k)
	_khung_vet(hang, k)


func _khung_vet(hang: int, k: int) -> void:
	var dn: Dictionary = cb.DON[hang]
	vet.visible = dn.vet[k]
	if vet.visible:
		vet.frame = hang * cb.COT + k
		vet.flip_h = hinh.flip_h
		vet.position.z = 0.04 if dn.truoc else -0.04


func _khung_danh(hang: int, cot: int) -> void:
	hinh_danh.frame = hang * cb.COT + cot
	hinh_danh.flip_h = hinh.flip_h
	vl_danh.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func _chem_trung() -> void:
	var n := ngam
	var bo := don == 2
	var hat := don == 3
	if la_tha > 0:
		tran.ban_kiem_khi(position + n * 0.8, n, la_tha, sat_kiem_khi * la_tha, anh_khi)
	if phep_jj and don == 1 and not la_phan and la_tha == 0:
		_phep_cau_nuoc(n)
		return
	if ban_xa:
		if la_tha == 0:
			if phep_jj:
				_phep_nuoc(n, bo, hat)
			elif dan_tranh != "":
				_dan_song_am(n, bo, hat)
			elif tieu4:
				_nem_tieu4(n, bo, hat)
			else:
				_ban_cung(n, bo, hat)
		return
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	if bo:
		tran.song_dat(position + n * 1.5)
		tran.rung(0.22)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		# Đòn 3 nổ một vùng tròn trước mặt, hai đòn đầu quét hình quạt
		if bo:
			if (v - n * 1.5).length() > 2.3:
				continue
		elif xa > tam_chem or (xa > 1.0 and v.normalized().dot(n) < 0.2):
			continue
		if q.trung_don(sat * randf_range(0.85, 1.2), (n + v.normalized()).normalized() * (17.0 if la_phan else 14.0 if bo else 2.0 if hat else 7.0), bo or hat):
			trung += 1
			if hat:
				q.hat_tung(8.5)
	if trung > 0:
		# Chém trúng mới có kiếm khí, trúng nhiều con được nhiều hơn (tối đa tính 3 con)
		them_kiem_khi(kiem_khi_chem * (2.0 if bo else 1.0) * mini(trung, 3))
		if la_phan:
			tran.het_cham()
			tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
		tran.rung(0.5 if la_phan else 0.32 if bo else 0.22 if hat else 0.1)
		dung = 0.12 if la_phan else 0.07 if bo or hat else 0.035  # chỉ người và quái khựng, cảnh vẫn trôi


## Thủy trượng JJ: trượng chĩa tới, ba cầu nước bay ra hình quạt.
func _phep_cau_nuoc(n: Vector3) -> void:
	var sat := sat_thuong * 0.7
	for g: float in [-0.22, 0.0, 0.22]:
		tran.ban_song_am(position + n * 0.7, n.rotated(Vector3.UP, g), sat, {"anh": "thuy_truong_jj_cau", "cot": 4, "hang": 2,
			"so": 8, "toc": 17.0, "tam_xa": 8.0, "ban_kinh": 0.75, "cao": 1.1, "day": 6.0, "mau": Color(0.45, 0.85, 1.3)})
	tran.rung(0.08)
	dung = 0.03


## Thủy trượng đánh xa (J không có đòn cận chiến): đòn 1 một cầu nước bay thẳng, đòn 2 ba cầu nước hình quạt,
## đòn 3 cầu nước lớn xuyên hàng đánh ngã, hất thì cột nước phụt lên dưới chân địch hất tung, phản công thả rồng nước.
func _phep_nuoc(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	var cau := {"anh": "thuy_truong_jj_cau", "cot": 4, "hang": 2, "so": 8, "toc": 18.0, "tam_xa": 10.0, "ban_kinh": 0.75,
		"cao": 1.1, "day": 6.0, "mau": Color(0.45, 0.85, 1.3)}
	if la_phan:
		tran.tha_thuy_long(position, n, huong, n.x > 0.0, sat)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	elif hat:
		tran.cot_nuoc(_dich_chieu(), sat)
		tran.rung(0.2)
	elif bo:
		tran.ban_song_am(position + n * 0.7, n, sat, cau.merged({"co": 1.7, "ban_kinh": 1.2, "xuyen": true, "nga": true,
			"day": 12.0, "tam_xa": 11.0, "no_cuoi": true}, true))
		tran.rung(0.2)
	elif don == 1:
		_phep_cau_nuoc(n)
		return
	else:
		tran.ban_song_am(position + n * 0.7, n, sat, cau)
		tran.rung(0.06)
	dung = 0.03


## Cung thủ / phi tiêu: đòn 1 một mũi, đòn 2 song tiễn, đòn 3 và phản công mũi tụ lực xuyên thấu, hất thì hất tung.
func _ban_cung(n: Vector3, bo: bool, hat: bool) -> void:
	var goc := position + n * 0.6
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	if la_phan or bo:
		tran.ban_ten(goc, n, sat, kieu_dan.merged({"xuyen": true, "nga": true, "to": true}))
		tran.rung(0.3 if la_phan else 0.18)
		if la_phan:
			tran.het_cham()
			tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	elif don == 1:
		for g: float in [-0.13, 0.13]:
			tran.ban_ten(goc, n.rotated(Vector3.UP, g), sat * 0.8, kieu_dan)
	else:
		tran.ban_ten(goc, n, sat, kieu_dan.merged({"hat": hat}))
	dung = 0.03


## Phi tiêu 4 cánh: đòn 1 ném ngang tay, đòn 2 ném mạnh bay xa hơn, đòn 3 phóng xuống đất xoáy giữa vòng lửa,
## hất thì hất tung, phản công bay xa và đánh ngã. Phi tiêu luôn bay về tay.
func _nem_tieu4(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.3 if don == 1 else 1.0)
	var k := {"sat": sat, "hat": hat, "nga": la_phan}
	if bo and not la_phan:
		var xa := 3.2
		if _con_dich():
			var v := dich.position - position
			v.y = 0.0
			xa = clampf(v.length(), 2.0, 4.5)
		k.merge({"kieu": "dat", "xa": xa, "gio_di": 0.26, "gio_xoay": 0.45, "gio_ve": 0.4, "ban_kinh": 0.8})
	elif la_phan or don == 1:
		k.merge({"xa": 9.0, "gio_di": 0.42, "gio_ve": 0.42, "ban_kinh": 1.0})
	else:
		k.merge({"xa": 7.0, "gio_di": 0.4, "gio_ve": 0.4})
	tran.nem_tieu4(position + n * 0.6, n, k)
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.03


## Phái đàn tranh: sóng âm bay từ đàn ra (chien_dau/song_am_bay.gd).
## Nữ: J một luồng sóng lớn, JJ sóng mạnh hơn, JJJ chơi dồn xả liên tiếp năm luồng so le,
##     phản công là bức sóng lớn xuyên thấu.
## Nam: J / JJ sóng mảnh bay nhanh và xa, JJJ đập đàn cho hàng gai đất chạy xa bằng tầm bắn thường,
##     phản công ba luồng xuyên thấu.
func _dan_song_am(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.2 if don == 1 else 1.0)
	var goc := position + n * 0.6
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	var kieu := {"anh": "tho_dan_song_nam", "toc": 22.0, "tam_xa": 10.0, "ban_kinh": 0.7}
	if dan_tranh == "nu":
		kieu = {"anh": "tho_dan_song_nu", "toc": 15.0, "tam_xa": 8.5, "ban_kinh": 0.95, "day": 8.0 if don == 1 else 6.0}
	if bo and not la_phan:
		if dan_tranh == "nu":
			_xa_song_am(n, sat * 0.6, 5, false, kieu)
		else:
			tran.gai_dat_tho(position + n * 0.9, n, sat, kieu.tam_xa)
	elif la_phan:
		if dan_tranh == "nu":
			tran.ban_song_am(goc, n, sat, {"anh": "tho_dan_k_song", "toc": 15.0, "tam_xa": 9.0, "ban_kinh": 1.3,
				"cao": 34 * 0.04375, "xuyen": true, "nga": true, "day": 13.0, "no_cuoi": true})
		else:
			_xa_song_am(n, sat * 0.8, 3, true, kieu)
	else:
		tran.ban_song_am(goc, n, sat, kieu.merged({"hat": hat}))
	dung = 0.03


## Đàn tranh: xả liên tiếp nhiều luồng sóng âm (hình theo kieu), lệch trái phải so le.
func _xa_song_am(n: Vector3, sat: float, so: int, xuyen: bool, kieu: Dictionary) -> void:
	var ngang := n.cross(Vector3.UP).normalized()
	for i in so:
		if i > 0:
			await get_tree().create_timer(0.09, false, true).timeout
		var lech := 0.0 if i == 0 else (0.3 if i % 2 == 1 else -0.3)
		tran.ban_song_am(position + n * 0.6 + ngang * lech, n, sat, kieu.merged({"xuyen": xuyen, "nga": xuyen}))


func _chieu(delta: float) -> void:
	van = van.move_toward(Vector3.ZERO, 50.0 * delta)
	var hang: int = 9 + THE[huong]
	var dn: Dictionary = cb.DON[hang]
	# Thả kiếm sớm để kiếm chạm đất đúng lúc đao quật xuống
	var t := 0.0
	for i: int in dn.trung:
		t += dn.gio[i]
	t_chieu += delta
	if chieu_rieng == "thuy_long":
		# Rồng bay ra đúng lúc ngọc đâm tới
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.tha_thuy_long(position, ngam, huong, ngam.x > 0.0, sat_thuong_chieu * 0.6)
	elif chieu_rieng == "hoa_long":
		# Cột lửa chạy dọc đất đúng lúc đao chém xuống
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.hoa_long(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "son_ha":
		# Đàn vừa đập xuống thì bức sóng âm lớn bay ra
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.song_lon_tho(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "thien_am":
		# Tay vừa chỉ lên trời thì trận đồ hiện ở chỗ địch, cột sóng âm giáng xuống đúng lúc tay chỉ tới
		if not da_trung and t_chieu >= t:
			da_trung = true
			var cho := position + ngam * 6.0
			if _con_dich():
				var v := dich.position - position
				v.y = 0.0
				cho = position + v.normalized() * clampf(v.length(), 2.0, 9.0) if v.length() > 0.1 else cho
			tran.thien_am_pha(cho, sat_thuong_chieu)
	elif chieu_rieng == "bach_diem":
		# Bách Điểm Thương: lúc đâm liên hoàn, bóng giáo vàng đâm tới tấp phía trước (mỗi nhịp trúng nhẹ cả vùng);
		# nhát cuối phóng cây giáo vàng khổng lồ bay xuyên cả hàng quái.
		if not da_trung and t_chieu >= 0.1 and t_chieu < t:
			nhip_ao -= delta
			if nhip_ao <= 0.0:
				nhip_ao = 0.05
				so_ao += 1
				tran.bong_giao_ao(position, ngam)
				tran.bong_giao_ao(position, ngam)
				if so_ao % 3 == 0:
					tran.dam_vung(position, ngam, 4.2, 1.1, sat_thuong_chieu * 0.08)
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.phong_giao_vang(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "kim_quang":
		# Kim Quang Kiếm Trận: vừa giơ kiếm, 8 phi kiếm vàng lần lượt hiện ra xoay quanh người;
		# đúng lúc cột sáng giáng xuống thì lần lượt lao vào quái gần nhất.
		while so_ao < 8 and t_chieu >= 0.04 + so_ao * 0.035:
			tran.phi_kiem(self, so_ao, 8, t + so_ao * 0.055 - t_chieu, sat_thuong_chieu * 0.2, ngam)
			so_ao += 1
	elif chieu_rieng == "pha_lam":
		# Phá Lâm Tiễn: tên bắn vọt lên trời, chốc sau mũi tên xanh khổng lồ cắm xuống chỗ địch,
		# gai xanh trồi lên quanh đó, dây leo trói chân mọi quái trong vòng.
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.pha_lam_tien(_dich_chieu(), sat_thuong_chieu)
	elif chieu_rieng == "moc_linh":
		# Mộc Linh Trấn: gậy cắm xuống thì cột sáng xanh giáng lên người, hai vòng rễ cây quấn dây leo
		# trồi lên lan ra xung quanh, hất tung mọi quái trong vòng.
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.moc_linh_tran(position, sat_thuong_chieu)
	elif chieu_rieng == "thuy_lao":
		# Thủy Lao: tay vừa nắm lại thì bong bóng nước nhốt các quái phía trước, nhấc lên lơ lửng rồi nổ tung
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.thuy_lao(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "bang_phong":
		# Băng Phong Toàn: quạt phẩy mạnh, cơn lốc nước băng bay ra
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.bang_phong_toan(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "khai_son":
		# Khai Sơn Phủ: rìu vừa bổ chạm đất thì đất nứt, cọc đá trồi lên ba hàng hình quạt
		if not da_trung and t_chieu >= t:
			da_trung = true
			tran.khai_son_phu(position, ngam, sat_thuong_chieu)
	elif chieu_rieng == "banh_lua":
		# Tay vừa buông thì phi tiêu bay ra, lăn tới đích (con quái đang nhắm, xa nhất 6) rồi xoáy tại chỗ
		if not da_trung and t_chieu >= t:
			da_trung = true
			var xa := 5.0
			if _con_dich():
				var v := dich.position - position
				v.y = 0.0
				xa = clampf(v.length(), 2.5, 6.0)
			phi_tieu = tran.nem_tieu4(position + ngam * 0.6, ngam, {"kieu": "banh", "xa": xa, "gio_di": 0.5,
				"gio_xoay": 0.8, "gio_ve": 0.5, "sat": sat_thuong_chieu * 0.6, "nhan_xoay": 0.3, "nhan_ve": 0.6,
				"ban_kinh": 1.3, "nga": true})
		# Giữ dáng tay vươn ra cho tới khi phi tiêu bay về tay
		if khung == cb.K_GIU[THE[huong]] and is_instance_valid(phi_tieu):
			dong_ho = 0.0
	elif not da_trung and t_chieu >= t - tran.GIO_ROI:
		da_trung = true
		tran.tha_kiem(_dich_chieu(), sat_thuong_chieu, loai_roi)
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			_de_bong(0.2, 0.25)
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung)
	_khung_vet(hang, khung)


func _dich_chieu() -> Vector3:
	return dich.position if _con_dich() else position + ngam * 3.5


func _luot(delta: float) -> void:
	# Bung nhanh rồi hãm dần, hết lướt thì chảy thẳng vào dáng chạy
	var t := clampf(dong_ho / GIO_LUOT, 0.0, 1.0)
	van = huong_luot * lerpf(19.0, toc_do_chay, t * t)
	_khung_danh(cb.HANG_LUOT, THE[huong] * 4 + mini(int(t * 4.6), 3))
	bong_mo -= delta
	if bong_mo <= 0.0:
		bong_mo = 0.06
		_de_bong(0.3, 0.0)
	if t >= 1.0:
		_doi(THUONG)


## Để lại bóng xanh của dáng hiện tại rồi tan thành bụi pixel.
func _de_bong(giay: float, tan_dau: float, mau_bong := Color(0.35, 0.7, 1.0)) -> void:
	var b := DUNG_HINH.tao(ten_combo, cb.COT, cb.HANG, false)
	if kn_anh != null:
		b.texture = kn_anh
		b.hframes = hinh_danh.hframes
		b.vframes = hinh_danh.vframes
		b.material_override.set_shader_parameter("anh", kn_anh)
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	b.frame = hinh_danh.frame
	b.flip_h = hinh_danh.flip_h
	b.material_override.set_shader_parameter("bong", 1.0)
	b.material_override.set_shader_parameter("bong_mau", mau_bong)
	tran.add_child(b)
	b.scale = hinh_danh.scale
	b.position = position + Vector3(0, hinh_danh.position.y, -0.06)
	var tw := b.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(b.material_override, "tan"), tan_dau, 1.0, giay)
	tw.tween_callback(b.queue_free)


## Bóng người mờ khi múa chiêu vũ khí (lướt xuyên): ánh màu lửa, nhạt dần đều chứ không tan thành chấm.
func _de_bong_mo(giay: float, mau_bong: Color, do_ro := 0.7) -> void:
	var b := Sprite3D.new()
	b.texture = kn_anh if kn_anh != null else hinh_danh.texture
	b.hframes = hinh_danh.hframes
	b.vframes = hinh_danh.vframes
	b.frame = hinh_danh.frame
	b.flip_h = hinh_danh.flip_h
	b.pixel_size = hinh_danh.pixel_size
	b.offset = hinh_danh.offset
	b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var vl := ShaderMaterial.new()
	vl.shader = BONG_MO
	vl.set_shader_parameter("anh", b.texture)
	vl.set_shader_parameter("bong_mau", mau_bong)
	vl.set_shader_parameter("mo", do_ro)
	b.material_override = vl
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(b)
	b.scale = hinh_danh.scale
	b.position = position + Vector3(0, hinh_danh.position.y, -0.06)
	var tw := b.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "mo"), do_ro, 0.0, giay).set_ease(Tween.EASE_IN)
	tw.tween_callback(b.queue_free)


## Quái gọi khi đánh trúng nhân vật.
func trung_don(luong: float, luc: Vector3, ai: Node3D = null) -> bool:
	# Đòn quật tới đúng lúc đang lướt cũng tính là né hoàn hảo
	if trang_thai == LUOT and not da_ne and ai != null:
		_ne_hoan_hao(ai)
		return false
	if bat_tu > 0.0 or trang_thai == CHET:
		return false
	luong *= 1.0 - minf(_tong_buff("giam_sat"), 0.8)
	mau = maxf(mau - luong, 0.0)
	# Đang múa chiêu vũ khí: giáp cứng, vẫn mất máu nhưng không bị ngắt chiêu (class Đao Hỏa nối combo không bị cắt ngang)
	if trang_thai == KY_NANG and KN.CHIEU[kn_dang].has("chuoi") and mau > 0.0:
		bat_tu = 0.4
		tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
		vl_danh.set_shader_parameter("trang", 0.6)
		create_tween().tween_method(DUNG_HINH.chinh.bind(vl_danh, "trang"), 0.6, 0.0, 0.12)
		return true
	day = luc
	bat_tu = 0.8
	nhay = 0.8
	tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
	tran.rung(0.2)
	if absf(luc.x) > 0.1:
		huong = "trai"
		hinh.flip_h = luc.x < 0.0  # quay mặt về phía quái
	_doi(CHET if mau <= 0.0 else DAU)
	vl_danh.set_shader_parameter("trang", 1.0)
	create_tween().tween_method(DUNG_HINH.chinh.bind(vl_danh, "trang"), 1.0, 0.0, 0.15)
	return true


func _dau() -> void:
	van = Vector3.ZERO
	_khung_danh(cb.HANG_NGA, 0 if dong_ho < 0.12 else 1)
	if dong_ho > 0.25:
		_doi(THUONG)


func _chet() -> void:
	van = Vector3.ZERO
	_khung_danh(cb.HANG_NGA, 0 if dong_ho < 0.15 else 2 if dong_ho < 0.45 else 3)
	if dong_ho > 2.5:
		position = cho_dau
		reset_physics_interpolation()
		mau = mau_toi_da
		kiem_khi = kiem_khi_dau
		mp = mp_toi_da
		for id: String in buff.keys():
			_bo_aura(id)
		buff.clear()
		bat_tu = 2.0
		nhay = 2.0
		huong = "xuong"
		hinh.flip_h = false
		_doi(THUONG)


func _doi(tt: int) -> void:
	trang_thai = tt
	dong_ho = 0.0
	da_trung = false
	la_phan = false
	la_tha = 0
	hinh_danh.position.x = 0.0
	if tt != DAM:
		_tan_vet_dam()
	vl_vet.set_shader_parameter("bong", 0.0)
	vl_danh.set_shader_parameter("nhuom", Color.BLACK)
	if kn_anh != null and tt != KY_NANG:
		_dat_anh_danh(null, 0)
	if tt != KY_NANG:
		mau_no_kn = Color(0, 0, 0, 0)
	if tt != CHEM:
		vet.visible = false
	if tt == THUONG:
		_dien("dung" if van.length() < 0.7 else "chay", 1.0)


func _quay(d: Vector2) -> void:
	# Đi chéo thì giữ hướng cũ, khỏi lật qua lật lại
	var ngang := absf(d.x) * (1.25 if huong == "trai" else 0.8) >= absf(d.y)
	if ngang:
		huong = "trai"
		hinh.flip_h = d.x > 0  # hình gốc quay trái, đi phải thì lật lại
	else:
		huong = "len" if d.y < 0 else "xuong"
		hinh.flip_h = false


## Quay mặt khi ra đòn. Nhân vật chỉ có đòn góc ngang thì luôn quay ngang về phía đánh.
func _quay_danh(d: Vector2) -> void:
	if not chi_ngang:
		_quay(d)
		return
	huong = "trai"
	if absf(d.x) > 0.01:
		hinh.flip_h = d.x > 0


## Hướng đang nhìn trên mặt đất.
func nhin() -> Vector3:
	match huong:
		"len": return Vector3.FORWARD
		"xuong": return Vector3.BACK
	return Vector3.RIGHT if hinh.flip_h else Vector3.LEFT


func _doc_phim() -> Vector2:
	if trang_thai == CHET:
		return Vector2.ZERO
	var d := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	d.x += float(Input.is_physical_key_pressed(KEY_D)) - float(Input.is_physical_key_pressed(KEY_A))
	d.y += float(Input.is_physical_key_pressed(KEY_S)) - float(Input.is_physical_key_pressed(KEY_W))
	return d.limit_length(1.0)


# ---------------- Kỹ năng 1..5 (docs/he_thong_ky_nang.md, dữ liệu ở ky_nang/du_lieu.gd) ----------------

func _dem_ky_nang(delta: float) -> void:
	mp = minf(mp + mp_hoi * delta, mp_toi_da)
	kn.dem_gio(delta)
	var sang := 0.0
	for id: String in buff.keys():
		buff[id].con -= delta
		if buff[id].con <= 0.0:
			buff.erase(id)
			_bo_aura(id)
			continue
		den_buff.light_color = buff[id].mau
		sang = 1.6 + 0.6 * sin(Time.get_ticks_msec() * 0.008)
	den_buff.light_energy = sang


## Bấm phím ô thứ o (0..4): đủ MP, hết hồi thì ra chiêu. Đang hồi thì giữ phím chờ như chiêu K.
func _dung_o(o: int, d: Vector2) -> void:
	var id: String = kn.thanh[o] if o < kn.thanh.size() else ""
	if id == "":
		cho_bam = ""
		tran.hien_so(position, "Ô %d trống (B)" % (o + 1), Color(0.8, 0.8, 0.85), 0.7)
		return
	if kn.hoi.has(id):
		return
	cho_bam = ""
	var du: Dictionary = KN.CHIEU[id]
	var bac: int = kn.bac(id)
	var can: float = KN.theo_bac(du.mp, bac)
	if mp < can:
		tran.hien_so(position, "Thiếu MP", Color(0.45, 0.6, 1.0), 0.8)
		return
	if trang_thai == KY_NANG:
		_de_bong(0.25, 0.0, KN.CHIEU[kn_dang].get("mau", VANG))   # huỷ đuôi chiêu cũ, nối ngay chiêu mới
	_ngam(d, maxf(du.get("tam", 0.0), 7.5))
	mp -= can
	_dem_lien(id)
	kn.hoi[id] = KN.theo_bac(du.hoi, bac)
	kn_dang = id
	_doi(KY_NANG)
	khung = 0
	t_chieu = 0.0
	var mau_kn: Color = du.get("mau", Color.WHITE)
	tran.hien_so(position + Vector3(0, 0.5, 0), du.ten, mau_kn.lightened(0.3), 0.9)
	if du.has("chuoi"):
		mau_no_kn = mau_kn
		# Chiêu vũ khí: không vẽ vòng phép, lưỡi vũ khí và vệt chém ánh màu lửa
		vl_danh.set_shader_parameter("nhuom", mau_kn * 0.22)
		vl_vet.set_shader_parameter("bong", du.get("anh_vet", 0.35))
		vl_vet.set_shader_parameter("bong_mau", mau_kn)
		if du.get("cham", false):
			tran.lam_cham()
		_vao_buoc(0)
		return
	tran.vong_phep(position, 3.0, 0.6, mau_kn)
	vl_danh.set_shader_parameter("nhuom", mau_kn * 0.5)


## Hàng hình ra chiêu theo dáng trong dữ liệu.
func _hang_ky_nang() -> int:
	match KN.CHIEU[kn_dang].get("dang", "chieu"):
		"bo": return THE[huong] * 3 + 2
		"chem": return THE[huong] * 3
	return 9 + THE[huong]


func _ky_nang(delta: float) -> void:
	if KN.CHIEU[kn_dang].has("chuoi"):
		_kn_chuoi(delta)
		return
	van = van.move_toward(Vector3.ZERO, 50.0 * delta)
	var hang := _hang_ky_nang()
	var dn: Dictionary = cb.DON[hang]
	var t := 0.0
	for i: int in dn.trung:
		t += dn.gio[i]
	t_chieu += delta
	if not da_trung and t_chieu >= t:
		da_trung = true
		vl_danh.set_shader_parameter("nhuom", Color.BLACK)
		tran.thi_trien(self, kn_dang, kn.bac(kn_dang))
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			_de_bong(0.2, 0.25, KN.CHIEU[kn_dang].get("mau", VANG))
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung)
	_khung_vet(hang, khung)


## Chiêu buff: số liệu theo bậc, dùng lại thì làm mới thời gian.
func nhan_buff(id: String, bac: int) -> void:
	var du: Dictionary = KN.CHIEU[id]
	var b := {"con": float(KN.theo_bac(du.buff.giay, bac)), "mau": du.get("mau", Color.WHITE)}
	for k: String in ["giam_sat", "tang_cong", "hut_mau"]:
		b[k] = float(KN.theo_bac(du.buff.get(k, 0.0), bac))
	buff[id] = b
	_hien_aura(id)


## Hình aura của buff (du.aura: sau = lớp sau lưng, truoc = lớp trước người; mỗi lớp anh, cot, hang, so, w, h,
## neo = điểm chân trong ô, fps; co = phóng to cả aura). Lặp mãi tới khi hết buff.
func _hien_aura(id: String) -> void:
	var du: Dictionary = KN.CHIEU[id]
	if not du.has("aura") or hinh_buff.has(id):
		return
	var ds := []
	for lop: String in ["sau", "truoc"]:
		if not du.aura.has(lop):
			continue
		var a: Dictionary = du.aura[lop]
		var s := DUNG_HINH.tao(a.anh, a.cot, a.hang, false)
		s.material_override.set_shader_parameter("phat", a.get("phat", 1.2))
		s.offset = Vector2(a.w * 0.5 - a.neo.x, a.neo.y - a.h * 0.5)
		s.scale *= float(du.aura.get("co", 1.0)) * co_nguoi
		s.position = Vector3(0, 0.02, -0.15 if lop == "sau" else 0.15)
		add_child(s)
		var so: int = a.so
		var tw := s.create_tween().set_loops()
		tw.tween_method(func(f: float) -> void: s.frame = mini(int(f), so - 1), 0.0, float(so), so / float(a.get("fps", 12.0)))
		ds.append(s)
	hinh_buff[id] = ds


func _bo_aura(id: String) -> void:
	for s: Sprite3D in hinh_buff.get(id, []):
		if is_instance_valid(s):
			s.queue_free()
	hinh_buff.erase(id)


func _tong_buff(khoa: String) -> float:
	var t := 0.0
	for b: Dictionary in buff.values():
		t += b.get(khoa, 0.0)
	return t


## quai.gd gọi trước khi trừ máu: buff tăng công, nội tại đánh quái đang cháy.
func he_so_sat(q: Node3D) -> float:
	var h := 1.0 + _tong_buff("tang_cong") + 0.08 * clampi(lien_hoan - 1, 0, 5)
	if q.dang_bi("dot"):
		for nt: Array in kn.noi_tai("danh_quai_chay"):
			h += KN.theo_bac(nt[0].tang, nt[1])
	return h


## quai.gd gọi sau khi đánh trúng: hút máu, nội tại gây hiệu ứng khi đánh.
func da_trung_quai(q: Node3D, luong: float) -> void:
	if lien_hoan > 0:
		gio_lien = GIO_LIEN
	var hut := _tong_buff("hut_mau")
	if hut > 0.0 and mau > 0.0:
		mau = minf(mau + luong * hut, mau_toi_da)
	for nt: Array in kn.noi_tai("dot_khi_danh"):
		if randf() < KN.theo_bac(nt[0].ti_le, nt[1]):
			q.gay_hieu_ung("dot", nt[0].giay, KN.theo_bac(nt[0].luc, nt[1]))


func hoi_mau(luong: float) -> void:
	if mau > 0.0:
		mau = minf(mau + luong, mau_toi_da)


## chien_dau.gd gọi khi giết quái.
func them_kinh_nghiem(n: int) -> void:
	if not kn.co_ky_nang():
		return
	var len_cap: int = kn.them_kinh_nghiem(n)
	if len_cap > 0:
		mp = mp_toi_da
		tran.vong_phep(position, 3.6, 0.9, VANG)
		tran.hien_so(position + Vector3(0, 0.6, 0), "Lên cấp %d! +%d điểm kỹ năng (B)" % [kn.cap, len_cap], VANG, 1.2)


# ---------------- Chiêu vũ khí: người tự múa chuỗi đòn (du_lieu.gd "chuoi") ----------------
# Mỗi bước là một hàng hình có sẵn trong bộ combo của nhân vật:
#   hang: j1, j2, j3 (nhát bổ nhảy), hat (hất), dam (đâm), chieu (dáng chiêu K), luot (lướt)
#   toc: chạy nhanh/chậm hơn bao nhiêu lần; tu, den: khung bắt đầu / kết thúc (cắt ngắn để nối đòn nhanh)
#   giay: (luot) lướt bao lâu; lao: tốc độ lao tới con đang nhắm (tới cách toi mét thì dừng)
#   xoay: xoay hướng chém đi bao nhiêu radian so với hướng nhắm (múa quanh người); bong: để bóng mờ suốt bước
#   sat (có thì bước này chạm): phần sát thương chiêu; trung: khung chạm (mặc định khung chạm của hàng)
#   anh, so, fps, tu_anh, den_anh, trung_anh: dáng vẽ riêng chien_dau/<combo>_<anh>.png (3 hàng ngang/xuống/lên, so khung);
#         nhân vật chưa có tệp đó thì bước này múa bằng hàng combo ở trên
#   khung_dung: người khựng bao lâu khi trúng; còn lại (vung, tam, khi, ...) xem chien_dau.gd kn_buoc


func _hang_buoc(b: Dictionary) -> int:
	var h: int = THE[huong]
	match b.get("hang", "j1"):
		"j1": return h * 3
		"j2": return h * 3 + 1
		"j3": return h * 3 + 2
		"hat": return HANG_HAT + h
		"dam": return HANG_DAM + h
		"luot": return cb.HANG_LUOT
	return 9 + h


func _vao_buoc(i: int) -> void:
	kn_buoc = i
	dong_ho = 0.0
	da_trung = false
	bong_mo = 0.0
	var b: Dictionary = KN.CHIEU[kn_dang].chuoi[i]
	kn_lap = b.get("lap", 0.0)
	kn_nhip = 0.0
	kn_lang = b.get("lang", 0.0)
	if kn_lang > 0.0:
		tran.khoang_lang(kn_lang)
	if y_danh < 0.0:
		y_danh = hinh_danh.position.y
	if b.has("nhay"):
		# bật lên không, treo đao suốt khoảng lặng, rồi bổ xuống đúng lúc chém
		var tw := hinh_danh.create_tween()
		tw.tween_property(hinh_danh, "position:y", y_danh + b.nhay, 0.16).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
		tw.tween_interval(kn_lang + 0.04)
		tw.tween_property(hinh_danh, "position:y", y_danh, 0.1).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	elif hinh_danh.position.y != y_danh:
		hinh_danh.position.y = y_danh
	# Mỗi bước nhắm lại con đang nhắm (nó có thể đã bị đánh bật đi); "giu": giữ hướng cũ (vừa lướt xuyên qua nó)
	if _con_dich() and not b.get("giu", false):
		var v := dich.position - position
		v.y = 0.0
		if v.length() > 0.1:
			ngam = v.normalized()
	if b.has("xoay"):
		ngam = ngam.rotated(Vector3.UP, b.xoay)
	_quay_danh(Vector2(ngam.x, ngam.z))
	if b.has("qua"):
		# lướt xuyên qua con đang nhắm, dừng sau lưng nó "qua" mét
		kn_goc = position
		var toi: Vector3 = (Vector3(dich.position.x, 0, dich.position.z) if _con_dich() else position + ngam * 3.0) + ngam * b.qua
		kn_diem = toi
		kn_toc_lao = clampf(position.distance_to(toi) / b.get("giay", 0.2), 8.0, 60.0)
	elif b.has("anh") and not b.has("lao") and not b.has("lap"):
		van = Vector3.ZERO   # bước đứng thế sau cú lướt: dừng hẳn, không trôi tiếp
	# Dáng vẽ riêng cho chiêu (PixelLab): có tệp cho nhân vật này thì dùng, không thì múa bằng hàng combo
	var p_anh := "res://chien_dau/%s_%s.png" % [ten_combo, b.get("anh", "")]
	_dat_anh_danh(load(p_anh) if b.has("anh") and ResourceLoader.exists(p_anh) else null, b.get("so", 0))
	khung = b.get("tu_anh", 0) if kn_anh != null else b.get("tu", 0)
	_ve_buoc(b)
	if kn_lang <= 0.0:
		_ra_don_vao(b)


## Lúc bắt đầu ra đòn của bước (ngay khi vào bước, hoặc khi hết khoảng lặng): nét mực theo đường đao, bụi gió.
func _ra_don_vao(b: Dictionary) -> void:
	if b.has("cung_vao"):
		tran.vet_dao(self, b.cung_vao)
	if b.get("bui", false):
		tran.bui_gio(position, kn_diem if b.has("qua") else position + ngam * 2.0)


## Đổi ảnh của lớp đòn đánh: tex = tấm dáng chiêu (3 hàng: ngang, xuống, lên; so cột), null = trả ảnh combo.
func _dat_anh_danh(tex: Texture2D, so: int) -> void:
	if tex == kn_anh:
		return
	kn_anh = tex
	var anh: Texture2D = tex if tex != null else anh_danh_goc
	hinh_danh.texture = anh
	hinh_danh.hframes = so if tex != null else cb.COT
	hinh_danh.vframes = 3 if tex != null else cb.HANG
	vl_danh.set_shader_parameter("anh", anh)
	var p_luoi := anh.resource_path.get_basename() + "_luoi.png"
	luoi_sang.texture = load(p_luoi) if tex != null and ResourceLoader.exists(p_luoi) else null
	luoi_sang.hframes = hinh_danh.hframes
	luoi_sang.vframes = hinh_danh.vframes
	luoi_sang.offset = hinh_danh.offset
	if luoi_sang.texture != null:
		luoi_sang.material_override.set_shader_parameter("anh", luoi_sang.texture)
	var p_khoi := anh.resource_path.get_basename() + "_khoi.png"
	vl_danh.set_shader_parameter("khoi", load(p_khoi) if ResourceLoader.exists(p_khoi) else null)


func _ve_buoc(b: Dictionary) -> void:
	if kn_anh != null:
		hinh_danh.frame = THE[huong] * hinh_danh.hframes + mini(khung, hinh_danh.hframes - 1)
		hinh_danh.flip_h = hinh.flip_h
		# lưỡi đao bừng sáng từ lúc giơ đao tới ngay sau nhát trúng
		var tr: int = b.get("trung_anh", 99)
		luoi_sang.visible = luoi_sang.texture != null and b.has("sat") and khung >= tr - 3 and khung <= tr + 1
		if luoi_sang.visible:
			luoi_sang.frame = hinh_danh.frame
			luoi_sang.flip_h = hinh_danh.flip_h
		vl_danh.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
		# Vệt chém lửa vẽ theo nét của game (lớp vet của hàng combo ghi trong bước), canh cho khung chạm trùng nhau
		vet.visible = false
		if b.get("hang", "luot") != "luot":
			var hang := _hang_buoc(b)
			var dn: Dictionary = cb.DON[hang]
			var i: int = khung - b.get("trung_anh", 8) + dn.trung
			if i >= 0 and i < dn.vet.size() and dn.vet[i]:
				vet.visible = true
				vet.frame = hang * cb.COT + i
				vet.flip_h = hinh.flip_h
				vet.position.z = 0.04 if dn.truoc else -0.04
		return
	if b.get("hang", "") == "luot":
		_khung_danh(cb.HANG_LUOT, THE[huong] * 4 + mini(khung, 3))
		vet.visible = false
		return
	var hang := _hang_buoc(b)
	_khung_danh(hang, khung)
	_khung_vet(hang, khung)


func _kn_chuoi(delta: float) -> void:
	var du: Dictionary = KN.CHIEU[kn_dang]
	var b: Dictionary = du.chuoi[kn_buoc]
	var mau_kn: Color = du.get("mau", VANG)
	if kn_lang > 0.0:   # khoảng lặng: giữ thế, không nhích
		kn_lang -= delta
		van = Vector3.ZERO
		dong_ho = 0.0   # đồng hồ khung đứng yên trong lúc lặng
		_ve_buoc(b)
		if kn_lang <= 0.0:
			tran.chop_man(Color(1, 0.95, 0.85), 0.25)   # bừng lại đúng lúc rút đao
			_ra_don_vao(b)
		return
	var co_anh := kn_anh != null
	var luot: bool = not co_anh and b.get("hang", "") == "luot"
	var dn: Dictionary = {} if luot or co_anh else cb.DON[_hang_buoc(b)]
	var trung: int = b.get("trung_anh", 8) if co_anh else b.get("trung", 2 if luot else dn.trung)
	var het: int = mini(b.get("den_anh", 99), hinh_danh.hframes - 1) if co_anh else 3 if luot else mini(b.get("den", dn.gio.size() - 1), dn.gio.size() - 1)
	var toc: float = b.get("toc", 1.0)
	# Lao tới con đang nhắm rồi phanh gấp khi tới sát
	var lao: float = b.get("lao", 0.0)
	var dang_lao := lao > 0.0 and (luot or khung <= trung)
	var da_toi := false
	if b.has("qua"):
		var vq := kn_diem - position
		vq.y = 0.0
		if vq.length() <= kn_toc_lao * delta + 0.05:
			dang_lao = false
			da_toi = true
			van = Vector3.ZERO
		lao = kn_toc_lao
	elif dang_lao and _con_dich():
		var v := dich.position - position
		v.y = 0.0
		if v.length() <= b.get("toi", 1.4) + van.length() * delta:
			dang_lao = false
			da_toi = true   # tới sát rồi: phanh gấp, không trượt qua quái
		elif v.length() > 0.1:
			ngam = v.normalized()   # quái chạy thì lao theo
	if b.has("qua") and dang_lao:
		van = ngam * lao   # lướt xuyên: tốc độ đều, không trôi
	else:
		van = van.move_toward(ngam * lao if dang_lao else Vector3.ZERO, (400.0 if dang_lao else 900.0 if da_toi else 70.0) * delta)
	# Lốc xoáy: múa lặp trong "lap" giây, vừa xoay vừa tiến (bấm hướng để lái), cứ "nhip" giây chém trúng một lần
	if kn_lap > 0.0:
		kn_lap -= delta
		var bam := _doc_phim()
		if bam.length() > 0.2:
			ngam = ngam.slerp(Vector3(bam.x, 0, bam.y).normalized(), minf(6.0 * delta, 1.0))
		elif _con_dich():
			var v2 := dich.position - position
			v2.y = 0.0
			if v2.length() > 1.0:
				ngam = ngam.slerp(v2.normalized(), minf(3.0 * delta, 1.0))
		van = ngam * b.get("di", 0.0)
		kn_nhip -= delta
		if kn_nhip <= 0.0 and b.has("sat"):
			kn_nhip = b.get("nhip", 0.2)
			tran.kn_buoc(self, kn_dang, kn.bac(kn_dang), b)
	if dang_lao or b.get("bong", false):
		bong_mo -= delta
		if bong_mo <= 0.0:
			bong_mo = 0.035
			_de_bong_mo(0.28, mau_kn)
	while true:
		var gio: float = (1.0 / b.get("fps", 16.0) if co_anh else b.get("giay", 0.2) / 4.0 if luot else dn.gio[khung]) / toc
		# Lấy đà rõ ("da": các khung trước nhát chém chậm lại, khung ngay trước giữ lâu hơn), rồi vung thật nhanh
		if b.has("da") and kn_lap <= 0.0:
			if khung < trung - 2:
				gio *= b.da
			elif khung == trung - 2:
				gio *= b.da * 1.8
			elif khung < trung:
				gio *= 0.5
		if dong_ho < gio:
			break
		dong_ho -= gio
		if khung >= het and kn_lap > 0.0:
			khung = b.get("tu_anh", 0) if co_anh else b.get("tu", 0)   # còn lốc: múa lại vòng xoay
			continue
		if khung >= het:
			if kn_buoc + 1 < du.chuoi.size():
				_vao_buoc(kn_buoc + 1)
				return
			_de_bong(0.2, 0.25, mau_kn)
			gio_lien = maxf(gio_lien, 1.5)
			_doi(THUONG)
			return
		khung += 1
		if khung == trung - 1 and b.has("nhich"):
			van += ngam * b.nhich   # bước dồn người tới theo nhát vung
		if khung == trung and b.has("sat") and not da_trung and not b.has("lap"):
			da_trung = true
			if tran.kn_buoc(self, kn_dang, kn.bac(kn_dang), b) > 0:
				dung = b.get("khung_dung", 0.06)   # người khựng lại khi lưỡi đao ăn vào thịt
	_ve_buoc(b)

## Đang ở bước cuối của chiêu vũ khí và nhát chém đã ra: bấm J hay chiêu khác thì huỷ đuôi chiêu, nối ngay.
func _kn_huy_duoc() -> bool:
	if trang_thai != KY_NANG or not KN.CHIEU[kn_dang].has("chuoi"):
		return false
	var du: Dictionary = KN.CHIEU[kn_dang]
	return kn_buoc == du.chuoi.size() - 1 and da_trung and kn_lap <= 0.0 and du.get("huy", true)


## Đếm liên hoàn khi ra chiêu: còn trong cửa sổ thì cộng, không thì bắt đầu lại.
func _dem_lien(id: String) -> void:
	if gio_lien > 0.0 and lien_hoan > 0:
		lien_hoan += 1
	else:
		lien_hoan = 1
		chuoi_lien.clear()
	chuoi_lien.append(id)
	gio_lien = GIO_LIEN
	if lien_hoan >= 2:
		tran.hien_lien_hoan(self, lien_hoan)


## Chuỗi đỉnh của class Đao Hỏa đã ra đủ theo thứ tự (Huyền Hỏa → Thăng Long → Thiên Hỏa Lạc → Tam Muội) trong một liên hoàn.
func lien_du() -> bool:
	# chuỗi đỉnh của mỗi class: chiêu ô 1, 3, 4, 5 (KHOI_DAU); class chưa có thì theo Hỏa Đao / Hỏa Tiêu
	var k: Array = KN.KHOI_DAU.get(bo_hinh, [])
	var dinh: Array = [k[0], k[2], k[3], k[4]] if k.size() >= 5 else CHUOI_DINH_TIEU if tieu4 else CHUOI_DINH
	var i := 0
	for id: String in chuoi_lien:
		if i < dinh.size() and id == dinh[i]:
			i += 1
	return i >= dinh.size()