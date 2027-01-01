extends RefCounted
## Nhiệm vụ chính của từng nhân vật: nhận, làm, trả, lưu. Lời và số liệu nằm ở các tệp tuyen_*.gd; phần chạy trong bản đồ
## (người, quái, dấu vết riêng của nhiệm vụ) ở viec_nv.gd. Mỗi nhân vật giữ tiến độ riêng, đổi nhân vật không mất.
##
## Một nhiệm vụ: {ma, ten, kn, giao, buoc: [...], tra}. Làm lần lượt từ trên xuống. Không bắt buộc:
##   ngan: tên ngắn cho bảng nhiệm vụ; tu_nhan: tới bản đồ của giao thì tự nhận (giao chỉ cần canh, cho);
##   tu_tra: xong bước cuối thì tự trả (khỏi có tra); sang: ánh sáng riêng cho bản đồ (ANH_SANG trong viec_nv.gd), mỗi bước đổi được;
##   vang: cất người có sẵn trong bản đồ `vang` đi; bay: [{canh, tu, den, hinh, cho...}] đồ bày thêm từ bước tu tới hết bước den
##   cat: [bản đồ, [tên]] chỉ cất đích danh mấy người ấy; tuyến có const MAT_SAU = [[mã, bản đồ, [tên]]] thì xong nhiệm vụ mã ấy là họ vắng hẳn
##   vang cất luôn bầy quái sẵn có; cat_quai: chỉ cất quái, người thì để lại (đứng nói chuyện ngay giữa vùng quái)
##   tru: [tên] người vẫn ở lại khi vang; hoang: người trong bản đồ ấy hoảng loạn chạy tán loạn (hoang_loan.gd);
##   giu: đang làm thì không ra khỏi bản đồ được, bước vào cổng hiện dòng chữ này. Bốn mục này đặt ở nhiệm vụ hoặc ở từng bước
##   giao / tra / người trong bước "noi": {canh, nut, ten, loi, hoi, het, cau}
##     loi: từng trang; trang là chữ (người ấy nói) hoặc [tên người nói, chữ]
##     hoi: [[câu chọn, [trang đáp]], ...] hiện sau loi (không bắt buộc; thêm false ở cuối = đáp sai, phải chọn lại); het: các trang sau khi đáp
##     cau: câu mở chuyện, dùng khi người ấy có sẵn trong bản đồ với lời riêng
##   buoc: {loai: "ha", canh, quai: [loài], so, tha: [[loài, chỗ]]}   hạ đủ số; tha = quái thêm riêng, chết không mọc lại
##         {loai: "noi", nguoi: [...]}                                nói chuyện đủ mọi người trong danh sách
##         {loai: "xem", vat: [{canh, nut, cho, hinh, chu, loi}]}     bấm E xem đủ mọi thứ (hinh: xem vat_nv.gd)
##         {loai: "nghe", canh, loi, nhin}                            tới nơi thì tự mở lời; nhin: máy quay ngó sang chỗ ấy
##         {loai: "kich", canh, cho, kich}                            việc viết riêng (kich_*.gd), nó tự báo xong
##     bước tập chiêu có thêm moi: {...} = phần thay đi khi nhân vật dùng bộ chiêu mới (theo_chieu)
##     mọi bước có hud (dòng trên bảng nhiệm vụ, dưới 24 chữ); kn: thưởng ngay khi xong bước
##     ha thêm: dau = trận đấu riêng (thua thì đánh lại từ đầu trận), do = gục thì có người kéo ra rồi đánh tiếp,
##              nhac = dòng nhắc lúc vào trận, nua = lời chen giữa trận khi quái còn nửa máu,
##              cang_dau = máu càng thấp đánh càng đau,
##              khong_hoi = vào trận với đúng số máu đang có, phuc = câu hiện ra khi hạ đối thủ bằng chiêu 1
##              san = [tâm, bán kính] sân đấu nằm ngang mặt đất (không có bục): vẫn không cho xuống sân
##              luat = {kieu, ...} luật đánh riêng của người ấy (luat_dau.gd)
##   khoi: khói trắng che mắt trong bản đồ ấy (khoi_trang.gd), đặt ở nhiệm vụ hoặc từng bước
##   dua_toi: [bản đồ, cổng] nhận xong thì được đưa tới đó luôn; di_theo: [hình người] đi theo sau lưng, đâm giúp (di_theo.gd); đặt ở nhiệm vụ hoặc từng bước
##   người trong NGUOI có `nghi`: [[mã, bước], ...] = vắng mặt ở những bước ấy
## Thêm nhân vật: viết tuyen_<tên>.gd rồi thêm vào TUYEN.

