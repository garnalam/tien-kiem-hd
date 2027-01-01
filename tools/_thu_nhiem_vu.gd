extends SceneTree
## Thử nhiệm vụ chính (ui/nhiem_vu/). Mỗi phần một tệp lưu riêng, chạy song song được:
##   Godot --headless --fixed-fps 60 --path . -s res://tools/_thu_nhiem_vu.gd -- kiem_trung | -- tuyen | -- dai | -- luoi_hai | -- banh | -- vo_duong | -- luu | -- khac | -- xe | -- du_lieu
## Có dòng SAI hoặc mã thoát 1 là hỏng. Không đụng bản lưu của người chơi.
## Thêm chữ "chup <thư mục>" sau tên phần để chụp hình (phải mở cửa sổ: bỏ --headless, thêm --rendering-driver vulkan).

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const DX := preload("res://ui/hoi_thoai/di_xe.gd")
const DONG := "res://canh/kim/dong_tuyet/dong_tuyet.tscn"
const DAI := "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn"
const KT := "res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn"
const VO := "res://canh/kim/vo_duong/vo_duong.tscn"
var BO := "kim_kiem_nam"
const DAU_TUYEN := ["cai_bong", "quet_tuyet"]
var nv: Node
var CC: Node
var sai := 0
var dung_ := 0
var chay_het := false
var chup := ""


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var phan: String = a[0] if a.size() > 0 else "tuyen"
	if a.size() > 2 and a[1] == "chup":
		chup = a[2]
	NV.nap()
	TV.nap()
	HN.nap()
	NV.tep = "user://nhiem_vu_thu_%s.json" % phan
	TV.tep = "user://tu_vi_thu_nv_%s.json" % phan
	HN.tep = "user://hoi_nhoc_thu_nv_%s.json" % phan
	_chay(phan)


func _chay(phan: String) -> void:
	await process_frame
	CC = root.get_node("ChuyenCanh")
	CC.bo_hinh = BO
	match phan:
		"tuyen": await _tuyen()
		"kiem_trung": await _kiem_trung()
		"dai": await _dai()
		"luoi_hai": await _luoi_hai()
		"banh": await _banh()
		"vo_duong": await _vo_duong()
		"luu": await _luu()
		"khac": await _khac()
		"xe": await _xe()
		"du_lieu": await _du_lieu()
	_kiem("chạy hết phần " + phan, chay_het)
	for t in [NV.tep, TV.tep, HN.tep, NV.tep + ".hong"]:
		if FileAccess.file_exists(t):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(t))
	print("%s: đạt %d, sai %d" % [phan, dung_, sai])
	quit(1 if sai > 0 else 0)


func _kiem(ten: String, dat: bool) -> void:
	if dat:
		dung_ += 1
	else:
		sai += 1
		print("SAI: ", ten)


func _cho(n: int) -> void:
	for i in n:
		await physics_frame


func _toi(canh: String) -> void:
	change_scene_to_file(canh)
	await _cho(14)
	for i in 4:                             # mở cửa sổ thì nhiều nhịp vật lí dồn vào một khung hình
		await process_frame
	nv = current_scene.get_node("NhanVat")
	nv.bat_tu = 9999.0


func _hud() -> Control:
	return nv.be.hud


func _hoi() -> Control:
	return _hud().hoi


func _nguoi(ten: String) -> Node:
	var n := NV.may.get_node_or_null(ten)
	return n if n else current_scene.get_node_or_null(ten)


func _dau(ten: String) -> String:
	var n := _nguoi(ten)
	return NV.dau(n) if n else "vắng"


func _anh(ten: String) -> void:
	if chup == "":
		return
	await _cho(20)
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png(chup + "/nv_" + ten + ".png")


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)
	Input.flush_buffered_events()


## Đứng cạnh người ấy rồi bấm E như người chơi.
func _bat_chuyen(ten: String) -> void:
	var n := _nguoi(ten)
	_kiem("có mặt " + ten, n != null)
	if n == null:
		return
	n.set("toc", 0.0)
	for lech: Vector3 in [Vector3(0.4, 0, 1.5), Vector3(1.0, 0, 0.3), Vector3(-1.0, 0, 0.3), Vector3(0, 0, -1.0), Vector3(0, 0, 0.6)]:      # người khác đi ngang có khi đứng gần hơn
		nv.position = n.global_position + lech
		nv.reset_physics_interpolation()
		for i in 40:
			await physics_frame
			if _hoi().gan_nhat == n and _hoi().bien_hien > 0.5:
				break
		if _hoi().gan_nhat == n and _hoi().bien_hien > 0.5:
			break
	if _hoi().gan_nhat != n:
		print("   gần nhất là ", _hoi().gan_nhat, " cách ", n.global_position - nv.global_position)
	_kiem("đứng cạnh %s thì hiện biển E" % ten, _hoi().gan_nhat == n and _hoi().bien_hien > 0.3)
	_bam(KEY_E)
	await physics_frame
	_kiem("bấm E mở hộp thoại với " + ten, _hoi().mo)


## Bấm E tới khi hiện câu chọn hoặc hộp thoại đóng. Trả về mọi trang đã đi qua ("tên: chữ").
func _doc() -> PackedStringArray:
	var ra := PackedStringArray()
	for i in 80:
		var h := _hoi()
		if not h.mo:
			return ra
		var d: String = h.ten_noi + ": " + h._cau()
		if ra.is_empty() or ra[-1] != d:
			ra.append(d)
		if h._het_chu() and h._trang_cuoi() and h.doan.chon.size() > 0:
			return ra
		_bam(KEY_E)
		await physics_frame
	_kiem("đọc hết lời thoại", false)
	return ra


func _chon(i: int) -> void:
	_bam([KEY_1, KEY_2, KEY_3, KEY_4][i])
	await physics_frame


func _soi() -> Array:
	return get_nodes_in_group("quai").filter(func(q: Node) -> bool: return q.loai == "soi" and q.con_song())


func _ha_soi(rieng: bool) -> void:
	for q in _soi():
		if q.has_meta("mot_lan") == rieng:
			_ha_mot(q)
			return
	_kiem("còn sói để hạ", false)


