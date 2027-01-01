extends RefCounted
## Trang bị (29/12/2026): tên, chỉ số từng món và ghép hình áo + mũ lên người.
## Mỗi người có 6 bậc vũ khí (tools/vu_khi_dang.py), 6 bậc giáp, 6 bậc mũ (tools/mac_do.py vẽ, tools/do_vao_game.py đóng gói) + bộ môn phái ban đầu; món khác bộ mặc lẫn được.
## Hình: trang_bi/<người>/ao_<bậc>.png = người đầu trần, tay không, mặc áo đó (0 = áo môn phái, 7 = áo lót khi tháo giáp), 15 hàng x 16 cột ô 144 như <người>_di_chuyen_8h.png
## (chạy chỉ có 8 cột đầu). mu_<bậc>.png = lớp mũ từng khung, cắt sát: hình / bản đồ khối / chỗ tóc phải giấu, xếp chồng.
## tay_<tấm>.png + tay_<tấm>_so.png = chỗ bóc cây cũ và thế của cây trên tấm ra đòn, cay_<bậc>.png = cây xoay sẵn 48 góc để cầm vào tay lúc đánh.
## vk_<bậc>.png = vũ khí đeo lưng, 5 hướng: hình / bản đồ khối. vun.png = mẩu vũ khí, mẩu tóc ló ra nhỏ như chấm bẩn thì giấu (hàng = áo * 7 + vũ khí).
## Đang mặc gì giữ trong ChuyenCanh.trang_bi (qua các bản đồ). Mã món: "giap3", "mu0", "giay2"...

const DL := preload("res://trang_bi/du_lieu.gd")
const O_CHU := {"vu_khi": "Vũ khí", "mu": "Mũ", "giap": "Giáp", "ngoc": "Trang sức", "giay": "Giày", "dai": "Đai"}
const VUNG := {"kim": "Bạch Kim", "moc": "Thanh Mộc", "thuy": "Huyền Thủy", "hoa": "Xích Hỏa", "tho": "Hoàng Thổ"}
## Tên gọi vũ khí theo loại, ghép sau tên bậc: "Bạch Kim Lân Kiếm"
const LOAI := {"kiem": "Kiếm", "giao": "Thương", "cung": "Cung", "gay": "Côn", "truong": "Trượng", "quat": "Phiến", "dai": "Đao", "tieu4": "Tiêu", "riu": "Phủ", "dan": "Cầm"}
const TEN := {"vu_khi": ["Môn Phái", "Ngân", "Cương", "Lân", "Vũ", "Vân", "Liên"], "mu": ["Mũ Môn Phái", "Bố Mạo", "Bì Mạo", "Lân Khôi", "Vũ Mão", "Vân Mạo", "Liên Hoa Quan"],
	"giap": ["Y Phục Môn Phái", "Bố Y", "Bì Giáp", "Lân Giáp", "Vũ Giáp", "Vân Giáp", "Liên Giáp"]}
const CAP := [1, 1, 5, 13, 20, 30, 40]
const PHAM := ["thuong", "thuong", "tot", "hiem", "hiem", "quy", "than"]
## Chỉ số từng bậc: công (% cộng vào công của người), thủ, sinh lực, chân khí, tốc độ (%)
const CS := {"vu_khi": [{"cong": 0}, {"cong": 6}, {"cong": 16}, {"cong": 28}, {"cong": 42}, {"cong": 60}, {"cong": 84}],
	"giap": [{"thu": 8, "mau": 100}, {"thu": 10, "mau": 150}, {"thu": 14, "mau": 250}, {"thu": 19, "mau": 400}, {"thu": 25, "mau": 550}, {"thu": 32, "mau": 750}, {"thu": 42, "mau": 1000}],
	"mu": [{"thu": 2, "luc": 5}, {"thu": 3, "luc": 8}, {"thu": 5, "luc": 14}, {"thu": 8, "luc": 21}, {"thu": 11, "luc": 29}, {"thu": 15, "luc": 39}, {"thu": 20, "luc": 50}]}
