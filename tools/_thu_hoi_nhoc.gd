extends SceneTree
## Thử Hội Nhóc: điểm thân mật, tuyến mở đầu, việc hằng ngày, bảng hồi sinh, ba mốc giúp đỡ, mọi bé con trong mọi bản đồ.
## Chạy cả bảy phần (song song được, mỗi phần một tệp lưu riêng):
##   Godot --headless --path . -s tools/_thu_hoi_nhoc.gd -- viec | -- guc | -- keo | -- rieng1 | -- rieng2 | -- ban_do1 | -- ban_do2
## Có dòng SAI hoặc mã thoát 1 là hỏng. Không đụng tiến trình của người chơi.

const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const CHO_DONG := "res://canh/trung_chau/cho_dong/cho_dong.tscn"
var nv: Node
var sai := 0
var dung_ := 0
var chay_het := false      # phần kiểm chạy tới dòng cuối; lỗi script giữa chừng thì vẫn là false


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var phan: String = a[0] if a.size() > 0 else "viec"
	HN.nap()                                        # chế độ bài kiểm: không đọc tệp thật
	HN.tep = "user://hoi_nhoc_thu_%s.json" % phan
	_chay(phan)


func _chay(phan: String) -> void:
	await process_frame
	_kiem("bài kiểm không dùng tệp lưu thật", HN.tep != "user://hoi_nhoc.json")
	match phan:
		"viec": await _phan_viec()
		"guc": await _phan_guc()
		"keo": await _phan_keo()
		"rieng1": await _phan_rieng(["trung_chau", "kim", "moc", "thuy"])
		"rieng2": await _phan_rieng(["hoa", "tho", "hac_vuc"])
		"ban_do1": await _phan_ban_do(0)
		"ban_do2": await _phan_ban_do(1)
	_kiem("chạy hết phần " + phan, chay_het)
	if FileAccess.file_exists(HN.tep):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(HN.tep))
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


## Đợi tới khi `xong` đúng, nhiều nhất `n` khung.
func _doi(n: int, xong: Callable) -> bool:
	for i in n:
		if xong.call():
			return true
		await physics_frame
	return xong.call()


func _toi(canh: String) -> void:
	change_scene_to_file(canh)
	await _cho(8)
	nv = current_scene.get_node("NhanVat")


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)
	Input.flush_buffered_events()


func _hoi() -> Control:
	return nv.be.hud.hoi


func _co(cau: String) -> bool:
	return _hoi().doan.chon.any(func(c: Array) -> bool: return c[2] == cau)


## Bấm tiếp tới trang cuối rồi chọn câu có đích `cau`.
func _chon(cau: String) -> void:
	var h := _hoi()
	h.trang = h.doan.loi.size() - 1
	h.chu_hien = 9999.0
	for i in h.doan.chon.size():
		if h.doan.chon[i][2] == cau:
			h._tra_loi(i)
			return
	_kiem("không thấy câu %s trong %s" % [cau, h.doan.chon], false)


func _noi(n: Node) -> void:
	_hoi().dong()
	_hoi().noi(n)


func _nut(ten: String) -> Node:
	return current_scene.get_node(ten)


func _xoa() -> void:
	HN.diem = 0
	HN.mo_dau = 4
	HN.ngay_noi = ""
	HN.ngay_xong = ""
	HN.viec = {}
	HN.viec_truoc = ""
	HN.so_viec = 0
	HN.hop = []
	HN.hop_lanh = false
	HN.keo_luc = 0.0
	HN.neo = {}
	HN.quen = {}