const TV := preload("res://nhan_vat/tu_vi.gd")
const KN := preload("res://chien_dau/ky_nang.gd")
const DX := preload("res://ui/hoi_thoai/di_xe.gd")
const TUYEN := {"kim_kiem_nam": preload("res://ui/nhiem_vu/tuyen_tham_da.gd"), "kim_kiem": preload("res://ui/nhiem_vu/tuyen_yen_suong.gd"),
	"kim_giao": preload("res://ui/nhiem_vu/tuyen_han_liet.gd"), "kim_giao_nu": preload("res://ui/nhiem_vu/tuyen_bach_nhan.gd"),
	"hoa_dai_dao": preload("res://ui/nhiem_vu/tuyen_chu_da.gd"),
	"hoa_dai_dao_nu": preload("res://ui/nhiem_vu/tuyen_dan_ha.gd"), "hoa_tieu4_nam": preload("res://ui/nhiem_vu/tuyen_da_anh.gd"), "hoa_tieu4": preload("res://ui/nhiem_vu/tuyen_nhat_sa.gd"),
	"tho_riu": preload("res://ui/nhiem_vu/tuyen_nghiem_thach.gd"), "tho_riu_nu": preload("res://ui/nhiem_vu/tuyen_kieu_man.gd"),
	"tho_dan_nam": preload("res://ui/nhiem_vu/tuyen_cao_tich.gd"), "tho_dan_nu": preload("res://ui/nhiem_vu/tuyen_phu_dao.gd"),
	"thuy_truong": preload("res://ui/nhiem_vu/tuyen_giang_tram.gd"), "thuy_truong_nu": preload("res://ui/nhiem_vu/tuyen_nguyet_trieu.gd"),
	"thuy_quat_nam": preload("res://ui/nhiem_vu/tuyen_ta_lang.gd"), "thuy_quat": preload("res://ui/nhiem_vu/tuyen_lam_tuyen.gd"),
	"moc_cung": preload("res://ui/nhiem_vu/tuyen_lam_vong.gd"), "moc_cung_nu": preload("res://ui/nhiem_vu/tuyen_thanh_nha.gd"),
	"moc_gay_nam": preload("res://ui/nhiem_vu/tuyen_kha_tri.gd"), "moc_gay": preload("res://ui/nhiem_vu/tuyen_linh_chi.gd")}
const CHUA_NHAN := -1

static var tien := {}              # bộ hình -> {xong: [mã], ma, buoc, dem, da: [nút đã nói / đã xem]}
static var may: Node3D             # viec_nv.gd của bản đồ đang đứng
static var tep := "user://nhiem_vu.json"
static var da_nap := false


# ---------------- lưu ----------------

## Nạp một lần. Chạy bằng -s (bài thử, chụp hình) thì dùng tệp riêng và bắt đầu trắng, không đụng bản lưu của người chơi.
static func nap() -> void:
	if da_nap:
		return
	da_nap = true
	if Engine.get_main_loop().get_script() != null:
		tep = "user://nhiem_vu_thu.json"
		return
	doc()


static func doc() -> void:
	tien = {}
	if not FileAccess.file_exists(tep):
		return
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(tep))
	if not d is Dictionary:
		push_warning("Nhiệm vụ: không đọc được " + tep + ", giữ lại bản hỏng ở .hong")
		DirAccess.copy_absolute(ProjectSettings.globalize_path(tep), ProjectSettings.globalize_path(tep + ".hong"))
		return
	for b: String in d:
		if d[b] is Dictionary and TUYEN.has(b):
			var c: Dictionary = d[b]
			var xong: Variant = c.get("xong", [])
			var da: Variant = c.get("da", [])
			tien[b] = {"xong": xong if xong is Array else [], "ma": str(c.get("ma", "")), "buoc": int(c.get("buoc", CHUA_NHAN)),
					"dem": maxi(int(c.get("dem", 0)), 0), "da": da if da is Array else []}