func _tuyen() -> void:
	NV.tien[BO] = {"xong": DAU_TUYEN.duplicate(), "ma": "", "buoc": -1, "dem": 0, "da": []}
	TV.them_kn(350)                    # phần thưởng của hai nhiệm vụ đầu
	await _toi(DONG)
	_kiem("chưa nhận thì hạ sói không tính", _ha_thu())
	await _toi(KT)
	_kiem("chưa nhận gì", NV.buoc() == NV.CHUA_NHAN and NV.nay().ma == "xuong_nui")
	_kiem("Thẩm Tùng có dấu ?", _dau("NvThamTung") == "co")
	_kiem("Bạch Nhạn chưa có mặt", _nguoi("NvBachNhan") == null)
	_kiem("bảng nhiệm vụ chỉ người giao: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Gặp Thẩm Tùng"))
	await _bat_chuyen("NvThamTung")
	await _anh("1_giao")
	var l := await _doc()
	_kiem("hỏi có nhận không: %d trang" % l.size(), _hoi().doan.chon.size() == 2 and l.size() == 3)
	await _anh("2_nhan")
	await _chon(1)
	_kiem("chọn Để sau thì chưa nhận", not _hoi().mo and NV.buoc() == NV.CHUA_NHAN)
	await _cho(30)
	await _bat_chuyen("NvThamTung")
	await _doc()
	await _chon(0)
	_kiem("nhận xong", not _hoi().mo and NV.buoc() == 0)
	_kiem("nhận rồi thì cha đưa xuống núi luôn", await _den(DONG))
	nv.bat_tu = 9999.0
	await _cho(40)
	_kiem("thả thêm ba con sói lẻ", _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).size() == 3)
	await _anh("3_san_soi")
	_ha_soi(true)
	_ha_soi(false)
	_kiem("đếm cả sói riêng lẫn sói sẵn có: %s" % [NV.dong_hud()], NV._t().dem == 2 and NV.dong_hud()[1].contains("2/3"))
	_kiem("cô gái chưa tới", _nguoi("NvBachNhan") == null)
	_ha_soi(true)
	_kiem("đủ ba con thì sang bước", NV.buoc() == 1)
	await _cho(10)
	_kiem("bước xong thì dọn sói lẻ còn lại", _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).is_empty())
	_kiem("Bạch Nhạn tới, có dấu ?", _dau("NvBachNhan") == "co")
	await _bat_chuyen("NvBachNhan")
	await _anh("4_bach_nhan")
	_bam(KEY_ESCAPE)
	await _cho(30)
	_kiem("bỏ ngang thì chưa tính", NV.buoc() == 1)
	await _bat_chuyen("NvBachNhan")
	l = await _doc()
	_kiem("hai người nói qua lại: %s" % [l], l.size() == 3 and l[0].begins_with("Bạch Nhạn:") and l[1].begins_with("Thẩm Dạ:"))
	_kiem("nói hết thì sang bước", NV.buoc() == 2)
	await _cho(25)
	_kiem("Bạch Nhạn chạy đi, không bắt chuyện được nữa", _nguoi("NvBachNhan") == null and NV.may.get_node_or_null("DiNvBachNhan") != null)
	await _anh("5_chay_di")
	await _cho(160)
	_kiem("rồi biến mất", NV.may.get_node_or_null("DiNvBachNhan") == null)
	_ha_soi(false)
	_kiem("đang bước khác thì sói không tính", NV._t().dem == 0)
	await _bat_chuyen("NvDauChan")
	await _anh("6_dau_chan")
	l = await _doc()
	_kiem("Thẩm Dạ tự nói", l[0].begins_with("Thẩm Dạ:"))
	_kiem("xem xong sang bước", NV.buoc() == 3)
	await _cho(20)
	_kiem("dấu chân cất đi", _nguoi("NvDauChan") == null)
	for i in 5:
		for j in 1200:
			if not _soi().is_empty():
				break
			await physics_frame
		_ha_soi(false)
		await _cho(2)
	_kiem("xong hết, chờ trả", NV.cho_tra())
	_kiem("bảng nhiệm vụ bảo sang bản đồ khác: %s" % [NV.dong_hud()], NV.dong_hud()[1] == "Tới Đài Tuyển Người" and NV.dong_hud()[2])
	await _toi(DAI)
	_kiem("trưởng lão có dấu !", _dau("TruongLaoGhi") == "xong")
	_kiem("Đồng Vũ chưa có mặt", _nguoi("NvDongVu") == null)
	await _anh("7_dau_than")
	var kn0 := TV.kn
	var cap0 := TV.cap
	await _bat_chuyen("TruongLaoGhi")
	await _doc()
	_kiem("người có sẵn: thêm một câu lên đầu, giữ lời cũ", _hoi().doan.chon.size() == 4 and _hoi().doan.chon[0][2] == "nv:mo" and _hoi().doan.chon[-1][2] == "")
	await _anh("8_tra")
	await _chon(0)
	l = await _doc()
	_kiem("trả xong hỏi luôn việc kế", NV._t().xong == DAU_TUYEN + ["xuong_nui"] and NV.nay().ma == "nguoi_con_song" and _hoi().mo)
	_kiem("được 400 kinh nghiệm (cấp %d, %d)" % [TV.cap, TV.kn], (kn0 + 400 == TV.kn and TV.cap == cap0) or (TV.cap == cap0 + 1 and kn0 + 400 - TV.can(cap0) == TV.kn))
	_kiem("sau nhiệm vụ Xuống núi thì cấp 2 như truyện (cấp %d)" % TV.cap, TV.cap == 2)
	await _chon(0)
	_kiem("nhận việc thứ hai", NV.buoc() == 0 and not _hoi().mo)
	await _cho(30)
	_kiem("trưởng lão ? tối màu, ba người có dấu ?", _dau("TruongLaoGhi") == "dang" and _dau("GacNam0") == "co" and _dau("BaGia") == "co" and _dau("NvDongVu") == "co")
	await _anh("9_hoi_chuyen")
	await _bat_chuyen("NvDongVu")
	await _doc()
	await _chon(0)
	l = await _doc()
	_kiem("đáp án rỗng thì vẫn nói phần sau", l[0].contains("Chẳng ai nhớ"))
	_kiem("nói rồi thì hết dấu", _dau("NvDongVu") == "" and NV._t().da.size() == 1 and NV.dong_hud()[1].contains("1/3"))
	await _cho(30)
	await _bat_chuyen("NvDongVu")
	await _doc()
	_kiem("nói lại không tính hai lần", NV._t().da.size() == 1)
	for ten in ["GacNam0", "BaGia"]:
		await _cho(30)
		await _bat_chuyen(ten)
		await _doc()
		await _chon(0)
		await _doc()
	_kiem("đủ ba người, về báo", NV.cho_tra() and _dau("TruongLaoGhi") == "xong")
	_kiem("Đồng Vũ vẫn đứng đó", _nguoi("NvDongVu") != null)
	await _cho(30)
	await _bat_chuyen("TruongLaoGhi")
	await _doc()
	await _chon(0)
	await _doc()
	_kiem("xong việc 4 thì mời luôn ba trận: %s" % [NV.dong_hud()], NV.nay().ma == "ba_tran" and NV.buoc() == NV.CHUA_NHAN and _hoi().mo)
	await _anh("10_het")
	_bam(KEY_ESCAPE)
	chay_het = true


