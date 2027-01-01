extends CharacterBody3D
## Nhân vật chính: mũi tên/WASD đi, Shift bật / tắt chạy nhanh, J chém, K chiêu, L lướt né, 1-5 chiêu của phái (tốn chân khí), N lên / xuống ngựa.
## Giữ J gồng rồi thả ra kiếm khí; J-J-K hất tung quái; đang lướt bấm J thì đâm xuyên.
## Tab khoá / đổi con quái đang nhắm, Q bỏ khoá.

@export var toc_do_di := 3.5
@export var toc_do_chay := 6.5
@export var toc_do_ngua := 10.5       # cưỡi ngựa phi
## Giới hạn vùng được đi trên bản đồ (x, z).
@export var gioi_han_min := Vector2(-17, -12)
@export var gioi_han_max := Vector2(17, 12)
@export_group("Đánh nhau")
@export var mau_toi_da := 1000.0      # máu, sát thương, sat_thuong_chieu, sat_kiem_khi: tinh_chi_so() tính lại theo cấp và điểm (nhan_vat/tu_vi.gd)
@export var sat_thuong := 120.0
@export var tam_chem := 2.8
@export var sat_thuong_chieu := 400.0
@export var noi_luc_k := 25.0         # chân khí (thanh xanh) tốn mỗi lần tung chiêu K
@export var noi_luc_chem := 2.0       # chân khí hồi mỗi con trúng đòn 1, 2 (đòn 3 gấp đôi)
@export var noi_luc_ne := 10.0        # chân khí hồi khi né hoàn hảo
@export var noi_luc_toi_da := 100.0
@export var noi_luc_hoi := 5.0        # chân khí tự hồi mỗi giây
@export var cho_chieu := 1.2
@export var cho_luot := 0.8
@export var sat_kiem_khi := 240.0      # kiếm khí bay khi gồng vừa, gồng đầy gấp đôi
@export var nhan_hat := 1.5           # hất tung
@export var nhan_dam := 1.5           # lướt đâm
@export var nhan_phan_cong := 3.0     # phản công mạnh gấp mấy
@export var gio_phan_cong := 1.4      # né xong còn bao lâu để phản công

