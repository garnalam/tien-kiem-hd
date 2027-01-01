extends "res://tools/_thu_nhiem_vu.gd"
## Thử mũi tên chỉ đường (ui/nhiem_vu/mui_chi.gd), bảng cổng (duong_di.gd) và phím Enter; cách chạy như _thu_nhiem_vu.gd. Phần: cong, di, xa, enter.

const DUONG := preload("res://ui/nhiem_vu/duong_di.gd")
const DTR := "res://canh/trung_chau/dich_tram/dich_tram.tscn"
const CD := "res://canh/trung_chau/cho_dong/cho_dong.tscn"
const MO := "res://canh/kim/lang_tho_mo/lang_tho_mo.tscn"


func _chay(phan: String) -> void:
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


## Bảng cổng khớp với các .tscn; mọi việc trong mọi tuyến đều có đường tới từ quê, trừ nơi phải có người dẫn.
func _cong() -> void:
	var that := {}
	for vung in DirAccess.get_directories_at("res://canh"):
		for d in DirAccess.get_directories_at("res://canh/" + vung):
			for tep in DirAccess.get_files_at("res://canh/%s/%s" % [vung, d]):      # Tháp Thiết Vệ có ba tầng, mỗi tầng một .tscn
				if tep.get_extension() != "tscn":
					continue
				var t := "res://canh/%s/%s/%s" % [vung, d, tep]
				for khuc in FileAccess.get_file_as_string(t).split("\n[node "):
					if not 'parent="Cong"' in khuc.get_slice("\n", 0) or ("\nkhoa = \"" in khuc and not "\nkhoa = \"\"" in khuc) or not "\ntoi = \"res" in khuc:
						continue
					that.get_or_add(tep.get_basename(), []).append(khuc.get_slice("\ntoi = \"", 1).get_slice("\"", 0).get_file().get_basename())
	_kiem("đọc được cổng thật: %d bản đồ" % that.size(), that.size() > 40)
	for d: String in that:
		var a: Array = that[d]
		var b: Array = DUONG.CONG.get(d, []).duplicate()
		a.sort()
		b.sort()
		_kiem("cổng của %s: %s / %s" % [d, a, b], a == b)
	_kiem("không thừa bản đồ", DUONG.CONG.keys().all(func(d: String) -> bool: return that.has(d)))
	_kiem("Làng Thợ Mỏ -> Võ Đường: qua chợ trước", DUONG.ke("lang_tho_mo", "vo_duong") == "cho_tuyet")
	_kiem("đang ở nơi cần tới", DUONG.ke("vo_duong", "vo_duong") == "")
	_kiem("không có đường", DUONG.ke("vo_duong", "cho_dong") == "")
	chay_het = true


func _mui() -> Control:
	return NV.may.mui


func _cong_node(ten: String) -> Node3D:
	return current_scene.get_node("Cong/" + ten)


## Mũi tên đang chỉ về p (và đang hiện).
func _chi(ten: String, p: Vector3) -> void:
	await _cho(70)
	var m := _mui()
	_kiem("mũi tên chỉ %s: %s, cần %s" % [ten, m.toi, p], m.toi != null and Vector2(m.toi.x - p.x, m.toi.z - p.z).length() < 1.5)
	var d: Vector3 = p - nv.global_position
	var xa := Vector2(d.x, d.z).length()
	_kiem("%s cách %.1f m: đúng hướng, hiện khi còn xa, tắt khi đã gần" % [ten, xa], (m.visible and absf(angle_difference(m.goc, atan2(d.x, -d.z))) < 0.2) if xa > m.GAN[m.kieu] + 0.6 else not m.visible if xa < m.GAN[m.kieu] - 0.1 else true)