func _phan_viec() -> void:
	await _toi(CHO_DONG)
	# --- tuyến mở đầu ---
	_kiem("chưa nhận thì HUD không có dòng Hội Nhóc", nv.be.hud.dong_be.is_empty())
	_noi(_nut("TreCon"))
	_chon("hn:hoi")
	_kiem("bé chỉ về bà lão", _hoi().doan.loi[0].contains("bà"))
	_kiem("bà lão có dấu ?", HN.dau(_nut("BaGia")) == "co" and HN.dau(_nut("TreCon")) == "")
	_noi(_nut("BaGia"))
	_chon("hn:nhan_mo_dau")
	_kiem("nhận tìm bé", HN.mo_dau == 1)
	_kiem("nhận rồi: dấu ? tối", HN.dau(_nut("BaGia")) == "dang" and HN.dau(nv.be.be_tron) == "")
	_hoi().dong()
	_kiem("bé đi trốn, bé thật ẩn", is_instance_valid(nv.be.be_tron) and not _nut("TreCon").visible)
	_kiem("bé trốn ở chỗ đi tới được", nv.be.dat().has(nv.be._o(nv.be.be_tron.global_position)))
	for t in ["DauBep", "LamXiec", "BanVai"]:
		_noi(_nut(t))
		_kiem("%s có manh mối" % t, _co("hn:manh_moi"))
		_chon("hn:manh_moi")
	_noi(nv.be.be_tron)
	_chon("hn:doi_keo")
	_kiem("bé đòi kẹo", HN.mo_dau == 2)
	_noi(_nut("DauBep"))
	_chon("hn:xin_keo")
	_kiem("có kẹo rồi: bé có dấu !", HN.dau(nv.be.be_tron) == "xong")
	_noi(nv.be.be_tron)
	_chon("hn:dua_keo")
	_kiem("báo xong: hết dấu", HN.dau(_nut("BaGia")) == "" and HN.dau(_nut("TreCon")) == "" and HN.dau(nv.be.be_tron) == "")
	_kiem("xong mở đầu, +8", HN.mo_dau == 4 and HN.diem == 8 and HN.da_xong_hom_nay())
	_hoi().dong()
	await _doi(60, func() -> bool: return nv.be.be_tron == null)
	_kiem("bé thật hiện lại", _nut("TreCon").visible and _nut("TreCon").is_in_group("nguoi_cho"))
	_noi(_nut("TreCon"))
	_chon("hn:hoi")
	_kiem("hôm nay hết việc", not _co("hn:nhan"))

	# --- 60 ngày: ngày nào cũng nói chuyện và làm việc ---
	_xoa()
	var ngay_moc := {}
	var loai_da := {}
	var goc := int(Time.get_unix_time_from_datetime_string("2027-01-01"))
	for i in 52:
		HN.ngay_gia = Time.get_date_string_from_unix_time(goc + i * 86400)
		var truoc: int = HN.diem
		var bac_truoc: int = HN.bac()
		var loai_truoc: String = HN.viec_truoc
		await _lam_mot_ngay()
		_kiem("ngày %d: +10 hoặc đầy" % (i + 1), HN.diem == mini(truoc + 10, 500))
		_kiem("ngày %d: không lặp việc hôm trước" % (i + 1), HN.viec_truoc != loai_truoc)
		loai_da[HN.viec_truoc] = true
		if HN.bac() > bac_truoc:
			ngay_moc[HN.bac()] = i + 1
		_noi(_nut("TreCon"))
		_chon("hn:hoi")
		_kiem("ngày %d: chỉ một việc" % (i + 1), not _co("hn:nhan") and HN.diem == mini(truoc + 10, 500))
		_hoi().dong()
	print("mốc đạt ở ngày: ", ngay_moc, "   loại việc đã gặp: ", loai_da.keys())
	_kiem("mốc đúng ngày 5, 20, 50", ngay_moc == {1: 5, 2: 20, 3: 50})
	_kiem("gặp đủ ba loại việc", loai_da.size() == 3)
	_kiem("lên mốc 3 thì hộp lành", HN.hop_lanh)

	# --- trốn tìm hết giờ ---
	_xoa()
	HN.ngay_gia = "2027-06-01"
	_noi(_nut("TreCon"))
	HN.giao(_nut("TreCon"), "tron")
	_hoi().dong()
	nv.be.con_lai = 0.05
	await _doi(60, func() -> bool: return nv.be.be_tron == null)
	_kiem("hết giờ: bé về, việc còn đó", _nut("TreCon").visible and HN.viec.loai == "tron" and not HN.viec.xong)
	_noi(_nut("TreCon"))
	_chon("hn:hoi")
	_kiem("cho chơi lại", _co("hn:choi_lai"))
	_chon("hn:choi_lai")
	_hoi().dong()
	_kiem("đang trốn lại", nv.be.dang_tron())
	# đổi bản đồ giữa lúc trốn: việc còn, không lỗi
	await _toi("res://canh/trung_chau/dich_tram/dich_tram.tscn")
	_kiem("sang bản đồ khác vẫn nhớ việc", HN.viec.loai == "tron" and nv.be.hud.dong_be[1].contains("Chợ Đông"))
	_noi(_nut("TreCon"))
	_kiem("bé Dịch Trạm (trùng tên TreCon) là bé thường: không có việc, không dấu", not _co("hn:hoi") and HN.dau(_nut("TreCon")) == "")
	_hoi().dong()
	await _toi(HN.CHINH.moc.canh)
	_noi(_nut("BeTrenGoc"))
	_chon("hn:hoi")
	_kiem("bé chính vùng khác: đổi việc được, không nhận vơ", _co("hn:nhan") and not _co("hn:choi_lai") and HN.dau(_nut("BeTrenGoc")) == "")
	_hoi().dong()

	# --- lưu rồi nạp ---
	HN.diem = 123
	HN.neo = {"canh": CHO_DONG, "nut": "TreCon", "ten": "Bé Con"}
	HN.luu()
	_xoa()
	HN.doc()
	HN.neo = {"canh": "res://canh/trung_chau/dich_tram/dich_tram.tscn", "nut": "TreCon", "ten": "Bé Con"}
	HN.luu()
	HN.doc()
	_kiem("tệp lưu cũ có bé không còn là bé chính: bỏ", HN.neo.is_empty())
	HN.neo = {"canh": CHO_DONG, "nut": "TreCon", "ten": "Bé Con"}
	_kiem("nạp lại đúng", HN.diem == 123 and HN.neo.nut == "TreCon" and HN.viec.loai == "tron" and HN.mo_dau == 4)
	var f := FileAccess.open(HN.tep, FileAccess.WRITE)
	f.store_string("{hỏng")
	f.close()
	_xoa()
	HN.doc()
	_kiem("tệp hỏng: không sập, giữ bản .hong", HN.diem == 0 and FileAccess.file_exists(HN.tep + ".hong"))
	DirAccess.remove_absolute(ProjectSettings.globalize_path(HN.tep + ".hong"))
	chay_het = true


