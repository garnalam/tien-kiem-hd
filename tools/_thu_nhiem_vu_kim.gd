extends "res://tools/_thu_nhiem_vu.gd"
## Thử tuyến của Yến Sương, Hàn Liệt, Bạch Nhạn; cách chạy và chụp hình như _thu_nhiem_vu.gd. Phần: ys1-ys6, hl1-hl6, bn1-bn6 (chạy song song được).
## Mỗi phần bắt đầu từ giữa tuyến, đi tới hết một hai nhiệm vụ: nói chuyện bằng phím E, đánh bằng phím thật ở các đoạn tập chiêu.

const PHO := "res://canh/kim/pho_ren_kiem/pho_ren_kiem.tscn"
const KD := "res://canh/kim/kim_dien/kim_dien.tscn"
const CHOT := "res://canh/kim/cho_tuyet/cho_tuyet.tscn"
const MO := "res://canh/kim/lang_tho_mo/lang_tho_mo.tscn"
const TRAI := "res://canh/kim/doanh_trai/doanh_trai.tscn"
const LINH := "res://canh/kim/tuyet_linh/tuyet_linh.tscn"
const AI := {"ys": "kim_kiem", "hl": "kim_giao", "bn": "kim_giao_nu"}


func _chay(phan: String) -> void:
	BO = AI[phan.substr(0, 2)]
	await process_frame
	CC = root.get_node("ChuyenCanh")
	CC.bo_hinh = BO
	await call("_" + phan)
	_kiem("chạy hết phần " + phan, chay_het)
	for t in [NV.tep, TV.tep, HN.tep]:
		if FileAccess.file_exists(t):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(t))
	print("%s: đạt %d, sai %d" % [phan, dung_, sai])
	quit(1 if sai > 0 else 0)


## Bắt đầu ngay trước nhiệm vụ thứ i.
func _tu(i: int, canh: String, buoc := -1) -> void:
	await _bat_dau(NV.TUYEN[BO].NHIEM_VU.slice(0, i).map(func(q: Dictionary) -> String: return q.ma), canh, buoc)
	await _cho(10)


func _nhan_viec(ma: String) -> void:
	await _bat_chuyen(NV.nay().giao.nut)
	if NV.nay().giao.has("cau"):
		await _doc()
		await _chon(0)
	await _doc()
	await _ket_chuyen()
	await _chon(0)
	_kiem("nhận " + ma, NV.nay().ma == ma and NV.buoc() == 0)
	await _cho(40)


## Có câu hỏi giữa chừng thì chọn câu đầu rồi đọc tiếp, tới khi hộp thoại đóng hoặc hỏi nhận việc.
var dap_sai := -1


func _ket_chuyen() -> PackedStringArray:
	var l := PackedStringArray()
	for i in 4:
		if not _hoi().mo or _hoi().doan.chon.is_empty() or _hoi().doan.chon[0][2] == "nv:nhan":
			break
		var c := 0
		if i > 0 and _hoi().doan.chon[0][2] == "nv:dap0":          # đáp sai thì hỏi lại đúng câu ấy: thử câu kế
			c = mini(dap_sai + 1, _hoi().doan.chon.size() - 1)
		dap_sai = c if _hoi().doan.chon[0][2] == "nv:dap0" else -1
		await _chon(c)
		l.append_array(await _doc())
	return l


## Nói chuyện với mọi người của bước này đang ở bản đồ đây.
func _noi_het() -> void:
	var canh: String = NV.may.canh
	for n: Dictionary in NV.viec().nguoi.duplicate():
		if n.canh != canh:
			continue
		await _bat_chuyen(n.nut)
		await _anh("%s_%s" % [NV.nay().ma, n.nut])
		await _doc()
		await _ket_chuyen()
		_kiem("nói xong với " + n.nut, not _hoi().mo)
		await _cho(30)