static func luu() -> void:
	var f := FileAccess.open(tep, FileAccess.WRITE)
	if f == null:
		push_warning("Nhiệm vụ: không ghi được " + tep)
		return
	f.store_string(JSON.stringify(tien, "\t"))


# ---------------- đang ở đâu trong tuyến ----------------

static func bo() -> String:
	return may.nguoi.bo_hinh if is_instance_valid(may) else ""


static func co_tuyen(b := bo()) -> bool:
	return TUYEN.has(b)


static func _ds(b := bo()) -> Array:
	return TUYEN[b].NHIEM_VU if TUYEN.has(b) else []


static func _t() -> Dictionary:
	var b := bo()
	if not tien.has(b):
		tien[b] = {"xong": [], "ma": "", "buoc": CHUA_NHAN, "dem": 0, "da": []}
	return tien[b]


static func _so_cua(ma: String) -> int:
	var ds := _ds()
	for i in ds.size():
		if ds[i].ma == ma:
			return i
	return -1


## Nhiệm vụ kế tiếp là việc đứng ngay sau việc xa nhất đã xong: chèn thêm nhiệm vụ vào đầu tuyến không bắt người chơi quay lại.
static func so_nay() -> int:
	var n := 0
	for m in _t().xong:
		n = maxi(n, _so_cua(str(m)) + 1)
	return n


## Nhiệm vụ đang làm hoặc sắp nhận; {} = hết tuyến, hoặc nhân vật chưa có tuyến.
static func nay() -> Dictionary:
	var ds := _ds()
	if ds.is_empty():
		return {}
	var i := so_nay()
	return ds[i] if i < ds.size() else {}


## CHUA_NHAN, số bước đang làm, hoặc số bước của nhiệm vụ = làm xong, chờ trả.
static func buoc() -> int:
	var q := nay()
	if q.is_empty() or _t().ma != q.ma:
		return CHUA_NHAN
	return clampi(int(_t().buoc), 0, q.buoc.size())


## Bước đang làm; {} = chưa nhận hoặc chờ trả.
static func viec() -> Dictionary:
	var q := nay()
	var b := buoc()
	return theo_chieu(q.buoc[b], bo()) if not q.is_empty() and b >= 0 and b < q.buoc.size() else {}


## Bước tập chiêu viết cho chiêu cũ; mục "moi" trong bước là phần thay đi khi nhân vật dùng bộ chiêu mới.
static func theo_chieu(v: Dictionary, bo_hinh: String) -> Dictionary:
	return v.merged(v.moi, true) if v.has("moi") and KN.la_moi(bo_hinh) else v


static func cho_tra() -> bool:
	var q := nay()
	return not q.is_empty() and buoc() >= q.buoc.size()


static func _vi(so: int, b: int) -> int:
	return so * 100 + b


## Người riêng của tuyến có mặt lúc này không.
static func co_mat(n: Dictionary) -> bool:
	var v := _vi(so_nay(), buoc())
	if [nay().get("ma", ""), buoc()] in n.get("nghi", []):
		return false
	return v >= _vi(_so_cua(n.tu[0]), n.tu[1]) and (not n.has("den") or v <= _vi(_so_cua(n.den[0]), n.den[1]))


## Ánh sáng, đồ bày... của nhiệm vụ này, bước đang làm được ghi đè; null = không có.
static func rieng(khoa: String) -> Variant:
	return viec().get(khoa, nay().get(khoa))


# ---------------- làm việc ----------------

static func nhan() -> void:
	var q := nay()
	if q.is_empty() or buoc() != CHUA_NHAN:
		return
	var t := _t()
	t.ma = q.ma
	t.buoc = 0
	t.dem = 0
	t.da = []
	luu()
	_bao("Nhận nhiệm vụ: " + q.ten, "[Nhiệm vụ] Nhận: %s." % q.ten)
	if q.has("dua_toi") and is_instance_valid(may) and may.canh != q.dua_toi[0]:
		may.dua(q.dua_toi[0], q.dua_toi[1])