func _ha_thu() -> bool:
	_ha_soi(false)
	return NV._t().dem == 0


func _luu() -> void:
	_kiem("không dùng tệp lưu thật", NV.tep != "user://nhiem_vu.json")
	await _toi(DONG)
	NV._t().xong = DAU_TUYEN.duplicate()
	NV.nhan()
	await _cho(10)
	NV.ha("soi", DONG)
	NV.ha("quy", DONG)
	NV.ha("soi", DAI)
	_kiem("chỉ tính đúng loài, đúng bản đồ", NV._t().dem == 1)
	var truoc := NV.tien.duplicate(true)
	NV.doc()
	_kiem("lưu rồi đọc lại y nguyên", str(NV.tien) == str(truoc))
	await _toi(DONG)
	_kiem("vào lại bản đồ: thả đúng hai con còn thiếu", _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).size() == 2)
	NV._t().xong = ["xuong_nui"]
	_kiem("đã xong việc 1 thì tới việc 2", NV.nay().ma == "nguoi_con_song" and NV.buoc() == NV.CHUA_NHAN)
	NV._t().xong = ["nguoi_con_song"]
	_kiem("thêm nhiệm vụ vào trước không bắt quay lại", NV.nay().ma == "ba_tran")
	NV._t().xong = ["nam_nhat"]
	_kiem("hết tuyến", NV.nay().is_empty() and NV.dong_hud()[2] and NV.dich().is_empty() and NV.dua().is_empty())
	NV.tra()
	NV.nhan()
	NV.xong_kich()
	_kiem("hết tuyến rồi thì gọi thêm cũng không sao", NV._t().xong == ["nam_nhat"])
	NV._t().xong = ["khong_co_that"]
	_kiem("mã lạ trong bản lưu thì bỏ qua", NV.nay().ma == "cai_bong")
	NV._t().xong = DAU_TUYEN.duplicate()
	NV._t().merge({"ma": "xuong_nui", "buoc": 99}, true)
	_kiem("số bước quá lớn thì coi như chờ trả", NV.cho_tra())
	for hong in ["{hong", "[1, 2]", "{\"kim_kiem_nam\": 5}", "{\"kim_kiem_nam\": {\"xong\": 3, \"da\": null, \"dem\": -4}, \"la\": {}}"]:
		var f := FileAccess.open(NV.tep, FileAccess.WRITE)
		f.store_string(hong)
		f.close()
		NV.doc()
		_kiem("bản lưu hỏng (%s) thì bắt đầu lại, không lỗi" % hong, NV.nay().ma == "cai_bong" and NV.buoc() == NV.CHUA_NHAN and int(NV._t().dem) == 0)
	NV._t().xong = DAU_TUYEN.duplicate()
	NV.nhan()
	NV.ha("soi", DONG)
	NV.ha("soi", DONG)
	NV.ha("soi", DONG)
	NV.ha("soi", DONG)
	_kiem("hạ dư không tràn sang bước sau", NV.buoc() == 1 and NV._t().dem == 0)
	await _toi(DONG)
	_kiem("Bạch Nhạn còn đó khi vào lại", _nguoi("NvBachNhan") != null)
	chay_het = true


func _khac() -> void:
	CC.bo_hinh = "tho_riu"
	NV.tien[BO] = {"xong": DAU_TUYEN.duplicate(), "ma": "xuong_nui", "buoc": 1, "dem": 0, "da": []}
	await _toi(DONG)
	_kiem("nhân vật khác: không thấy người của Thẩm Dạ", _nguoi("NvBachNhan") == null)
	var ten_nay: String = NV.nay().get("ten", "")
	_kiem("bảng hiện việc của chính người đó", ten_nay != "" and not ten_nay in NV.TUYEN[BO].NHIEM_VU.map(func(q: Dictionary) -> String: return q.ten))
	_ha_soi(false)
	_kiem("hạ quái không lỗi", NV.viec().is_empty())
	await _bat_chuyen("NguoiBaySoi")
	await _doc()
	_kiem("lời thường không đổi", not _hoi().doan.chon.any(func(c: Array) -> bool: return str(c[2]).begins_with("nv:")))
	_hoi().dong()
	await _cho(30)
	nv._nap_hinh(BO)
	await _cho(10)
	_kiem("đổi sang Kiếm nam giữa bản đồ: Bạch Nhạn hiện ra", _dau("NvBachNhan") == "co")
	NV._t().buoc = 0
	await _cho(10)
	_kiem("sói riêng có mặt", _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).size() == 3)
	nv._nap_hinh("tho_riu")
	await _cho(10)
	_kiem("đổi sang người khác: dọn người và sói riêng", _nguoi("NvBachNhan") == null and _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).is_empty())
	nv._nap_hinh(BO)
	await _cho(10)
	_kiem("đổi lại: còn nguyên tiến độ", NV.buoc() == 0 and _soi().filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).size() == 3)
	CC.bo_hinh = "tho_riu"
	await _toi(KT)
	_kiem("người khác tới Kiếm Trủng: không thấy bóng, kiếm, cha của Thẩm Dạ", NV.may.get_child_count() == 0 and NV.may.kich == null)
	CC.bo_hinh = BO
	# Hội Nhóc vẫn chạy cạnh nhiệm vụ chính
	await _toi("res://canh/trung_chau/cho_dong/cho_dong.tscn")
	_kiem("dấu của Hội Nhóc còn nguyên", HN.dau(current_scene.get_node("BaGia")) == "co" and NV.dau(current_scene.get_node("BaGia")) == "")
	await _bat_chuyen("BaGia")
	await _doc()
	_kiem("lời của Hội Nhóc còn nguyên", _hoi().doan.chon.any(func(c: Array) -> bool: return str(c[2]).begins_with("hn:")))
	chay_het = true