func _tra_viec(ma: String) -> void:
	_kiem("%s: làm xong, chờ trả" % ma, NV.cho_tra() and NV.nay().ma == ma)
	if NV.nay().tra.canh != NV.may.canh:
		await _toi(NV.nay().tra.canh)
		await _cho(20)
	await _cho(30)
	var t: Dictionary = NV.nay().tra
	_kiem("người chờ trả có dấu !", _dau(t.nut) == "xong")
	await _bat_chuyen(t.nut)
	await _anh(ma + "_tra")
	if t.has("cau"):
		await _doc()
		await _chon(0)
	await _doc()
	await _ket_chuyen()
	_kiem("trả xong " + ma, ma in NV._t().xong)
	if _hoi().mo:
		_bam(KEY_ESCAPE)
	await _cho(40)


func _xem_het() -> void:
	for v: Dictionary in NV.viec().vat.duplicate():
		await _bat_chuyen(v.nut)
		await _anh("%s_%s" % [NV.nay().ma, v.nut])
		await _doc()
		await _cho(30)


func _ha_het(loai: String) -> void:
	var b := NV.buoc()
	var ma: String = NV.nay().ma
	for i in 12:
		if NV.nay().get("ma", "") != ma or NV.buoc() != b:
			return
		var q := _doi_thu(loai)
		if q == null:
			await _cho(60)
			continue
		_ha_mot(q)
		await _cho(6)
	_kiem("hạ đủ " + loai, NV.nay().get("ma", "") != ma or NV.buoc() != b)


## Đứng ở p, quay mặt về `nhin`, bấm chiêu rồi đợi múa xong.
func _ra_chieu(phim: Key, p: Vector3, nhin: Vector3, anh := "") -> void:
	await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 400)
	_dung(p)
	nv.noi_luc = nv.noi_luc_toi_da
	nv.hoi_kn[BO][phim - KEY_1] = 0.0
	var d := nhin - p
	var k := (KEY_D if d.x > 0.0 else KEY_A) if absf(d.x) >= absf(d.z) else (KEY_S if d.z > 0.0 else KEY_W)
	var e := InputEventKey.new()
	e.physical_keycode = k
	e.keycode = k
	e.pressed = true
	Input.parse_input_event(e)
	await _cho(4)
	e = e.duplicate()
	e.pressed = false
	Input.parse_input_event(e)
	await _cho(4)
	_bam(phim)
	if anh != "":
		await _cho(26)
		await _anh(anh)
	await _cho(30)
	await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 500)
	await _cho(4)


# ---------------- Yến Sương ----------------

func _ys1() -> void:
	await _tu(0, VO)
	_kiem("bảng: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Gặp Cố Thanh Loan"))
	await _anh("ta_ao_dau")
	await _nhan_viec("ta_ao")
	var k: Node3D = NV.may.kich
	var c: Node3D = k.co
	_kiem("sư phụ đứng chờ, không có hai người", NV.may.get_node_or_null("NvThanhLoan") == null and c != null)
	_dung(c.position + Vector3(-1.8, 0, 0))
	_kiem("đứng im thì bị trúng", await _doi(func() -> bool: return nv.mau < nv.mau_toi_da, 900))
	_kiem("nhát trúng không tính", k.co.so_ne == 0)
	for lan in 14:
		if c.luot > 2:
			break
		if await _doi(func() -> bool: return c.sap_trung(), 900):
			if lan == 1:
				await _anh("ta_ao_giuong_kiem")
			_bam(KEY_L)
		await _cho(90)
		if lan == 2:
			_kiem("có lưu số nhát đã né: %s" % [NV.dong_hud()], int(NV._t().dem) == c.so_ne and c.so_ne > 0)
	_kiem("né đủ năm nhát: %s" % [NV.dong_hud()], c.luot == 3 and c.so_ne == 5)
	await _cho(140)
	for lan in 5:
		if not is_instance_valid(c) or c.luot > 3:
			break
		await _ra_chieu(KEY_1, c.position + Vector3(-4.5, 0, 0), c.position, "ta_ao_chieu1" if lan == 0 else "")
	_kiem("chiêu 1 chạm được", await _doi(func() -> bool: return NV.cho_tra(), 600))
	await _tra_viec("ta_ao")
	_kiem("giao luôn việc 2", NV.nay().ma == "chua_thua")
	await _nhan_viec("chua_thua")
	await _noi_het()
	await _tra_viec("chua_thua")
	chay_het = true


