extends RefCounted
## Hội Nhóc Năm Vùng: thân mật chung với bảy bé chính, mỗi vùng một bé (xem CHINH). Các bé khác chỉ nói chuyện thường.
## Mỗi ngày: nói chuyện lần đầu +2, xong một việc +8. Đủ 10 điểm mỗi ngày thì đầy 500 sau đúng 50 ngày.
## Mốc 50 (5 ngày): bé gọi dậy khi ngã. 200 (20 ngày): kẹo tiếp sức. 500 (50 ngày): bé che đòn chí tử.
## Tệp này giữ điểm, lưu, lời thoại. Phần chạy trong bản đồ (trái cây, trốn tìm, kéo người) ở viec_be.gd.

const DIEM_NOI := 2
const DIEM_VIEC := 8
const MOC := [50, 200, 500]
const DAY := 500
const TEN_MOC := ["Người lạ", "Quen mặt", "Thân", "Tri kỷ"]
const GIAY_KEO := 1800          # kẹo tiếp sức: 30 phút một lần
const GIAY_TRON := 60.0         # trốn tìm
## Bảy bé chính: bản đồ, tên nút, tên gọi, việc riêng, bé gọi người chơi và tự xưng thế nào, hình (canh/nguoi/<anh>.png).
const CHINH := {
	"trung_chau": {"canh": "res://canh/trung_chau/cho_dong/cho_dong.tscn", "nut": "TreCon", "anh": "tre_con", "ten": "Bé Con", "rieng": "keo", "goi": "huynh", "xung": "muội"},
	"kim": {"canh": "res://canh/kim/lang_tho_mo/lang_tho_mo.tscn", "nut": "TreCon", "anh": "be_den_mo", "ten": "Bé Đèn Mỏ", "rieng": "den", "goi": "huynh", "xung": "muội"},
	"moc": {"canh": "res://canh/moc/thu_oc/thu_oc.tscn", "nut": "BeTrenGoc", "anh": "be_tren_goc", "ten": "Bé Đứng Trên Gốc", "rieng": "cay", "goi": "chú", "xung": "cháu"},
	"thuy": {"canh": "res://canh/thuy/pho_kenh/pho_kenh.tscn", "nut": "BeThaThuyen", "anh": "be_thuyen", "ten": "Bé Thả Thuyền", "rieng": "thuyen", "goi": "huynh", "xung": "đệ"},
	"hoa": {"canh": "res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn", "nut": "BeTapDao", "anh": "be_dao", "ten": "Bé Tập Đao", "rieng": "ne", "goi": "ngươi", "xung": "ta"},
	"tho": {"canh": "res://canh/tho/dong_co/dong_co.tscn", "nut": "BeLuaBe", "anh": "lua_be", "ten": "Bé Lùa Bê", "rieng": "be_lac", "goi": "chú", "xung": "cháu"},
	"hac_vuc": {"canh": "res://canh/hac_vuc/trai_luu_day/trai_luu_day.tscn", "nut": "DuaTreTrai", "anh": "tre_trai", "ten": "Đứa Trẻ", "rieng": "troi", "goi": "ngươi", "xung": "ta"},
}
## Áo các bé mặc hình cô bé áo đỏ mà không phải bé chính, theo vùng: áo đỏ chỉ dành cho Bé Con ở Chợ Đông.
const AO_VUNG := {"trung_chau": "8f6fc0", "kim": "9fb2c4", "moc": "5d8a5a", "thuy": "4f86c6", "hoa": "c98a4a", "tho": "a5814f", "hac_vuc": "6b6478"}
const DANH_HIEU := "Sư Phụ Của Bé Con"      # quà ẩn: đã giúp đủ bảy bé
const LOAI_CHUNG := ["tron", "tin"]          # việc bé nào cũng có thể nhờ, xen với việc riêng
const TEN_LOAI := {"keo": "Kẹo hồng quả", "tron": "Trốn tìm", "tin": "Đưa tin", "den": "Thắp đèn", "cay": "Tưới cây con",
		"thuyen": "Vớt thuyền giấy", "ne": "Tập né đòn", "be_lac": "Tìm bê lạc", "troi": "Chuyện bầu trời"}
## Việc đi tới từng món trong bản đồ: số món, hình trước, hình sau khi chạm ("" = nhặt đi), nhặt sát mép (bờ nước) hay không, dòng HUD, chữ nổi.
const GOM := {
	"keo": {"so": 3, "anh": "res://ui/tui_do/bt_qua_do.png", "sau": "", "mep": false, "hud": "Nhặt hồng quả (%d/%d)", "noi": "Hồng quả %d/%d"},
	"thuyen": {"so": 3, "anh": "res://ui/than_mat/hinh/thuyen_giay.png", "sau": "", "mep": true, "hud": "Vớt thuyền giấy (%d/%d)", "noi": "Thuyền giấy %d/%d"},
	"den": {"so": 4, "anh": "res://ui/than_mat/hinh/den_tat.png", "sau": "res://ui/than_mat/hinh/den_sang.png", "mep": false, "hud": "Thắp đèn dẫn đường (%d/%d)", "noi": "Đèn sáng %d/%d"},
	"cay": {"so": 3, "anh": "res://ui/than_mat/hinh/cay_heo.png", "sau": "res://ui/than_mat/hinh/cay_xanh.png", "mep": false, "hud": "Tưới cây con (%d/%d)", "noi": "Cây tươi lại %d/%d"},
}
const NE_GIAY := 30.0           # tập né đòn: chịu được bấy nhiêu giây
const NE_THUA := 3              # trúng bấy nhiêu đòn thì thua, chơi lại
const TROI := ["Trời quê ta xanh lắm. Sáng sớm thì hơi hồng, chiều xuống lại vàng ươm.", "Ban đêm có trăng, tròn như cái bánh. Kể cho nó nghe, dặn nó đừng có đòi ăn.",
		"Sau cơn mưa có cầu vồng. Bảy màu bắc ngang trời, nhìn một lần là nhớ cả đời."]