const CS_CHU := {"cong": "Tấn công", "thu": "Phòng thủ", "mau": "Sinh lực", "luc": "Chân khí", "toc": "Tốc độ"}
## Món dùng chung cho mọi người: [biểu tượng, tên, phẩm, cấp, chỉ số, lời tả]
const CHUNG := {
	"ngoc1": ["ngoc_boi", "Thanh Ngọc Bội", "tot", 1, {"luc": 15}, "Ngọc bích đeo thắt lưng, giữ tâm bình tĩnh."],
	"ngoc2": ["ngoc_boi", "Ngọc Bội Bình An", "hiem", 5, {"mau": 400}, "Quà của sư phụ ngày xuống núi."],
	"ngoc3": ["nhan", "Ngân Giới", "tot", 5, {"luc": 20}, "Nhẫn bạc khắc phù văn."],
	"giay1": ["giay", "Bố Hài", "thuong", 1, {"toc": 4}, "Giày vải bền chắc."],
	"giay2": ["giay", "Đạp Vân Hài", "hiem", 13, {"toc": 12}, "Nhẹ như mây dưới chân."],
	"dai1": ["dai_lung", "Đai Da Ngọc", "tot", 1, {"mau": 200}, "Đai da khảm ngọc, đeo thêm được túi nhỏ."],
}
const O := 144

static var _nho := {}      # "người|áo|mũ" -> [hình, bản đồ khối]
static var _bt := {}


static func o_cua(ma: String) -> String:
	return ma.rstrip("0123456789")


static func bac_cua(ma: String) -> int:
	return int(ma.substr(o_cua(ma).length()))


static func co_do(bo: String) -> bool:
	return DL.NGUOI.has(bo)


## Mọi món của một người, xếp từ bậc cao xuống thấp.
static func kho(bo: String) -> Array:
	var r := []
	if co_do(bo):
		for b in [6, 5, 4, 3, 2, 1, 0]:
			r.append("vu_khi%d" % b)
			r.append("giap%d" % b)
			if DL.NGUOI[bo].mu.has(b):
				r.append("mu%d" % b)
	r.append_array(["ngoc2", "ngoc3", "ngoc1", "giay2", "giay1", "dai1"])
	return r


static func _noi() -> Node:
	var c := Engine.get_main_loop() as SceneTree
	return c.root.get_node_or_null("ChuyenCanh") if c else null


## Đang mặc gì: {vu_khi, mu, giap, ngoc, giay, dai}, ô trống = "".
static func dang_mac(bo: String) -> Dictionary:
	var g := bo_dau(bo)
	var n := _noi()
	if n == null:
		return g
	if not n.trang_bi.has(bo):
		n.trang_bi[bo] = g
	return n.trang_bi[bo]


## Đồ lúc mới nhập môn: mặc đúng bộ này thì chỉ số y như trong nhan_vat/tu_vi.gd, đồ khác chỉ tính phần hơn kém.
static func bo_dau(bo: String) -> Dictionary:
	return {"vu_khi": "vu_khi0", "mu": "mu0" if co_do(bo) and DL.NGUOI[bo].mu.has(0) else "", "giap": "giap0", "ngoc": "ngoc1", "giay": "giay1", "dai": "dai1"}


static func mac(bo: String, ma: String) -> void:
	dang_mac(bo)[o_cua(ma)] = ma


static func thao(bo: String, o: String) -> void:
	dang_mac(bo)[o] = "vu_khi0" if o == "vu_khi" else ""      # cất vũ khí thì cầm lại cây của môn phái, không đi tay không


## Tổng chỉ số của đồ đang mặc.
static func tong(bo: String, do_mac := {}) -> Dictionary:
	var t := {"cong": 0, "thu": 0, "mau": 0, "luc": 0, "toc": 0}
	for ma: String in (do_mac if do_mac else dang_mac(bo)).values():
		if ma != "":
			var cs: Dictionary = mon(bo, ma).cs
			for k: String in cs:
				t[k] += cs[k]
	return t


## Đồ đang mặc hơn bộ nhập môn bao nhiêu (kém thì âm).
static func hon(bo: String) -> Dictionary:
	var t := tong(bo)
	var g := tong(bo, bo_dau(bo))
	for k: String in t:
		t[k] -= g[k]
	return t


## Ăn đòn còn mấy phần: thủ càng cao càng nhẹ, mặc bộ nhập môn thì 1.0.
static func he_thu(bo: String) -> float:
	return (100.0 + tong(bo, bo_dau(bo)).thu) / (100.0 + tong(bo).thu)