func _ys2() -> void:
	await _tu(2, VO)
	await _nhan_viec("mo_duong")
	await _toi(DONG)
	await _cho(40)
	await _anh("mo_duong_soi")
	await _ha_het("soi")
	await _noi_het()
	await _noi_het()
	await _tra_viec("mo_duong")
	await _nhan_viec("nguoi_thua")
	await _toi(PHO)
	await _cho(20)
	await _noi_het()
	await _tra_viec("nguoi_thua")
	chay_het = true


func _ys3() -> void:
	await _tu(4, DAI)
	await _nhan_viec("giu_dai")
	var truoc := 0.0
	for i in 3:
		var loai: String = ["nv_cong_tu", "nv_van_kiem", "nv_thien_cuong"][i]
		_dung(Vector3(-3, 0, -4.5))
		_kiem("ra: " + loai, await _vao_tran(loai))
		if i > 0:
			_kiem("máu không hồi giữa trận: %d còn %d" % [truoc, nv.mau], absf(nv.mau - truoc) < 1.0)
		if i == 1:
			nv.bat_tu = 0.0
			nv.mau = 1.0
			_kiem("gục", await _doi(func() -> bool: return NV.may.dang_do, 900))
			await _doi(func() -> bool: return not NV.may.dang_do, 300)
			_kiem("đứng dậy với nửa máu: %d/%d" % [nv.mau, nv.mau_toi_da], absf(nv.mau - nv.mau_toi_da * 0.5) < 2.0)
			await _vao_tran(loai)
		nv.bat_tu = 9999.0
		var q := _doi_thu(loai)
		if i == 2:
			q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
			_kiem("có lời giữa trận", await _doi(func() -> bool: return _hoi().mo, 400))
			await _doc()
			await _cho(30)
		nv.mau = nv.mau_toi_da * 0.45
		truoc = nv.mau
		q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
		await _cho(4)
	await _cho(160)
	await _tra_viec("giu_dai")
	_kiem("Thẩm Dạ lên đài", _dau("NvThamDa") == "co")
	chay_het = true


## Đứng cạnh Đồng Vũ (hoặc trong vòng) tới khi mọi người ra hết.
func _cam_cu(cho: Variant = null) -> void:
	var b := NV.buoc()
	var ma: String = NV.nay().ma
	for i in 60 * 70:
		if NV.nay().ma != ma or NV.buoc() != b:
			break
		nv.bat_tu = 9999.0
		var han: Node3D = NV.may.kich.han if is_instance_valid(NV.may.kich) and is_instance_valid(NV.may.kich.han) else null
		if i % 30 == 0 and is_instance_valid(han) and not NV.may.dang_do:
			_dung(cho if cho != null else han.position + (Vector3(0, 0, -4) - han.position).normalized() * 3.0)
		if i == 420:
			await _anh(ma + "_cam_cu")
		await physics_frame
	_kiem("cầm cự xong", NV.nay().ma != ma or NV.buoc() == b + 1)


func _ys4() -> void:
	await _tu(5, DAI)
	await _nhan_viec("nho_ten")
	await _nghe("khoi")
	_kiem("sáu lính, dân hoảng loạn", get_nodes_in_group("quai").size() == 6 and NV.may.hoang != null)
	nv.bat_tu = 9999.0
	await _ha_het("nv_ma_cung")
	var l := await _nghe("nho_ten")
	_kiem("hỏi tên: %s" % [l], l.size() == 3)
	await _cam_cu()
	await _nghe("ao_rach")
	_kiem("xong, Hàn Liệt chờ", NV.nay().ma == "ghe_trong" and _dau("NvHanLiet") == "co")
	chay_het = true