const ANH_BE := ["tre_con", "tre_con_ngoi", "tre_con_ngoi_tay", "be_dao", "be_nhat_tieu", "be_go_chum", "be_thuyen", "lua_be", "tre_trai", "be_den_mo", "be_tren_goc"]
const MON := ["viên bi xanh", "lông gà đỏ", "nút áo đồng", "vỏ sò", "hòn sỏi hình trái tim", "sợi dây ngũ sắc", "con dế gỗ", "mảnh sứ men lam"]
const TAM_BIET := ["tam_biet", "Tạm biệt.", ""]
const DAU_HOI := "cho_dong"     # bé Chợ Đông là đầu hội, tuyến nhiệm vụ mở ở đây

## Lời nhắn của việc "Đưa tin": lời bé dặn, rồi [câu nói, người nghe đáp]; câu đầu là câu đúng.
const TIN := [
	["Chiều nay Hội Nhóc diễn rối, mời mọi người tới xem!",
		["Chiều nay tụi nhỏ diễn rối, mời tới xem.", "Diễn rối à? Để ta kiếm chỗ ngồi trước."],
		["Chiều nay tụi nhỏ đi hái rau dối.", "Hái rau dối? Rau gì lạ vậy... Cậu nghe lại giùm ta xem."],
		["Chiều nay tụi nhỏ xin nghỉ ngủ tối.", "Ngủ tối thì ai chẳng ngủ. Hình như cậu nhớ nhầm rồi."]],
	["Ai nhặt được chiếc dép rơm bên trái thì trả lại cho tụi {m}!",
		["Có ai nhặt được chiếc dép rơm bên trái không?", "À, ta thấy rồi, để ta treo lên cho dễ tìm."],
		["Có ai nhặt được con mèo mun bên phải không?", "Mèo thì ta không thấy. Mà mèo nào lại có bên phải?"],
		["Có ai muốn mua dép rơm không?", "Cậu chuyển nghề bán dép à? Chắc không phải lời của tụi nhỏ đâu."]],
	["Tối nay đừng cho Hội Nhóc ăn khuya, cả hội đang đau bụng vì ăn mận xanh!",
		["Tụi nhỏ đau bụng vì mận xanh, tối đừng cho ăn khuya.", "Lại mận xanh! Để ta nấu cho chúng nồi cháo loãng."],
		["Tụi nhỏ đói bụng, tối nay cho ăn thêm mận xanh.", "Ăn thêm nữa thì chết! Cậu nhớ kỹ lại xem nào."],
		["Tụi nhỏ dặn tối nay đừng đi đâu.", "Ta có đi đâu bao giờ. Chúng nó dặn vậy thật à?"]],
	["Cảm ơn vì hôm trước đã che mưa cho cả hội!",
		["Tụi nhỏ cảm ơn vì hôm trước đã cho trú mưa.", "Có gì đâu. Lần sau mưa cứ chạy vào đây."],
		["Tụi nhỏ xin lỗi vì hôm trước làm đổ mưa.", "Mưa mà cũng do chúng nó đổ? Ha ha, cậu nói nhầm rồi."],
		["Tụi nhỏ đòi trả tiền cái ô.", "Ta có cầm cái ô nào đâu. Hỏi lại xem?"]],
	["Có con chim non rơi khỏi tổ, đi ngang nhớ nhìn dưới chân nha!",
		["Có chim non rơi khỏi tổ, đi ngang nhớ nhìn dưới chân.", "Tội nghiệp. Ta sẽ dặn mọi người bước nhẹ thôi."],
		["Có chim to bay ngang, nhớ nhìn lên trời.", "Ta nhìn nãy giờ có thấy gì đâu, mỏi cả cổ. Thật vậy à?"],
		["Đi ngang nhớ nhìn dưới chân kẻo giẫm phải tụi nhỏ.", "Tụi nhỏ mà nhỏ tới vậy sao? Cậu nhớ lại xem."]],
]

static var diem := 0
static var mo_dau := 0          # tuyến mở đầu: 0 chưa nhận, 1 đang tìm bé, 2 tìm thấy và bé đòi kẹo, 3 đã có kẹo, 4 xong
static var ngay_noi := ""       # ngày gần nhất được điểm nói chuyện
static var ngay_xong := ""      # ngày gần nhất làm xong việc
static var viec := {}           # việc đang nhận: loai, canh, nut, xong (chờ trả), và số liệu riêng của từng loại
static var viec_truoc := ""
static var so_viec := 0
static var hop: Array = []      # các món trong Hộp Kho Báu
static var hop_lanh := false    # mốc 3: hộp còn lành thì đỡ được một đòn
static var keo_luc := 0.0       # giờ (unix) lần cuối được ném kẹo
static var neo := {}            # bé gọi dậy khi ngã: canh (đường dẫn .tscn), nut, ten
static var quen := {}           # khoá vùng -> đã giúp bé chính vùng đó mấy lần (có mặt trong này = đã gặp)
static var may: Node3D          # viec_be.gd của bản đồ đang đứng
static var tep := "user://hoi_nhoc.json"
static var ngay_gia := ""       # bài kiểm đặt ngày giả ở đây
static var da_nap := false


# ---------------- lưu ----------------

## Nạp tiến trình một lần. Bài kiểm (chạy bằng -s) dùng tệp riêng và bắt đầu trắng, không đụng tiến trình của người chơi.
static func nap() -> void:
	if da_nap:
		return
	da_nap = true
	if Engine.get_main_loop().get_script() != null:
		tep = "user://hoi_nhoc_thu.json"
		return
	doc()