## Các nhân vật chơi được: [ảnh đi/đứng/chạy, bản đồ khối, tên ảnh đòn đánh trong chien_dau/].
## Bấm F2 trong game để đổi qua lại. Chỉ gồm 20 nhân vật của 10 phái; các bản thử cũ (goc, bach_y, nu_024) đã bỏ khỏi danh sách.
const BO_HINH := {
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
var bo_hinh := "kim_giao"
## Tỉ lệ riêng từng nhân vật cho mọi người đứng cao, to đầu như nhau (11/12/2026).
## Kim, Mộc, Thủy làm trước nên vẽ nhỏ hơn Hỏa, Thổ khoảng 15%. Ai không có tên ở đây giữ 1.0.
const CO_NGUOI := {
	"kim_giao_nu": 0.96, "moc_cung_nu": 0.90, "moc_gay": 0.97,
	"thuy_truong": 1.15, "thuy_truong_nu": 1.0, "thuy_quat": 1.14, "thuy_quat_nam": 1.0,
	"hoa_dai_dao": 1.10, "hoa_dai_dao_nu": 1.03, "hoa_tieu4": 1.14, "hoa_tieu4_nam": 0.84,
	"tho_riu": 1.04, "tho_riu_nu": 1.12, "tho_dan_nam": 0.91, "tho_dan_nu": 1.02,
}
## Đo lại 28/12/2026 theo đỉnh đầu và chân mày, bỏ qua mũ miện, búi tóc (tools/xem_phoi.py hang): đỉnh đầu ai cũng cao 60-68 điểm, mày 44-50.
## Cỡ người lúc duyệt bộ chiêu 1-5: ai đổi cỡ nhiều thì khai ở đây để hiệu ứng chiêu phóng theo cùng một tỉ lệ (chieu_truong_chung.gd).
const CO_CHIEU := {"hoa_dai_dao": 1.0, "hoa_tieu4": 1.05, "tho_riu_nu": 1.08}
## 8 người Kim/Mộc vẽ lại (14/12/2026): cả hình đi lẫn hình đánh đã đúng cỡ chung, phóng 1.0 (trước đây hình đánh còn giữ hệ số
## của bộ cũ nên cứ đánh là to lên 15-22%). CO_DI: chỉ khai khi hình đi cần hệ số khác hình đánh.
const CO_DI := {}
## Bộ hình thay tạm lúc đang có hiệu lực buff: rìu nữ mặc Kim Ngưu Giáp (tools/ghep_rnu_giap.py).
const BO_GIAP := {
	"tho_riu_nu": ["res://nhan_vat/tho_riu_nu_giap_di_chuyen.png", "res://nhan_vat/tho_riu_nu_giap_di_chuyen_khoi.png", "tho_riu_nu_giap_combo"],
}
var co_nguoi := 1.0
## Mỗi hướng được vẽ riêng nên to nhỏ lệch nhau 5-10% và có hướng bị nhấc khỏi đất: bảng chỉnh từng hướng (tools/co_huong.py).
const CO_HUONG := preload("res://nhan_vat/co_huong.gd")
const CONG_TAC := preload("res://chien_dau/cong_tac.gd")
## Hạ một điểm ảnh bằng cách nhích hình về phía máy quay (máy nghiêng 33 độ), để mặt đất không cắt mất chân.
const HA := 0.04375 * 1.54
var goc_danh := 1.716
const O := 72  # mỗi khung hình 72x72 pixel
const KIEU := ["dung", "di", "chay"]
const HUONG_TEN := ["len", "xuong", "trai"]
## Hai hướng chéo (chéo phải là lật gương) cho đứng / đi / chạy / cưỡi ngựa. Đòn đánh thường (J, JJ, JJJ, hất tung, gồng, lướt đâm) cũng chéo
## nếu có chien_dau/<bộ>_combo_cheo.png (tools/don_cheo.py) và công tắc chien_dau/cong_tac.gd đang bật; K và chiêu 1-5 vẫn theo ba hướng trên.
## Nhân vật nào có nhan_vat/<bộ>_di_chuyen_8h.png thì tự có đi chéo (tools/di_cheo.py, tools/cuoi_cheo.py), chưa có thì đi như cũ.
const CHEO_TEN := ["cheo_xuong", "cheo_len"]
const CHEO_TOI := 0.42     # đang đi thẳng: lệch quá mức này (tỉ lệ cạnh ngắn / cạnh dài) mới quay chéo
const CHEO_THOI := 0.30    # đang đi chéo: còn dưới mức này mới quay thẳng lại
const CHEO_GIU := 0.08     # buông hai phím không đều tay thì vẫn đứng lại ở hướng chéo
const SO_KHUNG := [8, 8, 8]
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const THE := {"trai": 0, "xuong": 1, "len": 2}
const GIO_LUOT := 0.26
const HANG_HAT := 12   # hàng hất tung trong combo.png
const HANG_DAM := 15   # hàng đâm
const GIO_GONG := [0.4, 1.0]  # gồng bao lâu thì lên mức 1, mức 2
const TOC_DAM := 26.0
const VANG := Color(1.0, 0.8, 0.3)
const CHO_NOI := 0.35  # nghỉ lâu hơn thế này thì combo về đòn 1
const CHONG := 0.25                   # gần hơn chừng này (m) coi như đứng chồng lên nhau
const GIO_GIU := 3.0   # thôi đánh bấy nhiêu giây thì thôi nhớ con đang nhắm
const GOC_GIU := 0.7   # đang bấm hướng: con đang nhắm lệch quá 45 độ thì tìm con khác
const TAM_KHOA := 12.0 # Tab chọn được quái trong khoảng này
const BO_KHOA := 16.0  # con đang nhắm chạy xa quá thì thôi

const KN := preload("res://chien_dau/ky_nang.gd")
const LUC_GOC := 100.0      # chân khí khi mặc bộ môn phái
const TB := preload("res://trang_bi/trang_bi.gd")      # đồ đang mặc: hình ghép + chỉ số
const VD := preload("res://chien_dau/ve_cung_doc.gd")
const LOI_THUONG := preload("res://chien_dau/loi_thuong.gd")

enum { THUONG, CHEM, CHIEU, LUOT, DAU, CHET, GONG, DAM, KY_NANG, KEO }      # KEO: được bé con kéo ra chỗ an toàn

var huong := "xuong":
	set(v):
		huong = v
		cheo = ""       # đổi hướng đánh / bị đánh / qua cổng thì thôi quay chéo
var cheo := ""            # đang quay chéo: cheo_xuong, cheo_len; rỗng = quay thẳng
var co_cheo := false      # bộ hình đang dùng có hướng chéo không
var ngua_cheo := false
var gio_thang := 0.0      # đã bấm phím thẳng bao lâu kể từ lúc thôi bấm chéo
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
var giu_dich := 0.0       # đánh xong còn giữ con đang nhắm bao lâu
var khoa: Node3D          # con quái người chơi tự chọn (Tab): đòn nào cũng nhắm nó khi còn trong tầm
var da_chon: Array[Node3D] = []   # các con Tab đã đi qua, để bấm tiếp thì sang con chưa chọn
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
var mau := 1000.0
var hoi_chieu := 0.0
var noi_luc := 100.0
var hoi_kn := {}            # bộ hình -> giây hồi còn lại của 5 chiêu (đổi nhân vật không làm mới chiêu)
var be: Node3D               # Hội Nhóc của bản đồ này (ui/than_mat/viec_be.gd): bé đỡ đòn chí tử
var viec: Node3D             # phần nhiệm vụ của bản đồ này (ui/nhiem_vu/viec_nv.gd): trận của nhiệm vụ thì gục không chết
var bang_hoi_sinh: Control   # bảng chọn cách hồi sinh (ui/than_mat/bang_hoi_sinh.gd)
var ho_menh: Node3D         # áo Niết Bàn (chiêu 3 đao nữ) đang khoác: gục là tái sinh
var buff: Node3D            # rìu nam đang có Thiên Địa Quy Nhất (chien_dau/chieu_riu_nam.gd): né, chí mạng; rìu nữ đang mặc Kim Ngưu Giáp: đỡ nửa đòn, hồi máu
var he_toc := 1.0           # đi, chạy nhanh gấp mấy
var he_giay := 1.0          # thêm tốc độ của giày
var he_thu := 1.0           # ăn đòn còn mấy phần, theo phòng thủ của đồ đang mặc
var he_danh := 1.0          # ra đòn thường nhanh gấp mấy (chiêu đang tiếp sức)
var he_sat := 1.0:          # đòn thường mạnh gấp mấy (chiêu đang tiếp sức)
	set(v):
		he_sat = v
		_tinh_cong()
var gioi_han_dai := PackedVector2Array()      # đang đấu trên đài không vuông (Đấu Trường): không ra khỏi hình này
var bao_kich := 50          # 10 = 1%
var bao_them := 0           # bạo kích thêm khi chiêu đang tiếp sức
var nhanh_nhen := 0         # 10 = đánh thường nhanh hơn 1%
var bac := false            # đang dùng bộ hình tóc bạc (<tấm>_bac.png)
var hoi_tho: Node3D         # phái Trượng: ba bọt khí trên đầu quái, vỡ thì hồi máu (chien_dau/hoi_tho.gd); phái khác: null
var mat_xoay: Node3D        # phái Quạt: quái bị cuốn quay quanh người (chien_dau/mat_xoay.gd); phái khác: null
var hoi_tieu: Node3D        # phái Tiêu: phi tiêu cắm lại trên đất, gọi về được (chien_dau/hoi_tieu.gd); phái khác: null
var dung_da: Node3D         # phái Rìu: cột đá dựng quanh mình (chien_dau/dung_da.gd); phái khác: null
var day_dan: Node3D         # phái Đàn: dây đàn buộc quái thành chuỗi (chien_dau/day_dan.gd); phái khác: null
var bien_lua: Node3D        # phái Đao: vệt lửa cháy trên đất (chien_dau/bien_lua.gd); phái khác: null
var don_giao: Node          # phái Giáo: đòn J chọc, JJ quét, JJJ chọc liên thanh (chien_dau/don_giao.gd); phái khác: null
var gay: Node3D             # phái Gậy: cây gậy sống, càng đánh trúng càng lớn (chien_dau/gay_song.gd); phái khác: null
var buff_j: Node3D          # chiêu buff tiếp sức cho đòn J, K (chiêu mới): quái trúng đòn thường thì gọi trung_j(quai)
var khien := 0.0            # lớp khiên dùng chung: đỡ được bấy nhiêu sát thương nữa
var khien_toi := 1.0        # lúc đầy nhất là bao nhiêu (để vẽ)
var khien_giay := 0.0
var khien_hinh: Node3D
var ho_the: Node3D          # chiêu đang che chắn (khiên Long Quy của đàn nam): đỡ bớt đòn, không bị đánh khựng
var san_cu := 0.0            # mặt sàn đã báo cho hình
var chieu_nay: Node3D       # chiêu 1-5 đang ra (chien_dau/chieu_<nv>.gd)
var cho_lai := {}           # ô chiêu -> chiêu đang đợi bấm lần nữa (Kiếm 1: vụt về chỗ kiếm), không tốn chân khí, không phải đợi hồi
var cao_kn := 0.0           # độ cao hình của chiêu 1-5 lúc đứng đất
var ten_dang := "combo"     # tấm hình đòn đang gắn trên hinh_danh
var hoi_luot := 0.0
var cho_dau := Vector3.ZERO
var cb_cheo := {}            # đòn thường hướng chéo (chien_dau/<tên>_cheo.gd); rỗng = nhân vật chưa có, đánh chéo thì quay ngang / dọc
var tam_cheo := false       # hinh_danh đang gắn tấm đòn chéo
var cb: Dictionary          # giờ từng khung các đòn của nhân vật đang chơi (chien_dau/<tên>.gd)
var ten_combo := "combo"
var chi_ngang := false      # đòn đánh chỉ vẽ góc ngang: đánh luôn quay ngang
var truong := ""            # pháp sư trượng nước (Thủy trượng làm lại): đánh xa bằng phép nước
var giu_k := 0.0            # K Thủy trượng: còn giữ dáng chĩa trượng bao lâu sau khi thả phép
var ban_xa := false         # cung thủ: J bắn tên, không lao tới chém
var anh_khi := "kiem_khi"   # hình luồng khí khi gồng xong thả J
var loai_roi := "kiem"      # chiêu K: kiem, ten (mưa tên), moc (cọc mộc), thuy (giọt nước), hoa (cầu lửa), tieu (mưa phi tiêu)
var giat := Vector2.ZERO    # hình người lùi lại bấy nhiêu mét trên màn, trả về dần
var kieu_dan := {}          # hình bay riêng cho đòn bắn xa (vd phi tiêu lửa): anh, anh_to, mau
var chieu_rieng := ""         # chiêu K riêng của phái (thuy_long, hoa_long, banh_lua); rỗng = thả vật từ trời (tha_kiem)
var tieu4 := false          # nữ phi tiêu 4 cánh: J ném phi tiêu bay như boomerang (chien_dau/tieu4_bay.gd)
var phi_tieu: Node3D        # phi tiêu của chiêu K đang bay, giữ dáng chờ nó về
var hoa_cho: Node3D         # đàn nữ: búp hoa đang nở ở tay, chờ nhịp vung
var dan_troi: Node3D        # đàn trời của chiêu K phái đàn tranh, chờ nhịp vung tay cuối
var nhip_ao := 0.0          # chiêu K bách điểm: đếm giờ tới bóng giáo ảo kế tiếp
var so_ao := 0
var dan_tranh := ""         # phái đàn tranh: "nu" (sóng âm nặng, JJJ gai đất) / "nam" (sóng âm nhanh, JJJ xả liên hồi)
var mau_khi := Color(0.25, 0.75, 1.3)   # màu ánh lên người lúc gồng
var tran: Node3D          # chien_dau.gd tự gán
var du_day: Node3D        # đang nắm dây đu (canh/day_du.gd): dây lo việc đưa người đi, tới bờ thì thả

@onready var hinh: AnimatedSprite3D = $Hinh
## Cưỡi ngựa (13/12): ảnh nhan_vat/<bộ>_cuoi_ngua.png, ô 160x176, 6 hàng (dung/phi x len/xuong/trai), 8 khung.
## Người cưỡi đã phóng theo CO_NGUOI lúc làm ảnh (tools/cuoi_ngua_game.py) nên ngựa luôn cùng một cỡ.
const NGUA_O := Vector2i(160, 176)
const NGUA_DAT := 166.0        # hàng điểm ảnh của mặt đất (chân ngựa) trong ô
var cuoi := false
var chay_nhanh := false      # Shift bấm một cái là bật, bấm nữa là tắt; giữ qua các bản đồ (ChuyenCanh.chay_nhanh)
var hinh_ngua: AnimatedSprite3D
var hinh_danh: Sprite3D
var vet: Sprite3D
var vl_danh: ShaderMaterial
var vl_vet: ShaderMaterial


func _ready() -> void:

	collision_layer = 2
	collision_mask = 1
	add_to_group("nhan_vat")
	cho_dau = position
	TV.nap()
	tinh_chi_so()
	mau = mau_toi_da
	noi_luc = noi_luc_toi_da
	# Ô 150x150, chân ở (75, 112): cao 1.716 thì chân trùng với hình đi.
	hinh_danh = DUNG_HINH.tao("combo", 1, 1, true)
	hinh_danh.visible = false
	add_child(hinh_danh)
	vl_danh = hinh_danh.material_override
	vet = DUNG_HINH.tao("combo_vet", 1, 1, false)
	vet.position.y = 1.716
	vet.visible = false
	add_child(vet)
	vl_vet = vet.material_override
	vl_vet.set_shader_parameter("phat", 1.15)
	hinh_ngua = AnimatedSprite3D.new()
	hinh_ngua.pixel_size = hinh.pixel_size
	hinh_ngua.texture_filter = hinh.texture_filter
	hinh_ngua.material_override = (hinh.material_override as ShaderMaterial).duplicate()
	hinh_ngua.scale = Vector3(0.88, 1.05, 1.0)
	hinh_ngua.position.y = (NGUA_DAT - NGUA_O.y / 2.0) * hinh.pixel_size * 1.05
	hinh_ngua.visible = false
	add_child(hinh_ngua)
	var nho := get_node_or_null("/root/ChuyenCanh")      # giữ nhân vật đang chọn + đang cưỡi khi sang bản đồ khác
	if nho and nho.get("bo_hinh") and BO_HINH.has(nho.bo_hinh):
		bo_hinh = nho.bo_hinh
	_nap_hinh(bo_hinh)
	mau = mau_toi_da
	noi_luc = noi_luc_toi_da
	hinh.play("dung_xuong")
	if nho and nho.get("cuoi"):
		len_ngua()
	if nho:
		chay_nhanh = nho.get("chay_nhanh") == true


## Cắt ảnh thành 9 animation: dung_len, dung_xuong, dung_trai, di_len, ...
var san_kn: Array = []      # hình của 5 chiêu 1-5, nạp sẵn ở luồng phụ để lần ra chiêu đầu không khựng


func _nap_hinh(ten_bo: String) -> void:
	bo_hinh = ten_bo
	_tinh_cong()
	bac = false
	cheo = ""
	for d in san_kn:      # nhận hình của bộ trước rồi thả ra
		ResourceLoader.load_threaded_get(d)
	san_kn.clear()
	if KN.BO.has(ten_bo) and DisplayServer.get_name() != "headless":
		var tam = KN.BO[ten_bo].ra.TAM      # bộ thường: bảng tên tấm -> (cột, hàng); côn nam / côn nữ: mảng tên tấm
		var nguoi_kn: Array = [] if not _tam_rieng() else range(1, 6).map(func(i: int) -> String: return "%s_kn%d" % [ten_bo, i])
		for ten in (tam.keys() if tam is Dictionary else tam) + nguoi_kn:
			var d := "res://chien_dau/%s.png" % ten
			if ResourceLoader.load_threaded_request(d) == OK:
				san_kn.append(d)
	_nap_tam(BO_HINH[ten_bo])
	_nap_ky_nang()
	don = 0
	if is_instance_valid(don_giao):
		don_giao.queue_free()
	don_giao = null
	if cb.has("GIAO"):
		don_giao = load("res://chien_dau/don_giao.gd").new()
		don_giao.nguoi = self
		add_child(don_giao)
	if is_instance_valid(gay):
		gay.queue_free()
	gay = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("gay_song"):
		gay = preload("res://chien_dau/gay_song.gd").new()
		gay.nguoi = self
		add_child(gay)
	if is_instance_valid(hoi_tho):
		hoi_tho.queue_free()
	hoi_tho = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("hoi_tho"):
		hoi_tho = load("res://chien_dau/hoi_tho.gd").new()
		hoi_tho.nguoi = self
		add_child(hoi_tho)
	if is_instance_valid(mat_xoay):
		mat_xoay.queue_free()
	mat_xoay = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("mat_xoay"):
		mat_xoay = load("res://chien_dau/mat_xoay.gd").new()
		mat_xoay.nguoi = self
		add_child(mat_xoay)
	if is_instance_valid(bien_lua):
		bien_lua.queue_free()
	bien_lua = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("bien_lua"):
		bien_lua = load("res://chien_dau/bien_lua.gd").new()
		bien_lua.nguoi = self
		add_child(bien_lua)
	if is_instance_valid(hoi_tieu):
		hoi_tieu.queue_free()
	hoi_tieu = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("hoi_tieu"):
		var ht: Variant = KN.BO[ten_bo].hoi_tieu      # true, hoặc đường dẫn bản khác đang cất kho
		hoi_tieu = load(ht if ht is String else "res://chien_dau/hoi_tieu.gd").new()
		hoi_tieu.nguoi = self
		add_child(hoi_tieu)
	if is_instance_valid(dung_da):
		dung_da.queue_free()
	dung_da = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("dung_da"):
		dung_da = load("res://chien_dau/dung_da.gd").new()
		dung_da.nguoi = self
		add_child(dung_da)
	if is_instance_valid(day_dan):
		day_dan.queue_free()
	day_dan = null
	if KN.BO.has(ten_bo) and KN.BO[ten_bo].has("day_dan"):
		day_dan = load("res://chien_dau/day_dan.gd").new()
		day_dan.nguoi = self
		add_child(day_dan)
	_nap_ngua()
	tinh_chi_so(true)


## Vừa mặc hoặc tháo một món: đổi hình (tấm đang dùng) và tính lại chỉ số.
func doi_do() -> void:
	if not bac and not (is_instance_valid(buff) and buff.has_method("do_bot")):      # đang tóc bạc, đang khoác Kim Ngưu Giáp thì lúc hết chiêu tự nạp lại
		_nap_tam(BO_HINH[bo_hinh])
	TB.giu_tam(bo_hinh)
	tinh_chi_so(true)


## Nạp hình đi lại và bộ đòn đánh từ một dòng của BO_HINH hoặc BO_GIAP.
func _nap_tam(b: Array) -> void:
	var ten_bo := bo_hinh
	var goc := String(b[0]).trim_suffix(".png")
	co_cheo = not bac and ResourceLoader.exists(goc + "_8h.png")      # bản tóc bạc, bản mặc giáp chỉ có 3 hướng
	if not co_cheo:
		cheo = ""
	var ghep: Array = TB.hinh(ten_bo) if co_cheo and goc == String(BO_HINH[ten_bo][0]).trim_suffix(".png") else []      # đang mặc đồ khác bộ môn phái: tấm ghép áo + mũ
	var anh: Texture2D = ghep[0] if ghep else (load(goc + "_8h.png") if co_cheo else _tam_bac(goc))
	# Ô vuông, 9 hàng. Ô 72 (chân ở 36,68) hoặc ô to hơn với chân cách tâm ô đúng 32 pixel (ô 112: chân ở 56,88).
	# Bản 8 hướng: 9 hàng đầu y như cũ, thêm 6 hàng (đứng, đi, chạy x chéo xuống, chéo lên).
	var o: int = anh.get_height() / (15 if co_cheo else 9)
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
				khung_anh.region = Rect2((i % 8 if ghep and k == 2 else i) * o, (k * 3 + h) * o, o, o)      # tấm ghép: chạy chỉ có 8 khung
				bo.add_frame(ten, khung_anh)
		for h: int in (2 if co_cheo else 0):
			var ten: String = KIEU[k] + "_" + CHEO_TEN[h]
			bo.add_animation(ten)
			bo.set_animation_speed(ten, [6.0, 12.0, 17.0][k] * so / 8.0)
			for i: int in so:
				var khung_anh := AtlasTexture.new()
				khung_anh.atlas = anh
				khung_anh.region = Rect2((i % 8 if ghep and k == 2 else i) * o, (9 + k * 2 + h) * o, o, o)
				bo.add_frame(ten, khung_anh)
	var dang := String(hinh.animation)
	var khung_cu := hinh.frame
	hinh.sprite_frames = bo
	var vl: ShaderMaterial = hinh.material_override
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", ghep[1] if ghep else (load(goc + "_8h_khoi.png") if co_cheo else load(b[1])))
	# Phóng to / thu nhỏ quanh chân (chân đứng ở mặt đất nên chỉ cần nhân độ cao tâm hình)
	co_nguoi = CO_NGUOI.get(ten_bo, 1.0)
	var co_di: float = CO_DI.get(ten_bo, co_nguoi)
	for sp: SpriteBase3D in [hinh_danh, vet]:
		sp.scale = Vector3(0.88, 1.05, 1.0) * co_nguoi
	hinh.scale = Vector3(0.88, 1.05, 1.0) * co_di
	vet.position.y = 1.716 * co_nguoi
	# Bộ đòn đánh của nhân vật này
	ten_combo = b[2]
	cb = load("res://chien_dau/%s.gd" % ten_combo).get_script_constant_map()
	var p_cheo := "res://chien_dau/%s_cheo" % ten_combo
	cb_cheo = load(p_cheo + ".gd").get_script_constant_map() if CONG_TAC.DANH_8_HUONG and co_cheo and ResourceLoader.exists(p_cheo + ".png") else {}
	_giu_cheo = [load(p_cheo + ".png"), load(p_cheo + "_khoi.png")] if not cb_cheo.is_empty() else []
	chi_ngang = cb.get("CHI_NGANG", false)
	ban_xa = cb.get("BAN_XA", false)
	truong = cb.get("TRUONG", "")
	anh_khi = cb.get("KHI", "kiem_khi")
	loai_roi = cb.get("ROI", "kiem")
	kieu_dan = {"anh": "tieu_bay", "anh_to": "tieu_khi", "mau": Color(1.0, 0.55, 0.25)} if cb.get("TIEU", false) else {}
	if VD.CUNG.has(bo_hinh):      # cung thủ: mũi tên đang cầm, kéo vệt nhựa (ve_cung_doc.gd)
		kieu_dan = {"cung": true}
	chieu_rieng = cb.get("CHIEU", "")
	tieu4 = cb.get("TIEU4", false)
	dan_tranh = cb.get("DAN", "")
	mau_khi = cb.get("MAU", Color(0.25, 0.75, 1.3))
	if trang_thai != KY_NANG:      # đang ra chiêu 1-5 thì xong chiêu mới gắn tấm đòn
		_gan_tam(ten_combo, cb.COT, cb.HANG)
	# Lớp hiệu ứng đòn: nhân vật có ảnh riêng <combo>_vet.png thì dùng, không thì dùng vệt chém chung.
	var p_vet := "res://chien_dau/%s_vet.png" % ten_combo
	var anh_vet: Texture2D = load(p_vet if ResourceLoader.exists(p_vet) else "res://chien_dau/combo_vet.png")
	vet.texture = anh_vet
	vl_vet.set_shader_parameter("anh", anh_vet)
	vet.hframes = cb.COT
	vet.vframes = cb.HANG_VET
	vet.visible = false
	if bo.has_animation(dang):
		hinh.play(dang)
		hinh.frame = khung_cu
	elif dang != "":             # đang quay chéo mà bộ hình mới không có hướng chéo
		hinh.play("dung_" + huong)


const VET_MUC := preload("res://chien_dau/hoa_dai_dao_vet_muc.gd")

## Đổi vệt cam vẽ liền trong khung đòn của Chu Dã thành nét mực đen (chiêu mới phái Đao gọi mỗi nhịp; bat = false: trả lại).
func phu_vet(bat: bool) -> void:
	var i: int = VET_MUC.KHUNG.find(hinh_danh.frame) if bat and ten_dang == "hoa_dai_dao_combo" else -1
	if i < 0:
		vl_danh.set_shader_parameter("phu_doi", Vector3.ZERO)
		return
	var o_nay := Vector2(hinh_danh.frame % hinh_danh.hframes, hinh_danh.frame / hinh_danh.hframes)
	var o_phu := Vector2(i % VET_MUC.COT, i / VET_MUC.COT)
	var doi := (o_phu - o_nay) * VET_MUC.O
	vl_danh.set_shader_parameter("phu", preload("res://chien_dau/hoa_dai_dao_vet_muc.png"))
	vl_danh.set_shader_parameter("phu_doi", Vector3(doi.x, doi.y, 1.0))


## Gắn tấm hình đòn lên người. cao_chan: ô của tấm chiêu 1-5 có chân cao hơn giữa ô bao nhiêu điểm ảnh (bỏ trống = tấm đòn thường).
func _gan_tam(ten: String, cot: int, hang: int, cao_chan := INF) -> void:
	ten_dang = ten
	tam_cheo = false
	var anh: Texture2D = load("res://chien_dau/%s.png" % ten)
	hinh_danh.frame = 0
	hinh_danh.texture = anh
	hinh_danh.hframes = cot
	hinh_danh.vframes = hang
	vl_danh.set_shader_parameter("anh", _tam_bac("res://chien_dau/" + ten))
	vl_danh.set_shader_parameter("khoi", load("res://chien_dau/%s_khoi.png" % ten))
	TB.to_ao(vl_danh, ten, anh.get_size() / Vector2(cot, hang))
	# Ô đòn đánh to hơn 150 (O_LECH điểm ảnh) thì nâng tâm hình lên cho chân vẫn chạm đất
	goc_danh = (1.716 + (0 if ten.ends_with("_cheo") else cb.get("O_LECH", 0)) * 0.04375 if cao_chan == INF else 0.0975 + cao_chan * 0.04375) * co_nguoi
	_chinh_huong(true)


## Tấm hình của lúc này: đang tóc bạc mà tấm ấy có bản bạc thì dùng bản bạc.
func _tam_bac(p: String) -> Texture2D:
	return load(p + ("_bac.png" if bac and ResourceLoader.exists(p + "_bac.png") else ".png"))


## Khoác hoặc cởi giáp (rìu nữ chiêu 2): đổi cả hình đi lại lẫn bộ đòn đánh.
func doi_giap(bat: bool) -> void:
	_nap_tam(BO_GIAP[bo_hinh] if bat else BO_HINH[bo_hinh])


## Đổi cả bộ hình sang tóc bạc hoặc trở lại. Hình đi lại phải nạp lại vì bản thường có 8 hướng, bản bạc chỉ có 3.
func doi_bac(bat: bool) -> void:
	bac = bat
	_nap_tam(BO_HINH[bo_hinh])
	vl_danh.set_shader_parameter("anh", _tam_bac("res://chien_dau/" + ten_dang))


var _giu_cheo := []         # giữ sẵn tấm đòn chéo
var _giu_anh := []          # giữ sẵn tấm chiêu 1-5 trong bộ nhớ, bấm lần đầu khỏi khựng

func _nap_ky_nang() -> void:
	_giu_anh.clear()
	if not KN.BO.has(bo_hinh):
		return
	if not hoi_kn.has(bo_hinh):
		hoi_kn[bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]
	for i in (5 if _tam_rieng() else 0):
		for duoi in ["", "_khoi"]:
			_giu_anh.append(load("res://chien_dau/%s_kn%d%s.png" % [bo_hinh, i + 1, duoi]))
	for duoi in ["", "_khoi"]:          # giữ cả tấm đòn thường: ra chiêu xong khỏi đọc lại từ đĩa
		_giu_anh.append(load("res://chien_dau/%s%s.png" % [ten_combo, duoi]))
	for ten: String in KN.BO[bo_hinh].ra.TAM:
		_giu_anh.append(load("res://chien_dau/%s.png" % ten))
	TB.giu_tam(bo_hinh)


## Nạp bộ hình cưỡi ngựa của nhân vật đang chọn (không có thì không cưỡi được).
func _nap_ngua() -> void:
	var p := "res://nhan_vat/%s_cuoi_ngua.png" % bo_hinh
	if not ResourceLoader.exists(p):
		hinh_ngua.sprite_frames = null
		if cuoi:
			xuong_ngua()
		return
	var p8 := "res://nhan_vat/%s_cuoi_ngua_8h.png" % bo_hinh
	ngua_cheo = ResourceLoader.exists(p8)
	if ngua_cheo:
		p = p8
	var anh: Texture2D = load(p)
	var so: int = anh.get_width() / NGUA_O.x
	var bo := SpriteFrames.new()
	for k in 2:
		for h in 3:
			var ten: String = ["dung", "phi"][k] + "_" + HUONG_TEN[h]
			bo.add_animation(ten)
			bo.set_animation_speed(ten, [8.0, 14.0][k])
			for i: int in so:
				var kh := AtlasTexture.new()
				kh.atlas = anh
				kh.region = Rect2(i * NGUA_O.x, (k * 3 + h) * NGUA_O.y, NGUA_O.x, NGUA_O.y)
				bo.add_frame(ten, kh)
		for h: int in (2 if ngua_cheo else 0):
			var ten: String = ["dung", "phi"][k] + "_" + CHEO_TEN[h]
			bo.add_animation(ten)
			bo.set_animation_speed(ten, [8.0, 14.0][k])
			for i: int in so:
				var kh := AtlasTexture.new()
				kh.atlas = anh
				kh.region = Rect2(i * NGUA_O.x, (6 + k * 2 + h) * NGUA_O.y, NGUA_O.x, NGUA_O.y)
				bo.add_frame(ten, kh)
	hinh_ngua.sprite_frames = bo
	var vl: ShaderMaterial = hinh_ngua.material_override
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", load(p.replace(".png", "_khoi.png")))
	hinh_ngua.play("dung_" + _mat(ngua_cheo))


func len_ngua() -> void:
	if hinh_ngua.sprite_frames == null or trang_thai != THUONG:
		return
	cuoi = true
	hinh_ngua.visible = true
	hinh_ngua.flip_h = hinh.flip_h
	hinh_ngua.play("dung_" + _mat(ngua_cheo))
	$BongChan.scale = Vector3(1.9, 1, 1.5)
	_nho_ngua()


func xuong_ngua() -> void:
	cuoi = false
	hinh_ngua.visible = false
	$BongChan.scale = Vector3.ONE
	van = van.limit_length(toc_do_chay)
	_nho_ngua()


func _doi_chay() -> void:
	chay_nhanh = not chay_nhanh
	var nho := get_node_or_null("/root/ChuyenCanh")
	if nho:
		nho.set("chay_nhanh", chay_nhanh)
	if is_instance_valid(tran):
		tran.hien_so(position + Vector3(0, 0.9, 0), "Tăng tốc" if chay_nhanh else "Đi thường", Color(0.65, 1.0, 0.75) if chay_nhanh else Color(0.85, 0.85, 0.85), 1.0)


func _nho_ngua() -> void:
	var nho := get_node_or_null("/root/ChuyenCanh")
	if nho:
		nho.set("cuoi", cuoi)
		nho.set("bo_hinh", bo_hinh)


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo:
		return
	if e.physical_keycode == KEY_F2:
		if trang_thai != THUONG:
			return
		var ten: Array = BO_HINH.keys()
		_nap_hinh(ten[(ten.find(bo_hinh) + 1) % ten.size()])
		_nho_ngua()
		return
	if e.physical_keycode == KEY_N:
		if cuoi:
			xuong_ngua()
		elif not has_meta("dang_noi"):
			len_ngua()
		return
	if e.physical_keycode == KEY_SHIFT:
		if not cuoi and not e.alt_pressed and not e.ctrl_pressed:      # Alt+Shift, Ctrl+Shift là đổi bàn phím của máy
			_doi_chay()
		return
	if e.physical_keycode == KEY_TAB:
		if not e.alt_pressed:
			doi_muc_tieu()
		return
	if e.physical_keycode == KEY_Q:
		bo_khoa()
		return
	match e.physical_keycode:
		KEY_J: cho_bam = "chem"
		KEY_K: cho_bam = "chieu"
		KEY_L: cho_bam = "luot"
		KEY_1, KEY_2, KEY_3, KEY_4, KEY_5:
			if not KN.BO.has(bo_hinh) or has_meta("dang_noi"):
				return
			cho_bam = "kn%d" % (e.physical_keycode - KEY_1)
		_: return
	gio_bam = 0.35


func _physics_process(delta: float) -> void:
	if is_instance_valid(du_day):
		du_day.du(self, delta)
		return
	# Nhớ phím đã bấm: lúc chờ quạt về tay, và lúc J / JJ đang vung chưa tới đoạn nối được (đòn dài mà bấm sớm thì đừng để lỡ)
	if not (trang_thai == CHEM and (khung < _don_nay().trung + 2 if don < 2 else don == 2 and cb.has("QUAT_BAY") and khung >= _don_nay().trung)):
		gio_bam -= delta
	if dung > 0.0:
		dung -= delta
		return
	dong_ho += delta
	if gio_bam <= 0.0:
		cho_bam = ""
	giu_j = giu_j + delta if Input.is_physical_key_pressed(KEY_J) and not has_meta("dang_noi") else 0.0
	if trang_thai != CHEM:
		gio_noi -= delta
	bat_tu = maxf(bat_tu - delta, 0.0)
	nhay = maxf(nhay - delta, 0.0)
	hoi_chieu = maxf(hoi_chieu - delta, 0.0)
	hoi_luot = maxf(hoi_luot - delta, 0.0)
	if khien > 0.0:
		khien_giay -= delta
		if khien_giay <= 0.0 or trang_thai in [CHET, KEO]:
			khien = 0.0
	noi_luc = minf(noi_luc + noi_luc_hoi * delta, noi_luc_toi_da)
	for ds: Array in hoi_kn.values():
		for i in 5:
			ds[i] = maxf(ds[i] - delta, 0.0)
	phan_cong = maxf(phan_cong - delta, 0.0)
	day = day.move_toward(Vector3.ZERO, 40.0 * delta)
	_soat_muc_tieu(delta)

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
		KY_NANG: _ky_nang(d)
		DAU: _dau()
		CHET: _chet()
		KEO: _keo()
	velocity = van + day
	velocity.y = 0.0
	move_and_slide()
	position.x = clampf(position.x, gioi_han_min.x, gioi_han_max.x)
	position.z = clampf(position.z, gioi_han_min.y, gioi_han_max.y)
	if not gioi_han_dai.is_empty():
		var gh := MatCao.kep(Vector2(position.x, position.z), gioi_han_dai)
		position.x = gh.x
		position.z = gh.y
	var san := MatCao.cao_tai(position.x, position.z)
	if san != position.y or san != san_cu:      # hình của người biết mặt sàn cao bao nhiêu thì đao, vệt chém không chìm dưới mặt đài
		san_cu = san
		DUNG_HINH.nen(self, san)
	position.y = san   # đài, bục (canh/mat_cao.gd); không có thì 0
	_chinh_huong()
	if giat != Vector2.ZERO:      # cung giật lại sau khi buông tên
		giat = giat.move_toward(Vector2.ZERO, 1.5 * delta)
		hinh_danh.position.x = giat.x
		if trang_thai != KY_NANG:
			hinh_danh.position.y += giat.y
	hinh.material_override.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
	# Vừa bị đánh thì nhấp nháy, nhưng đang ra đòn thì luôn hiện rõ
	hinh.visible = not cuoi and (nhay <= 0.0 or trang_thai != THUONG or int(nhay * 16.0) % 2 == 0)
	if cuoi:
		hinh_ngua.material_override.set_shader_parameter("lat", -1.0 if hinh_ngua.flip_h else 1.0)
	hinh_danh.visible = trang_thai != THUONG and not (trang_thai == KY_NANG and is_instance_valid(chieu_nay) and chieu_nay.an)
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if trang_thai == THUONG \
		else GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY


func _nhan_lenh(d: Vector2) -> void:
	if cho_bam == "" or trang_thai in [DAU, CHET, KEO] or has_meta("dang_noi"):      # đang nói chuyện, đang đếm vào trận: không ra đòn
		return
	if cuoi:
		xuong_ngua()       # đang cưỡi mà bấm đánh / lướt: nhảy xuống rồi làm luôn
	# Lướt cắt ngang được đòn chém; các lệnh khác phải đợi đòn gần xong.
	if cho_bam == "luot":
		if hoi_luot > 0.0 or trang_thai == LUOT or (trang_thai == KY_NANG and not chieu_nay.roi):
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
	if trang_thai == KY_NANG and not chieu_nay.roi:
		if cho_bam == "kn%d" % chieu_nay.so and chieu_nay.has_method("bam_giua"):      # bấm lại giữa chiêu (Giáo 2: đang trên không thì cắm xuống ngay)
			cho_bam = ""
			chieu_nay.bam_giua()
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
			_ngam(d, 9.5 if ban_xa else 4.5 + (gay.dung_cach() - 1.5 if gay else 0.0))
			don = 3
			_doi(CHEM)
			_dat_khung(0)
		return
	# Đòn sau cắt được đòn trước khi còn 3 khung cuối, hoặc đã qua khung trúng 2 khung (đòn có đoạn trớn dài, vd Hỏa tiêu nữ)
	# (JJJ phi quạt: phải đợi quạt bay về tay)
	if trang_thai not in [THUONG, KY_NANG] and not (trang_thai == CHEM and khung >= (khung_bat() if don == 2 and cb.has("QUAT_BAY") else mini(_don_nay().gio.size() - 3, _don_nay().trung + 2))) \
			and not (trang_thai == DAM and t_dam > 0.26):
		return
	if cho_bam == "chem":
		cho_bam = ""
		_ngam(d, 9.5 if ban_xa else 4.5 + (gay.dung_cach() - 1.5 if gay else 0.0))
		var lien: bool = trang_thai == CHEM and khung < _don_nay().gio.size() - 5
		don = don + 1 if don < 2 and (trang_thai in [CHEM, DAM] or gio_noi > 0.0) else 0
		_doi(CHEM)
		_dat_khung(0 if don == 0 or not cb.has("VAO_NHANH") else 1 if _danh_cheo() else cb[&"VAO_NHANH" if lien else &"VAO_MUON"][don][THE[huong]])
	elif cho_bam == "chieu":
		if hoi_chieu > 0.0:
			return
		cho_bam = ""
		if noi_luc < noi_luc_k:
			tran.hien_so(position, "Thiếu chân khí", Color(0.5, 0.75, 1.0), 0.8)
			return
		_ngam(d, 11.0 if ban_xa else 7.5, false)
		noi_luc -= noi_luc_k
		hoi_chieu = cho_chieu
		_doi(CHIEU)
		khung = 0
		t_chieu = 0.0
		nhip_ao = 0.0
		so_ao = 0
		dan_troi = null
		if chieu_rieng == "":
			tran.vong_phep(position, 3.4, 0.75, tran.mau_vong(loai_roi))
	elif cho_bam.begins_with("kn"):
		var so := int(cho_bam.right(1))
		cho_bam = ""
		_ra_ky_nang(so, d)


## Phím 1-5: đủ chân khí và đã hồi thì ra chiêu của phái.
func _ra_ky_nang(so: int, d: Vector2) -> void:
	if cho_lai.has(so):
		var c_cu: Variant = cho_lai[so]
		cho_lai.erase(so)
		if is_instance_valid(c_cu) and c_cu.bam_lai():
			return
	if not KN.BO.has(bo_hinh) or hoi_kn[bo_hinh][so] > 0.0:
		return
	var bo: Dictionary = KN.BO[bo_hinh]
	var c: Dictionary = bo.chieu[so]
	if noi_luc < c.noi_luc:
		tran.hien_so(position, "Thiếu chân khí", Color(0.5, 0.75, 1.0), 0.8)
		return
	_ngam(d, c.get("tam_ngam", 9.0), false)      # chiêu tầm xa (Rìu 4) nhắm xa hơn
	noi_luc -= c.noi_luc
	hoi_kn[bo_hinh][so] = c.hoi
	_tha_chieu(so)


## Đặt người vào chiêu theo hướng đang ngắm. them: biến đổi sẵn của chiêu.
func _tha_chieu(so: int, them := {}) -> void:
	_doi(KY_NANG)
	don = 0
	gio_noi = 0.0
	_gan_tam_kn(so)
	chieu_nay = KN.BO[bo_hinh].ra.new()
	chieu_nay.tran = tran
	chieu_nay.nguoi = self
	chieu_nay.so = so
	chieu_nay.mat = huong
	chieu_nay.huong = ngam
	chieu_nay.dich = dich
	chieu_nay.loai = loai_dam(so)
	chieu_nay.sat = float(TV.chi_so()[chieu_nay.loai]) * he_sat
	for ten: String in them:
		chieu_nay.set(ten, them[ten])
	tran.add_child(chieu_nay)
	_khung_kn()


## Khung tung chiêu riêng của bộ chiêu mới (phái Cung: tu_the_cung.gd); {} = không có.
func tu_the() -> Dictionary:
	return KN.BO[bo_hinh].get("tu_the", {}).get(bo_hinh, {}) if KN.BO.has(bo_hinh) else {}


## Chiêu 1-5 của bộ này có tấm hình người riêng (kn1..5), không mượn khung đòn J, K.
func _tam_rieng() -> bool:
	return not KN.BO[bo_hinh].has("don_thuong") or not tu_the().is_empty()


var tam_kn := -1            # khung tung chiêu riêng: đang gắn tấm kn thứ mấy

func _gan_tam_kn(so: int, tam_khac := -1) -> void:
	if not _tam_rieng():      # chiêu mới, bản chơi thử: người dùng khung J, JJ, JJJ, K có sẵn
		_gan_tam(ten_combo, cb.COT, cb.HANG)
		return
	var tt := tu_the()
	if not tt.is_empty():
		so = tt.chieu[so].get(huong, tt.chieu[so]).tam if tam_khac < 0 else tam_khac
	tam_kn = so
	var k: Dictionary = (tt if not tt.is_empty() else KN.BO[bo_hinh]).khung.CHIEU[so]
	_gan_tam("%s_kn%d" % [bo_hinh, so + 1], k.cot, k.mot * 3, k.chan - k.cao * 0.5)
	cao_kn = goc_danh      # không lấy position.y: đang ở trên không mà đổi tấm thì nó gồm cả độ cao đang bay


## Vào lại một chiêu đã ra từ trước (Niết Bàn: gục xuống rồi tái sinh).
func vao_lai_chieu(c: Node3D) -> void:
	if cuoi:
		xuong_ngua()
	van = Vector3.ZERO
	day = Vector3.ZERO
	_doi(KY_NANG)
	don = 0
	gio_noi = 0.0
	cho_bam = ""
	_gan_tam_kn(c.so)
	chieu_nay = c
	_khung_kn()


func _khung_kn() -> void:
	if not _tam_rieng():
		var o: Vector2i = chieu_nay.o_khung()
		khung = o.y
		_khung_danh(o.x, o.y)
		_khung_vet(o.x, o.y)
		return
	var tt := tu_the()
	if not tt.is_empty() and chieu_nay.o_khung().x != tam_kn:      # chiêu này giữa chừng đổi sang tấm hình khác
		_gan_tam_kn(chieu_nay.so, chieu_nay.o_khung().x)
	var k: Dictionary = KN.BO[bo_hinh].khung.CHIEU[chieu_nay.so] if tt.is_empty() else tt.khung.CHIEU[tam_kn]
	hinh_danh.frame = THE[huong] * int(k.mot) * int(k.cot) + (chieu_nay.khung if tt.is_empty() else chieu_nay.o_khung().y)
	hinh_danh.position.y = cao_kn + chieu_nay.cao
	hinh_danh.flip_h = hinh.flip_h
	vl_danh.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


## Đang ra chiêu 1-5: khung hình và quãng lướt do nút chiêu quyết; đòn đã chạm xong thì bấm đi là đi luôn.
func _ky_nang(d: Vector2) -> void:
	var doi_nguoi: bool = is_instance_valid(chieu_nay) and chieu_nay.get("bo_dau") not in [null, "", bo_hinh]      # vừa đổi nhân vật giữa chiêu
	if not is_instance_valid(chieu_nay) or chieu_nay.xong or doi_nguoi or (chieu_nay.roi and d != Vector2.ZERO):
		_de_bong(0.18, 0.25, chieu_nay.mau_sang if is_instance_valid(chieu_nay) else VANG)
		_doi(THUONG)
		return
	van = chieu_nay.van
	_khung_kn()


## Nhắm con quái hợp ý nhất: con đang khoá (Tab) trước hết, rồi tới con vừa đánh, rồi mới tìm con khác:
## đang bấm hướng nào thì tìm phía đó, không bấm thì con gần nhất. Không có con nào thì đánh theo hướng bấm.
func _ngam(d: Vector2, tam: float, duoc_cheo := true) -> void:
	var muon := Vector3(d.x, 0, d.y).normalized() if d != Vector2.ZERO else nhin()
	giu_dich = GIO_GIU
	if _trong_tam(khoa, tam):
		dich = khoa
	elif not _trong_tam(dich, tam) or (d != Vector2.ZERO and _toi(dich).normalized().dot(muon) < GOC_GIU):
		dich = null
	if dich:
		ngam = _huong_toi(dich, muon)
		_quay_danh(Vector2(ngam.x, ngam.z), duoc_cheo)
		return
	ngam = muon
	var tot := INF
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		if not q.con_song() or xa > tam:
			continue
		var thang := _huong_toi(q, muon).dot(muon)
		if d != Vector2.ZERO and thang < 0.35:
			continue
		if xa - 1.5 * thang < tot:
			tot = xa - 1.5 * thang
			dich = q
			ngam = _huong_toi(q, muon)
	_quay_danh(Vector2(ngam.x, ngam.z), duoc_cheo)


func _con_dich() -> bool:
	return is_instance_valid(dich) and dich.con_song()


## Từ chỗ đứng tới con quái, tính trên mặt đất.
func _toi(q: Node3D) -> Vector3:
	return Vector3(q.position.x - position.x, 0.0, q.position.z - position.z)


func _trong_tam(q, tam: float) -> bool:
	if not is_instance_valid(q) or not q.con_song():
		return false
	return _toi(q).length() <= tam


## Hướng đánh vào con quái; nó đứng chồng lên người thì cứ đánh theo hướng đang quay.
func _huong_toi(q: Node3D, muon: Vector3) -> Vector3:
	var v := _toi(q)
	return v.normalized() if v.length() > CHONG else muon


## Con quái đang nhắm, để vẽ vòng dưới chân (chien_dau/vong_ngam.gd) và hiện máu trên HUD; không có thì null.
func muc_tieu() -> Node3D:
	if is_instance_valid(khoa) and khoa.con_song():
		return khoa
	return dich if _con_dich() else null


## Các con chọn được bằng Tab.
func quai_gan() -> Array[Node3D]:
	var ds: Array[Node3D] = []
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if _trong_tam(q, TAM_KHOA):
			ds.append(q)
	return ds


## Tab: khoá con gần nhất; bấm tiếp thì lần lượt sang từng con còn lại, hết vòng thì quay lại.
func doi_muc_tieu() -> void:
	var ds := quai_gan()
	if ds.is_empty() or trang_thai in [CHET, KEO]:
		return
	var cu := muc_tieu()
	da_chon = da_chon.filter(func(q): return is_instance_valid(q))
	if cu and cu not in da_chon:
		da_chon.append(cu)
	var con := ds.filter(func(q): return q not in da_chon)
	if con.is_empty():               # đã đi hết một vòng
		da_chon.clear()
		con = ds.filter(func(q): return q != cu)
	if con.is_empty():               # quanh đây chỉ có đúng con đang nhắm
		con = ds
	con.sort_custom(func(a, b): return _toi(a).length_squared() < _toi(b).length_squared())
	khoa = con[0]
	da_chon.append(khoa)


## Q: bỏ khoá, trở lại tự nhắm.
func bo_khoa() -> void:
	khoa = null
	da_chon.clear()
	if trang_thai == THUONG:
		dich = null


## Con đang khoá chết, lặn mất, chạy xa hoặc mình gục thì bỏ khoá; thôi đánh một lúc thì quên con vừa nhắm.
func _soat_muc_tieu(delta: float) -> void:
	if trang_thai == CHET or not is_instance_valid(khoa) or not khoa.con_song() or _toi(khoa).length() > BO_KHOA:
		khoa = null
	if trang_thai == THUONG:
		giu_dich -= delta
		if giu_dich <= 0.0 or not _con_dich() or _toi(dich).length() > BO_KHOA:
			dich = null
	if khoa == null and dich == null:
		da_chon.clear()


## Lướt đúng lúc quái chớp đỏ: quái chậm hẳn lại, được một nhát phản công.
func _ne_hoan_hao(q: Node3D) -> void:
	da_ne = true
	dich = q
	giu_dich = GIO_GIU
	phan_cong = gio_phan_cong
	bat_tu = maxf(bat_tu, tran.GIO_CHAM)
	hoi_luot = minf(hoi_luot, 0.35)
	hoi_noi_luc(noi_luc_ne)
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


func hoi_noi_luc(luong: float) -> void:
	noi_luc = minf(noi_luc + luong, noi_luc_toi_da)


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
	_khung_danh(_hang_don(), _don_nay().gong[int(dong_ho * 8.0) % 2], _danh_cheo())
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
				hoi_noi_luc(noi_luc_chem)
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
	var ch := _danh_cheo()
	var hang: int = CHEO_TEN.find(cheo) * 5 + 4 if ch else HANG_DAM + THE[huong]
	var dn: Dictionary = (cb_cheo if ch else cb).DON[hang]
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			gio_noi = CHO_NOI
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung, ch)