func _dua(diem: Array, ve: Array, anh: String) -> void:
	var k: Node3D = NV.may.kich
	var b := NV.buoc()
	nv.bat_tu = 9999.0
	for p: Vector3 in diem:
		await _di_bo(p)
		await _cho(20)
	_kiem("đón đủ, bảng: %s" % [NV.dong_hud()], k._la(k.CHO).is_empty())
	await _anh(anh)
	for p: Vector3 in ve:
		await _di_bo(p)
		await _cho(90)
	_kiem("đưa tới nơi hết", await _doi(func() -> bool: return NV.buoc() != b, 1500))


func _ys5() -> void:
	await _tu(6, DAI)
	await _nhan_viec("ghe_trong")
	await _anh("ghe_trong_san")
	await _dua([Vector3(6, 0, 6.6), Vector3(11.6, 0, 6.6), Vector3(0, 0, 7.6), Vector3(-6, 0, 6.6), Vector3(-11.6, 0, 4.8)],
		[Vector3(-11.7, 0, -4), Vector3(-11.7, 0, -12), Vector3(-3, 0, -13)], "ghe_trong_dua")
	await _toi(KD)
	await _cho(30)
	_kiem("hai đoàn trưởng không có ở đây", not current_scene.get_node("DoanTruongKiem").visible and not current_scene.get_node("DoanTruongThuong").visible)
	await _noi_het()
	_dung(Vector3(0, 0, 6.5))
	await _cho(40)
	await _anh("ghe_trong_hai_ghe")
	await _xem_het()
	_kiem("xong việc 7", NV.nay().ma == "nam_vong")
	chay_het = true


func _ys6() -> void:
	await _tu(7, VO)
	_kiem("tự nhận", await _doi(func() -> bool: return NV.buoc() == 0, 60))
	await _cho(30)
	await _xem_het()
	await _cho(40)
	_kiem("năm vòng", NV.may.kich.coc.size() == 5)
	var phim: Key = (KEY_1 + int(NV.viec().get("chieu", 1))) as Key
	await _ra_chieu(phim, Vector3(0, 0, 17), Vector3(0, 0, 14))
	_kiem("đứng ngang hông thì không đủ: vẫn bước 1", NV.buoc() == 1)
	for x: float in [-6.0, 6.0, -7.0]:
		if NV.buoc() != 1 or NV.may.kich.xong:
			break
		await _ra_chieu(phim, Vector3(x, 0, 14), Vector3(0, 0, 14), "nam_vong_bay")
		print("   từ ", x, " xong ", NV.may.kich.xong if is_instance_valid(NV.may.kich) else true)
	_kiem("bay xuyên cả năm vòng", await _doi(func() -> bool: return NV.buoc() == 2, 300))
	await _nghe("ten_anh")
	_kiem("hết tuyến", NV.nay().is_empty())
	chay_het = true


# ---------------- Hàn Liệt ----------------

func _hl1() -> void:
	await _tu(0, TRAI)
	await _nhan_viec("nhat_nghin")
	var c := Vector3(0, 0, 6)
	await _anh("nhat_nghin_coc")
	await _ra_chieu(KEY_1, c + Vector3(0, 0, 4), c)
	_kiem("đâm ngang hàng thì không qua: %s" % [NV.dong_hud()], int(NV._t().dem) == 0 and NV.dong_hud()[1].begins_with("Nhát 998"))
	for h: Vector3 in [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(-0.72, 0, 0.72)]:
		var truoc: int = NV.may.kich.thu if is_instance_valid(NV.may.kich) else 9
		for xa: float in [4.4, 3.6, 5.2]:
			await _ra_chieu(KEY_1, c + h * xa, c, "nhat_nghin_dam")
			await _cho(110)
			if NV.cho_tra() or NV.may.kich.thu > truoc:
				print("   bộ ", truoc, " qua ở ", xa, " m")
				break
		_kiem("xuyên cả ba cọc, bộ %d" % truoc, NV.cho_tra() or NV.may.kich.thu > truoc)
	await _tra_viec("nhat_nghin")
	await _nhan_viec("tam_mua")
	await _toi(DONG)
	await _cho(20)
	await _noi_het()
	await _tra_viec("tam_mua")
	chay_het = true