## Việc ở vùng khác thì bảng nhiệm vụ chỉ chỗ đi xe. Chuyến xe thật: tools/_thu_que.gd -- xe.
func _xe() -> void:
	NV.tien[BO] = {"xong": DAU_TUYEN.duplicate(), "ma": "xuong_nui", "buoc": 0, "dem": 0, "da": []}
	await _toi("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	_kiem("ở Kinh Thành: chỉ ra Dịch Trạm: %s" % [NV.dong_hud()], NV.dong_hud()[1] == "Đi xe ở Dịch Trạm")
	await _toi(DX.TRAM)
	_kiem("ở Dịch Trạm: chỉ cô bán vé, có dấu ?: %s" % [NV.dong_hud()], NV.dong_hud()[1] == "Đi xe: Cô Bán Vé" and _dau("BanVe") == "co")
	_kiem("cô bán vé không có dấu khi việc ở ngay Kinh Thành", not DX.cho_toi(current_scene.get_node("BanVe"), "trung_chau"))
	chay_het = true


## Soát mọi tuyến: hình, chân dung, bản đồ, tên nút có thật; đứng tới được; đi bộ được từ Kinh Thành; chữ vừa bảng.
## Chỉ làm nhiệm vụ, chỉ hạ đúng số quái được giao, thì xong nhiệm vụ nào lên cấp mấy.
func _len_cap() -> void:
	for b: String in NV.TUYEN:
		TV.cap = 1
		TV.kn = 0
		var cap := []
		for q: Dictionary in NV.TUYEN[b].NHIEM_VU:
			for v: Dictionary in q.buoc:
				if v.loai == "ha":
					TV.them_kn(int(v.so) * TV.kn_quai(preload("res://chien_dau/quai.gd").LOAI[v.quai[0]]))
				TV.them_kn(int(v.get("kn", 0)))
			TV.them_kn(int(q.kn))
			cap.append(TV.cap)
		print("   cấp sau từng nhiệm vụ của ", NV.TUYEN[b].TEN, ": ", cap, " dư ", TV.kn)
		_kiem("%s lên cấp đúng chỗ như truyện" % b, cap == [1, 1, 2, 2, 3, 4, 4, 5])
	TV.cap = 1
	TV.kn = 0


func _du_lieu() -> void:
	_len_cap()
	var canh_can := {}
	for b: String in NV.TUYEN:
		CC.bo_hinh = b
		var t: GDScript = NV.TUYEN[b]
		var ma := {}
		for q: Dictionary in t.NHIEM_VU:
			_kiem("mã không trùng: " + q.ma, not ma.has(q.ma))
			ma[q.ma] = q.buoc.size()
			_kiem("tên ngắn: " + q.ten, ("Chính: " + q.get("ngan", q.ten)).length() <= 27)
			var nguoi: Array = []
			if q.get("tu_nhan", false):
				canh_can.get_or_add(q.giao.canh, []).append(["chỗ nhận " + q.ma, q.giao.cho])
			else:
				nguoi.append(q.giao)
			_kiem(q.ma + ": có người trả hoặc tự trả", q.has("tra") != q.get("tu_tra", false))
			if q.has("tra"):
				nguoi.append(q.tra)
			_kiem(q.ma + ": lời nhận không quá 3 trang liền", q.giao.get("loi", []).size() <= 3)
			for v: Dictionary in q.buoc:
				_kiem("%s có dòng hud ngắn" % q.ma, v.hud.length() <= 24)
				nguoi.append_array(v.get("nguoi", []))
				for x: Dictionary in v.get("vat", []):
					canh_can.get_or_add(x.canh, []).append([x.nut, x.cho])
				if v.has("lui"):
					canh_can.get_or_add(v.canh, []).append(["chỗ đứng dậy " + q.ma, v.lui])
				if v.loai == "kich":
					_kiem("có tệp " + v.kich, ResourceLoader.exists(v.kich))
					for bo: Array in v.get("bo", []):
						for d: Vector3 in bo:
							canh_can.get_or_add(v.canh, []).append(["cọc " + q.ma, v.cho + d])
					for d: Array in v.get("dong_doi", []):
						canh_can.get_or_add(v.canh, []).append(["lính " + d[0], v.cho + d[1]])
					for d: Array in (v.dot.values().map(func(x: Array) -> Array: return [0, x]) if v.get("dot") is Dictionary else v.get("dot", [])):
						if v.has("dong_doi"):
							for th: Array in d:
								canh_can.get_or_add(v.canh, []).append(["quái " + th[0], v.cho + th[1]])
				for th: Array in v.get("dan", []):
					canh_can.get_or_add(v.canh, []).append(["dân " + th[0], th[1]])
					_kiem("có hình " + th[0], ResourceLoader.exists("res://canh/nguoi/%s.png" % th[0]))
				if v.loai == "ha":
					canh_can.get_or_add(v.canh, [])
					for th: Array in v.get("tha", []):
						canh_can[v.canh].append(["quái " + th[0], th[1]])
						_kiem("loài đúng việc", th[0] in v.quai)
			for n: Dictionary in nguoi:
				if t.NGUOI.has(n.nut):
					_kiem(n.nut + " đúng bản đồ", t.NGUOI[n.nut].canh == n.canh)
				else:
					canh_can.get_or_add(n.canh, []).append([n.nut, null])
		for ten: String in t.NGUOI:
			var n: Dictionary = t.NGUOI[ten]
			for g: Array in n.get("nghi", []):
				_kiem(ten + ": bước nghỉ có thật", ma.has(g[0]))
			_kiem(ten + ": bước có thật", ma.has(n.tu[0]) and (not n.has("den") or ma.has(n.den[0]) and n.den[1] <= ma[n.den[0]]))
			var goc: String = "res://nhan_vat/%s_di_chuyen" % n.anh.substr(1) if n.anh.begins_with("@") else "res://canh/nguoi/" + n.anh
			_kiem(ten + ": có hình", ResourceLoader.exists(goc + ".png") and ResourceLoader.exists(goc + "_khoi.png"))
			_kiem(ten + ": có chân dung", n.cd.begins_with("@") or ResourceLoader.exists("res://ui/hoi_thoai/cd_%s.png" % n.cd))
			canh_can.get_or_add(n.canh, []).append([ten, n.cho])
		for y: Dictionary in t.BAY:
			_kiem("đồ bày: bước có thật", ma.has(y.tu[0]) and ma.has(y.den[0]))
	# đi bộ từ Quảng Trường
	var toi_duoc := {}
	var hang := ["res://canh/trung_chau/quang_truong/quang_truong.tscn"]
	var re := RegEx.create_from_string("(?m)^toi = \"(.+?)\"")
	while not hang.is_empty():
		var c: String = hang.pop_back()
		if toi_duoc.has(c):
			continue
		toi_duoc[c] = true
		for m in re.search_all(FileAccess.get_file_as_string(c)):
			hang.append(m.get_string(1))
		if DX.BEN.has(c):
			for v: String in DX.NOI:
				hang.append(DX.NOI[v][1])
	for b: String in NV.TUYEN:                      # người đưa đi (chưa có đường bộ)
		for n: Dictionary in NV.TUYEN[b].NGUOI.values():
			if n.has("dua"):
				_kiem("%s đưa tới chỗ đi bộ được" % n.ten, toi_duoc.has(n.dua.canh))
				toi_duoc[n.canh] = true
	CC.bo_hinh = "kim_giao_nu"                      # nhân vật nào vào đầu tuyến mà cất người trong bản đồ (Chu Dã) thì sẽ báo thiếu người
	for c: String in canh_can:
		_kiem("đi bộ từ Kinh Thành tới được " + c.get_file(), toi_duoc.has(c))
		await _toi(c)
		var o_dat: Dictionary = nv.be.dat()
		for x: Array in canh_can[c]:
			var p: Variant = x[1]
			if p == null:
				var n := current_scene.get_node_or_null(x[0])
				_kiem("%s có trong %s" % [x[0], c.get_file()], n != null and n.is_in_group("nguoi_cho"))
				p = n.global_position if n else Vector3.INF
			var gan := INF
			for o: Vector2i in o_dat:
				var k: Vector3 = nv.be._cho(o)
				gan = minf(gan, Vector2(k.x - p.x, k.z - p.z).length())
			var rong := current_scene.get_node_or_null(x[0])
			_kiem("đứng tới được cạnh %s (%.1f)" % [x[0], gan], gan < 2.0 + (float(rong.xa_them) if rong and "xa_them" in rong else 0.0))
	chay_het = true


# ---------------- các nhiệm vụ có trận riêng ----------------

func _den(canh: String) -> bool:
	for i in 900:
		await physics_frame
		if current_scene and current_scene.scene_file_path == canh and not CC.dang:
			break
	if current_scene == null or current_scene.scene_file_path != canh:
		return false
	nv = current_scene.get_node("NhanVat")
	await _cho(8)
	return true


## Đợi tới khi dk đúng, nhiều nhất n nhịp.
func _doi(dk: Callable, n := 600) -> bool:
	for i in n:
		if dk.call():
			return true
		await physics_frame
	return dk.call()


## Hạ một con: quái có vùng riêng, đứng ngoài vùng thì không hạ được, nên bước tới cạnh nó rồi mới đánh.
func _ha_mot(q: Node3D) -> void:
	var cu: Vector3 = nv.position
	nv.position = q.position
	q.trung_don(999999.0, Vector3.ZERO, true, "chuan")
	nv.position = cu


func _dung(p: Vector3) -> void:
	nv.global_position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
	nv.reset_physics_interpolation()


func _bat_dau(xong: Array, canh: String, buoc := -1) -> void:
	var ma := ""
	for q: Dictionary in NV.TUYEN[BO].NHIEM_VU:
		if not q.ma in xong:
			ma = q.ma
			break
	NV.tien[BO] = {"xong": xong.duplicate(), "ma": ma if buoc >= 0 else "", "buoc": buoc, "dem": 0, "da": []}
	await _toi(canh)
	nv.bat_tu = 0.0


## Bước "nghe": đợi hộp thoại tự mở rồi đọc hết.
func _nghe(ten: String) -> PackedStringArray:
	_kiem("tự mở lời: " + ten, await _doi(func() -> bool: return _hoi().mo, 400))
	await _anh("nghe_" + ten)
	var l := await _doc()
	await _cho(30)
	return l


func _kiem_trung() -> void:
	CC.ve_que()
	_kiem("vào game ở Kiếm Trủng", await _den(KT))
	_kiem("tự nhận nhiệm vụ đầu", NV.nay().ma == "cai_bong" and NV.buoc() == 0)
	_kiem("cha chưa ra", _nguoi("NvThamTung") == null)
	await _cho(50)
	await _anh("a1_man_den")
	_kiem("màn đen thì chưa đi được", nv.has_meta("dang_noi"))
	_kiem("rồi sáng lên", await _doi(func() -> bool: return not nv.has_meta("dang_noi"), 300))
	await _cho(80)
	var b: Node3D = NV.may.kich.bong
	_kiem("bảng: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Đánh J ba lần"))
	await _anh("a2_bong")
	# lượt 1: sai cách
	_dung(b.position + Vector3(-1.8, 0, 0))
	await _cho(4)
	_bam(KEY_K)
	await _cho(110)
	_kiem("chiêu K không tính", b.luot == 1 and b.dem == 0)
	for lan in 6:
		if b.luot > 1:
			break
		_dung(b.position + Vector3(-1.8, 0, 0))
		await _cho(40)
		for i in 3:
			_bam(KEY_J)
			await _cho(16)
		await _anh("a3_jjj")
		await _cho(60)
	_kiem("ba đòn J liền thì qua lượt 1", b.luot == 2)
	_kiem("lưu lại đang ở lượt 2", NV._t().dem == 1)
	# lượt 2: đứng im thì trúng nhưng không chết
	nv.mau = 5.0
	_kiem("đứng im thì bị bổ trúng, không chết", await _doi(func() -> bool: return NV.may.dang_do or nv.mau > 900.0, 900) and nv.trang_thai != nv.CHET and b.luot == 2)
	await _doi(func() -> bool: return not NV.may.dang_do and not nv.has_meta("dang_noi"), 300)
	for lan in 5:
		if b.luot > 2:
			break
		_kiem("bóng giơ kiếm", await _doi(func() -> bool: return b.sap_trung(), 900))
		if lan == 0:
			await _anh("a4_gio_kiem")
		_bam(KEY_L)
		await _cho(170)
	_kiem("lướt né thì qua lượt 2", b.luot == 3)
	await _cho(110)
	# lượt 3
	_kiem("bóng giữ khoảng cách: %.1f" % b.position.distance_to(nv.position), b.position.distance_to(nv.position) > 4.5)
	await _anh("a5_lui_xa")
	for lan in 4:
		if b.luot > 3:
			break
		nv.noi_luc = 100.0
		nv.hoi_kn[BO][0] = 0.0
		_bam(KEY_1)
		await _cho(45)
		await _anh("a6_chieu1")
		await _cho(170)
	_kiem("chiêu 1 trúng thì qua lượt 3", b.luot == 4)
	_kiem("bóng chào rồi tan", await _doi(func() -> bool: return NV.buoc() == 1, 600))
	await _cho(60)
	_dung(Vector3(6, 0, -8))
	await _cho(40)
	await _anh("a8_cu_kiem")
	await _bat_chuyen("NvCuKiem")
	await _anh("a7_rut_kiem")
	await _doc()
	_kiem("rút kiếm xong", NV.buoc() == 2)
	var l := await _nghe("dao_cao")
	_kiem("thấy cái bóng thứ hai: %s" % [l], l.size() == 1 and l[0].contains("quay lưng"))
	_kiem("xong nhiệm vụ 1, tự trả", NV._t().xong == ["cai_bong"] and TV.kn == 100)
	_kiem("cha ra gọi", _dau("NvThamTung") == "co")
	await _cho(200)
	await _bat_chuyen("NvThamTung")
	await _anh("b1_sang")
	await _doc()
	await _chon(0)
	_kiem("nhận Quét tuyết", NV.nay().ma == "quet_tuyet" and NV.buoc() == 0)
	await _cho(30)
	for ten in ["NvKiemGay", "NvKiemManh", "NvSongKiem", "NvKiemLua", "NvChoTrong"]:
		await _bat_chuyen(ten)
		if ten != "NvSongKiem":
			await _anh("b2_" + ten)
		l = await _doc()
		_kiem(ten + ": một câu", l.size() == 1)
		await _cho(20)
		_kiem(ten + ": xem rồi vẫn còn đó, thôi mời", NV.may.get_node_or_null(ten) != null and not _nguoi(ten).is_in_group("nguoi_cho"))
	_dung(Vector3(5, 0, -9))
	await _cho(30)
	await _anh("b4_san")
	_kiem("đủ năm thanh, về gặp cha: %s" % [NV.dong_hud()], NV.cho_tra() and _dau("NvThamTung") == "xong")
	await _bat_chuyen("NvThamTung")
	l = await _doc()
	_kiem("cha hỏi, có hai câu để chọn", _hoi().doan.chon.size() == 2 and l.size() == 3)
	await _chon(1)
	l = await _doc()
	_kiem("đáp đúng câu đã chọn, rồi giao luôn việc xuống núi", l[0].contains("hỏi lại được") and NV.nay().ma == "xuong_nui" and TV.kn == 350)
	await _chon(0)
	_kiem("cha đưa xuống Đồng Tuyết Trắng", await _den(DONG))
	_kiem("ở đó có việc: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Hạ sói"))
	# lỡ về lại quê thì nhờ cha đưa đi tiếp
	CC.ve_que()
	_kiem("về quê", await _den(KT))
	_kiem("đứng đúng sân nhà", nv.position.distance_to(Vector3(-3, 0, -8)) < 0.6)
	_kiem("bảng nhắc nhờ cha: %s" % [NV.dong_hud()], NV.dong_hud()[1] == "Nhờ Thẩm Tùng đưa đi" and _dau("NvThamTung") == "co")
	await _bat_chuyen("NvThamTung")
	await _doc()
	await _anh("b3_dua")
	await _chon(0)
	_kiem("cha đưa đi lần nữa", await _den(DONG))
	chay_het = true