static func doc() -> void:
	if not FileAccess.file_exists(tep):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(tep))
	if not d is Dictionary:
		push_warning("Hội Nhóc: không đọc được " + tep + ", giữ lại bản hỏng ở .hong")
		DirAccess.copy_absolute(ProjectSettings.globalize_path(tep), ProjectSettings.globalize_path(tep + ".hong"))
		return
	diem = clampi(int(d.get("diem", 0)), 0, DAY)
	mo_dau = int(d.get("mo_dau", 0))
	ngay_noi = str(d.get("ngay_noi", ""))
	ngay_xong = str(d.get("ngay_xong", ""))
	viec = d.get("viec", {})
	viec_truoc = str(d.get("viec_truoc", ""))
	so_viec = int(d.get("so_viec", 0))
	hop = d.get("hop", [])
	hop_lanh = bool(d.get("hop_lanh", false))
	keo_luc = float(d.get("keo_luc", 0.0))
	neo = d.get("neo", {})
	quen = d.get("quen", {})
	if khoa_cua(neo.get("canh", ""), neo.get("nut", "")) == "":      # tệp lưu từ lúc bé nào cũng nhận được: bỏ bé không còn là bé chính
		neo = {}
	if khoa_cua(viec.get("canh", ""), viec.get("nut", "")) == "" or not TEN_LOAI.has(viec.get("loai", "")):
		viec = {}


static func luu() -> void:
	var f := FileAccess.open(tep, FileAccess.WRITE)
	if f == null:
		push_warning("Hội Nhóc: không ghi được " + tep)
		return
	f.store_string(JSON.stringify({"diem": diem, "mo_dau": mo_dau, "ngay_noi": ngay_noi, "ngay_xong": ngay_xong, "viec": viec,
			"viec_truoc": viec_truoc, "so_viec": so_viec, "hop": hop, "hop_lanh": hop_lanh, "keo_luc": keo_luc, "neo": neo, "quen": quen}, "\t"))


static func hom_nay() -> String:
	return ngay_gia if ngay_gia != "" else Time.get_date_string_from_system()


# ---------------- điểm và mốc ----------------

static func bac() -> int:
	var b := 0
	for m: int in MOC:
		if diem >= m:
			b += 1
	return b


## Cộng điểm, trả về mốc vừa lên (0 = chưa lên mốc nào).
static func cong(n: int, be: Node) -> int:
	var cu := bac()
	diem = mini(diem + n, DAY)
	var moi := bac()
	if moi > cu:
		if moi >= 1 and neo.is_empty() and be:
			_nhan_neo(be)
		if moi >= 3:
			hop_lanh = true
	luu()
	return moi if moi > cu else 0


static func san_keo() -> bool:
	var bay := Time.get_unix_time_from_system()
	keo_luc = minf(keo_luc, bay)      # đồng hồ máy bị vặn lùi thì không khoá kẹo mãi
	return bac() >= 2 and bay - keo_luc >= GIAY_KEO


static func san_do() -> bool:
	return bac() >= 3 and hop_lanh


static func da_xong_hom_nay() -> bool:
	return ngay_xong == hom_nay()


# ---------------- nhận ra ai là ai ----------------

static func ten_anh(npc: Node) -> String:
	var a: Texture2D = npc.get("anh")
	return a.resource_path.get_file().get_basename() if a else ""


static func la_be(npc: Node) -> bool:
	return is_instance_valid(npc) and ten_anh(npc) in ANH_BE


## Khoá vùng của bé chính đứng ở bản đồ `canh`, nút `nut`; "" = không phải bé chính.
static func khoa_cua(canh: String, nut: String) -> String:
	for k: String in CHINH:
		if CHINH[k].canh == canh and CHINH[k].nut == nut:
			return k
	return ""


static func khoa(npc: Node) -> String:
	if npc.has_meta("hn_goc"):      # bản tạm lúc bé đi trốn
		npc = npc.get_meta("hn_goc")
	return khoa_cua(canh_nay(npc), String(npc.name))


## Màu nhuộm áo cho hình cô bé áo đỏ; trong suốt = giữ nguyên.
static func mau_ao(npc: Node) -> Color:
	if not ten_anh(npc).begins_with("tre_con"):
		return Color.TRANSPARENT
	var k := khoa(npc)
	if k != "":
		return Color.TRANSPARENT
	return Color(AO_VUNG.get(canh_nay(npc).get_base_dir().get_base_dir().get_file(), "8f6fc0"))


static func nhuom(vl: ShaderMaterial, mau: Color) -> void:
	vl.set_shader_parameter("doi_ao", mau.a)
	vl.set_shader_parameter("ao_mau", Vector3(mau.r, mau.g, mau.b))


static var _cd_nhuom := {}
## Chân dung trong hộp thoại, nhuộm cùng màu áo với hình ngoài bản đồ.
static func chan_dung(npc: Node, cd: Texture2D) -> Texture2D:
	var mau := mau_ao(npc)
	if cd == null or mau.a == 0.0 or not cd.resource_path.get_file().begins_with("cd_tre_con"):
		return cd
	var ma := cd.resource_path + mau.to_html()
	if not _cd_nhuom.has(ma):
		var im := cd.get_image()
		for y in im.get_height():
			for x in im.get_width():
				var c := im.get_pixel(x, y)
				if c.a > 0.0 and c.s > 0.65 and (c.h < 0.032 or c.h > 0.955):      # cùng ngưỡng với nhan_vat/khoi.gdshader
					var d := mau * (c.v * 1.25)
					im.set_pixel(x, y, Color(minf(d.r, 1.0), minf(d.g, 1.0), minf(d.b, 1.0), c.a))
		_cd_nhuom[ma] = ImageTexture.create_from_image(im)
	return _cd_nhuom[ma]


## Dấu trên đầu người có nhiệm vụ: "co" = có việc để nhận (?), "dang" = đã nhận, chưa xong (? tối màu), "xong" = xong, chờ báo (!), "" = không có gì.
static func dau(npc: Node) -> String:
	var c := canh_nay(npc)
	if mo_dau < 4:
		if c != CHINH.trung_chau.canh:
			return ""
		if npc.name == "BaGia":
			return "co" if mo_dau == 0 else "dang"
		if npc.has_meta("hn_tron"):
			return {2: "dang", 3: "xong"}.get(mo_dau, "")      # đang đi tìm (1) thì không chỉ chỗ bé trốn
		return ""
	var k := khoa(npc)
	if k == "" or npc.has_meta("hn_tron"):
		return ""
	if not viec.is_empty():
		return ("xong" if viec.xong else "dang") if _la_viec_cua(npc) else ""
	return "" if da_xong_hom_nay() else "co"