static func mon(bo: String, ma: String) -> Dictionary:
	var o := o_cua(ma)
	if CHUNG.has(ma):
		var c: Array = CHUNG[ma]
		return {"ma": ma, "o": o, "ten": c[1], "kieu": "", "pham": c[2], "cap": c[3], "cs": c[4], "ta": c[5], "anh": load("res://ui/tui_do/bt_%s.png" % c[0])}
	var b := bac_cua(ma)
	var n: Dictionary = DL.NGUOI[bo]
	var ten: String = TEN[o][b]
	if o == "vu_khi":
		var l: String = LOAI[bo.get_slice("_", 1)]
		ten = ten + " " + l if b > 0 else l + " " + ten
	if b > 0:
		ten = VUNG[bo.get_slice("_", 0)] + " " + ten
	var kieu: String = (n.kvk if o == "vu_khi" else n.kieu)[b - 1] if b > 0 else ""
	var ta: String
	if b == 0:
		ta = "Đồ môn phái phát ngày nhập môn."
	elif o == "vu_khi":
		ta = n.tvk[b - 1]
	elif o == "giap":
		ta = "Kiểu %s. %s." % [kieu, n.truyen]
	else:
		ta = "Đội cùng bộ %s là đẹp nhất." % kieu
	return {"ma": ma, "o": o, "ten": ten, "kieu": kieu, "pham": PHAM[b], "cap": CAP[b], "cs": CS[o][b], "ta": ta, "anh": _bieu_tuong(bo, o, b)}


static func _bieu_tuong(bo: String, o: String, b: int) -> Texture2D:
	var k := "%s|%s|%d" % [bo, o, b]
	if not _bt.has(k):
		var a := AtlasTexture.new()
		if o == "vu_khi":
			a.atlas = load("res://trang_bi/%s/bieu_tuong_vk.png" % bo)
			a.region = Rect2(b * 64, 0, 64, 64)
			_bt[k] = a
			return a
		a.atlas = load("res://trang_bi/%s/bieu_tuong.png" % bo)
		a.region = Rect2(b * 64, 0 if o == "giap" else 64, 64, 64)
		_bt[k] = a
	return _bt[k]


## Hình đi lại của bộ đồ đang mặc: [hình, bản đồ khối]; rỗng = đang mặc nguyên bộ môn phái, dùng tấm gốc.
static func hinh(bo: String) -> Array:
	if not co_do(bo):
		return []
	var d := dang_mac(bo)
	var goc: Dictionary = DL.NGUOI[bo]
	var mu: String = d.mu
	if d.vu_khi == "vu_khi0" and d.giap == "giap0" and mu == ("mu0" if goc.mu.has(0) else ""):
		return []
	var ao: int = 7 if d.giap == "" else bac_cua(d.giap)
	var vk := bac_cua(d.vu_khi)
	var k := "%s|%d|%s|%d" % [bo, ao, mu, vk]
	if _nho.has(k):
		return _nho[k]
	var r: Array = _ghep(bo, ao, mu, vk)
	while _nho.size() >= 3:
		_nho.erase(_nho.keys()[0])
	_nho[k] = r
	return r


## Số bộ áo đang mặc: 0 = áo môn phái, 1..6, 7 = áo lót (đã tháo giáp).
static func bac_ao(bo: String) -> int:
	if not co_do(bo):
		return 0
	var g: String = dang_mac(bo).giap
	return 7 if g == "" else bac_cua(g)


## Thế cầm cây mới của 5 chiêu chỉ dựng cho bộ chiêu mới; chạy bộ cũ thì giữ vũ khí gốc, không thì khung có khung không.
static func _cam_duoc(bo: String, tam: String) -> bool:
	return tam == "combo" or load("res://chien_dau/ky_nang.gd").la_moi(bo)