## Đợi đối thủ trên đài ra và đếm 3 2 1 xong.
func _vao_tran(loai: String) -> bool:
	return await _doi(func() -> bool: return _doi_thu(loai) != null and not NV.may.dang_dem, 700)


func _doi_thu(loai: String) -> Node3D:
	for q in get_nodes_in_group("quai"):
		if q.loai == loai and q.con_song():
			return q
	return null


func _dai() -> void:
	await _bat_dau(DAU_TUYEN + ["xuong_nui", "nguoi_con_song"], DAI)
	_kiem("hai đoàn trưởng ngồi xem", _nguoi("NvThanhLoan") != null and _nguoi("NvThietHoanh") != null)
	await _bat_chuyen("TruongLaoGhi")
	await _doc()
	await _chon(0)
	await _doc()
	await _chon(0)
	_kiem("nhận Ba trận", NV.nay().ma == "ba_tran" and NV.buoc() == 0)
	await _cho(30)
	await _bat_chuyen("NvTrongTai")
	await _anh("c1_trong_tai")
	var l := await _doc()
	_kiem("ba trang", l.size() == 3 and NV.buoc() == 1)
	var tran := 0
	for loai in ["nv_cong_tu", "nv_thien_cuong", "nv_van_kiem"]:
		tran += 1
		_dung(Vector3(-3, 0, -4.5))
		_kiem("đối thủ ra: " + loai, await _vao_tran(loai))
		var q := _doi_thu(loai)
		_kiem("đứng trên đài", q.position.y > 2.0)
		_kiem("%s vào đòn" % loai, await _doi(func() -> bool: return q.trang_thai == q.DANH, 900))
		await _cho(int(float(q.so.lay) * 60.0) - 6)
		await _anh("c2_%s_lay_da" % loai)
		await _cho(11)
		await _anh("c3_%s_danh" % loai)
		if tran == 1:
			nv.bat_tu = 0.0
			nv.mau = 1.0
			var day: float = q.so.mau
			_kiem("thua thì không chết, đánh lại", await _doi(func() -> bool: return NV.may.dang_do, 900) and nv.trang_thai != nv.CHET)
			_kiem("được đứng dậy", await _doi(func() -> bool: return not NV.may.dang_do, 300) and nv.mau == nv.mau_toi_da)
			_kiem("vẫn ở trận 1", NV.buoc() == 1)
			_kiem("đối thủ ra lại, đầy máu", await _vao_tran(loai) and _doi_thu(loai).mau == day)
			q = _doi_thu(loai)
		nv.bat_tu = 9999.0
		if tran == 3:
			q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
			_kiem("nửa trận thì trưởng lão đứng dậy", await _doi(func() -> bool: return _hoi().mo, 400))
			await _anh("c4_truong_lao")
			l = await _doc()
			_kiem("ba câu: %s" % [l], l.size() == 3 and l[2].begins_with("Cố Thanh Loan") and NV.buoc() == 3)
			await _cho(30)
			_kiem("đối thủ đánh tiếp", q.process_mode != Node.PROCESS_MODE_DISABLED and q.con_song())
		q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
		_kiem("thắng trận %d" % tran, NV.buoc() == tran + 1)
		await _cho(20)
		await _anh("c5_%s_thua" % loai)
	_kiem("báo trọng tài: %s" % [NV.dong_hud()], NV.cho_tra() and _dau("NvTrongTai") == "xong")
	await _cho(200)
	await _bat_chuyen("NvTrongTai")
	await _doc()
	_kiem("xong ba trận, Yến Sương ra", NV.nay().ma == "luoi_hai" and await _doi(func() -> bool: return _dau("NvYenSuong") == "co", 60))
	chay_het = true