func _tan_vet_dam() -> void:
	if not is_instance_valid(vet_dam):
		return
	var m := vet_dam
	vet_dam = null
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.25)
	tw.tween_callback(m.queue_free)


func _thuong(d: Vector2, delta: float) -> void:
	if cuoi:
		_cuoi(d, delta)
		return
	var bo_kn: Dictionary = KN.BO.get(bo_hinh, {})
	if bo_kn.has("da"):      # phái Giáo: chạy là tích đà (chien_dau/da_giao.gd)
		bo_kn.da.cua(self).chay(delta)
	var chay := chay_nhanh
	var van_muon: Vector3 = Vector3(d.x, 0, d.y) * (toc_do_chay if chay else toc_do_di) * he_toc * he_giay * (bien_lua.toc() if bien_lua else 1.0)
	# Tăng tốc, phanh và đổi hướng trong khoảng 0,1 giây
	van = van.move_toward(van_muon, (65.0 if d != Vector2.ZERO else 45.0) * delta)
	if d != Vector2.ZERO:
		_quay_di(d, co_cheo, delta)
	var nhanh := van.length()
	if nhanh < 0.7:
		_dien("dung", 1.0)
	elif nhanh > (toc_do_di + toc_do_chay) * 0.5:
		_dien("chay", nhanh / toc_do_chay)
	else:
		_dien("di", maxf(nhanh / toc_do_di, 0.5))


