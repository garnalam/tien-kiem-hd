extends "res://tools/_thu_nhiem_vu_kim.gd"
## Thử tuyến của Chu Dã; cách chạy và chụp hình như _thu_nhiem_vu.gd. Phần: cd1-cd6 (chạy song song được).

const DT := "res://canh/hoa/dau_truong/dau_truong.tscn"
const PDD := "res://canh/hoa/pho_da_do/pho_da_do.tscn"
const HS := "res://canh/hoa/hoang_sa/hoang_sa.tscn"
const AI_HOA := {"cd": "hoa_dai_dao"}


func _chay(phan: String) -> void:
	BO = AI_HOA[phan.substr(0, 2)]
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


func _hien(ten: String) -> bool:
	var n := current_scene.get_node(ten)
	return n.visible and n.is_in_group("nguoi_cho")


## Giữ phím một lúc.
func _nhan(k: Key, xuong: bool) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = k
	e.keycode = k
	e.pressed = xuong
	Input.parse_input_event(e)
	Input.flush_buffered_events()


# ---------------- Chu Dã ----------------

func _cd1() -> void:
	await _tu(0, DT)
	_kiem("tự nhận trận thứ bảy", await _doi(func() -> bool: return NV.buoc() == 0, 120))
	_kiem("đêm nhớ lại: chỉ còn người xem", _hien("XemHoaT0") and not _hien("ViemBa") and not _hien("LaoGiuCua"))
	_kiem("ba câu", (await _nghe("tran_bay")).size() == 3)
	var k: Node3D = NV.may.kich
	var c: Node3D = k.ds[0]
	_dung(c.position + Vector3(-1.7, 0, 0))
	_kiem("đứng im thì bị chém", await _doi(func() -> bool: return nv.mau < nv.mau_toi_da, 900))
	_kiem("hắn vẫn cầm đao", c.so_moc == 0)
	await _cho(60)
	# J lúc đao chưa đỏ: không tính
	_dung(c.position + Vector3(-1.7, 0, 0))
	await _doi(func() -> bool: return c.trang_thai == c.DANH and c.dong_ho > 0.02 and not c._dang_chop(), 600)
	_bam(KEY_J)
	await _cho(12)
	_kiem("bấm sớm quá thì không móc được", c.so_moc == 0)
	nv.bat_tu = 9999.0
	for lan in 12:
		if c.luot > 2 or c.so_moc >= 3:
			break
		await _doi(func() -> bool: return nv.trang_thai == nv.THUONG and c.trang_thai != c.DANH and c.dao == null and c.nghi_luot <= 0.0, 400)
		_dung(c.position + Vector3(-1.7, 0, 0))
		if not await _doi(func() -> bool: return c._dang_chop(), 600):
			continue
		if lan == 0:
			await _anh("tran_bay_do")
		await _cho(4)
		_bam(KEY_J)
		var truoc: int = c.so_moc
		await _doi(func() -> bool: return c.so_moc > truoc, 40)
		await _cho(8)
		if lan == 0:
			await _anh("tran_bay_moc")
			_kiem("đao văng ra, tay không", c.dao != null and c.hinh.texture != c.anh_thuong)
	_kiem("móc đủ ba lần, có lưu: %s" % [NV._t().dem], c.so_moc == 3 and int(NV._t().dem) == 3)
	_kiem("thêm hai người vào", await _doi(func() -> bool: return k.ds.size() == 3, 400))
	_kiem("hắn nhặt lại đao", c.dao == null and c.hinh.texture == c.anh_thuong)
	_dung(Vector3(0, 0, 3))
	_kiem("cả ba áp sát", await _doi(func() -> bool: return k.ds.all(func(x: Node3D) -> bool: return x.position.distance_to(nv.position) < 3.2), 600))
	await _cho(20)
	_bam(KEY_J)
	await _cho(60)
	_kiem("đánh J thì chưa xong", NV.buoc() == 1 and not k.het)
	for lan in 4:
		if k.het:
			break
		await _ra_chieu(KEY_1 + k.quet, nv.position, nv.position + Vector3(1, 0, 0), "tran_bay_xich" if lan == 0 else "")
		print("   trúng ", k.trung.size() if is_instance_valid(k) else -1)
		print("   cách ", k.ds.map(func(x: Node3D) -> float: return snappedf(x.position.distance_to(nv.position), 0.1)) if is_instance_valid(k) else [])
	await _cho(70)
	await _anh("tran_bay_quy")
	_kiem("Xích Lửa trúng cả ba", await _doi(func() -> bool: return NV.buoc() == 2, 300))
	await _noi_het()
	_kiem("xong việc 1", NV.nay().ma == "hang_vach")
	_kiem("trời sáng lại, mọi người về chỗ", await _doi(func() -> bool: return _hien("ViemBa") and _hien("LaoGiuCua") and NV.may.get_node_or_null("NvXichChung") == null, 60))
	await _nhan_viec("hang_vach")
	await _xem_het()
	await _noi_het()
	await _tra_viec("hang_vach")
	chay_het = true