## Đường dẫn .tscn của bản đồ đang đứng; "" khi chạy cảnh lẻ không có current_scene.
static func canh_nay(n: Node) -> String:
	var c := n.get_tree().current_scene
	return c.scene_file_path if c else ""


static func ten_canh(npc: Node) -> String:
	return canh_nay(npc).get_file().get_basename()


static func ten_ban_do(duong: String) -> String:
	var k := duong.get_file().get_basename()
	return str(load("res://ui/hud/hud.gd").TEN_BAN_DO.get(k, k.capitalize()))


static func _ten(npc: Node) -> String:
	var k := khoa(npc)
	if k != "":
		return CHINH[k].ten
	return str(load("res://ui/hoi_thoai/loi_thoai.gd").cua(npc).ten)


static func _xung(npc: Node) -> String:
	var k := khoa(npc)
	return CHINH[k].xung if k != "" else "em"


static func _la_viec_cua(npc: Node) -> bool:
	return not viec.is_empty() and viec.nut == String(npc.name) and viec.canh == canh_nay(npc)


static func _viec_o_day(npc: Node) -> bool:
	return not viec.is_empty() and viec.canh == canh_nay(npc)


static func _nhan_neo(be: Node) -> void:
	if be.has_meta("hn_goc"):      # đang nói với bé lúc trốn: lấy đúng bé thật
		be = be.get_meta("hn_goc")
	neo = {"canh": canh_nay(be), "nut": String(be.name), "ten": _ten(be)}


# ---------------- lời thoại ----------------

## Hộp thoại gọi lúc bắt chuyện: thêm câu của Hội Nhóc vào lời sẵn có. Không dính tới Hội thì trả lại y nguyên.
static func loi(npc: Node, goc: Dictionary) -> Dictionary:
	nap()
	if npc.has_meta("hn_tron"):
		return {"ten": _ten(npc), "cd": goc.cd, "goc": _tim_thay(npc)}
	var dl := goc.duplicate(true)
	var c := ten_canh(npc)
	var k := khoa(npc)
	if k == "" and la_be(npc):      # bé thường dùng chung lời với Bé Con: bỏ câu "bà em đang tìm"
		dl.goc.chon = dl.goc.chon.filter(func(x: Array) -> bool: return x[2] != "ba")
	if k != "":
		dl.ten = CHINH[k].ten
		if k == "kim":
			dl.cd = "be_den_mo"
			dl.goc = {"loi": ["Huynh có gặp cha muội không? Cha xuống mỏ từ lúc trời chưa sáng.", "Muội giữ đèn ở đây. Có đèn thì cha mới thấy đường về."], "chon": [TAM_BIET]}
		if mo_dau >= 4 and not quen.has(k):
			quen[k] = 0
			dl.goc.loi.append(_thay("A, huynh là người của Hội Nhóc! {M} là bạn của Bé Con ở Kinh Thành đó. (Đã gặp %d/%d bé)" % [quen.size(), CHINH.size()], npc))
		if c == DAU_HOI and mo_dau >= 4:      # đã tìm thấy bé, thôi nhắc bà đang tìm
			dl.goc.chon = dl.goc.chon.filter(func(x: Array) -> bool: return x[2] != "ba")
		_them(dl, ["nhiem_vu", "Chuyện Hội Nhóc.", "hn:hoi"])
		if mo_dau >= 4 and ngay_noi != hom_nay():
			ngay_noi = hom_nay()
			var len_moc := cong(DIEM_NOI, npc)
			dl.goc.loi.append("Thân mật +%d (%d/%d)." % [DIEM_NOI, diem, DAY] if len_moc == 0 else _loi_moc(len_moc, npc))
		return dl
	if c == DAU_HOI and mo_dau < 4:
		if npc.name == "BaGia":
			dl.goc = _ba_lao()
		elif mo_dau == 1 and npc.name in ["DauBep", "LamXiec", "BanVai"]:
			_them(dl, ["hoi", "Có thấy bé áo đỏ không?", "hn:manh_moi"])
		elif mo_dau == 2 and npc.name == "DauBep":
			_them(dl, ["tang_qua", "Xin một xâu kẹo dỗ bé.", "hn:xin_keo"])
	elif c == DAU_HOI and npc.name == "BaGia":
		dl.goc = {"loi": ["Con bé dạo này ngoan hẳn, cứ nhắc tới cậu suốt. Già cảm ơn cậu nhiều lắm."], "chon": [TAM_BIET]}
	if _viec_o_day(npc):
		if viec.loai == "keo" and int(viec.nhat) >= GOM.keo.so and not viec.xong and viec.bep == String(npc.name):
			_them(dl, ["nau_an", "Nhúng đường giúp 3 quả này.", "hn:nhung"])
		elif viec.loai == "tin" and String(npc.name) in viec.nguoi and not String(npc.name) in viec.da_noi:
			_them(dl, ["noi_chuyen", "Có lời nhắn của Hội Nhóc.", "hn:tin"])
		elif viec.loai == "troi" and String(npc.name) in viec.nguoi and not String(npc.name) in viec.da_noi:
			_them(dl, ["hoi", "Trời ở quê mình màu gì?", "hn:troi"])
	return dl


## Chèn một câu trả lời lên đầu; nhiều nhất 4 câu (phím 1-4), dư thì bỏ câu áp chót, giữ "Tạm biệt".
static func _them(dl: Dictionary, cau: Array) -> void:
	var ds: Array = dl.goc.chon
	ds.insert(0, cau)
	while ds.size() > 4:
		ds.remove_at(ds.size() - 2)