## Cưỡi ngựa: đi đâu cũng phi (ngựa tăng tốc chậm hơn người, hãm cũng chậm hơn).
func _cuoi(d: Vector2, delta: float) -> void:
	van = van.move_toward(Vector3(d.x, 0, d.y) * toc_do_ngua, (28.0 if d != Vector2.ZERO else 22.0) * delta)
	if d != Vector2.ZERO:
		_quay_di(d, ngua_cheo, delta)
	hinh_ngua.flip_h = hinh.flip_h      # hàng "trai" là ngựa quay trái như hình người
	var ten := ("phi_" if van.length() > 1.5 else "dung_") + _mat(ngua_cheo)
	if hinh_ngua.animation != ten:
		var kh := hinh_ngua.frame
		hinh_ngua.play(ten)
		if ten.begins_with("phi"):
			hinh_ngua.frame = kh
	hinh_ngua.speed_scale = clampf(van.length() / toc_do_ngua, 0.6, 1.0) if ten.begins_with("phi") else 1.0


## Đang nắm dây đu: giữ một khung sải chân, quay mặt theo chiều bay.
func dang_du(chieu: float) -> void:
	if trang_thai != THUONG:
		_doi(THUONG)
	van = Vector3.ZERO
	cho_bam = ""
	_quay(Vector2(chieu, 0))
	_dien("chay", 1.0)
	hinh.speed_scale = 0.0
	hinh.material_override.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