func _cd2() -> void:
	await _tu(2, DT)
	await _nhan_viec("tien_cong")
	await _toi(HS)
	await _cho(40)
	nv.bat_tu = 9999.0
	_kiem("năm tên cướp", get_nodes_in_group("quai").filter(func(q: Node) -> bool: return q.has_meta("mot_lan")).size() == 5)
	var goc: float = nv.sat_thuong
	nv.mau = nv.mau_toi_da * 0.5
	await _doi(func() -> bool: return nv.sat_thuong > goc * 1.4, 60)
	_kiem("còn nửa máu thì đánh nặng gấp rưỡi: %.2f" % (nv.sat_thuong / goc), absf(nv.sat_thuong / goc - 1.5) < 0.04)
	await _anh("tien_cong_nang")
	nv.mau = nv.mau_toi_da
	_kiem("đầy máu thì như thường", await _doi(func() -> bool: return absf(nv.sat_thuong / goc - 1.0) < 0.01, 60))
	nv.mau = nv.mau_toi_da * 0.3
	await _ha_het("cuop")
	_kiem("xong bước thì thôi", await _doi(func() -> bool: return is_equal_approx(nv.he_sat, 1.0), 60))
	await _nghe("tien_cong")
	await _tra_viec("tien_cong")
	await _nhan_viec("nguoi_chuoc")
	await _toi(PDD)
	await _cho(20)
	await _noi_het()
	await _toi(DT)
	await _cho(20)
	await _noi_het()
	await _tra_viec("nguoi_chuoc")
	_kiem("tới việc 5", NV.nay().ma == "biet_dung")
	chay_het = true