## Hộp thoại gọi khi chọn câu "hn:<k>": làm việc đó rồi trả về đoạn thoại kế. {} = đóng.
static func doan(k: String, npc: Node) -> Dictionary:
	match k:
		"hoi": return _hoi(npc)
		"nhan": return _nhan_viec(npc)
		"tra": return _tra_viec(npc)
		"choi_lai":
			if viec.loai == "ne":
				may.bat_dau_ne(npc)
				return _noi(npc, ["Nữa hả? Được, {m} không nương tay đâu!"], [["ti_thi", "Tới đi!", ""]])
			may.bat_dau_tron(npc)
			return _noi(npc, ["Lần này {m} trốn kỹ hơn nha. Nhắm mắt đếm tới ba đi!"], [["tam_biet", "Một, hai, ba!", ""]])
		"neo":
			_nhan_neo(npc)
			luu()
			return _noi(npc, ["Được rồi! Huynh mà ngã ở đâu, {m} chạy tới lay huynh dậy, đưa về đây."])
		"xem": return _xem(npc)
		"manh_moi": return _noi(npc, [{"DauBep": "Áo đỏ hả? Vừa đứng đây hít mùi mì, rồi chạy về phía mấy giỏ quả.",
				"LamXiec": "Con bé vỗ tay to nhất đám! Xem xong nó chui vào sau mấy giỏ quả gần đây.",
				"BanVai": "Có, có. Nó hỏi ta vải đỏ nào giống áo nó. Rồi bảo đi tìm hàng quả phía nam chợ."}.get(String(npc.name), "Ta không để ý.")])
		"nhan_mo_dau":
			mo_dau = 1
			luu()
			may.dat_mo_dau()
			return _noi(npc, ["Ôi, tốt quá! Con bé tóc buộc hai búi, mặc áo đỏ. Cậu thử hỏi mấy người trong chợ xem.", "Hễ có hàng quả, hàng kẹo là nó đứng lì ở đó."])
		"doi_keo":
			if mo_dau == 1:
				mo_dau = 2
				luu()
			return _noi(npc, ["Bà tìm muội hả? Muội chưa về đâu! Muội đang canh mấy giỏ quả này.", "Trừ khi... huynh có kẹo. Ông Đầu Bếp có kẹo đó!"])
		"xin_keo":
			mo_dau = 3
			luu()
			return _noi(npc, ["Ha ha, lại con bé áo đỏ chứ gì. Cầm lấy, bảo nó ăn xong nhớ về với bà."])
		"dua_keo":
			mo_dau = 4
			ngay_xong = hom_nay()
			so_viec += 1
			hop.append(MON[0])
			quen["trung_chau"] = 1
			cong(DIEM_VIEC, npc)
			may.dat_mo_dau.call_deferred()
			return _noi(npc, ["Kẹo! Huynh là người tốt nhất chợ này luôn!", "Muội nói huynh nghe bí mật nha: mỗi vùng đất có một bạn của Hội Nhóc tụi muội.",
					"Mỗi ngày Hội có một việc cần người lớn giúp. Huynh thấy bạn nào có dấu hỏi trên đầu là bạn của Hội đó!",
					"Cho huynh viên bi này, muội cất trong Hộp Kho Báu giùm huynh. (Thân mật +%d: %d/%d)" % [DIEM_VIEC, diem, DAY]])
		"nhung":
			viec.xong = true
			luu()
			return _noi(npc, ["Để ta nhúng qua nồi đường, chờ nguội... Xong! Đỏ bóng thế này đứa nào chẳng mê. Mang về cho bé đi."])
		"tin": return _dua_tin(npc)
		"troi":
			var i: int = viec.da_noi.size()
			viec.da_noi.append(String(npc.name))
			viec.xong = viec.da_noi.size() >= viec.nguoi.size()
			luu()
			return _noi(npc, [TROI[i % TROI.size()]])
	if k.begins_with("dap"):
		return _dap_tin(npc, int(k.substr(3)))
	return {}


## {m} = bé tự xưng, {M} = viết hoa ở đầu câu; "huynh" đổi theo cách bé ấy gọi người chơi (CHINH.goi).
static func _thay(s: String, npc: Node) -> String:
	var k := khoa(npc)
	if k != "" and CHINH[k].goi != "huynh":
		s = s.replace("huynh", CHINH[k].goi).replace("Huynh", _hoa_dau(CHINH[k].goi))
	return s.replace("{m}", _xung(npc)).replace("{M}", _hoa_dau(_xung(npc)))


static func _noi(npc: Node, ds: Array, chon: Array = [TAM_BIET]) -> Dictionary:
	return {"loi": ds.map(func(s: String) -> String: return _thay(s, npc)), "chon": chon}


static func _ba_lao() -> Dictionary:
	match mo_dau:
		0:
			return {"loi": ["Cậu trẻ ơi, cậu có thấy đứa cháu gái nhà già này đâu không? Con bé chạy đi chơi từ sáng..."],
					"chon": [["nhiem_vu", "Để cháu tìm giúp.", "hn:nhan_mo_dau"], TAM_BIET]}
		1:
			return {"loi": ["Cậu tìm thấy con bé chưa? Hỏi thử ông Đầu Bếp, cậu làm xiếc hay cô bán vải xem, họ tinh mắt lắm."], "chon": [TAM_BIET]}
	return {"loi": ["Thấy nó rồi à? Nó đòi kẹo hả? Trời ơi, con bé này... Cậu chiều nó giùm già một xâu nhé."], "chon": [TAM_BIET]}


