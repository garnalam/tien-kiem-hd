extends RefCounted
## Cấp, kinh nghiệm và điểm tiềm năng của người chơi. Mọi con số cân bằng nằm ở đây, muốn chỉnh thì sửa các hằng bên dưới.
## Mỗi cấp tự tăng một ít Công và Máu, thêm 3 điểm để tự cộng (ui/tui_do/tui_do.gd, trang Tiềm Năng). Cộng thẳng số, không cộng %.
## Giữ trong user://tu_vi.json, dùng chung cho mọi nhân vật đang chơi (đổi phái bằng F2 không mất cấp).

const CAP_TOI := 100
const DIEM_CAP := 3            # điểm mỗi cấp
const TAY_MIEN_PHI := 3

const CONG_GOC := 120          # cả Công vật lí lẫn Công phép
const CONG_CAP := 7            # tự tăng mỗi cấp
const CONG_DIEM := 3           # mỗi điểm Ngoại lực: Công vật lí; mỗi điểm Nội lực: Công phép
const MAU_GOC := 1000
const MAU_CAP := 120
const MAU_DIEM := 40           # mỗi điểm Thể chất
const BAO_GOC := 50            # 10 Bạo kích = 1% ra đòn bạo kích
const BAO_DIEM := 3            # mỗi điểm Thân pháp
const NHANH_DIEM := 3          # mỗi điểm Thân pháp; 10 Nhanh nhẹn = đánh thường nhanh hơn 1%
const BAO_NHAN := 1.5          # đòn bạo kích mạnh gấp mấy

const LOAI := ["ngoai", "noi", "than", "the"]
## Phái đánh bằng phép; các phái còn lại đánh vật lí. Chiêu nào khác loại với phái thì thêm "loai": "phep" / "vat_li" vào chiêu đó trong chien_dau/ky_nang.gd.
const PHEP := ["thuy_truong", "thuy_quat", "tho_dan"]
## Phái ra đòn nhanh: gợi ý có thêm Thân pháp.
const NHANH := ["moc_cung", "hoa_tieu4", "kim_kiem"]

static var cap := 1
static var kn := 0                                          # kinh nghiệm đã có trong cấp này
static var cong := {"ngoai": 0, "noi": 0, "than": 0, "the": 0}
static var da_tay := 0
static var tep := "user://tu_vi.json"
static var da_nap := false
static var do_cong := 0.0      # vũ khí đang cầm thêm bấy nhiêu phần công, áo giáp và ngọc thêm bấy nhiêu máu (nhan_vat.gd tinh_chi_so)
static var do_mau := 0


# ---------------- lưu ----------------

## Nạp một lần. Chạy bằng -s (bài thử, chụp hình) thì dùng tệp riêng và bắt đầu từ cấp 1, không đụng bản lưu của người chơi.
static func nap() -> void:
	if da_nap:
		return
	da_nap = true
	if Engine.get_main_loop().get_script() != null:
		tep = "user://tu_vi_thu.json"
		return
	doc()


static func doc() -> void:
	if not FileAccess.file_exists(tep):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(tep))
	if not d is Dictionary:
		push_warning("Tu vi: không đọc được " + tep + ", giữ lại bản hỏng ở .hong")
		DirAccess.copy_absolute(ProjectSettings.globalize_path(tep), ProjectSettings.globalize_path(tep + ".hong"))
		return
	cap = clampi(int(d.get("cap", 1)), 1, CAP_TOI)
	kn = clampi(int(d.get("kn", 0)), 0, maxi(can(cap) - 1, 0))
	da_tay = maxi(int(d.get("da_tay", 0)), 0)
	var c: Variant = d.get("cong", {})
	for l: String in LOAI:
		cong[l] = maxi(int(c.get(l, 0)), 0) if c is Dictionary else 0
	if con_lai() < 0:                                     # tệp bị sửa tay hoặc luật đổi: trả lại hết điểm để cộng lại
		_xoa_diem()


static func luu() -> void:
	var f := FileAccess.open(tep, FileAccess.WRITE)
	if f == null:
		push_warning("Tu vi: không ghi được " + tep)
		return
	f.store_string(JSON.stringify({"cap": cap, "kn": kn, "cong": cong, "da_tay": da_tay}, "\t"))


# ---------------- kinh nghiệm ----------------

## Kinh nghiệm cần để từ cấp c lên c + 1. Nhắm cấp 20 khoảng 12 giờ, cấp 30 khoảng 25 giờ, cấp 60 khoảng 85 giờ (docs/co_che_choi.md),
## cấp 100 khoảng 205 giờ;
## năm cấp đầu bớt lại cho mau.
static func can(c: int) -> int:
	if c >= CAP_TOI:
		return 0
	var g := 2500.0 * (pow(c, 1.727) - pow(c - 1, 1.727)) * minf(0.3 + 0.14 * (c - 1), 1.0)
	return roundi(g / 10.0) * 10