## Đổi animation mà giữ nhịp chân, để quay hướng hay đi sang chạy không bị khựng.
func _dien(kieu: String, nhip: float) -> void:
	hinh.speed_scale = nhip
	var ten := kieu + "_" + _mat(co_cheo)
	if hinh.animation == ten:
		return
	var cu := String(hinh.animation)
	var khung_cu := hinh.frame
	var le := hinh.frame_progress
	hinh.play(ten)
	if not cu.begins_with("dung") and kieu != "dung":
		hinh.set_frame_and_progress(khung_cu, le)


func _don_nay() -> Dictionary:
	return (cb_cheo if _danh_cheo() else cb).DON[_hang_don()]


## Đang quay chéo và nhân vật có hình đòn chéo: lấy hàng trong tấm chéo.
func _danh_cheo() -> bool:
	return cheo != "" and not cb_cheo.is_empty()


## JJJ phi quạt (Thủy quạt nam): khung quạt về tay.
func khung_bat() -> int:
	return int(_don_nay().get("bat", cb.QUAT_BAY))


func _hang_don() -> int:
	if _danh_cheo():
		return CHEO_TEN.find(cheo) * 5 + don
	if don == 3:
		return HANG_HAT + THE[huong]
	return THE[huong] * 3 + don


func _chem(delta: float) -> void:
	dong_ho += delta * (he_danh * (1.0 + nhanh_nhen / 1000.0) - 1.0)
	var dn := _don_nay()
	if la_phan and khung < dn.trung:
		_ap_sat(dn, delta)
	else:
		# Lao tới lúc vung đao rồi hãm dần; đòn 3 lao suốt lúc nhảy.
		var lao := 0.0
		if ban_xa:
			lao = 0.0   # cung thủ / pháp sư đứng yên mà bắn
		elif don == 2 and cb.has("QUAT_BAY"):
			lao = 0.0   # đứng chồm tại chỗ phi quạt
		elif mat_xoay and mat_xoay.quay_quanh(dich):
			lao = 0.0   # con đang nhắm đang quay quanh mình: đứng giữa xoáy mà quạt
		elif don == 2:
			lao = 6.5 if khung >= 2 and khung <= dn.trung - int(cb.has("NUT")) and not la_phan else 0.0
		elif la_tha == 0 and khung >= dn.trung - 3 and khung <= dn.trung + 1:
			lao = 9.0 if _con_dich() else 7.5
		# Tới sát quái thì dừng, không lao xuyên qua
		var sat := false
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if q.con_song() and v.length() < (gay.dung_cach() if gay else 1.5) and v.dot(ngam) > 0.0:
				sat = true
		if sat:
			lao = 0.0
		van = van.move_toward(ngam * lao, (300.0 if sat or la_phan else 110.0 if lao > 0.0 else 50.0) * delta)
		if don_giao and don_giao.dung():      # phái Giáo đứng yên mà đánh, chỉ JJJ mới lướt lúc lấy đà
			van = ngam * don_giao.lao()
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			# Đòn 3 xong thì combo về đầu
			gio_noi = CHO_NOI if don < 2 else 0.0
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		_dat_khung(khung + 1)
		if dan_tranh == "nu" and khung == dn.trung - 2 and la_tha == 0:
			_no_hoa()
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
	_khung_danh(hang, k, _danh_cheo())
	_khung_vet(hang, k)
	if don_giao:
		don_giao.nhip(k)
	if k == 1 and don == 2 and kieu_dan.has("cung"):      # mũi thứ ba giương lâu: nhựa tụ về đầu tên
		VD.lay(self).tu(position + ngam * 0.7 + Vector3(0, 1.3, 0), ngam, 0.3)