func _cd3() -> void:
	await _tu(4, DT)
	await _nhan_viec("biet_dung")
	_dung(Vector3(0, 0, 21))
	await _cho(200)
	_kiem("chưa lên đài thì chưa ra đối thủ", _doi_thu("nv_dau_si") == null and not NV.may.tren_dai)
	for i in 3:
		var loai: String = ["nv_dau_si", "nv_de_tu_dao", "nv_dau_si_gia"][i]
		_dung(Vector3(-3, 0, 3))
		_kiem("ra: " + loai, await _vao_tran(loai))
		var q := _doi_thu(loai)
		_kiem("đứng trên đài", q.position.y > 1.0 and NV.may.tren_dai)
		if i == 0:
			nv.bat_tu = 9999.0
			for p: Vector3 in [Vector3(14, 0, 3), Vector3(-14, 0, 3), Vector3(0, 0, 18), Vector3(0, 0, -12), Vector3(9.5, 0, 12.5), Vector3(-9.5, 0, -6.5)]:
				_dung(p)
				await _cho(4)
				_kiem("không ra khỏi mép tám cạnh %s -> %s" % [p, nv.position], nv.position.y > 1.15)
			_dung(Vector3(-3, 0, 3))
		_kiem("%s vào đòn" % loai, await _doi(func() -> bool: return q.trang_thai == q.DANH, 900))
		await _cho(int(float(q.so.lay) * 60.0) - 5)
		await _anh("biet_dung_%s_da" % loai)
		await _cho(10)
		await _anh("biet_dung_%s_danh" % loai)
		if i == 0:
			nv.bat_tu = 0.0
			nv.mau = 1.0
			_kiem("thua thì đánh lại", await _doi(func() -> bool: return NV.may.dang_do, 900))
			await _doi(func() -> bool: return not NV.may.dang_do, 300)
			await _vao_tran(loai)
			q = _doi_thu(loai)
		nv.bat_tu = 9999.0
		if i == 2:
			q.trung_don(q.so.mau * 0.6, Vector3.ZERO, true, "chuan")
			_kiem("có lời giữa trận", await _doi(func() -> bool: return _hoi().mo, 400))
			await _doc()
			await _cho(30)
		q.trung_don(99999.0, Vector3.RIGHT, true, "chuan")
		await _cho(6)
	_kiem("sang bước thả phím", NV.buoc() == 3 and NV.may.kich != null and not NV.may.tren_dai)
	var k: Node3D = NV.may.kich
	_kiem("ông ấy vẫn quỳ đó", is_instance_valid(k.han) and k.han.hinh.frame == 21 or await _doi(func() -> bool: return k.han.hinh.frame == 21, 60))
	await _cho(100)
	_bam(KEY_J)
	await _cho(10)
	_kiem("chém nữa thì đếm lại: %s" % [NV.dong_hud()], k.gio < 0.3)
	await _cho(210)                         # nhát đại đao dài gần hai giây
	await _anh("biet_dung_tha")
	await _doi(func() -> bool: return k.xong, 400)
	await _anh("biet_dung_noi")
	_kiem("đang đếm: %.2f" % k.gio, k.gio > 1.0)
	_kiem("bỏ tay đủ lâu thì xong", await _doi(func() -> bool: return NV.cho_tra(), 600))
	await _cho(10)
	_kiem("dọn sạch", get_nodes_in_group("quai").is_empty())
	await _tra_viec("biet_dung")
	chay_het = true


func _cd4() -> void:
	await _tu(5, DT)
	_kiem("Viêm Bá đã lên đài", not _hien("ViemBa") and NV.may.get_node_or_null("NvViemTran") != null and NV.may.get_node_or_null("NvChin") != null)
	await _anh("mot_tram_san")
	await _nhan_viec("mot_tram")
	_kiem("bốn câu", (await _nghe("mot_tram")).size() == 4)
	var k: Node3D = NV.may.kich
	_kiem("cảnh trận một trăm", k != null and k.viem != null and nv.has_meta("dang_noi"))
	if chup == "":
		_nhan(KEY_ENTER, true)
	else:
		for i in 44:
			if not is_instance_valid(k) or NV.buoc() != 1:
				break
			await _anh("mot_tram_canh%02d" % i)
			await _cho(7 if i < 12 else 40)
	_kiem("xem hết trận", await _doi(func() -> bool: return NV.buoc() == 2, 2400))
	_nhan(KEY_ENTER, false)
	await _cho(6)
	_kiem("đi lại được", not nv.has_meta("dang_noi"))
	await _thu_cong(["Nam"], DT)
	k = NV.may.kich
	for lan in 3:
		nv.bat_tu = 0.0
		_dung(k.han.position + Vector3(-1.5, 0, 0))
		if lan == 1:
			k.gio = 19.0                      # né giỏi mấy rồi cũng gục
			nv.bat_tu = 9999.0
		else:
			nv.mau = 1.0
		_kiem("gục lần %d" % (lan + 1), await _doi(func() -> bool: return k.nam, 900))
		_kiem("nằm xuống, không chết", nv.trang_thai == nv.KEO and nv.mau >= 1.0)
		if lan == 2:
			break
		await _cho(50)
		for i in 40:
			if not k.nam:
				break
			_nhan(KEY_J, true)
			await _cho(3)
			_nhan(KEY_J, false)
			await _cho(3)
			if i == 5 and lan == 0:
				await _anh("mot_tram_nam")
		_kiem("bấm J thì đứng dậy, hắn đánh tiếp", not k.nam and nv.trang_thai == nv.THUONG)
		await _cho(4)
		_kiem("hắn cử động lại", k.han.process_mode != Node.PROCESS_MODE_DISABLED)
	_kiem("lần ba thì thôi", await _doi(func() -> bool: return NV.buoc() == 3, 600))
	var l := await _nghe("mot_tram_cuoi")
	_kiem("câu cuối: %s" % l[-1], l[-1].contains("quên tao luôn"))
	_kiem("tự xong", NV.nay().ma == "hai_phai")
	await _cho(20)
	_kiem("Viêm Bá không còn", not _hien("ViemBa") and NV.may.get_node_or_null("NvViemTran") == null)
	_kiem("cổng mở lại", current_scene.get_node("Cong/Nam").chan == "")
	chay_het = true