func _hl2() -> void:
	await _tu(2, DONG)
	await _nhan_viec("giu_hang")
	var k: Node3D = NV.may.kich
	_dung(Vector3(0, 0, 27))
	_kiem("sói tới", await _doi(func() -> bool: return _yeu().size() == 2, 300))
	await _cho(60)
	await _anh("giu_hang")
	_dung(Vector3(0, 0, 33))
	_kiem("ra khỏi hàng thì bảng nhắc", await _doi(func() -> bool: return NV.dong_hud()[1].begins_with("Về lại"), 120))
	var thap := 100.0
	for i in 900:
		await physics_frame
		thap = minf(thap, minf(k.linh[0].suc, k.linh[1].suc))
		if i == 200:
			await _anh("giu_hang_ho")
		if NV.may.dang_do:
			break
	_kiem("người bên cạnh bị cắn, hàng vỡ (thấp nhất %d)" % thap, NV.may.dang_do)
	await _doi(func() -> bool: return not NV.may.dang_do, 300)
	_kiem("được đưa về hàng, lính đứng dậy", nv.position.distance_to(Vector3(0, 0, 27)) < 1.0 and k.linh[0].suc > 90.0 and k.dot == 0)
	for i in 60 * 90:
		if NV.cho_tra():
			break
		nv.bat_tu = 9999.0
		if i % 60 == 0 and not NV.may.dang_do:
			_dung(Vector3(0, 0, 27))
		if i % 22 == 0:
			_bam(KEY_J)
		await physics_frame
	print("   sức hai lính lúc xong: ", k.linh.map(func(l: Dictionary) -> int: return int(l.suc)) if is_instance_valid(k) else "")
	_kiem("đứng trong hàng bấm J thì giữ được cả ba đợt: %s" % [NV.dong_hud()], NV.cho_tra())
	await _tra_viec("giu_hang")
	chay_het = true


func _hl3() -> void:
	await _tu(3, DONG)
	await _nhan_viec("hai_ben")
	await _toi(KD)
	await _cho(20)
	await _noi_het()
	await _tra_viec("hai_ben")
	await _nhan_viec("ba_nhat")
	for i in 3:
		var loai: String = ["nv_cong_tu", "nv_thien_cuong", "nv_van_kiem"][i]
		_dung(Vector3(-3, 0, -4.5))
		_kiem("ra: " + loai, await _vao_tran(loai))
		nv.bat_tu = 9999.0
		var q := _doi_thu(loai)
		if i == 2:
			q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
			_kiem("có lời giữa trận", await _doi(func() -> bool: return _hoi().mo, 400))
			await _doc()
			await _cho(30)
		if i == 0:
			q.mau = 5.0
			CC.chu.visible = false
			await _ra_chieu(KEY_1, q.position + Vector3(-3.4, 0, 0), q.position)
			_kiem("kết bằng chiêu 1 thì đối thủ phục: %s" % CC.chu.text, NV.buoc() == 1 and "Một nhát" in CC.chu.text)
			await _anh("ba_nhat_phuc")
		else:
			q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
		await _cho(4)
	await _cho(160)
	await _tra_viec("ba_nhat")
	_kiem("Thiết Hoành gọi", _dau("NvThietHoanh") == "co")
	chay_het = true