func _luoi_hai() -> void:
	await _bat_dau(DAU_TUYEN + ["xuong_nui", "nguoi_con_song", "ba_tran"], DAI)
	await _bat_chuyen("NvYenSuong")
	await _anh("d1_yen_suong")
	await _doc()
	await _chon(0)
	var l := await _nghe("khoi")
	_kiem("ba câu: %s" % [l], l.size() == 3 and NV.buoc() == 1)
	_kiem("Cố Thanh Loan đi rồi", _nguoi("NvThanhLoan") == null)
	var hl: Node3D = NV.may.hoang
	_kiem("lính vào thì dân hoảng loạn, đủ 20 người", hl != null and hl.ds.size() == 20 and hl.linh.size() == 4)
	_kiem("không bắt chuyện được, không còn đường nhờ xe", not _nguoi("ThuSinh").is_in_group("nguoi_cho") and not _nguoi("GacNam1").is_in_group("nguoi_cho"))
	await _loi_chay(hl)
	await _thu_cong(["Bac", "Tay", "Dong", "Nam"], DAI)
	var linh := get_nodes_in_group("quai").filter(func(q: Node) -> bool: return q.loai == "nv_ma_cung")
	_kiem("sáu lính Hắc Vực", linh.size() == 6)
	_dung(Vector3(0, 0, 5))
	await _cho(60)
	await _anh("d2_linh")
	linh[0].trung_don(99999.0, Vector3.ZERO, true, "chuan")
	nv.mau = 1.0
	_kiem("gục thì được kéo ra", await _doi(func() -> bool: return NV.may.dang_do, 900) and nv.trang_thai != nv.CHET)
	await _doi(func() -> bool: return not NV.may.dang_do, 300)
	_kiem("lính đã hạ thì thôi", NV._t().dem == 1 and NV.buoc() == 1)
	nv.bat_tu = 9999.0
	for q in linh.slice(1):
		q.trung_don(99999.0, Vector3.ZERO, true, "chuan")
	_kiem("hạ đủ sáu, có thưởng ngay: %d" % TV.kn, NV.buoc() == 2 and TV.cap >= 3)
	await _nghe("dong_vu")
	_kiem("tới lượt Đồng Vũ", NV.buoc() == 3 and NV.may.kich != null)
	var dv := _doi_thu("nv_dong_vu")
	_kiem("Đồng Vũ có mặt", dv != null)
	_kiem("số trên bảng bằng số người còn trong sân", hl == NV.may.hoang and hl.co_hai and hl._o_lai().size() == NV.may.kich.con)
	nv.bat_tu = 0.0
	_dung(Vector3(-2, 0, -4.5))
	_kiem("Đồng Vũ vào đòn", await _doi(func() -> bool: return dv.trang_thai == dv.DANH, 600))
	dv.trung_don(99999.0, Vector3.RIGHT)
	_kiem("đánh trúng cũng không khựng, không chết", dv.trang_thai == dv.DANH and dv.con_song())
	await _cho(40)
	await _anh("d3_dong_vu")
	nv.mau = 1.0
	_kiem("gục thì được kéo ra, vẫn cầm cự tiếp", await _doi(func() -> bool: return NV.may.dang_do, 900) and NV.buoc() == 3)
	await _doi(func() -> bool: return not NV.may.dang_do, 300)
	var con: int = NV.may.kich.con
	_dung(Vector3(-13, 0, 4))
	await _cho(6)
	if dv.position.distance_to(nv.position) > 9.0:
		_kiem("bỏ hắn thì bảng nhắc: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Lại gần"))
	for i in 60 * 60:
		if NV.buoc() != 3:
			break
		nv.bat_tu = 9999.0
		if i % 30 == 0 and not NV.may.dang_do:
			_dung(dv.position + (Vector3(0, 0, -4) - dv.position).normalized() * 3.0)      # luôn đứng phía giữa sân, kẻo lọt vào cổng
		if i == 400:
			await _anh("d4_chay")
			_kiem("người ra tới đâu bảng giảm tới đó", hl._o_lai().size() == NV.may.kich.con)
		if i == 900:
			await _anh("d5_chay")
		await physics_frame
	_kiem("cầm cự tới khi mọi người ra hết (lúc bị kéo ra còn %d)" % con, NV.buoc() == 4 and con > 10)
	_kiem("Đồng Vũ đi rồi", _doi_thu("nv_dong_vu") == null)
	await _cho(5)
	_kiem("sân vắng, chỉ còn lính gác", NV.may.hoang == null and not _nguoi("ThuSinh").visible and _nguoi("GacNam1").visible and _nguoi("GacNam1").is_in_group("nguoi_cho"))
	l = await _nghe("ngam")
	_kiem("xong nhiệm vụ 6: %s" % [l], NV.nay().ma == "nua_banh")
	_kiem("không kẹt: máu đầy, đi được", nv.mau == nv.mau_toi_da and not nv.has_meta("dang_noi") and _dau("NvHanLiet") == "co")
	await _cho(60)
	_kiem("xong thì cổng mở lại", current_scene.get_node("Cong").get_children().all(func(g: Node) -> bool: return g.chan == ""))
	chay_het = true