func _lam_mot_ngay() -> void:
	var be := _nut("TreCon")
	_noi(be)
	_chon("hn:hoi")
	_chon("hn:nhan")
	_hoi().dong()
	match HN.viec.loai:
		"keo":
			_kiem("rải đủ 3 quả", nv.be.mon.size() == 3)
			for q: Node3D in nv.be.mon.duplicate():
				nv.position = Vector3(q.position.x, 0, q.position.z)
				var ma := q.get_instance_id()
				await _doi(30, func() -> bool: return not is_instance_id_valid(ma))
			_kiem("nhặt đủ", int(HN.viec.nhat) == 3 and HN.dau(be) == "dang")
			_noi(_nut(HN.viec.bep))
			_chon("hn:nhung")
		"tin":
			_kiem("ba người nghe", HN.viec.nguoi.size() == 3)
			for n: String in HN.viec.nguoi.duplicate():
				_noi(_nut(n))
				_chon("hn:tin")
				_chon("hn:dap2")
				_kiem("nói sai thì chưa tính", not n in HN.viec.da_noi)
				_chon("hn:tin")
				_chon("hn:dap1")
				_kiem("nói đúng thì tính", n in HN.viec.da_noi)
		"tron":
			_kiem("đang trốn", nv.be.dang_tron())
			_noi(nv.be.be_tron)
			_chon("hn:tra")
			_hoi().dong()
			await _doi(60, func() -> bool: return nv.be.be_tron == null)
			return
	_noi(be)
	_chon("hn:hoi")
	_chon("hn:tra")
	_hoi().dong()