## Tấm ra đòn (<người>_combo, <người>_kn1..5) mang màu bộ áo đang mặc. Tấm khác, hoặc đang mặc áo môn phái: để nguyên.
## o = cỡ một ô của tấm: vũ khí đang đeo cũng thay vào tay (tools/lap_tay.py) nếu tấm ấy có tay_<tấm>.png.
static func to_ao(vl: ShaderMaterial, ten: String, o := Vector2.ZERO) -> void:
	var i := ten.find("_mot_tay")      # chiêu 4 phái Giáo: tên tấm có thêm một dấu gạch
	i = ten.rfind("_") if i < 0 else i
	var bo := ten.left(i)
	var b := bac_ao(bo)
	var p := "res://trang_bi/%s/ao_%s.png" % [bo, ten.substr(i + 1)]
	if b > 0 and ResourceLoader.exists(p):
		vl.set_shader_parameter("ao_cho", load(p))
		vl.set_shader_parameter("ao_mau", load("res://trang_bi/%s/mau.png" % bo))
		vl.set_shader_parameter("ao_bac", float(b))
	else:
		vl.set_shader_parameter("ao_bac", 0.0)
	var vk := bac_cua(dang_mac(bo).vu_khi) if co_do(bo) and _cam_duoc(bo, ten.substr(i + 1)) else 0
	var pt := "res://trang_bi/%s/tay_%s" % [bo, ten.substr(i + 1)]
	if vk > 0 and o != Vector2.ZERO and ResourceLoader.exists(pt + ".png"):
		vl.set_shader_parameter("tay_va", load(pt + ".png"))
		vl.set_shader_parameter("tay_so", load(pt + "_so.png"))
		vl.set_shader_parameter("tay_cay", load("res://trang_bi/%s/cay_%d.png" % [bo, vk]))
		vl.set_shader_parameter("tay_o", o)
	else:
		vl.set_shader_parameter("tay_o", Vector2.ZERO)


static var _giu := {}      # đường dẫn -> tấm đang giữ sẵn trong bộ nhớ
static var _cho := {}      # tấm đang đọc ngầm từ đĩa
static var _can := {}      # những tấm bộ đồ hiện tại cần


## Giữ sẵn tấm đổi áo, tấm cầm vũ khí của đòn thường và 5 chiêu. Đọc ngầm: vừa đổi đồ mà đọc ngay thì game khựng cả giây.
static func giu_tam(bo: String) -> void:
	_can = {}
	var vk := bac_cua(dang_mac(bo).vu_khi) if co_do(bo) else 0
	for t: String in ["combo", "kn1", "kn2", "kn3", "kn4", "kn5", "mot_tay"]:
		if bac_ao(bo) > 0 and (t != "mot_tay" or bo.begins_with("kim_giao")):
			_can["res://trang_bi/%s/ao_%s.png" % [bo, t]] = true
		if vk > 0 and _cam_duoc(bo, t) and ResourceLoader.exists("res://trang_bi/%s/tay_%s.png" % [bo, t]):
			_can["res://trang_bi/%s/tay_%s.png" % [bo, t]] = true
			_can["res://trang_bi/%s/tay_%s_so.png" % [bo, t]] = true
			_can["res://trang_bi/%s/cay_%d.png" % [bo, vk]] = true
	if bac_ao(bo) > 0:
		_can["res://trang_bi/%s/mau.png" % bo] = true
	for p: String in _giu.keys():
		if not _can.has(p):
			_giu.erase(p)
	for p: String in _can:
		if not _giu.has(p) and not _cho.has(p) and ResourceLoader.load_threaded_request(p) == OK:
			_cho[p] = true
	var cay := Engine.get_main_loop() as SceneTree
	if _cho and not cay.process_frame.is_connected(_nhan_tam):
		cay.process_frame.connect(_nhan_tam)


static func _nhan_tam() -> void:
	for p: String in _cho.keys():
		var tt := ResourceLoader.load_threaded_get_status(p)
		if tt == ResourceLoader.THREAD_LOAD_IN_PROGRESS:
			continue
		_cho.erase(p)
		if tt == ResourceLoader.THREAD_LOAD_LOADED:
			var tam := ResourceLoader.load_threaded_get(p)
			if _can.has(p):
				_giu[p] = tam
	if _cho.is_empty():
		(Engine.get_main_loop() as SceneTree).process_frame.disconnect(_nhan_tam)


const HUONG_VK := [4, 0, 2, 4, 0, 2, 4, 0, 2, 1, 3, 1, 3, 1, 3]      # từng hàng nhìn hướng nào: 0 trước, 1 chéo trước, 2 ngang, 3 chéo sau, 4 sau
const COT := [16, 16, 16, 16, 16, 16, 8, 8, 8, 16, 16, 16, 16, 8, 8]      # số khung từng hàng
const NEN_KHOI := Color(128 / 255.0, 128 / 255.0, 1.0)


static func _anh(p: String) -> Image:
	var a: Image = load(p)
	if a.get_format() != Image.FORMAT_RGBA8:
		a = a.duplicate()
		a.convert(Image.FORMAT_RGBA8)
	return a