## Quái vừa gục.
static func ha(loai: String, canh: String) -> void:
	var v := viec()
	if v.is_empty() or v.loai != "ha" or v.canh != canh or not loai in v.quai:
		return
	_t().dem = int(_t().dem) + 1
	if v.has("phuc") and is_instance_valid(may) and _bang_chieu_1(may.nguoi):
		may.phuc(v.phuc)
	if int(_t().dem) >= int(v.so):
		_sang_buoc()
	else:
		luu()
		_nhay()


static func _bang_chieu_1(n: CharacterBody3D) -> bool:
	if KN.la_moi(n.bo_hinh) and n.hoi_kn[n.bo_hinh][0] > KN.chieu(n.bo_hinh)[0].hoi - 1.3:      # vết chém của chiêu mới bung sau khi lướt xong một nhịp
		return true
	return n.trang_thai == n.KY_NANG and is_instance_valid(n.chieu_nay) and n.chieu_nay.so == 0


## Nói chuyện xong với một người, hoặc xem xong một thứ, trong bước này.
static func cham(nut: String) -> void:
	var v := viec()
	var t := _t()
	if v.is_empty() or nut in t.da:
		return
	var ds: Array = v.get("nguoi", v.get("vat", []))
	if not ds.any(func(x: Dictionary) -> bool: return x.nut == nut):
		return
	t.da.append(nut)
	if t.da.size() >= ds.size():
		_sang_buoc()
	else:
		luu()
		_nhay()


## Việc viết riêng (kich_*.gd) báo xong, hoặc ghi lại làm tới đâu.
static func xong_kich(loai := "kich") -> void:
	if viec().get("loai", "") == loai:
		_sang_buoc()


static func ghi_kich(n: int) -> void:
	_t().dem = n
	luu()
	_nhay()


static func _sang_buoc() -> void:
	var t := _t()
	var kn: int = viec().get("kn", 0)
	t.buoc = buoc() + 1
	t.dem = 0
	t.da = []
	luu()
	if kn > 0 and is_instance_valid(may):
		may.nguoi.nhan_kinh_nghiem(kn)
	if cho_tra() and nay().get("tu_tra", false):
		tra()
	elif cho_tra():
		_bao("Làm xong: %s. Về gặp %s" % [nay().ten, nay().tra.ten], "[Nhiệm vụ] Gặp %s để trả." % nay().tra.ten)
	else:
		_nhay()


static func tra() -> void:
	if not cho_tra():
		return
	var q := nay()
	var t := _t()
	t.xong.append(q.ma)
	t.ma = ""
	t.buoc = CHUA_NHAN
	t.dem = 0
	t.da = []
	luu()
	var co_kn: bool = TV.cap < TV.CAP_TOI
	_bao("Hoàn thành: " + q.ten, "[Nhiệm vụ] Xong: %s." % q.ten + (" +%d kinh nghiệm" % q.kn if co_kn else ""))
	if is_instance_valid(may):
		may.nguoi.nhan_kinh_nghiem(int(q.kn))


static func _nhay() -> void:
	if is_instance_valid(may):
		may.hud.nhay_nv[0] = 1.2


static func _bao(giua: String, dong: String) -> void:
	_nhay()
	if is_instance_valid(may):
		may.bao(giua)
		may.hud._tin(dong, Color(1.0, 0.86, 0.5))


# ---------------- người có việc ----------------

static func _la(n: Dictionary, canh: String, nut: String) -> bool:
	return n.canh == canh and n.get("nut", "") == nut


## Người này đang giữ phần nào của nhiệm vụ: ["giao" / "tra" / "buoc", thoại], hoặc [] = không có gì.
static func phan(canh: String, nut: String) -> Array:
	var q := nay()
	if q.is_empty() or nut == "":
		return []
	if buoc() == CHUA_NHAN:
		return ["giao", q.giao] if _la(q.giao, canh, nut) else []
	if cho_tra():
		return ["tra", q.tra] if _la(q.tra, canh, nut) else []
	for n: Dictionary in viec().get("nguoi", []):
		if _la(n, canh, nut) and not n.nut in _t().da:
			return ["buoc", n]
	return []