## Trong bản đồ và qua cổng gần.
func _di() -> void:
	BO = "kim_kiem"
	CC.bo_hinh = BO
	await _bat_dau([], VO, -1)
	await _chi("người giao việc", current_scene.get_node("NhiemVu/NvThanhLoan").global_position)
	await _anh("mui_giao")
	_dung(current_scene.get_node("NhiemVu/NvThanhLoan").global_position + Vector3(0, 0, 1.6))
	await _cho(40)
	_kiem("đứng cạnh thì tắt", not _mui().visible)
	await _bat_dau(["ta_ao"], VO, 0)
	await _cho(20)
	_dung(current_scene.get_node("Tro1").global_position + Vector3(5, 0, 0))
	var gan := INF
	for t in ["Tro1", "Tro4", "DoiDau"]:
		gan = minf(gan, current_scene.get_node(t).global_position.distance_to(nv.position))
	await _cho(30)
	_kiem("ba người thì chỉ người gần nhất", absf(_mui().toi.distance_to(nv.position) - gan) < 0.5)
	await _bat_dau(["ta_ao", "chua_thua"], VO, 0)
	_dung(Vector3(0, 0, 18))
	await _chi("cổng ra Phố Rèn", _cong_node("Nam").global_position)
	await _anh("mui_cong")
	await _toi(DONG)
	await _chi("chỗ có sói hoặc con sói gần nhất", _mui().toi if _mui().toi != null else Vector3.ZERO)
	var soi := _doi_thu("soi")
	_kiem("có sói", soi != null)
	if soi:
		_dung(soi.global_position + Vector3(0, 0, 7))
		await _cho(20)
		_kiem("gần sói thì chỉ con sói gần nhất", _mui().kieu == "quai")
		await _anh("mui_soi")
	_hoi().noi(current_scene.get_node("LinhDongTuyet"))
	await _cho(30)
	_kiem("đang nói chuyện thì tắt", not _mui().visible)
	chay_het = true


## Khác bản đồ, khác vùng, và nhân vật chưa có tuyến.
func _xa() -> void:
	await _bat_dau(DAU_TUYEN, KT, 0)
	await _cho(30)
	_kiem("Kiếm Trủng không có đường bộ ra: chỉ người dẫn, hoặc việc ở ngay đây: %s %s" % [NV.dong_hud(), _mui().toi], _mui().toi != null)
	await _anh("mui_dan")
	BO = "kim_kiem"
	CC.bo_hinh = BO
	await _bat_dau([], MO, -1)
	await _chi("cổng xuống chợ", _cong_node("Nam").global_position)
	await _bat_dau([], CD, -1)
	await _chi("đi về phía trạm xe: cổng tây", _cong_node("Tay").global_position)
	await _bat_dau([], DTR, -1)
	await _chi("cô bán vé", current_scene.get_node("BanVe").global_position)
	await _anh("mui_xe")
	nv._nap_hinh("tho_riu")
	await _cho(60)
	_kiem("đổi sang Nghiêm Thạch thì mũi tên chỉ theo việc của anh ấy", NV.bo() == "tho_riu" and _mui().toi != null)
	chay_het = true