func _hl4() -> void:
	await _tu(5, DAI)
	await _nhan_viec("giu_lenh")
	await _nghe("lenh")
	_kiem("bốn người trẻ, dân hoảng loạn, chưa thấy lưỡi hái", NV.may.kich.dan.size() == 4 and NV.may.hoang != null and not NV.may.hoang.co_hai)
	await _thu_cong(["Bac", "Nam"], DAI)
	await _dua([Vector3(-11.6, 0, 5), Vector3(-11.7, 0, 3), Vector3(-11.7, 0, -10), Vector3(-11.7, 0, -12.4), Vector3(0, 0, -13.2), Vector3(11.7, 0, -12.4), Vector3(11.7, 0, -10), Vector3(11.7, 0, 3)],
		[Vector3(11.4, 0, 5.4), Vector3(6, 0, 6.6), Vector3(1.5, 0, 7.4)], "giu_lenh_dan")
	await _nghe("dong_vu")
	await _cho(40)
	var k: Node3D = NV.may.kich
	_dung(Vector3(0, 0, 6.2))
	_kiem("Đồng Vũ tự đi tới đầu hàng", await _doi(func() -> bool: return is_instance_valid(k.han) and k.han.position.distance_to(nv.position) < 3.2, 900))
	await _anh("giu_lenh_hang")
	_dung(Vector3(-9, 0, 6))
	await _cho(6)
	_kiem("rời chỗ thì bảng nhắc: %s" % [NV.dong_hud()], NV.dong_hud()[1].begins_with("Về đứng"))
	await _cam_cu(Vector3(0, 0, 6.2))
	await _nghe("du_nguoi")
	_kiem("xong, lính mới chờ", NV.nay().ma == "quay_lai" and _dau("NvLinhMoiDai") == "co")
	chay_het = true


func _hl5() -> void:
	await _tu(6, DAI)
	await _nhan_viec("quay_lai")
	await _toi(DONG)
	await _cho(20)
	await _xem_het()
	nv.bat_tu = 9999.0
	await _anh("quay_lai_linh")
	await _ha_het("nv_ma_cung")
	await _toi(DAI)
	await _cho(20)
	var k: Node3D = NV.may.kich
	_dung(Vector3(-10, 0, 6))
	_kiem("không ai ngăn thì hai bên áp sát", await _doi(func() -> bool: return k.cach < 1.8, 600))
	await _cho(40)
	_dung(Vector3(0, 0, 8.2))
	await _cho(150)
	await _anh("quay_lai_ngan")
	_kiem("đứng giữa thì lùi ra", k.cach > 3.0)
	_kiem("đứng đủ lâu thì xong", await _doi(func() -> bool: return NV.buoc() == 3, 1000))
	await _nghe("ve_cho")
	_kiem("xong việc 7", NV.nay().ma == "hang_khong")
	chay_het = true


func _hl6() -> void:
	await _tu(7, TRAI)
	_kiem("đêm trại vắng, chỉ còn lính mới", get_nodes_in_group("nguoi_cho").filter(func(n: Node) -> bool: return n.visible).size() <= 1)
	await _nhan_viec("hang_khong")
	await _nghe("tam_cho")
	_kiem("tám cọc", NV.may.kich.coc.size() == 8)
	for p: Vector3 in [Vector3(0, 0, 8), Vector3(0, 0, 9), Vector3(0, 0, 7)]:
		if NV.cho_tra() or NV.may.kich.xong:
			break
		await _ra_chieu((KEY_1 + int(NV.viec().get("chieu", 1))) as Key, p, Vector3(0, 0, 5), "hang_khong_chieu2")
		print("   đứng ", p, " xong ", NV.may.kich.xong if is_instance_valid(NV.may.kich) else true)
	_kiem("trúng cả tám cọc", await _doi(func() -> bool: return NV.cho_tra(), 300))
	await _tra_viec("hang_khong")
	_kiem("hết tuyến", NV.nay().is_empty())
	chay_het = true