## Người chỉ đường sang bản đồ khác (chưa có đường đi bộ): {} = ở bản đồ này không có, hoặc việc ở ngay đây.
static func dua() -> Dictionary:
	var d := dich()
	if d.is_empty() or not is_instance_valid(may) or d[0] == may.canh:
		return {}
	for ten: String in TUYEN[bo()].NGUOI:
		var n: Dictionary = TUYEN[bo()].NGUOI[ten]
		if n.has("dua") and n.canh == may.canh and co_mat(n):
			return n
	return {}


static func _canh(n: Node) -> String:
	var c := n.get_tree().current_scene
	return c.scene_file_path if c else ""


## Dấu trên đầu, cùng cách hiểu với HN.dau: "co" = có chuyện cần gặp (?), "dang" = đã nhận, chưa xong (? tối), "xong" = chờ báo (!).
static func dau(npc: Node) -> String:
	var q := nay()
	if q.is_empty():
		return ""
	var c := _canh(npc)
	var nut := String(npc.name)
	if npc.has_meta("nv_vat"):
		return "co"
	if npc.has_meta("nv_nguoi") and dua() == npc.get_meta("nv_nguoi"):
		return "co"
	if DX.cho_toi(npc, DX.vung_cua(str(dich()[0]))):      # người bán vé xe tới vùng có việc
		return "co"
	match phan(c, nut):
		["giao", _], ["buoc", _]: return "co"
		["tra", _]: return "xong"
	if buoc() >= 0 and not cho_tra() and (_la(q.giao, c, nut) or _la(q.get("tra", q.giao), c, nut)):
		return "dang"
	return ""


# ---------------- lời thoại ----------------

## Tên người nói -> khoá chân dung (ui/hoi_thoai/cd_<khoá>.png; "@<bộ hình>" = cắt từ hình nhân vật chơi được).
static func vai() -> Dictionary:
	var ra := {}
	if co_tuyen():
		for n: Dictionary in TUYEN[bo()].NGUOI.values():
			ra[n.ten] = n.cd
		ra[TUYEN[bo()].TEN] = "@" + bo()
	return ra


## Hộp thoại gọi lúc bắt chuyện. Người riêng của tuyến: vào thẳng chuyện. Người có sẵn: thêm một câu lên đầu.
static func loi(npc: Node, goc: Dictionary) -> Dictionary:
	var p := phan(_canh(npc), String(npc.name))
	if npc.has_meta("nv_nguoi"):
		var n: Dictionary = npc.get_meta("nv_nguoi")
		var thuong := {"loi": n.loi, "chon": []}
		if n.has("dua"):
			thuong.chon = [["noi_chuyen", n.dua.cau, "nv:dua"], ["tam_biet", "Để lát nữa.", ""]]
		return {"ten": n.ten, "cd": n.cd, "goc": _dung(p) if not p.is_empty() else thuong}
	if p.is_empty():
		return goc
	var dl := goc.duplicate(true)
	dl.goc.chon.push_front(["nhiem_vu", str(p[1].get("cau", nay().ten)), "nv:mo"])
	while dl.goc.chon.size() > 4:              # phím chọn chỉ có 1-4: bỏ câu áp chót, giữ câu tạm biệt
		dl.goc.chon.remove_at(dl.goc.chon.size() - 2)
	if p[1].has("ten"):
		dl.ten = p[1].ten
	return dl


## Hộp thoại gọi khi tới câu "nv:<k>": làm việc đó rồi trả về đoạn thoại kế. {} = đóng.
static func doan(k: String, npc: Node) -> Dictionary:
	if k == "vat":
		cham(String(npc.name))
		return {}
	if k == "dua":
		var d: Dictionary = npc.get_meta("nv_nguoi").dua
		may.dua(d.canh, d.cong)
		return {}
	var p := phan(_canh(npc), String(npc.name))
	if p.is_empty():
		return {}
	match k:
		"mo": return _dung(p)
		"nhan":
			nhan()
			if npc.has_meta("nv_nguoi") and dua() == npc.get_meta("nv_nguoi"):      # nhận xong thì người ấy đưa đi luôn
				may.dua(dua().dua.canh, dua().dua.cong)
		"xong":
			if p[0] == "tra":
				tra()
				var ke := phan(_canh(npc), String(npc.name))      # người này giao luôn việc kế tiếp
				return _dung(ke) if not ke.is_empty() else {}
			cham(String(npc.name))
	if k.begins_with("dap"):
		var h: Array = p[1].hoi[int(k.substr(3))]
		if h.size() > 2 and not h[2]:                       # đáp sai: nghe trách rồi chọn lại
			return {"loi": h[1], "chon": _dung(p).chon}
		return _ket(p, h[1] + p[1].get("het", []))
	return {}