func _khung_vet(hang: int, k: int) -> void:
	if _danh_cheo():
		vet.visible = false
		return
	if kieu_dan.has("cung"):      # cung thủ: không có vệt vung, chớp lúc buông tên lo thay (ve_cung_doc.gd)
		vet.visible = false
		return
	var dn: Dictionary = cb.DON[hang]
	vet.visible = dn.vet[k]
	if vet.visible:
		vet.frame = hang * cb.COT + k
		vet.flip_h = hinh.flip_h
		vet.position.z = 0.04 if dn.truoc else -0.04


func _khung_danh(hang: int, cot: int, dung_cheo := false) -> void:
	if dung_cheo != tam_cheo:
		var t: Dictionary = cb_cheo if dung_cheo else cb
		_gan_tam(ten_combo + ("_cheo" if dung_cheo else ""), t.COT, t.HANG)
		tam_cheo = dung_cheo
	hinh_danh.frame = hang * hinh_danh.hframes + cot
	phu_vet(trang_thai == KY_NANG and is_instance_valid(chieu_nay) and chieu_nay.get("bong_muc") == true)
	hinh_danh.flip_h = hinh.flip_h
	vl_danh.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func _chem_trung() -> void:
	var n := ngam
	var bo := don == 2
	var hat := don == 3
	if la_tha > 0:
		tran.ban_kiem_khi(position + n * 0.8, n, la_tha, sat_kiem_khi * la_tha, anh_khi)
	if ban_xa:
		if la_tha == 0:
			if truong == "nu":
				_phep_trang(n, bo, hat)
			elif truong != "":
				_phep_truong(n, bo, hat)
			elif dan_tranh != "":
				_dan_song_am(n, bo, hat)
			elif tieu4:
				_nem_tieu4(n, bo, hat)
			else:
				_ban_cung(n, bo, hat)
		return
	if don_giao and don_giao.dung():
		don_giao.trung()
		return
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	var chi: float = buff.chi_mang(don) if is_instance_valid(buff) else 1.0
	sat *= chi
	if dung_da:      # phái Rìu: lưỡi rìu bổ trúng cột đá thì cột nứt rồi vỡ
		dung_da.chem(n, don)
	if bien_lua:      # phái Đao: lưỡi đao quệt lửa xuống đất
		bien_lua.vet_dao(n, don)
	if bo and cb.has("SEN"):
		_goi_sen(n, sat)
		return
	if bo and cb.has("QUAT_BAY"):
		_phi_quat(n, sat)
		return
	if bo and cb.has("NUT"):
		_bo_nut_dat(n, sat)
		return
	if bo and cb.has("PHUONG"):
		_tha_phuong(n, sat)
		return
	var gay_tam := 1.0
	if gay:      # gậy đang mọc: vung rộng hơn, nặng hơn
		gay_tam = gay.tam()
		sat *= gay.suc()
		gay.vung(n, don)
	var tam_bo := n * 1.5 * gay_tam      # giữa vùng nổ của đòn 3: ngay con quái đang nhắm, không có thì trước mặt 1,5 m
	if _con_dich():
		tam_bo = _toi(dich).limit_length(3.0 * gay_tam)
	if bo:
		tran.song_dat(position + tam_bo)
		tran.rung(0.22)
	var vong: float = cb.get("QUET_VONG", 0.0) if don == 1 and not la_phan else 0.0     # đòn quét tròn quanh người
	var trung := 0
	var cho_chi := Vector3.ZERO
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		# Đòn 3 nổ một vùng tròn trước mặt, hai đòn đầu quét hình quạt
		if mat_xoay and mat_xoay.quay_quanh(q):      # con đang quay trong xoáy thì cú quạt nào cũng tới, con không nhắm trúng nhẹ hơn
			q.trung_don(sat * (1.0 if q == dich else 0.55) * randf_range(0.85, 1.2), Vector3.ZERO, false)
			trung += 1
			cho_chi += q.position
			continue
		if bo:
			if (v - tam_bo).length() > 2.3 * lerpf(1.0, gay_tam, 0.5):
				continue
		elif vong > 0.0:
			if xa > vong:
				continue
		elif xa > tam_chem * gay_tam or (xa > 1.0 and v.normalized().dot(n) < 0.2):
			continue
		if q.trung_don(sat * randf_range(0.85, 1.2), (v.normalized() if vong > 0.0 and xa > 0.1 else (n + v.normalized()).normalized()) * (17.0 if la_phan else 14.0 if bo else 2.0 if hat else 7.0), bo or hat):
			trung += 1
			cho_chi += q.position
			if gay:
				gay.trung_don(q, don)
			if hat:
				q.hat_tung(8.5)
	if trung > 0:
		if is_instance_valid(buff) and buff.has_method("chem_trung"):
			buff.chem_trung(cho_chi / trung, trung, don)
		# Chém trúng hồi chân khí, trúng nhiều con được nhiều hơn (tối đa tính 3 con)
		hoi_noi_luc(noi_luc_chem * (2.0 if bo else 1.0) * mini(trung, 3))
		if la_phan:
			tran.het_cham()
			tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
		tran.rung(0.5 if la_phan else 0.32 if bo else 0.22 if hat else 0.1)
		if chi > 1.0 and buff.has_method("vet_chi_mang"):
			buff.vet_chi_mang(cho_chi / trung)
		dung = 0.12 if la_phan or chi > 1.0 else 0.07 if bo or hat else 0.035  # chỉ người và quái khựng, cảnh vẫn trôi


## JJJ Thủy quạt nữ: áp quạt xuống đất thì sen nước nở dưới chân con quái đang nhắm (phản công cũng vậy, nở tức thì).
func _goi_sen(n: Vector3, sat: float) -> void:
	var xa := 3.6 if huong == "xuong" else 2.8
	var h := n
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		xa = v.length()
		if xa > 0.1:
			h = v / xa
	if la_phan:
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.04
	tran.sen_nuoc(position + h * minf(xa, 6.0), sat, la_phan)


## JJJ Hỏa đại đao nam: lưỡi đao cắm xuống đất, đất nứt hình sao và lửa phụt lên ngay chỗ mũi đao.
## Nhìn xuống / nhìn lên thì lưỡi đao cắm lệch sang phải người, nên tâm lửa cũng lệch theo một chút.
func _bo_nut_dat(n: Vector3, sat: float) -> void:
	van = Vector3.ZERO      # đao đã cắm đất thì đứng yên, không trượt khỏi vết nứt
	var cho := position + n * 2.2
	if huong == "xuong":
		cho = position + n * 0.9 + Vector3(1.5, 0, 0)
	elif huong == "len":
		cho = position + n * 1.5 + Vector3(1.0, 0, 0)
	var vung := position + n * 2.0
	if _con_dich() and _toi(dich).length() < 5.0:      # đang nhắm con nào thì đất nứt ngay dưới chân con đó
		cho = position + _toi(dich)
		vung = cho
	if la_phan:
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	var trung: int = tran.nut_dat(cho, vung, position.z, sat, la_phan)
	if trung > 0:
		hoi_noi_luc(noi_luc_chem * 2.0 * mini(trung, 3))
		dung = 0.12 if la_phan else 0.07


## JJJ Hỏa đại đao nữ: bật lên không vung đao, phượng hoàng lửa bay ra từ lưỡi đao về phía con quái đang nhắm.
func _tha_phuong(n: Vector3, sat: float) -> void:
	var h := n
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		if v.length() > 0.1:
			h = v.normalized()
	if la_phan:
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.04
	tran.phuong_hoang(position, h, huong, sat, la_phan)


## JJJ Thủy quạt nam: phi quạt tới con quái đang nhắm, quạt xoay ở đó rồi bay về tay (chien_dau/quat_bay.gd).
func _phi_quat(n: Vector3, sat: float) -> void:
	var xa := 4.2
	var h := n
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		xa = v.length()
		if xa > 0.1:
			h = v / xa
	if la_phan:
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.03
	tran.phi_quat(position + h * minf(xa, 6.0), h, cheo if _danh_cheo() else huong, sat)


## Thủy trượng đánh xa: J một cầu nước, JJ vung trượng hất ba cầu hình quạt, JJJ nện trượng thì nước nổ tung dưới chân quái,
## J-J-K cầu nước hất tung, phản công cầu lớn xuyên cả hàng. Cầu bay ra từ miệng rồng (nhìn xuống/lên thì đầu trượng lệch sang phải).
func _phep_truong(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 0.7 if don == 1 else 1.0)
	dung = 0.03
	if bo and not la_phan:
		var cho := position + n * 5.2
		if _con_dich():
			var v := dich.position - position
			v.y = 0.0
			cho = position + (v.normalized() if v.length() > 0.1 else n) * minf(v.length(), 9.0)
		tran.nen_truong(position + n * (1.1 if huong == "trai" else 0.0), cho, sat)
		return
	var xa := 8.0
	if _con_dich():
		xa = clampf(Vector2(dich.position.x - position.x, dich.position.z - position.z).length(), 1.0, 8.0)
	var goc := position + n * (1.3 if huong == "trai" else 0.7)
	if huong != "trai":
		goc.x += 1.1 * clampf((xa - 1.5) / 3.0, 0.0, 1.0)
	var toi := (position + n * maxf(xa, 2.5) - goc)
	toi.y = 0.0
	var h := toi.normalized()
	var kieu := {"anh": "thuy_truong_jj_cau", "cot": 4, "hang": 2, "so": 8, "toc": 19.0, "tam_xa": 8.5, "ban_kinh": 0.8, "cao": 1.6 if _danh_cheo() and cheo == "cheo_len" else 1.15,
		"day": 6.0, "mau": Color(0.45, 0.85, 1.3), "hat": hat}
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
		tran.ban_song_am(goc, h, sat, kieu.merged({"co": 1.6, "ban_kinh": 1.3, "xuyen": true, "nga": true, "day": 12.0}, true))
	elif don == 1:
		for g: float in [-0.22, 0.0, 0.22]:
			tran.ban_song_am(goc, h.rotated(Vector3.UP, g), sat, kieu)
		tran.rung(0.08)
	else:
		tran.ban_song_am(goc, h, sat, kieu)