func _cd5() -> void:
	await _tu(6, DT)
	_kiem("vắng Viêm Bá", not _hien("ViemBa"))
	await _nhan_viec("hai_phai")
	var k: Node3D = NV.may.kich
	_dung(Vector3(-20, 0, 12))
	_kiem("không ai ngăn thì hai bên áp sát", await _doi(func() -> bool: return k.cach < 1.8, 600))
	_dung(Vector3(0, 0, 2.6))
	await _cho(150)
	await _anh("hai_phai_ngan")
	_kiem("đứng giữa đủ lâu thì xong", await _doi(func() -> bool: return NV.buoc() == 1, 1200))
	nv.bat_tu = 9999.0
	await _cho(20)
	_kiem("sáu lính", get_nodes_in_group("quai").size() == 6)
	await _anh("hai_phai_linh")
	await _ha_het("nv_ma_cung")
	await _noi_het()
	await _tra_viec("hai_phai")
	_kiem("tới việc 8", NV.nay().ma == "quen_tao")
	chay_het = true


func _cd6() -> void:
	await _tu(7, DT)
	_kiem("tự nhận", await _doi(func() -> bool: return NV.buoc() == 0, 60))
	await _cho(30)
	_kiem("sân trống", get_nodes_in_group("nguoi_cho").filter(func(n: Node) -> bool: return n.visible and not n.has_meta("nv_vat")).is_empty())
	await _xem_het()
	await _cho(40)
	_kiem("sáu cọc trên đài", NV.may.kich.coc.size() == 6 and NV.may.kich.coc[0].position.y > 1.0)
	await _anh("quen_tao_coc")
	for p: Vector3 in [Vector3(-3.4, 0, 2), Vector3(3.4, 0, 2), Vector3(-3.0, 0, 2), Vector3(-2.6, 0, 2)]:
		if NV.buoc() != 1 or NV.may.kich.xong:
			break
		await _ra_chieu(KEY_2, p, Vector3(0, 0, 2), "quen_tao_chieu2")
		print("   đứng ", p, " xong ", NV.may.kich.xong if is_instance_valid(NV.may.kich) else true)
	_kiem("trúng cả sáu cọc", await _doi(func() -> bool: return NV.buoc() == 2, 300))
	await _cho(20)
	await _xem_het()
	_kiem("hết tuyến", NV.nay().is_empty())
	await _cho(30)
	_kiem("sau đó Viêm Bá vẫn vắng, người khác về đủ", not _hien("ViemBa") and _hien("DaHongLien"))
	chay_het = true