## Thứ tự từ dưới lên: vũ khí sau lưng, người, mũ, vũ khí đeo trước lưng (nhìn từ phía sau). Trả về [hình, bản đồ khối].
static func _ghep(bo: String, ao: int, mu: String, vk: int) -> Array:
	var n: Dictionary = DL.NGUOI[bo]
	var hinh_ := _anh("res://trang_bi/%s/ao_%d.png" % [bo, ao]).duplicate() as Image
	var khoi := _anh("res://trang_bi/%s/ao_%d_khoi.png" % [bo, ao]).duplicate() as Image
	if mu != "":
		var b := bac_cua(mu)
		var h: Array = n.mu[b]
		var m := _anh("res://trang_bi/%s/mu_%d.png" % [bo, b])
		var ow: int = h[2]
		var oh: int = h[3]
		var giau := m.get_height() == 45 * oh
		var trong := Image.create_empty(m.get_width(), m.get_height(), false, Image.FORMAT_RGBA8) if giau else null
		for r in 15:
			for c: int in COT[r]:
				var cho := Vector2i(c * O + h[0], r * O + h[1])
				if giau:
					hinh_.blit_rect_mask(trong, m, Rect2i(c * ow, (30 + r) * oh, ow, oh), cho)
				hinh_.blend_rect(m, Rect2i(c * ow, r * oh, ow, oh), cho)
				khoi.blend_rect(m, Rect2i(c * ow, (15 + r) * oh, ow, oh), cho)
	# mẩu vụn: tóc bị vũ khí che cụt thì giấu trên người, vũ khí ló ra vài điểm thì để sau xóa khỏi lớp vũ khí
	var vun := _anh("res://trang_bi/%s/vun.png" % bo)
	var sau := {}      # ô -> các điểm của vũ khí phải giấu
	for i in vun.get_width():
		var p := vun.get_pixel(i, ao * 7 + vk)
		if p.a8 == 0:
			break
		if p.a8 == 255:
			sau.get_or_add(p.r8, []).append(Vector2i(p.g8, p.b8))
		else:
			hinh_.set_pixel((p.r8 % 16) * O + p.g8, (p.r8 / 16) * O + p.b8, Color(0, 0, 0, 0))
	var v := _anh("res://trang_bi/%s/vk_%d.png" % [bo, vk])
	var ho: Array = n.o_vk
	var kho_o := Vector2i(ho[2], ho[3])
	# chỉ đụng tới mảnh hình có vũ khí của từng ô: ghép cả tấm thì mỗi lần đổi đồ game khựng nửa giây
	for r in 15:
		var j: int = HUONG_VK[r]
		var truoc: bool = n.truoc[mini(vk, 1)][j] == 1
		for c: int in COT[r]:
			var o := Rect2i(c * O, r * O, O, O)
			var tu := Rect2i(o.position + Vector2i(ho[0] + n.cho[r][c * 2], ho[1] + n.cho[r][c * 2 + 1]), kho_o)
			var cat := tu.intersection(o)      # vũ khí dài không tràn sang ô bên cạnh
			if not cat.has_area():
				continue
			var nguon := Rect2i(Vector2i(j * kho_o.x, 0) + cat.position - tu.position, cat.size)
			var nguon_khoi := Rect2i(nguon.position + Vector2i(0, kho_o.y), nguon.size)
			if truoc:
				hinh_.blend_rect(v, nguon, cat.position)
				khoi.blend_rect(v, nguon_khoi, cat.position)
				continue
			var m := v.get_region(nguon)
			var mk := Image.create_empty(cat.size.x, cat.size.y, false, Image.FORMAT_RGBA8)
			mk.fill(NEN_KHOI)
			mk.blend_rect(v, nguon_khoi, Vector2i.ZERO)
			for d: Vector2i in sau.get(r * 16 + c, []):
				var q := o.position + d - cat.position
				if Rect2i(Vector2i.ZERO, cat.size).has_point(q):
					m.set_pixelv(q, Color(0, 0, 0, 0))
			m.blend_rect(hinh_, cat, Vector2i.ZERO)
			mk.blit_rect_mask(khoi, hinh_, cat, Vector2i.ZERO)
			hinh_.blit_rect(m, Rect2i(Vector2i.ZERO, cat.size), cat.position)
			khoi.blit_rect(mk, Rect2i(Vector2i.ZERO, cat.size), cat.position)
	khoi.convert(Image.FORMAT_RGB8)
	return [ImageTexture.create_from_image(hinh_), ImageTexture.create_from_image(khoi)]