## Thủy trượng nữ (múa trượng trăng): J một lưỡi nước hình trăng khuyết, JJ ba lưỡi nối nhau toả hình quạt,
## JJJ cắm trượng gọi sóng lớn cuộn tới đổ ập (chien_dau/song_nu.gd), phản công lưỡi trăng to xuyên thấu.
func _phep_trang(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 0.7 if don == 1 else 1.0)
	dung = 0.03
	var xa := 8.0
	if _con_dich():
		xa = clampf(Vector2(dich.position.x - position.x, dich.position.z - position.z).length(), 1.0, 8.0)
	if bo and not la_phan:
		tran.song_nu(position, n, xa if _con_dich() else 5.5, sat)
		return
	var goc := position + n * (1.3 if huong == "trai" else 0.7)
	var toi := position + n * maxf(xa, 2.5) - goc
	toi.y = 0.0
	var h := toi.normalized()
	var kieu := {"anh": "thuy_truong_nu_trang", "cot": 4, "hang": 2, "so": 8, "toc": 19.0, "tam_xa": 8.5, "ban_kinh": 0.8, "cao": 1.3,
		"day": 6.0, "mau": Color(0.45, 0.85, 1.3), "hat": hat}
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
		tran.ban_song_am(goc, h, sat, kieu.merged({"co": 1.6, "ban_kinh": 1.3, "xuyen": true, "nga": true, "day": 12.0}, true))
	elif don == 1 and not hat:
		tran.rung(0.08)
		for i in 3:
			if i > 0:
				await get_tree().create_timer(0.08, false, true).timeout
				if trang_thai in [DAU, CHET, KEO]:
					return
			tran.ban_song_am(goc, h.rotated(Vector3.UP, -0.22 + 0.22 * i), sat, kieu)
	else:
		tran.ban_song_am(goc, h, sat, kieu)


## Cung thủ / phi tiêu: đòn 1 một mũi, đòn 2 song tiễn, đòn 3 và phản công mũi tụ lực xuyên thấu, hất thì hất tung.
func _ban_cung(n: Vector3, bo: bool, hat: bool) -> void:
	var goc := position + n * 0.6
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	var kieu := kieu_dan
	if kieu_dan.has("cung"):
		var manh := la_phan or bo
		var ve := VD.lay(self)
		kieu = {"ve": ve}
		ve.buong(position + n * 0.7 + Vector3(0, 1.3, 0), n, 1.1 if manh else 0.45)
		if manh:
			ve.khi(position + n * 1.5 + Vector3(0, 1.3, 0), n, 0.95, 0.24)
		giat = Vector2(-n.x, n.z * 0.6) * (0.26 if manh else 0.14)
		if manh:
			van = -n * 6.0
	if la_phan or bo:
		tran.ban_ten(goc, n, sat, kieu.merged({"xuyen": true, "nga": true, "to": true}))
		tran.rung(0.3 if la_phan else 0.18)
		if la_phan:
			tran.het_cham()
			tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	elif don == 1:
		for g: float in [-0.13, 0.13]:
			tran.ban_ten(goc, n.rotated(Vector3.UP, g), sat * 0.8, kieu)
	else:
		tran.ban_ten(goc, n, sat, kieu.merged({"hat": hat}))
	dung = 0.03


## Hình phi tiêu bay đúng phi tiêu trên tay người ném.
func _bo_tieu() -> String:
	return "tieu4_nam" if bo_hinh == "hoa_tieu4_nam" else "tieu4"


## Đang cầm phi tiêu mới thì ném ra đúng cây đó ("" = cây môn phái).
func _cay_tieu() -> String:
	var p := "res://trang_bi/%s/bay_%d.png" % [bo_hinh, TB.bac_cua(TB.dang_mac(bo_hinh).vu_khi)]
	return p if TB.co_do(bo_hinh) and ResourceLoader.exists(p) else ""


## Phi tiêu 4 cánh: đòn 1 ném ngang tay, đòn 2 ném mạnh bay xa hơn, đòn 3 phóng xuống đất xoáy giữa vòng lửa,
## hất thì hất tung, phản công bay xa và đánh ngã. Phi tiêu luôn bay về tay.
func _nem_tieu4(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.3 if don == 1 else 1.0)
	var k := {"sat": sat, "hat": hat, "nga": la_phan, "bo": _bo_tieu(), "cay": _cay_tieu(), "ti_le": co_nguoi}
	if bo and not la_phan:
		var xa := 3.2
		if _con_dich():
			var v := dich.position - position
			v.y = 0.0
			xa = clampf(v.length() - 0.6, 0.1, 6.0)      # tiêu rời tay cách người 0,6 m
		k.merge({"kieu": "dat", "xa": xa, "gio_di": 0.26, "gio_xoay": 0.45, "gio_ve": 0.4, "ban_kinh": 0.8})
	elif la_phan or don == 1:
		k.merge({"xa": 9.0, "gio_di": 0.42, "gio_ve": 0.42, "ban_kinh": 1.0})
	else:
		k.merge({"xa": 7.0, "gio_di": 0.4, "gio_ve": 0.4})
	tran.nem_tieu4(position + n * 0.6, n, k)
	if hoi_tieu and (bo or hat):      # phái Tiêu: J thứ ba và đòn hất để lại một phi tiêu sau lưng địch
		hoi_tieu.nem_them(n)
	if hoi_tieu and hoi_tieu.has_method("them_j"):      # đang bật Tay Không Bắt Tiêu
		hoi_tieu.them_j(n)
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.03


## Phái đàn tranh: sóng âm (chien_dau/song_dan.gd). Nam: J lưỡi sóng mảnh, JJ lưỡi sóng lớn, JJJ lốc âm.
## Nữ: J hoa âm nhỏ, JJ hoa lớn, JJJ bướm vàng (búp nở ở tay trước nhịp vung, xem _no_hoa). JJJ, hất tung và phản công xuyên cả hàng quái.
func _loai_song() -> String:
	var bac := mini(don, 2)
	return (["hoa", "hoa_lon", "buom"] if dan_tranh == "nu" else ["nho", "lon", "loc"])[bac]


func _huong_dich(n: Vector3) -> Vector3:
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		if v.length() > 0.1:
			return v.normalized()
	return n


## Đàn nữ: hai khung trước nhịp vung tay, búp hoa nở ở tay.
func _no_hoa() -> void:
	hoa_cho = tran.song_dan(_loai_song(), position, _huong_dich(ngam), huong, 0.0, false, false, true)


func _dan_song_am(n: Vector3, bo: bool, hat: bool) -> void:
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.2 if don == 1 else 1.0)
	if la_phan:
		tran.rung(0.3)
		tran.het_cham()
		tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
	dung = 0.03
	if bo or hat:
		tran.rung(0.4 if la_phan else 0.25)
	if is_instance_valid(hoa_cho) and hoa_cho.cho_no:
		hoa_cho.phong(_huong_dich(n), sat, hat, la_phan)
	else:
		tran.song_dan(_loai_song(), position, _huong_dich(n), huong, sat, hat, la_phan)
	hoa_cho = null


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
			tran.hoa_long(position, ngam, sat_thuong_chieu, cb.get("LUA_XA", 0.9))
	elif chieu_rieng == "thien_am":
		# Bắt đầu gảy là đàn trời hiện trên đầu địch, mỗi tiếng gảy một sợi dây giáng; tay vung nhịp cuối thì cả chùm cùng giáng
		if dan_troi == null:
			var cho := position + ngam * 6.0
			if _con_dich():
				var v := dich.position - position
				v.y = 0.0
				cho = position + v.normalized() * minf(v.length(), 9.0) if v.length() > 0.1 else cho
			dan_troi = tran.thien_am_pha(cho, dich if _con_dich() else null, huong, t)
		if not da_trung and t_chieu >= t:
			da_trung = true
			if is_instance_valid(dan_troi):
				dan_troi.giang()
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
		# Thủy Lao: chĩa trượng thì ngục nước xoáy nhốt các quái phía trước, nhấc lên rồi đập xuống đất nổ tung
		if not da_trung and t_chieu >= t:
			da_trung = true
			giu_k = t + 1.3 if tran.thuy_lao(position, ngam, sat_thuong_chieu) > 0 else 0.0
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
				xa = clampf(v.length() - 0.6, 0.1, 9.0)
			phi_tieu = tran.nem_tieu4(position + ngam * 0.6, ngam, {"kieu": "banh", "bo": _bo_tieu(), "cay": _cay_tieu(), "ti_le": co_nguoi, "xa": xa, "gio_di": 0.5,
				"gio_xoay": 0.8, "gio_ve": 0.5, "sat": sat_thuong_chieu * 0.6, "nhan_xoay": 0.3, "nhan_ve": 0.6,
				"ban_kinh": 1.3, "nga": true})
			if hoi_tieu and hoi_tieu.has_method("them_j"):
				hoi_tieu.them_j(ngam, 4)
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
		if cb.has("K_LAP") and da_trung and t_chieu < giu_k and khung > cb.K_LAP[THE[huong]][1]:
			khung = cb.K_LAP[THE[huong]][0]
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


## Để lại bóng xanh của dáng hiện tại rồi tan thành bụi pixel. dam: bóng rõ dáng người gần hết giờ rồi mới tan.
func _de_bong(giay: float, tan_dau: float, mau_bong := Color(0.35, 0.7, 1.0), lui := 1.0, dam := false, muc := false) -> void:
	var b := DUNG_HINH.tao(ten_dang, hinh_danh.hframes, hinh_danh.vframes, false)
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	b.frame = hinh_danh.frame
	b.flip_h = hinh_danh.flip_h
	TB.to_ao(b.material_override, ten_dang, hinh_danh.texture.get_size() / Vector2(hinh_danh.hframes, hinh_danh.vframes))
	b.material_override.set_shader_parameter("bong", 1.0)
	b.material_override.set_shader_parameter("bong_mau", mau_bong)
	if muc:      # bóng đen viền cam thay cho bóng một màu
		b.material_override.set_shader_parameter("bong", 0.0)
		b.material_override.set_shader_parameter("nguoc", 2.0)
	b.material_override.set_shader_parameter("lui", lui)      # lướt lên phía bắc: bóng để lại ở gần máy quay hơn, đẩy ra sau cho khỏi che người
	tran.add_child(b)
	b.scale = hinh_danh.scale
	b.position = position + Vector3(0, hinh_danh.position.y, hinh_danh.position.z - 0.06)
	var tw := b.create_tween()
	if dam:
		tw.tween_method(DUNG_HINH.chinh.bind(b.material_override, "tan"), tan_dau * 0.35, 0.33, giay * 0.92)
		tan_dau = 0.33
		giay *= 0.25
	tw.tween_method(DUNG_HINH.chinh.bind(b.material_override, "tan"), tan_dau, 1.0, giay)
	tw.tween_callback(b.queue_free)