## Lên đài rồi thì không xuống được; đếm 3 2 1 rồi mới đánh (viec_nv.gd).
func _dai_dau() -> void:
	BO = "kim_kiem"
	CC.bo_hinh = BO
	await _bat_dau(["ta_ao", "chua_thua", "mo_duong", "nguoi_thua"], DAI, 0)
	_dung(Vector3(0, 0, 7))
	await _cho(260)
	_kiem("chưa lên đài thì chưa ra đối thủ, chưa giữ", _doi_thu("nv_cong_tu") == null and not NV.may.tren_dai)
	await _di_bo(Vector3(0, 0, -1.5))
	_kiem("tự đi lên bậc được", nv.position.y > 2.0 and NV.may.tren_dai)
	_kiem("đối thủ ra thì đếm", await _doi(func() -> bool: return NV.may.dang_dem, 300))
	await _cho(12)
	var q := _doi_thu("nv_cong_tu")
	var p0: Vector3 = q.position
	var n0: Vector3 = nv.position
	var mau: float = q.mau
	_kiem("đối thủ đứng xa mình, ngay trên đài: %.1f m" % p0.distance_to(n0), p0.distance_to(n0) > 3.0 and p0.y > 2.0)
	var so := {}
	var bam := InputEventKey.new()
	bam.physical_keycode = KEY_D
	bam.keycode = KEY_D
	bam.pressed = true
	Input.parse_input_event(bam)
	for i in 240:
		if not NV.may.dang_dem:
			break
		so[NV.may.so_dem.chu] = true
		if i == 60:
			await _anh("dem_2")
		if i % 20 == 0:
			_bam([KEY_J, KEY_L, KEY_1][i / 20 % 3])
		await physics_frame
	_kiem("đếm đủ 3 2 1: %s" % [so.keys()], so.has("3") and so.has("2") and so.has("1"))
	_kiem("lúc đếm cả hai đứng yên, không ra đòn", nv.position.distance_to(n0) < 0.2 and q.position.distance_to(p0) < 0.4 and q.mau == mau)
	await _cho(6)
	_kiem("hiện Bắt đầu!", NV.may.so_dem.chu == "Bắt đầu!")
	await _anh("dem_bat_dau")
	await _cho(40)
	_kiem("hết đếm thì đi lại được, đối thủ cũng động", nv.position.distance_to(n0) > 0.8 and q.position.distance_to(p0) > 0.3)
	bam = bam.duplicate()
	bam.pressed = false
	Input.parse_input_event(bam)
	nv.bat_tu = 9999.0
	# đi, lướt, chiêu ra cả bốn phía, đúng chỗ có bậc
	for h: Array in [[KEY_S, Vector3(0, 0, -2)], [KEY_W, Vector3(0, 0, -7)], [KEY_A, Vector3(-5, 0, -4.2)], [KEY_D, Vector3(5, 0, -4.2)]]:
		_dung(h[1])
		var e := InputEventKey.new()
		e.physical_keycode = h[0]
		e.keycode = h[0]
		e.pressed = true
		Input.parse_input_event(e)
		var thap := 9.0
		for i in 170:
			if i % 45 == 20:
				nv.hoi_luot = 0.0
				_bam(KEY_L)
			if i == 100:
				nv.noi_luc = nv.noi_luc_toi_da
				nv.hoi_kn[BO][1] = 0.0
				_bam(KEY_2)
			await physics_frame
			thap = minf(thap, nv.position.y)
		if h[0] == KEY_S:
			await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 300)
			await _cho(260)
			await _anh("mep_dai")
			_kiem("có nhắc ở mép: " + CC.chu.text, "chưa xuống đài" in CC.chu.text)
		e = e.duplicate()
		e.pressed = false
		Input.parse_input_event(e)
		await _doi(func() -> bool: return nv.trang_thai == nv.THUONG, 300)
		_kiem("không ra khỏi đài phía %s: thấp nhất %.2f" % [OS.get_keycode_string(h[0]), thap], thap > 2.2)
	for t in ["nv_cong_tu", "nv_van_kiem", "nv_thien_cuong"]:
		_kiem("trận " + t, await _vao_tran(t))
		_kiem("vẫn bị giữ trên đài", NV.may.tren_dai)
		_doi_thu(t).set_meta("x", 1)
		NV.may.da_nua = true
		_doi_thu(t).trung_don(99999.0, Vector3.ZERO, true, "chuan")
		await _cho(4)
	await _cho(20)
	_kiem("xong ba trận thì thả", NV.cho_tra() and not NV.may.tren_dai)
	await _di_bo(Vector3(0, 0, 6))
	_kiem("xuống đài được", nv.position.y < 0.5)
	chay_het = true


## Từ đầu tới cuối chỉ dùng Enter.
func _enter() -> void:
	BO = "kim_kiem"
	CC.bo_hinh = BO
	await _bat_dau([], VO, -1)
	var n: Node3D = current_scene.get_node("NhiemVu/NvThanhLoan")
	_bam(KEY_ENTER)
	await _cho(10)
	_kiem("ở xa bấm Enter không có gì", not _hoi().mo)
	_dung(n.global_position + Vector3(0.4, 0, 1.5))
	await _cho(40)
	_bam(KEY_ENTER)
	await _cho(4)
	_kiem("Enter mở lời", _hoi().mo and _hoi().npc == n)
	for i in 12:
		if NV.buoc() >= 0:
			break
		_bam(KEY_ENTER)
		await _cho(20)
	_kiem("chỉ bấm Enter mà nhận được việc", NV.buoc() == 0 and not _hoi().mo)
	chay_het = true