static func _hoi(npc: Node) -> Dictionary:
	if mo_dau < 4:
		if ten_canh(npc) == DAU_HOI:
			return _noi(npc, ["Suỵt! Bí mật đó. Huynh nói chuyện với bà muội trước đi."])
		return _noi(npc, ["Hội Nhóc hả? Đầu hội là bạn áo đỏ ở Chợ Đông, trong Kinh Thành.", "Nghe nói bà bạn ấy đang tìm bạn ấy khắp chợ. Huynh tới giúp bà đi, rồi Hội mới tin huynh."])
	var ds: Array = []
	var loi_noi: Array = []
	if _la_viec_cua(npc) and viec.xong:
		loi_noi = ["Huynh làm xong rồi hả? Đưa {m} xem nào!"]
		ds.append(["nhiem_vu", "Xong rồi đây.", "hn:tra"])
	elif _la_viec_cua(npc):
		loi_noi = [_nhac_viec()]
		if viec.loai in ["tron", "ne"] and not may.dang_choi():
			ds.append(["ti_thi", "Chơi lại nào.", "hn:choi_lai"])
	elif da_xong_hom_nay():
		loi_noi = ["Hôm nay huynh giúp Hội rồi. Mai lại tới nha, {m} chờ!"]
	elif not viec.is_empty():
		loi_noi = ["Huynh đang giúp %s ở %s mà. Hay là huynh giúp {m} trước?" % [viec.ten, ten_ban_do(viec.canh)]]
		ds.append(["nhiem_vu", "Đổi sang giúp bé này.", "hn:nhan"])
	else:
		loi_noi = [_chao()]
		ds.append(["nhiem_vu", "Hôm nay có việc gì?", "hn:nhan"])
	if bac() >= 1:
		var dang_neo: bool = neo.get("nut", "") == String(npc.name) and neo.get("canh", "") == canh_nay(npc)
		if not dang_neo:
			ds.append(["hoi", "Nhờ bé gọi dậy khi ngã.", "hn:neo"])
	ds.append(["noi_chuyen", "Hội thân tới đâu rồi?", "hn:xem"])
	ds.append(TAM_BIET)
	return _noi(npc, loi_noi, ds)


static func _chao() -> String:
	var nghi := 0
	if ngay_xong != "":
		nghi = roundi((Time.get_unix_time_from_datetime_string(hom_nay()) - Time.get_unix_time_from_datetime_string(ngay_xong)) / 86400.0) - 1
	if nghi >= 1:
		return "Mấy bữa nay huynh không tới! Không sao, {m} vẫn để dành việc cho huynh nè."
	return "Huynh tới rồi! Hôm nay Hội có việc cho huynh đó."


static func _xem(npc: Node) -> Dictionary:
	var ke := -1
	for m: int in MOC:
		if diem < m:
			ke = m
			break
	var ds := ["Thân mật %d/%d: %s. Mỗi ngày nói chuyện +%d, giúp một việc +%d." % [diem, DAY, TEN_MOC[bac()], DIEM_NOI, DIEM_VIEC]]
	if ke > 0:
		ds.append("Tới %d điểm có quà ???. {M} không nói trước đâu, hì hì!" % ke)
	else:
		ds.append("Đầy rồi! Hộp Kho Báu %s" % ("đang lành, {m} giữ cho huynh đó." if hop_lanh else "đang vỡ. Giúp Hội một việc là {m} dán lại liền."))
	if not hop.is_empty():
		ds.append("Trong Hộp Kho Báu có %d món, món mới nhất là %s." % [hop.size(), hop[-1]])
	ds.append("Đã giúp %d/%d bé của Hội. %s" % [so_be_da_giup(), CHINH.size(), "Danh hiệu: " + DANH_HIEU + "." if co_danh_hieu() else "Đủ hết thì có ???."])
	if not neo.is_empty():
		ds.append("Huynh mà ngã thì %s ở %s gọi dậy." % [neo.ten, ten_ban_do(neo.canh)])
	for i in ds.size():
		ds[i] = ds[i].replace("{M}", _xung(npc).capitalize())
	return _noi(npc, ds)


static func _loi_moc(m: int, npc: Node) -> String:
	return _thay(["Quen huynh rồi nha! {M} có nghề gọi người ta dậy đó. Huynh lỡ ngủ quên ngoài đường thì cứ để {m} lo.",
			"Từ nay {m} để dành kẹo cho huynh. Lúc nào huynh mệt lả, {m} thấy liền à.",
			"Hộp Kho Báu này cứng lắm, cái gì đập vào cũng không sợ. Huynh nhớ đó nha!"][m - 1], npc)


static func _hoa_dau(s: String) -> String:
	return s.left(1).to_upper() + s.substr(1)


# ---------------- việc mỗi ngày ----------------

static func so_be_da_giup() -> int:
	return quen.values().filter(func(n: Variant) -> bool: return int(n) > 0).size()


static func co_danh_hieu() -> bool:
	return so_be_da_giup() >= CHINH.size()


static func _nhan_viec(npc: Node) -> Dictionary:
	var k := khoa(npc)
	if da_xong_hom_nay() or k == "":
		return _hoi(npc)
	return giao(npc, chon_viec(k, npc))


## Lần đầu giúp một bé luôn là việc riêng của bé đó; sau thì quá nửa là việc riêng, còn lại là việc chung. Không trùng loại hôm trước.
static func chon_viec(k: String, npc: Node) -> String:
	var rieng: String = CHINH[k].rieng
	var duoc: bool = may.lam_duoc(rieng, npc)
	if duoc and rieng != viec_truoc and (int(quen.get(k, 0)) == 0 or randf() < 0.6):
		return rieng
	var ds := LOAI_CHUNG.filter(func(l: String) -> bool: return l != viec_truoc and may.lam_duoc(l, npc))
	return ds.pick_random() if not ds.is_empty() else rieng if duoc else "tron"