# ---------------- Bạch Nhạn ----------------

func _bn1() -> void:
	await _tu(0, LINH)
	_dung(Vector3(4, 0, -20))      # chỗ vào game: trạm gác trên đỉnh
	_kiem("tự nhận", await _doi(func() -> bool: return NV.buoc() >= 0, 120))
	await _nghe("con_hac_mo")
	await _cho(100)
	var k: Node3D = NV.may.kich
	_kiem("xem hạc nhảy trước: %s" % [NV.dong_hud()], not k._san_sang() and NV.dong_hud()[1].begins_with("Xem"))
	_kiem("lời hướng dẫn không bị dòng giới thiệu bản đồ đè: " + CC.chu.text, CC.chu.visible and "con hạc" in CC.chu.text.to_lower())
	await _cho(200)
	_kiem("cô còn xa thì hạc đứng đợi", k.dong_ho < 0.0)
	await _di_bo(Vector3(-9.5, 0, -25))
	await _doi(func() -> bool: return k.dong_ho > 0.35, 200)
	await _anh("con_hac_bay")
	await _doi(func() -> bool: return k.dong_ho > 0.9, 200)
	await _anh("con_hac_dap")
	for bo in 3:
		_kiem("tới lượt cô", await _doi(func() -> bool: return is_instance_valid(k) and k._san_sang() and not k.xong and k.thu == bo, 600))
		var c: Vector3 = k.coc[0].position
		for h: Vector3 in [Vector3(-4.4, 0, 0), Vector3(-3.6, 0, 0), Vector3(4.4, 0, 0)]:
			await _ra_chieu((KEY_1 + int(NV.viec().get("chieu", 1))) as Key, c + h, c, "con_hac_%d" % bo)
			if NV.buoc() != 1 or k.xong or k.thu > bo:
				print("   ụ ", bo, " qua ở ", h)
				break
		_kiem("đáp đúng ụ %d" % bo, await _doi(func() -> bool: return NV.buoc() != 1 or k.thu > bo, 300))
	await _nghe("long_hac")
	_kiem("xong, tự nhận việc 2", await _doi(func() -> bool: return NV.nay().ma == "khong_lua" and NV.buoc() == 0, 200))
	await _cho(60)
	_dung(Vector3(23.8, 0, 15.6))
	await _cho(30)
	await _anh("bep_lanh_gan")
	_dung(Vector3(2.6, 0, 31.6))
	await _cho(30)
	await _anh("manh_ao_gan")
	await _xem_het()
	await _nghe("di_bao")
	_kiem("xong việc 2", NV.nay().ma == "chay_xuong")
	chay_het = true


func _bn2() -> void:
	await _tu(2, LINH)
	_kiem("tự nhận", await _doi(func() -> bool: return NV.buoc() == 0, 60))
	await _cho(30)
	nv.bat_tu = 9999.0
	_kiem("cổng nam đóng", current_scene.get_node("Cong/Nam").chan != "")
	_dung(Vector3(0, 0, 17))
	await _cho(40)
	_kiem("còn thấy lời hướng dẫn: " + CC.chu.text, "Sói vây" in CC.chu.text)
	await _anh("chay_xuong_soi")
	await _ha_het("soi")
	await _cho(30)
	_kiem("cổng mở lại", current_scene.get_node("Cong/Nam").chan == "")
	await _toi(DONG)
	await _cho(20)
	await _noi_het()
	_kiem("tự nhận việc báo tin", await _doi(func() -> bool: return NV.nay().ma == "khong_tin" and NV.buoc() == 0, 200))
	for c in [DAI, CHOT, MO]:
		await _toi(c)
		await _cho(20)
		await _noi_het()
	await _tra_viec("khong_tin")
	chay_het = true