# ---------------- gục, hồi sinh, giúp đỡ ----------------

func _danh(luong: float) -> void:
	nv.bat_tu = 0.0
	nv.trung_don(luong, Vector3(3, 0, 0))


func _bang() -> Control:
	return nv.bang_hoi_sinh


func _phan_guc() -> void:
	_xoa()
	HN.mo_dau = 0
	root.get_node("ChuyenCanh").bo_hinh = "tho_riu_nu"      # quê Kiều Mãn ở ngay bản đồ có quái này
	var nv_ := preload("res://ui/nhiem_vu/nhiem_vu.gd")      # xong việc đầu rồi: đang nhớ lại thì bầy quái bị cất đi
	nv_.tien["tho_riu_nu"] = {"xong": ["day_bo"], "ma": "don_chuong", "buoc": nv_.CHUA_NHAN, "dem": 0, "da": []}
	var canh := "res://canh/tho/dong_co/dong_co.tscn"
	print("bản đồ có quái: ", canh)
	await _toi(canh)
	_kiem("có yêu thú", get_nodes_in_group("quai").size() > 0)
	for q in get_nodes_in_group("quai"):
		q.troi = 9999.0
	# --- bảng hai cách ---
	var xa: Vector3 = nv.cho_dau + Vector3(3, 0, 0)
	nv.position = xa
	await _cho(3)
	_danh(9999.0)
	_kiem("gục", nv.trang_thai == nv.CHET)
	_kiem("bảng chưa hiện ngay", not _bang().mo())
	await _cho(240)
	_kiem("4 giây vẫn nằm, đợi chọn", nv.trang_thai == nv.CHET and _bang().mo())
	_kiem("chưa thân: hai cách", _bang().cac_cach().size() == 2)
	_bam(KEY_B)
	_kiem("đang gục không mở túi đồ", not paused)
	_bam(KEY_3)
	_kiem("phím 3 chưa có tác dụng", nv.trang_thai == nv.CHET)
	var cho_guc: Vector3 = nv.position
	_bam(KEY_2)
	_kiem("tại chỗ: sống lại đúng chỗ, đầy máu", nv.trang_thai == nv.THUONG and nv.position.distance_to(cho_guc) < 0.1 and nv.mau == nv.mau_toi_da and nv.bat_tu > 1.0)
	await _cho(5)
	nv.position = xa
	_danh(9999.0)
	await _cho(80)
	_bam(KEY_1)
	await _doi(120, func() -> bool: return nv.trang_thai == nv.THUONG)
	var que: Vector3 = preload("res://nhan_vat/que.gd").cho_dung(nv, nv.bo_hinh)      # quê ở ngay bản đồ này; quê ở bản đồ khác thì tools/_thu_que.gd thử
	_kiem("nơi sinh ra: về quê", nv.trang_thai == nv.THUONG and Vector2(nv.position.x - que.x, nv.position.z - que.z).length() < 0.6)
	await _doi(120, func() -> bool: return not root.get_node("ChuyenCanh").dang)
	# chuột
	_danh(9999.0)
	await _cho(80)
	var o: Rect2 = _bang()._o(1)
	_kiem("ô bấm trúng nút 2", _bang()._o_duoi(o.get_center()) == 1 and _bang()._o_duoi(Vector2(5, 5)) == -1)
	_bang()._chon(1)

	# --- mốc 2: kẹo ---
	HN.mo_dau = 4
	HN.diem = 200
	await _cho(5)
	nv.mau = nv.mau_toi_da
	_danh(nv.mau_toi_da * 0.75)
	_kiem("còn 25% máu", nv.mau > 0.0 and nv.mau < nv.mau_toi_da * 0.3)
	await _doi(120, func() -> bool: return nv.mau > nv.mau_toi_da * 0.5)
	_kiem("kẹo hồi 30%%: %.0f" % nv.mau, is_equal_approx(nv.mau, nv.mau_toi_da * 0.55))
	await _cho(150)
	nv.mau = nv.mau_toi_da * 0.2
	await _cho(90)
	_kiem("chưa đủ 30 phút: không ném nữa", is_equal_approx(nv.mau, nv.mau_toi_da * 0.2))
	HN.keo_luc -= 1790.0
	await _cho(60)
	_kiem("29 phút 50 giây: vẫn chưa", is_equal_approx(nv.mau, nv.mau_toi_da * 0.2))
	HN.keo_luc -= 11.0
	await _doi(120, func() -> bool: return nv.mau > nv.mau_toi_da * 0.4)
	_kiem("đủ 30 phút: ném lại", is_equal_approx(nv.mau, nv.mau_toi_da * 0.5))
	await _cho(150)

	# --- mốc 3: đỡ đòn chí tử ---
	HN.diem = 500
	HN.hop_lanh = true
	var q0: Node3D = get_nodes_in_group("quai")[0]
	nv.position = nv.be.cho_canh(q0.global_position)
	await _cho(3)
	var gan0: float = nv.be._gan_quai(nv.position)
	_danh(9999.0)
	_kiem("còn 1 máu, đang được kéo", nv.mau == 1.0 and nv.trang_thai == nv.KEO and not HN.hop_lanh)
	_kiem("kéo đi không ăn đòn", not nv.trung_don(50.0, Vector3.ZERO) and nv.mau == 1.0)
	_bam(KEY_J)
	await _cho(5)
	_kiem("đang bị kéo không đánh được", nv.trang_thai == nv.KEO)
	var giay := 0
	while nv.trang_thai == nv.KEO and giay < 1200:
		await physics_frame
		giay += 1
	print("kéo xong sau %.1f giây, cách quái %.1f -> %.1f m" % [giay / 60.0, gan0, nv.be._gan_quai(nv.position)])
	_kiem("tới chỗ cách quái 12 m", nv.be._gan_quai(nv.position) > 11.0 and nv.trang_thai == nv.THUONG)
	_kiem("chỗ tới đi bộ được", nv.be.trong(nv.position))
	await _doi(600, func() -> bool: return nv.mau >= nv.mau_toi_da * 0.5)
	await _cho(60)
	_kiem("hồi dần tới nửa máu rồi thôi", is_equal_approx(nv.mau, nv.mau_toi_da * 0.5))
	HN.keo_luc = Time.get_unix_time_from_system()
	_danh(9999.0)
	_kiem("hộp vỡ rồi: lần sau gục thật", nv.trang_thai == nv.CHET)

	# --- mốc 1: bé gọi dậy ở bản đồ khác ---
	HN.neo = {"canh": CHO_DONG, "nut": "TreCon", "ten": "Bé Con"}
	await _cho(80)
	_kiem("có cách thứ ba", _bang().cac_cach().size() == 3)
	_bam(KEY_3)
	await _doi(600, func() -> bool: return current_scene != null and current_scene.scene_file_path == CHO_DONG)
	await _doi(300, func() -> bool: return not root.get_node("ChuyenCanh").dang)
	nv = current_scene.get_node("NhanVat")
	var be: Node3D = _nut("TreCon")
	print("cách bé ", nv.global_position.distance_to(be.global_position))
	_kiem("đứng cạnh bé Chợ Đông", nv.global_position.distance_to(be.global_position) < 4.0 and nv.trang_thai == nv.THUONG and nv.mau == nv.mau_toi_da)
	# cùng bản đồ
	nv.position = nv.cho_dau
	_danh(9999.0)
	await _cho(80)
	_bam(KEY_3)
	await _doi(200, func() -> bool: return nv.trang_thai == nv.THUONG)
	_kiem("cùng bản đồ: đứng cạnh bé", nv.global_position.distance_to(be.global_position) < 4.0)
	await _doi(200, func() -> bool: return not root.get_node("ChuyenCanh").dang)
	# đang nói chuyện mà gục
	_noi(_nut("BaGia"))
	_danh(9999.0)
	await _cho(5)
	_kiem("gục thì đóng hộp thoại", not _hoi().mo and not nv.has_meta("dang_noi"))
	chay_het = true