static func giao(npc: Node, loai: String) -> Dictionary:
	may.don_viec()
	viec = {"loai": loai, "canh": canh_nay(npc), "nut": String(npc.name), "ten": _ten(npc), "xong": false}
	var kq: Dictionary
	match loai:
		"keo":
			viec.nhat = 0
			var bep: Node3D = may.chon_bep(npc)
			viec.bep = String(bep.name)
			viec.ten_bep = _ten(bep)
			may.rai_vat()
			kq = _noi(npc, ["Có %d quả hồng rơi đâu đây. Huynh nhặt giùm {m}, rồi nhờ %s nhúng đường nha!" % [GOM.keo.so, viec.ten_bep],
					"Kẹo hồng quả là ngon nhất trên đời!"], [["nhiem_vu", "Để ta đi nhặt.", ""]])
		"tin":
			var ds_nguoi: Array = may.chon_nguoi_nghe(npc)
			viec.nguoi = ds_nguoi.map(func(n: Node) -> String: return String(n.name))
			viec.ten_nguoi = ds_nguoi.map(func(n: Node) -> String: return _ten(n))
			viec.da_noi = []
			viec.cau = randi() % TIN.size()
			kq = _noi(npc, ["Huynh nhắn giùm Hội với %s nha:" % ", ".join(viec.ten_nguoi), "\"" + TIN[viec.cau][0] + "\"", "Nhớ nói cho đúng đó! Lần trước có người nói sai, cả xóm đi tìm con vịt."],
					[["nhiem_vu", "Ta nhớ rồi.", ""]])
		"den":
			viec.nhat = 0
			may.rai_vat()
			kq = _noi(npc, ["Trời sắp tối mà cha {m} chưa lên. Mấy ngọn đèn dọc đường tắt hết rồi!", "Huynh lại gần thắp giùm {m} %d ngọn đèn nha. Cha thấy sáng là biết lối về." % GOM.den.so],
					[["nhiem_vu", "Để ta thắp.", ""]])
		"cay":
			viec.nhat = 0
			may.rai_vat()
			kq = _noi(npc, ["Ông dặn {m} trông mấy cây con. Mà nắng quá, héo mất %d cây rồi!" % GOM.cay.so, "Huynh lại gần tưới giùm {m} nha. Cây mà chết là ông buồn lắm."],
					[["nhiem_vu", "Để ta tưới.", ""]])
		"thuyen":
			viec.nhat = 0
			may.rai_vat()
			kq = _noi(npc, ["Gió lớn quá, %d chiếc thuyền tuần của {m} dạt vào bờ hết rồi!" % GOM.thuyen.so, "Huynh vớt về giùm {m} đi. Không có thuyền thì ai canh kênh?"],
					[["nhiem_vu", "Để ta tìm.", ""]])
		"be_lac":
			viec.nhat = 0
			may.tha_be()
			kq = _noi(npc, ["Con Cột lại đi lạc rồi! {M} gọi khản cả cổ mà nó không về.", "Huynh tìm giùm {m} nha. Lại gần là nó tự đi theo, dắt nó về đây là được."],
					[["nhiem_vu", "Để ta đi tìm.", ""]])
		"troi":
			var ds_ke: Array = may.chon_nguoi_nghe(npc)
			viec.nguoi = ds_ke.map(func(n: Node) -> String: return String(n.name))
			viec.ten_nguoi = ds_ke.map(func(n: Node) -> String: return _ten(n))
			viec.da_noi = []
			kq = _noi(npc, ["Ai trong trại cũng từng thấy trời, chỉ có {m} là chưa.", "Huynh hỏi giùm {m} nha: %s. Hỏi họ trời ở quê họ màu gì, rồi về kể lại." % ", ".join(viec.ten_nguoi)],
					[["nhiem_vu", "Để ta đi hỏi.", ""]])
		"ne":
			may.bat_dau_ne(npc)
			kq = _noi(npc, ["Đứng yên chém chán lắm. Huynh né thử đi!", "Thấy vòng đỏ dưới chân thì chạy ra. Chịu được %d giây là thắng, trúng %d đòn là thua." % [int(NE_GIAY), NE_THUA]],
					[["ti_thi", "Tới đi!", ""]])
		_:
			may.bat_dau_tron(npc)
			kq = _noi(npc, ["Chơi trốn tìm đi! {M} trốn, huynh có %d giây để tìm.".replace("{M}", _hoa_dau(_xung(npc))) % int(GIAY_TRON), "Nghe tiếng cười mà đoán nha. Nhắm mắt lại!"],
					[["ti_thi", "Một, hai, ba!", ""]])
	luu()
	return kq


static func _nhac_viec() -> String:
	match viec.loai:
		"keo":
			return "Còn thiếu %d quả hồng nữa đó huynh!" % (GOM.keo.so - int(viec.nhat)) if int(viec.nhat) < GOM.keo.so else "Đủ quả rồi! Huynh nhờ %s nhúng đường giùm {m} đi." % viec.ten_bep
		"den": return "Còn %d ngọn chưa sáng. Huynh cứ lại gần là thắp được." % (GOM.den.so - int(viec.nhat))
		"cay": return "Còn %d cây chưa được tưới đó huynh!" % (GOM.cay.so - int(viec.nhat))
		"thuyen": return "Còn %d chiếc thuyền nữa. Chắc nó dạt sát mép nước thôi." % (GOM.thuyen.so - int(viec.nhat))
		"be_lac": return "Cột đi theo huynh rồi hả? Dắt nó lại sát {m} đi!" if int(viec.nhat) > 0 else "Huynh nghe tiếng bê kêu mà tìm nha."
		"troi": return "Huynh hỏi được %d/%d người rồi. Hỏi hết rồi kể {m} nghe một lượt!" % [viec.da_noi.size(), viec.nguoi.size()]
		"tin":
			return "Huynh nhắn được %d/%d người rồi. Nhớ kỹ: \"%s\"" % [viec.da_noi.size(), viec.nguoi.size(), TIN[viec.cau][0]]
		"ne": return "Thua có một trận mà đã nản rồi hả? Tập lại đi!"
	return "Huynh tìm không ra {m} hả? Hì hì, chơi lại nha!"