func _banh() -> void:
	await _bat_dau(DAU_TUYEN + ["xuong_nui", "nguoi_con_song", "ba_tran", "luoi_hai"], DAI)
	await _bat_chuyen("NvHanLiet")
	await _doc()
	await _chon(0)
	_kiem("sân còn vắng", not _nguoi("BaGia").visible)
	_kiem("nhận Nửa cái bánh", NV.buoc() == 0 and NV.nay().ma == "nua_banh")
	await _toi(DONG)
	nv.bat_tu = 9999.0
	_dung(Vector3(0, 0, -20))
	await _cho(60)
	var k: Node3D = NV.may.kich
	_kiem("năm người dân, bảng: %s" % [NV.dong_hud()], k.dan.size() == 5 and NV.dong_hud()[1].contains("0/5"))
	_kiem("chưa đón ai thì chưa có yêu thú", _yeu().is_empty())
	await _thu_cong(["Bac"], DONG)
	nv.bat_tu = 9999.0
	await _di_bo(Vector3(-2, 0, -15))
	await _cho(30)
	_kiem("lại gần thì theo, yêu thú ra", k._la(k.THEO).size() == 1 and _yeu().size() == 2)
	await _anh("e1_dan")
	nv.mau = 1.0                                   # gục giữa đường: người đang theo đứng lại chờ
	nv.bat_tu = 0.0
	nv.trung_don(500.0, Vector3.ZERO)
	await _doi(func() -> bool: return NV.may.dang_do, 60)
	await _doi(func() -> bool: return not NV.may.dang_do, 300)
	_kiem("gục thì kéo về cổng, không mất ai: %s" % [NV.dong_hud()], k._la(k.CHO).size() == 5 and k.da_vao == 0 and nv.mau == nv.mau_toi_da)
	nv.bat_tu = 9999.0
	for p: Vector3 in [Vector3(-3, 0, -14.5), Vector3(-7, 0, -10), Vector3(0, 0, -7), Vector3(4, 0, -10), Vector3(7, 0, -13)]:
		await _di_bo(p)
	await _cho(20)
	_kiem("đón đủ năm, bảng: %s" % [NV.dong_hud()], k._la(k.CHO).is_empty() and NV.dong_hud()[1].begins_with("Dẫn"))
	await _anh("e2_theo")
	_kiem("không ai bị bỏ lại xa", k._la(k.THEO).all(func(d: Dictionary) -> bool: return d.n.global_position.distance_to(nv.position) < 9.0))
	_kiem("yêu thú vừa phải: %d" % _yeu().size(), _yeu().size() <= 5)
	await _di_bo(Vector3(0, 0, -20))
	await _anh("e2_ve")
	await _di_bo(Vector3(0, 0, -25))
	_kiem("dẫn về cổng thì vào thành hết, không cần giết hết yêu thú", await _doi(func() -> bool: return NV.buoc() == 1, 600))
	_kiem("cổng mở lại", await _doi(func() -> bool: return current_scene.get_node("Cong/Bac").chan == "", 60))
	await _cho(10)
	_kiem("dọn yêu thú còn lại", NV.may.quai.is_empty())
	for ten in ["NvOngTo", "NvGoiGiay", "NvNuaBanh"]:
		await _bat_chuyen(ten)
		await _anh("e3_" + ten)
		await _doc()
		await _cho(20)
	_kiem("đặt nửa cái bánh thì xong", NV.nay().ma == "nam_nhat")
	await _cho(60)
	await _anh("e4_con_lai")
	_kiem("nửa cái bánh còn để đó", get_nodes_in_group("nguoi_cho").all(func(n: Node) -> bool: return n.name != "NvNuaBanh") and NV.may.get_children().any(func(n: Node) -> bool: return String(n.name).begins_with("Bay") and n.so.hinh == "nua_banh"))
	chay_het = true