# ---------------- đường kéo ở mọi bản đồ có quái ----------------

func _phan_keo() -> void:
	_xoa()
	HN.diem = 500
	var so := 0
	for c in _moi_canh("res://canh"):
		if not FileAccess.get_file_as_string(c).contains("tha_rieng = "):
			continue
		await _toi(c)
		so += 1
		var ds := get_nodes_in_group("quai")
		_kiem(c + ": có quái", ds.size() > 0)
		var ke := []
		for i in mini(ds.size(), 4):
			var q: Node3D = ds[i * ds.size() / mini(ds.size(), 4)]
			nv.position = nv.be.cho_canh(q.global_position)
			nv.mau = nv.mau_toi_da
			HN.hop_lanh = true
			HN.keo_luc = Time.get_unix_time_from_system()
			await physics_frame
			var t := Time.get_ticks_usec()
			_danh(9999.0)
			t = Time.get_ticks_usec() - t
			var dai: int = nv.be.duong.size()
			_kiem("%s quái %d: được kéo" % [c.get_file(), i], nv.trang_thai == nv.KEO)
			await _doi(900, func() -> bool: return nv.trang_thai != nv.KEO)
			var xa: float = nv.be._gan_quai(nv.position)
			ke.append("%d ô, %d ms, cách quái %.0f m" % [dai, t / 1000, xa])
			_kiem("%s quái %d: tới chỗ vắng (%.1f m)" % [c.get_file(), i, xa], nv.trang_thai == nv.THUONG and xa > 8.0 and nv.be.trong(nv.position) and nv.mau > 0.0)
			_kiem("%s quái %d: chỗ tới nối với chỗ vào bản đồ" % [c.get_file(), i], nv.be.dat().has(nv.be._o(nv.position)))
		print(c.trim_prefix("res://canh/"), "  ", ke)
	_kiem("có bản đồ để thử", so > 5)
	chay_het = true