func _bn3() -> void:
	await _tu(4, DAI)
	await _nhan_viec("ba_tran_cau")
	var sang: Array = []
	for i in 3:
		var loai: String = ["nv_cong_tu", "nv_van_kiem", "nv_thien_cuong"][i]
		_dung(Vector3(-3, 0, -4.5))
		_kiem("ra: " + loai, await _vao_tran(loai))
		nv.bat_tu = 9999.0
		await _cho(190)
		sang.append(current_scene.get_node("MatTroi").light_energy)
		await _anh("ba_tran_%d" % i)
		var q := _doi_thu(loai)
		if i == 2:
			q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
			_kiem("có lời giữa trận", await _doi(func() -> bool: return _hoi().mo, 400))
			await _doc()
			await _cho(30)
		q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
		await _cho(4)
	_kiem("trời tối dần: %s" % [sang], sang[0] > sang[1] and sang[1] > sang[2])
	await _cho(160)
	await _tra_viec("ba_tran_cau")
	chay_het = true


func _bn4() -> void:
	await _tu(5, DAI)
	await _nhan_viec("tre_roi")
	await _nghe("tre")
	nv.bat_tu = 9999.0
	await _ha_het("nv_ma_cung")
	await _nghe("dong_vu")
	await _cam_cu()
	await _nghe("mot_ngay")
	_kiem("xong, Hàn Liệt chờ", NV.nay().ma == "chi_co_biet" and _dau("NvHanLiet") == "co")
	chay_het = true


func _bn5() -> void:
	await _tu(6, DAI)
	await _nhan_viec("chi_co_biet")
	_kiem("ba lính theo sau", NV.may.theo != null and NV.may.theo.linh.size() == 3)
	await _di_bo(Vector3(8, 0, 7))
	await _cho(40)
	await _anh("chi_co_theo")
	_kiem("họ chạy theo", NV.may.theo.linh.all(func(n: Node3D) -> bool: return n.global_position.distance_to(nv.position) < 6.0))
	await _toi(CHOT)
	await _cho(20)
	_kiem("sang bản đồ khác vẫn theo", NV.may.theo != null)
	await _xem_het()
	await _toi(DONG)
	await _cho(20)
	await _xem_het()
	nv.bat_tu = 9999.0
	await _di_bo(Vector3(-27, 0, -6))
	var d0 := int(NV._t().dem)
	await _doi(func() -> bool: return int(NV._t().dem) > d0 or NV.buoc() != 2, 900)
	await _anh("chi_co_danh")
	_kiem("lính đâm giúp, không cần cô ra tay cũng hạ được: %d" % int(NV._t().dem), int(NV._t().dem) > d0 or NV.buoc() != 2)
	await _ha_het("nv_ma_cung")
	await _nghe("xin_loi")
	_kiem("xong việc 7, lính về", NV.nay().ma == "duoi_cong")
	await _cho(20)
	_kiem("không ai theo nữa", not is_instance_valid(NV.may.theo))
	chay_het = true


func _bn6() -> void:
	await _tu(7, MO)
	await _anh("duoi_cong_dem")
	await _nhan_viec("duoi_cong")
	_kiem("năm cọc", NV.may.kich.coc.size() == 5)
	for x: float in [16.0, 15.0, 16.8]:
		if NV.cho_tra() or NV.may.kich.xong:
			break
		await _ra_chieu((KEY_1 + int(NV.viec().get("chieu", 1))) as Key, Vector3(x, 0, 1.6), Vector3(20, 0, 1.6), "duoi_cong_chieu2")
		print("   đứng ", x, " xong ", NV.may.kich.xong if is_instance_valid(NV.may.kich) else true)
	_kiem("trúng cả năm cọc", await _doi(func() -> bool: return NV.cho_tra(), 300))
	await _tra_viec("duoi_cong")
	_kiem("hết tuyến", NV.nay().is_empty())
	chay_het = true