static func _dung(p: Array) -> Dictionary:
	var t: Dictionary = p[1]
	if not t.has("hoi"):
		return _ket(p, t.loi + t.get("het", []))
	var chon := []
	for i in t.hoi.size():
		chon.append(["noi_chuyen", t.hoi[i][0], "nv:dap%d" % i])
	return {"loi": t.loi, "chon": chon}


## Trang cuối: nhiệm vụ mới thì hỏi có nhận không, còn lại nói hết là xong.
static func _ket(p: Array, cac_trang: Array) -> Dictionary:
	if p[0] == "giao":
		return {"loi": cac_trang, "chon": [["nhiem_vu", "Nhận: " + nay().ten, "nv:nhan"], ["tam_biet", "Để sau.", ""]]}
	return {"loi": cac_trang, "chon": [], "sau": "nv:xong"}


# ---------------- bảng nhiệm vụ ----------------

## Chỗ cần tới: [bản đồ, điểm hoặc null].
static func dich() -> Array:
	var q := nay()
	if q.is_empty():
		return []
	var v := viec()
	var n: Dictionary = q.tra if cho_tra() and q.has("tra") else q.giao
	if not v.is_empty():
		if v.loai == "kich" and is_instance_valid(may) and is_instance_valid(may.kich) and may.kich.has_method("cho_toi"):
			return [v.canh, may.kich.cho_toi()]
		if v.loai in ["ha", "nghe", "kich"]:
			return [v.canh, v.get("cho")]
		var con: Array = v.get("nguoi", v.get("vat", [])).filter(func(x: Dictionary) -> bool: return not x.nut in _t().da)
		n = con[0]
		var xa := INF
		for x: Dictionary in con if is_instance_valid(may) else []:      # còn mấy chỗ thì chỉ chỗ gần nhất ngay trong bản đồ này trước
			var p: Variant = may.cho_cua(x.nut) if x.canh == may.canh else null
			if p != null and p.distance_to(may.nguoi.global_position) < xa:
				xa = p.distance_to(may.nguoi.global_position)
				n = x
	return [n.canh, may.cho_cua(n.nut) if is_instance_valid(may) and may.canh == n.canh and n.has("nut") else n.get("cho")]


## Dòng cho HUD: [tên, chi tiết, xong]; [] = nhân vật này chưa có tuyến.
static func dong_hud() -> Array:
	if not co_tuyen():
		return []
	var q := nay()
	if q.is_empty():
		return ["Chính: " + TUYEN[bo()].TEN, "Phần sau chưa mở", true]
	var ten := "Chính: " + str(q.get("ngan", q.ten))
	var d := dich()
	if is_instance_valid(may) and d[0] != may.canh:
		var xe := DX.huong_dan(may.canh, DX.vung_cua(str(d[0])))
		if xe != "":
			return [ten, xe, cho_tra()]
		if not dua().is_empty():
			return [ten, "Nhờ %s đưa đi" % dua().ten, cho_tra()]
		return [ten, "Tới " + may.hud.TEN_BAN_DO.get(str(d[0]).get_file().get_basename(), "bản đồ khác"), cho_tra()]
	var phia: String = may.phia(d[1]) if is_instance_valid(may) and d[1] != null else ""
	var v := viec()
	if v.is_empty():
		return [ten, "Gặp " + str((q.tra if cho_tra() else q.giao).ten) + phia, cho_tra()]
	if v.loai == "ha":
		return [ten, "%s %d/%d%s" % [v.hud, int(_t().dem), int(v.so), phia] if int(v.so) > 1 else v.hud + phia, false]
	if v.loai == "kich" and is_instance_valid(may) and is_instance_valid(may.kich):
		return [ten, may.kich.dong() + phia, false]
	var ds: Array = v.get("nguoi", v.get("vat", [])) if v.loai in ["noi", "xem"] else []
	return [ten, str(v.hud) + (" %d/%d" % [_t().da.size(), ds.size()] if ds.size() > 1 else "") + phia, false]