## Hạ một con được bấy nhiêu kinh nghiệm: con càng trâu càng nhiều.
static func kn_quai(so: Dictionary) -> int:
	return maxi(roundi(so.mau * 0.1), 1)


## Cộng kinh nghiệm, trả về số cấp vừa lên.
static func them_kn(n: int) -> int:
	if cap >= CAP_TOI or n <= 0:
		return 0
	var cu := cap
	kn += n
	while cap < CAP_TOI and kn >= can(cap):
		kn -= can(cap)
		cap += 1
	if cap >= CAP_TOI:
		kn = 0
	luu()
	return cap - cu


## Phần đầy của thanh kinh nghiệm, 0..1.
static func phan() -> float:
	return 1.0 if cap >= CAP_TOI else float(kn) / can(cap)


static func canh_gioi(c := cap) -> String:
	if c <= 15:
		return "Luyện Khí tầng %d" % (1 + (c - 1) * 9 / 15)
	if c > 60:                                            # hai bậc sau, mỗi bậc 20 cấp
		return "%s %s kỳ" % ["Hóa Thần" if c <= 80 else "Luyện Hư", ["sơ", "trung", "hậu"][(c - 61) % 20 * 3 / 20]]
	var b := (c - 1) / 15
	return "%s %s kỳ" % [["", "Trúc Cơ", "Kim Đan", "Nguyên Anh"][b], ["sơ", "trung", "hậu"][mini((c - 1 - b * 15) / 5, 2)]]


# ---------------- điểm ----------------

static func tong_diem() -> int:
	return DIEM_CAP * (cap - 1)


static func da_cong() -> int:
	return cong.ngoai + cong.noi + cong.than + cong.the


static func con_lai() -> int:
	return tong_diem() - da_cong()


## Tính thật các điểm đang thử. Quá số điểm còn lại hoặc có số âm thì không nhận.
static func xac_nhan(thu: Dictionary) -> bool:
	var n := 0
	for l: String in LOAI:
		var v: int = thu.get(l, 0)
		if v < 0:
			return false
		n += v
	if n == 0 or n > con_lai():
		return false
	for l: String in LOAI:
		cong[l] += int(thu.get(l, 0))
	luu()
	return true


static func _xoa_diem() -> void:
	for l: String in LOAI:
		cong[l] = 0


## Lấy lại toàn bộ điểm. Game chưa có bạc thật nên hết lượt miễn phí vẫn tẩy được; có bạc rồi thì trừ ở đây.
static func tay() -> bool:
	if da_cong() == 0:
		return false
	_xoa_diem()
	da_tay += 1
	luu()
	return true


## Chia n điểm theo phái: 2 điểm chỉ số chính, 1 điểm Thể chất; phái ra đòn nhanh thì xen thêm Thân pháp.
static func goi_y(bo: String, n: int) -> Dictionary:
	var c := chinh(bo)
	var vong: Array = [c, c, "than", c, c, "the"] if _goc(bo) in NHANH else [c, c, "the"]
	var ra := {"ngoai": 0, "noi": 0, "than": 0, "the": 0}
	for i in n:
		ra[vong[(da_cong() + i) % vong.size()]] += 1
	return ra


# ---------------- chỉ số ----------------

static func _goc(bo: String) -> String:
	return bo.trim_suffix("_nam").trim_suffix("_nu")


## Loại sát thương của phái: "vat_li" hoặc "phep".
static func loai_phai(bo: String) -> String:
	return "phep" if _goc(bo) in PHEP else "vat_li"


## Chỉ số nên dồn của phái: "ngoai" hoặc "noi".
static func chinh(bo: String) -> String:
	return "noi" if loai_phai(bo) == "phep" else "ngoai"


## Chỉ số ở cấp hiện tại, cộng thêm các điểm đang thử nếu có.
static func chi_so(thu := {}) -> Dictionary:
	var l := cap - 1
	return {
		"vat_li": roundi((CONG_GOC + CONG_CAP * l + CONG_DIEM * (cong.ngoai + int(thu.get("ngoai", 0)))) * (1.0 + do_cong)),
		"phep": roundi((CONG_GOC + CONG_CAP * l + CONG_DIEM * (cong.noi + int(thu.get("noi", 0)))) * (1.0 + do_cong)),
		"bao": BAO_GOC + BAO_DIEM * (cong.than + int(thu.get("than", 0))),
		"nhanh": NHANH_DIEM * (cong.than + int(thu.get("than", 0))),
		"mau": MAU_GOC + MAU_CAP * l + MAU_DIEM * (cong.the + int(thu.get("the", 0))) + do_mau,
	}