# ---------------- mọi bé con ----------------

func _moi_canh(d: String) -> PackedStringArray:
	var ds: PackedStringArray = []
	for t in DirAccess.get_directories_at(d):
		ds.append_array(_moi_canh(d + "/" + t))
	for t in DirAccess.get_files_at(d):
		if t.ends_with(".tscn"):
			ds.append(d + "/" + t)
	return ds


## Làm trọn việc riêng của từng bé chính bằng đúng đường người chơi đi: hỏi, nhận, làm, báo.
func _phan_rieng(ds: Array) -> void:
	_xoa()
	var i := 0
	for k: String in HN.CHINH:      # coi như đã giúp các bé ngoài phần này
		if not k in ds:
			HN.quen[k] = 1
	for k: String in ds:
		var c: Dictionary = HN.CHINH[k]
		i += 1
		HN.ngay_gia = "2027-03-%02d" % i
		await _toi(c.canh)
		var be: Node3D = _nut(c.nut)
		nv.position = nv.be.cho_canh(be.global_position)
		await _cho(15)
		_kiem(k + ": có dấu ? trên đầu", nv.be.dau_nv.dau.has(be) and nv.be.dau_nv.dau[be].loai == "co")
		_noi(be)
		_chon("hn:hoi")
		_chon("hn:nhan")
		_kiem("%s: lần đầu là việc riêng (%s)" % [k, HN.viec.loai], HN.viec.loai == c.rieng)
		_hoi().dong()
		await _cho(15)
		_kiem(k + ": nhận rồi, dấu ? tối", nv.be.dau_nv.dau[be].loai == "dang")
		var truoc := Time.get_ticks_msec()
		match c.rieng:
			"keo", "den", "cay", "thuyen":
				var so: int = HN.GOM[c.rieng].so
				_kiem(k + ": rải đủ món", nv.be.mon.size() == so)
				for q: Sprite3D in nv.be.mon.duplicate():
					if c.rieng == "thuyen":
						_kiem("thuyền giấy ở sát mép", nv.be._sat_mep(nv.be._o(q.position)))
					nv.position = Vector3(q.position.x, 0, q.position.z)
					var con: int = nv.be.mon.size()
					await _doi(30, func() -> bool: return nv.be.mon.size() < con)
				_kiem(k + ": đủ món", int(HN.viec.nhat) == so)
				if c.rieng == "keo":
					_noi(_nut(HN.viec.bep))
					_chon("hn:nhung")
					_hoi().dong()
			"troi":
				_kiem("đủ 3 người để hỏi", HN.viec.nguoi.size() == 3)
				for n: String in HN.viec.nguoi.duplicate():
					_noi(_nut(n))
					_chon("hn:troi")
					_hoi().dong()
			"be_lac":
				var bo: Sprite3D = nv.be.con_be
				print("bê lạc cách bé %.0f m, %s" % [bo.position.distance_to(be.global_position), nv.be.goi_y_be()])
				nv.position = bo.position + Vector3(1.0, 0, 0)
				await _doi(60, func() -> bool: return int(HN.viec.nhat) == 1)
				_kiem("bê chịu đi theo", int(HN.viec.nhat) == 1)
				nv.position = nv.be.cho_canh(be.global_position)
				await _doi(900, func() -> bool: return HN.viec.xong)
			"ne":
				await _doi(1200, func() -> bool: return not nv.be.dang_choi())      # đứng yên: phải thua
				_kiem("đứng yên thì thua, việc còn đó", not HN.viec.xong and nv.be.ne_trung == HN.NE_THUA and nv.mau == nv.mau_toi_da)
				_noi(be)
				_chon("hn:hoi")
				_chon("hn:choi_lai")
				_hoi().dong()
				var p0: Vector3 = nv.position
				var goc := 0.0
				while nv.be.dang_choi():      # chạy vòng quanh với tốc độ chạy thật
					goc += nv.toc_do_chay / 60.0 / 4.0
					nv.position = p0 + Vector3(cos(goc) * 4.0, 0, sin(goc) * 4.0)
					await physics_frame
				print("chạy vòng: trúng %d đòn" % nv.be.ne_trung)
				_kiem("chạy thì né được", HN.viec.xong)
		_kiem(k + ": việc xong", HN.viec.xong)
		await _cho(15)
		_kiem(k + ": xong rồi, dấu !", nv.be.dau_nv.dau.has(be) and nv.be.dau_nv.dau[be].loai == "xong")
		_noi(be)
		_chon("hn:hoi")
		_chon("hn:tra")
		_kiem(k + ": báo lại được điểm", HN.viec.is_empty() and int(HN.quen[k]) == 1 and HN.diem == i * 10)
		_kiem(k + ": danh hiệu chỉ có khi đủ bảy bé", HN.co_danh_hieu() == (i == ds.size()) and " ".join(_hoi().doan.loi).contains(HN.DANH_HIEU) == (i == ds.size()))
		_hoi().dong()
		await _cho(15)
		_kiem(k + ": báo xong thì hết dấu, dọn sạch món", nv.be.dau_nv.dau.is_empty() and nv.be.mon.is_empty() and nv.be.da_cham.is_empty() and nv.be.con_be == null)
	chay_het = true