## Quái gọi khi đánh trúng nhân vật.
func trung_don(luong: float, luc: Vector3, ai: Node3D = null) -> bool:
	# Đòn quật tới đúng lúc đang lướt cũng tính là né hoàn hảo
	if trang_thai == LUOT and not da_ne and ai != null:
		_ne_hoan_hao(ai)
		return false
	if trang_thai == KY_NANG and is_instance_valid(chieu_nay) and chieu_nay.mien:
		chieu_nay.do_don(ai)
		return false
	if bat_tu > 0.0 or trang_thai in [CHET, KEO]:
		return false
	if is_instance_valid(buff) and buff.ne(ai):
		return false
	luong *= he_thu
	var vung: bool = is_instance_valid(buff) and buff.has_method("do_bot")      # Kim Ngưu Giáp: giảm sát thương, không bị đẩy lùi, không bị ngắt đòn
	if vung:
		luong = buff.do_bot(luong)
	var co_khien := is_instance_valid(ho_the)
	if co_khien:
		luong = ho_the.khien_do(luong, ai)
	if ai != null and is_instance_valid(ai) and "khieu" in ai and ai.khieu > 0.0:      # con đang bị khiêu khích đánh loạn, nhẹ đi một phần tư
		luong *= 0.75
	if dung_da:      # phái Rìu: cột đá đứng quanh mình đỡ bớt
		luong = dung_da.do_don(luong)
	if is_instance_valid(buff_j) and buff_j.has_method("do_nuoc"):      # Nín Thở: màn nước đỡ bớt
		luong = buff_j.do_nuoc(luong)
	if is_instance_valid(buff_j):      # chiêu buff mới đáp trả con vừa đánh mình
		buff_j.bi_danh(ai if is_instance_valid(ai) else null, luong)
	if khien > 0.0:
		co_khien = true
		var do_ := minf(khien, luong)
		khien -= do_
		luong -= do_
		tran.hien_so(position + Vector3(0, 0.25, 0), "Khiên %d" % roundi(do_), Color(1.0, 0.82, 0.4), 0.9)
		if luong < 0.5:
			bat_tu = 0.5
			tran.rung(0.08)
			return true
	mau = maxf(mau - luong, 0.0)
	if mau <= 0.0 and is_instance_valid(viec) and viec.do_chet():
		tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
		tran.rung(0.3)
		return true
	if mau <= 0.0 and is_instance_valid(ho_menh) and ho_menh.do_chet():
		tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
		tran.rung(0.3)
		return true
	if mau <= 0.0 and is_instance_valid(be) and be.do_chi_tu():      # mốc 3 của Hội Nhóc, sau Niết Bàn
		tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
		tran.rung(0.3)
		return true
	if cuoi:
		xuong_ngua()
	var giu_chieu := (trang_thai == KY_NANG or vung or co_khien) and mau > 0.0      # đang ra chiêu 1-5: mất máu nhưng không bị ngắt
	if not giu_chieu:
		day = luc
	bat_tu = 0.8
	nhay = 0.0 if co_khien else 0.8
	tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
	tran.rung(0.2)
	if not giu_chieu:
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
	if dong_ho > 2.5 and not is_instance_valid(bang_hoi_sinh):      # có bảng thì đợi người chơi chọn
		song_lai(cho_dau)


# ---------------- cấp và chỉ số ----------------

## Loại sát thương của đòn đang đánh: theo phái, riêng chiêu 1-5 (so 0..4) được ghi loại khác trong ky_nang.gd.
func loai_dam(so := -1) -> String:
	var phai := TV.loai_phai(bo_hinh)
	if so < 0 and don_giao and LOI_THUONG.cua(self):      # cây thương đang mang sét
		return "chuan"
	return KN.BO[bo_hinh].chieu[so].get("loai", phai) if so >= 0 else phai


## Sức đánh theo phái đang chơi. J gấp 1, K gấp 10/3, kiếm khí gấp 2.
func _tinh_cong() -> void:
	var c: float = TV.chi_so()[TV.loai_phai(bo_hinh)]
	sat_thuong = c * he_sat
	sat_thuong_chieu = c * 10.0 / 3.0
	sat_kiem_khi = c * 2.0


## Tính lại mọi chỉ số sau khi lên cấp, cộng điểm, tẩy điểm, thay đồ. Lên cấp: máu tối đa tăng bao nhiêu thì máu đang có được thêm bấy nhiêu;
## thay đồ (giu_phan): đang còn mấy phần máu, chân khí thì vẫn còn chừng ấy. Mặc đúng bộ môn phái thì chỉ số y như trong tu_vi.gd.
func tinh_chi_so(giu_phan := false) -> void:
	var t: Dictionary = TB.hon(bo_hinh)
	TV.do_cong = t.cong / 100.0
	TV.do_mau = t.mau
	var c := TV.chi_so()
	var phan := mau / mau_toi_da
	var phan_luc := noi_luc / noi_luc_toi_da
	var them: float = c.mau - mau_toi_da
	mau_toi_da = c.mau
	noi_luc_toi_da = LUC_GOC + t.luc
	if mau > 0.0 and trang_thai != KEO:
		mau = maxf(phan * mau_toi_da, 1.0) if giu_phan else clampf(mau + maxf(them, 0.0), 1.0, mau_toi_da)
	noi_luc = phan_luc * noi_luc_toi_da
	he_giay = 1.0 + t.toc / 100.0
	he_thu = TB.he_thu(bo_hinh)
	bao_kich = c.bao
	nhanh_nhen = c.nhanh
	_tinh_cong()


## Thêm một lớp khiên: đỡ được `luong` sát thương trong `giay` giây. Còn khiên cũ thì cộng dồn, nhiều nhất `tran_khien` phần máu tối đa.
func them_khien(luong: float, giay: float, tran_khien := 0.5) -> void:
	if mau <= 0.0:
		return
	khien = maxf(khien, minf(khien + luong, mau_toi_da * tran_khien))
	khien_toi = maxf(khien, khien_toi if khien_giay > 0.0 else 1.0)
	khien_giay = maxf(khien_giay, giay)
	if not is_instance_valid(khien_hinh) and not KN.BO[bo_hinh].has("khien_an"):
		khien_hinh = preload("res://chien_dau/khien_quanh.gd").new()
		khien_hinh.nguoi = self
		add_child(khien_hinh)


## Hồi máu, hiện số xanh lá.
func hoi_mau(luong: float) -> void:
	if mau <= 0.0 or trang_thai in [CHET, KEO]:
		return
	var them := minf(luong, mau_toi_da - mau)
	if them < 0.5:
		return
	mau += them
	tran.hien_so(position + Vector3(0, 0.3, 0), "+%d" % roundi(them), Color(0.45, 1.0, 0.5), 1.0)


## Hạ quái được kinh nghiệm. Lên cấp thì đầy máu, đầy chân khí.
func nhan_kinh_nghiem(n: int) -> void:
	if TV.them_kn(n) == 0:
		return
	tinh_chi_so()
	if mau > 0.0 and trang_thai != KEO:
		mau = mau_toi_da
		noi_luc = noi_luc_toi_da
	tran.hien_so(position + Vector3(0, 0.6, 0), "Lên cấp %d!" % TV.cap, VANG, 1.7)
	tran.vong_phep(position, 3.4, 0.9, Color(1.0, 0.82, 0.35))
	if tran.bang and tran.bang.has_method("len_cap"):
		tran.bang.len_cap()


## Đứng dậy ở `cho` với `phan` phần máu, bất tử 2 giây.
func song_lai(cho: Vector3, phan := 1.0) -> void:
	position = cho
	reset_physics_interpolation()
	day = Vector3.ZERO
	mau = mau_toi_da * phan
	noi_luc = noi_luc_toi_da
	bat_tu = 2.0
	nhay = 2.0
	huong = "xuong"
	hinh.flip_h = false
	_doi(THUONG)


## Nằm yên cho bé con kéo đi; viec_be.gd dời chỗ và đổi trạng thái khi tới nơi.
func _keo() -> void:
	van = Vector3.ZERO
	_khung_danh(cb.HANG_NGA, 3)


func _doi(tt: int) -> void:
	# Chiêu K bị ngắt (lướt, trúng đòn) trước khi kịp ra gì thì trả lại chân khí và hồi chiêu
	if trang_thai == CHIEU and tt != CHIEU and not da_trung and so_ao == 0:
		hoi_noi_luc(noi_luc_k)
		hoi_chieu = 0.0
	if trang_thai == KY_NANG:
		vl_danh.set_shader_parameter("nguoc", 0.0)
	if trang_thai == KY_NANG and tt != KY_NANG:
		_gan_tam(ten_combo, cb.COT, cb.HANG)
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


## Quay mặt khi đi lại: bấm chéo thì quay chéo, còn lại như _quay. Đi chéo thì đòn đánh tính là góc ngang, đúng phía đang nhìn.
func _quay_di(d: Vector2, duoc: bool, delta: float) -> void:
	var x := absf(d.x)
	var y := absf(d.y)
	if duoc and minf(x, y) > maxf(x, y) * (CHEO_THOI if cheo != "" else CHEO_TOI):
		huong = "trai"
		cheo = "cheo_len" if d.y < 0.0 else "cheo_xuong"
		hinh.flip_h = d.x > 0.0
		gio_thang = 0.0
		return
	if cheo != "":
		gio_thang += delta
		if gio_thang < CHEO_GIU:
			return
	_quay(d)


## Tên hướng của hình đi lại đang hiện.
func _mat(duoc: bool) -> String:
	return cheo if duoc and cheo != "" else huong


## Đặt cỡ và chỗ đứng theo hướng đang quay, để quay hướng nào người cũng to như nhau và chân chạm đất.
func _chinh_huong(gan := false) -> void:
	var b: Dictionary = CO_HUONG.BANG.get(bo_hinh, {})
	var co_di: float = CO_DI.get(bo_hinh, co_nguoi)
	var ten := String(hinh.animation)
	var v: Array = b.get(ten.substr(ten.find("_") + 1), [1.0, 0.0, 0.0, 0.0])
	var kieu := maxi(KIEU.find(ten.get_slice("_", 0)), 0)
	hinh.scale = Vector3(0.88, 1.05, 1.0) * co_di * v[0]
	hinh.position.y = 1.41 * co_di * v[0]
	hinh.position.z = v[1 + kieu] * HA * co_di
	# Chiêu 1-5 tự nhấc người lên và canh hiệu ứng theo cỡ vẽ gốc: chỉ đặt lúc gắn tấm, rồi để chiêu lo
	if trang_thai == KY_NANG and _tam_rieng():
		if not gan:
			return
		v = [1.0, 0.0, 0.0, 0.0]
	else:
		v = b.get(cheo if tam_cheo else huong, [1.0, 0.0, 0.0, 0.0])
	hinh_danh.scale = Vector3(0.88, 1.05, 1.0) * co_nguoi * v[0]
	hinh_danh.position.y = goc_danh * v[0] + (chieu_nay.cao if trang_thai == KY_NANG and is_instance_valid(chieu_nay) else 0.0)
	hinh_danh.position.z = (v[1] if tam_cheo else 0.0) * HA * co_nguoi
	vet.scale = hinh_danh.scale
	vet.position.y = 1.716 * co_nguoi * v[0]
	if cuoi:
		hinh_ngua.position.z = CO_HUONG.NGUA[_mat(ngua_cheo)] * 0.85 * HA


## Quay mặt khi ra đòn. Nhân vật chỉ có đòn góc ngang thì luôn quay ngang về phía đánh.
func _quay_danh(d: Vector2, duoc_cheo := true) -> void:
	if duoc_cheo and not cb_cheo.is_empty():
		var x := absf(d.x)
		var y := absf(d.y)
		if minf(x, y) > maxf(x, y) * (CHEO_THOI if cheo != "" else CHEO_TOI):
			huong = "trai"
			cheo = "cheo_len" if d.y < 0.0 else "cheo_xuong"
			hinh.flip_h = d.x > 0.0
			gio_thang = 0.0
			return
	if not chi_ngang:
		_quay(d)
		return
	huong = "trai"
	if absf(d.x) > 0.01:
		hinh.flip_h = d.x > 0


## Hướng đang nhìn trên mặt đất.
func nhin() -> Vector3:
	if cheo != "":
		return Vector3(1.0 if hinh.flip_h else -1.0, 0.0, -1.0 if cheo == "cheo_len" else 1.0).normalized()
	match huong:
		"len": return Vector3.FORWARD
		"xuong": return Vector3.BACK
	return Vector3.RIGHT if hinh.flip_h else Vector3.LEFT


func _doc_phim() -> Vector2:
	if trang_thai in [CHET, KEO] or has_meta("dang_noi"):     # đang nói chuyện với NPC: đứng yên
		return Vector2.ZERO
	var d := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	d.x += float(Input.is_physical_key_pressed(KEY_D)) - float(Input.is_physical_key_pressed(KEY_A))
	d.y += float(Input.is_physical_key_pressed(KEY_S)) - float(Input.is_physical_key_pressed(KEY_W))
	return d.limit_length(1.0)