## Yêu thú nhiệm vụ thả ra, còn sống.
func _yeu() -> Array:
	return NV.may.quai.filter(func(q: Variant) -> bool: return is_instance_valid(q) and q.con_song())


## Đi bộ thẳng tới chỗ ấy với tốc độ chạy thường, không nhảy cóc.
func _di_bo(den: Vector3) -> void:
	for i in 900:
		var d: Vector3 = den - nv.position
		d.y = 0.0
		if d.length() < 0.2:
			return
		nv.position += d.normalized() * minf(6.5 / 60.0, d.length())
		await physics_frame


## Bước vào từng cổng: vẫn ở bản đồ cũ, có dòng chữ báo.
func _thu_cong(ds: Array, canh: String) -> void:
	for ten: String in ds:
		var g: Node3D = current_scene.get_node("Cong/" + ten)
		_kiem("cổng %s đang đóng" % ten, g.chan != "")
		_dung(g.global_position + g.vao)
		await _cho(20)
		CC.chu.visible = false
		_dung(g.global_position)
		await _cho(20)
		_kiem("bước vào cổng %s thì không đi đâu, có báo" % ten, current_scene != null and current_scene.scene_file_path == canh and not CC.dang and CC.chu.visible)
		if ten == ds[0]:
			await _anh("cong_" + ten)
		_dung(g.global_position + g.vao)
		await _cho(20)


## Người hoảng loạn không chạy xuyên nhà cửa, có chạy thật.
func _loi_chay(hl: Node3D) -> void:
	var tv := PhysicsShapeQueryParameters3D.new()
	var h := SphereShape3D.new()
	h.radius = 0.25
	tv.shape = h
	tv.collision_mask = 1
	var vuong := {}
	for i in hl.DIEM.size():
		for j: int in hl.NOI[i]:
			_kiem("lối %d-%d hai chiều" % [i, j], i in hl.NOI[j])
			for k in 105:                         # cả phần lệch sang bên của từng người
				var g: Vector2 = [Vector2.ZERO, Vector2(1, 1), Vector2(-1, 1), Vector2(1, -1), Vector2(-1, -1)][k % 5]
				var p: Vector3 = hl.DIEM[i].lerp(hl.DIEM[j], int(k / 5.0) / 20.0) + Vector3(hl.LE.x * g.x, 0, hl.LE.z * g.y)
				tv.transform.origin = p + Vector3(0, 0.9, 0)
				for v in current_scene.get_world_3d().direct_space_state.intersect_shape(tv, 4):
					if v.collider != nv and not v.collider.is_in_group("quai"):
						vuong["%d-%d %s" % [mini(i, j), maxi(i, j), v.collider.name]] = p.snapped(Vector3.ONE * 0.1)
	_kiem("lối chạy vướng: %s" % [vuong], vuong.is_empty())
	var cu: Array = hl.ds.map(func(x: Dictionary) -> Vector3: return x.n.global_position)
	await _cho(90)
	var chay := 0
	for i in cu.size():
		if hl.ds[i].n.global_position.distance_to(cu[i]) > 1.0:
			chay += 1
	_kiem("đa số đang chạy (%d/20)" % chay, chay >= 14)


func _vo_duong() -> void:
	await _bat_dau(DAU_TUYEN + ["xuong_nui", "nguoi_con_song", "ba_tran", "luoi_hai", "nua_banh"], VO)
	await _cho(20)
	_kiem("sân vắng", get_nodes_in_group("nguoi_cho").all(func(n: Node) -> bool: return NV.may.is_ancestor_of(n) or n.has_method("bam_e")))
	await _bat_chuyen("NvThanhLoanDem")
	await _anh("f1_dem")
	await _doc()
	_kiem("hai câu để hỏi", _hoi().doan.chon.size() == 2)
	await _chon(0)
	await _doc()
	await _chon(0)
	var l := await _nghe("tho")
	_kiem("nghe chỉ dạy: %d câu" % l.size(), l.size() == 4 and NV.buoc() == 1)
	var k: Node3D = NV.may.kich
	_kiem("năm cọc", k.coc.size() == 5)
	_dung(Vector3(3, 0, 15.5))
	await _cho(20)
	await _anh("f2_coc")
	_bam(KEY_1)
	await _cho(60)
	_kiem("chiêu 1 không tính", k.nhieu_nhat == 0)
	await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 400)
	for huong: Vector3 in [Vector3(3, 0, 15.5), Vector3(0, 0, 12), Vector3(3, 0, 12)]:
		if not is_instance_valid(k) or k.xong:
			break
		_dung(huong)
		await _cho(20)
		_bam((KEY_1 + int(NV.viec().get("chieu", 1))) as Key)
		await _cho(120)
		await _anh("f3_chieu2")
		await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 600)
		await _cho(4)
		print("   đứng ", huong, ": trúng ", k.nhieu_nhat if is_instance_valid(k) else 5, " xong ", not is_instance_valid(k) or k.xong)
	_kiem("trúng cả năm cọc trong một lần", await _doi(func() -> bool: return NV.cho_tra(), 200))
	await _cho(30)
	await _bat_chuyen("NvThanhLoanDem")
	await _doc()
	_kiem("hết tuyến", NV.nay().is_empty() and NV._t().xong.size() == 6 + 2)
	await _cho(300)
	_kiem("sân có người lại", get_nodes_in_group("nguoi_cho").size() > 5)
	await _anh("f4_het")
	await _toi(KT)
	_kiem("hết tuyến rồi cha vẫn đưa xuống núi được", _nguoi("NvThamTung") != null and _dau("NvThamTung") == "")
	await _bat_chuyen("NvThamTung")
	await _doc()
	await _chon(0)
	_kiem("xuống tới nơi", await _den(DONG))
	chay_het = true