static func _tim_thay(npc: Node) -> Dictionary:
	if npc.get_meta("hn_tron") == "mo_dau":
		if mo_dau >= 3:
			return _noi(npc, ["Huynh quay lại rồi! Cái gì sau lưng huynh đó?"], [["tang_qua", "Kẹo của muội đây.", "hn:dua_keo"], TAM_BIET])
		return _noi(npc, ["Á! Sao huynh thấy muội?"], [["hoi", "Bà muội đang tìm đấy.", "hn:doi_keo"], TAM_BIET])
	may.het_tron(true)
	return _noi(npc, ["Á, bị bắt rồi! Huynh giỏi ghê!"], [["nhiem_vu", "Ta thắng rồi nhé.", "hn:tra"]])


static func _dua_tin(npc: Node) -> Dictionary:
	var t: Array = TIN[int(viec.cau)]
	var lech: int = (viec.nguoi as Array).find(String(npc.name))
	var ds: Array = []
	for i in 3:
		var j := (i + lech + 1) % 3 + 1
		ds.append(["noi_chuyen", t[j][0], "hn:dap%d" % j])
	return _noi(npc, ["Tụi nhỏ nhắn gì thế?"], ds)


static func _dap_tin(npc: Node, j: int) -> Dictionary:
	var dap: String = TIN[int(viec.cau)][j][1]
	if j != 1:
		return _noi(npc, [dap], [["hoi", "Để ta nói lại.", "hn:tin"], TAM_BIET])
	if not String(npc.name) in viec.da_noi:
		viec.da_noi.append(String(npc.name))
	if viec.da_noi.size() >= viec.nguoi.size():
		viec.xong = true
	luu()
	return _noi(npc, [dap])


static func _tra_viec(npc: Node) -> Dictionary:
	if viec.is_empty() or not viec.xong or da_xong_hom_nay():
		return _hoi(npc)
	var loai: String = viec.loai
	var mon: String = MON[so_viec % MON.size()]
	var k := khoa(npc)
	var truoc_dh := co_danh_hieu()
	quen[k] = int(quen.get(k, 0)) + 1
	viec_truoc = loai
	viec = {}
	so_viec += 1
	ngay_xong = hom_nay()
	hop.append(mon)
	var va := bac() >= 3 and not hop_lanh
	if bac() >= 3:
		hop_lanh = true
	var len_moc := cong(DIEM_VIEC, npc)
	var ds := [{"keo": "Oa, đỏ bóng luôn! Ngon quá đi mất!", "tin": "Mọi người nghe hết rồi hả? Huynh là người đưa tin giỏi nhất Hội!",
			"tron": "Lần sau {m} trốn chỗ khác, huynh hết tìm ra luôn!", "den": "Sáng hết rồi! Cha mà ngoi lên là thấy liền. Cảm ơn huynh nha!",
			"cay": "Lá xanh lại rồi kìa! Tối nay {m} khoe với ông mới được.", "thuyen": "Đủ đội thuyền rồi! Huynh được phong làm thuyền trưởng đó.",
			"ne": "Né giỏi ghê! Mai mốt {m} lớn, mình đấu đao thật nha.", "be_lac": "Cột! Mày làm {m} lo muốn chết! Nó liếm tay huynh kìa, là nó cảm ơn đó.",
			"troi": "Xanh, có trăng, có cả cầu vồng... Bữa nào {m} lên trên đó, huynh chỉ cho {m} xem nha."}[loai]]
	ds.append("Cho huynh %s nè, {m} bỏ vào Hộp Kho Báu rồi. (Thân mật +%d: %d/%d)" % [mon, DIEM_VIEC, diem, DAY])
	if len_moc > 0:
		ds.append(_loi_moc(len_moc, npc))
	elif va:
		ds.append("Với lại {m} dán lại Hộp Kho Báu xong rồi. Lần sau đỡ được nữa đó!")
	if co_danh_hieu() and not truoc_dh:
		ds.append("Huynh giúp đủ bảy bạn của Hội rồi! Từ nay cả Hội gọi huynh là: " + DANH_HIEU + "!")
	if may:
		may.vua_xong()
	return _noi(npc, ds)


## Dòng cho bảng nhiệm vụ trên HUD: [tên, chi tiết, xong]; [] = chưa có gì để hiện.
static func dong_hud(canh: String) -> Array:
	match mo_dau:
		0: return []
		1: return ["Phụ: Tìm Bé Con", "Hỏi thăm người trong Chợ Đông", false]
		2: return ["Phụ: Tìm Bé Con", "Xin kẹo của Đầu Bếp", false]
		3: return ["Phụ: Tìm Bé Con", "Mang kẹo cho bé", false]
	if viec.is_empty():
		return ["Hội Nhóc %d/%d" % [diem, DAY], "Xong việc hôm nay" if da_xong_hom_nay() else "Tìm bé có dấu ? trên đầu", da_xong_hom_nay()]
	var t := "Hội Nhóc: " + str(TEN_LOAI[viec.loai])
	if viec.canh != canh:
		return [t, "Ở " + ten_ban_do(viec.canh), false]
	if viec.xong:
		return [t, "Quay lại gặp " + str(viec.ten), true]
	if viec.loai == "keo" and int(viec.nhat) >= GOM.keo.so:
		return [t, "Nhờ %s nhúng đường" % viec.ten_bep, false]
	if GOM.has(viec.loai):
		return [t, GOM[viec.loai].hud % [int(viec.nhat), GOM[viec.loai].so], false]
	match viec.loai:
		"tin": return [t, "Đã nhắn %d/%d người" % [viec.da_noi.size(), viec.nguoi.size()], false]
		"troi": return [t, "Đã hỏi %d/%d người" % [viec.da_noi.size(), viec.nguoi.size()], false]
		"be_lac": return [t, "Dắt Cột về cho bé" if int(viec.nhat) > 0 else may.goi_y_be() if may else "Tìm con bê tên Cột", false]
	return [t, may.goi_y_choi() if may and may.dang_choi() else "Gặp %s để chơi lại" % viec.ten, false]