func _so_cong() -> int:
	var cha := current_scene.get_node_or_null("Cong")
	return cha.get_child_count() if cha else 0


func _phan_ban_do(nua: int) -> void:
	_xoa()
	HN.diem = 50
	var so_be := 0
	var so_canh := 0
	var stt := -1
	var chinh := []
	for c in _moi_canh("res://canh"):
		var chu := FileAccess.get_file_as_string(c)
		if not chu.contains("chien_dau.gd") or not HN.ANH_BE.any(func(k: String) -> bool: return chu.contains("nguoi/%s.png" % k)):
			continue
		stt += 1
		if stt % 2 != nua:
			continue
		await _toi(c)
		var t := Time.get_ticks_msec()
		var o_di: int = nv.be.dat().size()
		t = Time.get_ticks_msec() - t
		var ds := get_nodes_in_group("nguoi_cho").filter(func(n: Node) -> bool: return HN.la_be(n))
		so_canh += 1
		so_be += ds.size()
		_kiem(c + ": tìm thấy cổng, đất đi không dính cổng", nv.be.cong.size() == _so_cong() and not nv.be.dat().keys().any(func(o: Vector2i) -> bool: return o != nv.be._o(nv.cho_dau) and nv.be.cong.any(func(r: Rect2) -> bool: return r.has_point(Vector2(o) * nv.be.BUOC))))
		print("%-46s bé %d  ô đi được %d (%d ms)" % [c.trim_prefix("res://canh/"), ds.size(), o_di, t])
		_kiem(c + ": có bé, có đất đi", ds.size() > 0 and o_di > 100)
		for be: Node3D in ds:
			var ten := c.get_file() + " " + be.name
			var cho: Vector3 = nv.be.cho_canh(be.global_position)
			var k := HN.khoa(be)
			var ao: Color = HN.mau_ao(be)
			_noi(be)
			if k == "":
				_kiem(ten + ": bé thường, không có việc, không có dấu", not _co("hn:hoi") and not _co("ba") and HN.dau(be) == "" and not be.has_meta("bien_ten_be"))
				_kiem(ten + ": mặc hình áo đỏ thì đã nhuộm", (ao.a > 0.0) == HN.ten_anh(be).begins_with("tre_con") and is_equal_approx(be.vl.get_shader_parameter("doi_ao"), ao.a))
				_hoi().dong()
				continue
			chinh.append(k)
			_kiem("%s: hồi sinh ở chỗ nói chuyện được với bé" % ten, Vector2(cho.x - be.global_position.x, cho.z - be.global_position.z).length() < 2.4 + be.xa_them and nv.be.trong(cho))
			_kiem(ten + ": có câu Hội Nhóc, tối đa 4 câu, có biển tên, có dấu ?", _co("hn:hoi") and _hoi().doan.chon.size() <= 4 and be.has_meta("bien_ten_be") and HN.dau(be) == "co")
			_kiem(ten + ": có hình và chân dung riêng", HN.ten_anh(be) == HN.CHINH[k].anh and _hoi().cd.resource_path.ends_with("cd_%s.png" % HN.CHINH[k].anh) and ao.a == 0.0)
			_kiem(ten + ": đúng tên", _hoi().du_lieu.ten == HN.CHINH[k].ten)
			_kiem(ten + ": không trùng màu áo bé thường", ao.a == 0.0 or not ao.to_html(false) in HN.AO_VUNG.values())
			_chon("hn:hoi")
			_chon("hn:neo")
			_kiem(ten + ": nhận làm bé gọi dậy", HN.neo.nut == String(be.name) and HN.neo.canh == c)
			_hoi().dong()
			for loai: String in HN.LOAI_CHUNG + [HN.CHINH[k].rieng]:
				_kiem("%s: làm được việc %s" % [ten, loai], nv.be.lam_duoc(loai, be))
				var d := HN.giao(be, loai)
				var chu_d := " ".join(d.loi)
				_kiem("%s: giao %s: %s" % [ten, loai, chu_d], not chu_d.contains("{") and not chu_d.contains("%"))
				_kiem("%s: %s gọi đúng ngôi" % [ten, loai], HN.CHINH[k].goi == "huynh" or not chu_d.to_lower().contains("huynh"))
				_kiem("%s: HUD %s" % [ten, loai], HN.dong_hud(c).size() == 3 and not " ".join([HN.dong_hud(c)[0], HN.dong_hud(c)[1]]).contains("%"))
				_kiem("%s: nhận %s thì dấu tối" % [ten, loai], HN.dau(be) == "dang")
			nv.be.don_viec()
			HN.viec = {}
		_noi(ds[0])
		_hoi().dong()
	print("tổng: %d bé ở %d bản đồ, bé chính: %s" % [so_be, so_canh, chinh])
	chinh.sort()
	var tat := HN.CHINH.keys().filter(func(k: String) -> bool: return chinh.count(k) > 1)
	_kiem("không bé chính nào bị đếm hai lần", tat.is_empty())
	_kiem("đủ 25 bản đồ (nửa đầu 13, nửa sau 12), cộng 40 bé (19 + 21)", stt == 24 and so_canh == 13 - nua and so_be == 19 + nua * 2)
	chay_het = true
