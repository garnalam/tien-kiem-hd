extends SceneTree
# Bộ chiêu mới: mỗi chiêu ở ba hướng, quái gần và xa: có trúng con đang nhắm không, hiệu ứng (cháy, độc, choáng, khiên, hồi máu...) có vào không.
#   godot --headless --fixed-fps 60 --path . -s res://tools/_thu_chieu_moi.gd -- kim_kiem_nam [chiêu, vd 0,3]
#   Có cửa sổ + CHUP=<thư mục>: mỗi chiêu một tấm 9 hình (hướng ngang, quái cách 3,5 m).
#   MAC=5: đeo vũ khí bậc 5 mà tung chiêu; in mỗi tấm hình có bao nhiêu khung hiện cây mới / cây gốc.
#   CHI=chung | rieng: chỉ chạy phần chung (từng chiêu) hoặc phần riêng của phái, để chia ra chạy song song.
const KN := preload("res://chien_dau/ky_nang.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const H := {"trai": Vector3(-1, 0, 0), "phai": Vector3(1, 0, 0), "xuong": Vector3(0, 0, 1), "len": Vector3(0, 0, -1)}
const PHAI_CO := {
	"kiem": [[], [], ["buff"], [], []],
	"cung": [["doc"], ["choang", "doc"], ["buff"], ["troi", "loang", "doc"], ["troi", "doc", "cao"]],
	"truong": [["hoi"], ["hoi", "cham"], ["buff"], ["hoi", "choang"], ["hoi"]],
	"dao": [["chay"], ["chay"], ["buff"], ["chay"], ["chay"]],
	"riu": [["choang", "khien"], ["khieu", "khien"], ["buff", "khien"], ["choang"], ["choang", "khien"]],
	"giao": [[], [], ["buff"], [], []],
	"gay": [["troi"], ["choang"], ["buff"], ["cham"], ["cao"]],
	"quat": [["hoi"], ["hoi"], ["buff", "hoi"], ["hoi"], ["hoi"]],
	"tieu": [["chay"], ["chay"], ["buff"], ["chay"], ["chay"]],
	"dan": [["choang"], ["choang"], ["buff", "khien", "khieu"], ["choang"], ["choang", "khien"]],
}
const KT := preload("res://chien_dau/kiem_tran.gd")
const DG := preload("res://chien_dau/da_giao.gd")
const TT_ := preload("res://chien_dau/than_toc.gd")
const LT := preload("res://chien_dau/loi_thuong.gd")
const DT := preload("res://chien_dau/dan_ten.gd")
const VD := preload("res://chien_dau/ve_cung_doc.gd")
const TL := preload("res://chien_dau/ten_luon.gd")
const TT := preload("res://chien_dau/ten_thang.gd")
var nv: Node3D
var CHUP := OS.get_environment("CHUP")
var MAC := int(OS.get_environment("MAC"))
var CHI := OS.get_environment("CHI")
var hien := {}
var dat := 0
var loi := 0
var bo := ""
var xong_rieng := false       # lỗi mã giữa chừng thì bài riêng dừng lặng lẽ: phải tới được cuối


func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	_chay()


func _bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)


func _soat(dung: bool, ten: String) -> void:
	if dung:
		dat += 1
	else:
		loi += 1
		print("LOI ", bo, " ", ten)


func _quai(p: Vector3, mau := 9999999.0) -> Node3D:
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = "ma"
	q.set("tran", nv.tran)
	q.set("nguoi", nv)
	q.set_meta("mot_lan", true)
	q.position = p
	nv.tran.add_child(q)
	q.mau = mau
	return q


func _sach() -> void:
	if nv.has_meta("da_giao") and is_instance_valid(nv.get_meta("da_giao")):
		nv.get_meta("da_giao").free()
	if nv.has_meta("kiem_tran") and is_instance_valid(nv.get_meta("kiem_tran")):
		nv.get_meta("kiem_tran").free()
	for x in nv.tran.get_children():
		if x.is_in_group("quai") or x.get_script() in [TT_, LT, DT, TL, TT] or (x.get_script() and "/chieu_" in x.get_script().resource_path) or (x.get_script() and "dan_moi" in x.get_script().resource_path):
			x.free()
	if nv.hoi_tho:
		_sach_bot()
	if nv.mat_xoay:
		nv.mat_xoay.tan_het()
		nv.mat_xoay.kho = nv.mat_xoay.KHO
	if nv.bien_lua:
		nv.bien_lua.tan_het()
		nv.bien_lua.o.clear()
	if nv.hoi_tieu:
		nv.hoi_tieu.tan_het()
	if nv.dung_da:
		nv.dung_da.tan_het()
	if nv.day_dan:
		nv.day_dan.tan_het()
	nv.dich = null
	nv.khoa = null
	nv._doi(nv.THUONG)
	nv.van = Vector3.ZERO
	nv.day = Vector3.ZERO
	nv.khien = 0.0
	nv.dung = 0.0
	nv.noi_luc = nv.noi_luc_toi_da
	nv.hoi_kn[bo] = [0.0, 0.0, 0.0, 0.0, 0.0]


func _chay() -> void:
	while current_scene == null:
		await process_frame
	for i in 5:
		await physics_frame
	nv = current_scene.get_node("NhanVat")
	bo = OS.get_cmdline_user_args()[0]
	nv._nap_hinh(bo)
	if MAC > 0:
		load("res://trang_bi/trang_bi.gd").mac(bo, "vu_khi%d" % MAC)
		nv.doi_do()
		physics_frame.connect(_xem_tay)
	nv.gioi_han_min = Vector2(-300, -300)
	nv.gioi_han_max = Vector2(300, 300)
	nv.gioi_han_dai = PackedVector2Array()
	nv.collision_mask = 0
	for b: Node in current_scene.find_children("*", "CollisionObject3D", true, false):
		if b != nv:
			b.collision_layer = 0
	for q in get_nodes_in_group("quai"):
		q.free()
	var phai := ""
	for p: String in KN.PHAI:
		if bo in KN.PHAI[p]:
			phai = p
	var p0: Vector3 = nv.position
	var a := OS.get_cmdline_user_args()
	for k: String in (PackedStringArray() if CHI == "rieng" else (a[1] if a.size() > 1 else "0,1,2,3,4").split(",")):
		if CHUP != "":
			await _mot(int(k), "phai", 3.5, p0, PHAI_CO[phai][int(k)])
			continue
		for h: String in H:
			for xa: float in [0.4, 2.5, 7.5]:
				await _mot(int(k), h, xa, p0, PHAI_CO[phai][int(k)])
	if CHUP == "" and CHI != "chung":
		await _rieng(phai, p0)
		_soat(xong_rieng, "bai rieng dung giua chung")
	if MAC > 0:
		print("HIEN ", bo, " ", hien)
	print("%s: dat %d, loi %d" % [bo, dat, loi])
	quit(1 if loi else 0)


func _xem_tay() -> void:
	if not is_instance_valid(nv) or not nv.hinh_danh.visible:
		return
	var h: Array = hien.get_or_add(nv.ten_dang, [0, 0])
	var o: Variant = nv.vl_danh.get_shader_parameter("tay_o")
	var co: bool = o is Vector2 and o != Vector2.ZERO
	h[0 if co else 1] += 1
	if co and not o.is_equal_approx(nv.hinh_danh.texture.get_size() / Vector2(nv.hinh_danh.hframes, nv.hinh_danh.vframes)):
		_soat(false, "co o %s %s" % [nv.ten_dang, o])


func _mot(k: int, h: String, xa: float, p0: Vector3, co: Array) -> void:
	seed(7)
	_sach()
	nv.position = p0
	nv._quay(Vector2(H[h].x, H[h].z))
	nv.mau = nv.mau_toi_da * 0.4
	var q := _quai(p0 + H[h] * xa)
	var q2 := _quai(p0 + H[h] * (xa + 1.0) + Vector3(0.8, 0, 0.8)) if CHUP != "" else null
	for i in 3:
		await physics_frame
		q.position = p0 + H[h] * xa
	nv.khoa = q
	if k == 2 and "chay" in co and bo.begins_with("hoa_dai_dao"):
		q.bi_chay(3, 10.0)
	if CHUP != "":
		await create_timer(0.3).timeout
	var ten := "chieu %d %s xa %.1f" % [k + 1, h, xa]
	var mau0: float = q.mau
	var mau_nv: float = nv.mau
	nv.mau_toi_da = nv.mau_toi_da
	if CHUP != "" and k == 4 and bo.begins_with("kim_kiem"):      # đủ kiếm mới thấy thanh lớn
		KT.cua(nv).giu(9.0)
		for i in 6:
			KT.cua(nv).them(nv.position + Vector3(0, 1, 0))
		await create_timer(0.5).timeout
	nv.cho_bam = "kn%d" % k
	nv.gio_bam = 0.3
	var thay := {}
	var ra := false
	var lau := 0
	var anh := []
	for i in 260:
		nv.bat_tu = 1.0
		q.nghi = 5.0
		if CHUP != "" and k == 0 and i == 62 and bo.begins_with("kim_kiem"):
			nv.cho_bam = "kn0"
			nv.gio_bam = 0.3
		if co.has("buff") and i > 60 and i % 9 == 0 and xa < 3.0:
			nv.cho_bam = "chem"
			nv.gio_bam = 0.3
		await physics_frame
		if nv.trang_thai == nv.KY_NANG:
			ra = true
			lau += 1
			if nv.hinh_danh.texture.resource_path.get_file() != bo_combo(k) or nv.hinh_danh.frame >= nv.hinh_danh.hframes * nv.hinh_danh.vframes:
				thay["sai_hinh"] = true
		if q.troi > 0.0: thay["troi"] = true
		if q.loang > 0.0: thay["loang"] = true
		if q.cham > 0.0: thay["cham"] = true
		if q.doc_giay > 0.0: thay["doc"] = true
		if q.chay_tang > 0: thay["chay"] = maxi(thay.get("chay", 0), q.chay_tang)
		if q.khieu > 0.0: thay["khieu"] = true
		if q.pu_giay > 0.0 and q.pu_dau == 2: thay["choang"] = true
		if q.cao > 0.5 and q.mang <= 0.0: thay["cao"] = true
		if nv.khien > 0.0: thay["khien"] = true
		if nv.mau > mau_nv + 1.0: thay["hoi"] = true
		if is_instance_valid(nv.buff_j) or TT_.cua(nv): thay["buff"] = true
		if CHUP != "" and i % 15 == 7 and anh.size() < 9 and i >= 7:
			await process_frame
			await process_frame
			var im := root.get_texture().get_image()
			im.convert(Image.FORMAT_RGB8)
			var c0 := im.get_size()
			im = im.get_region(Rect2i(c0 / 6, c0 * 2 / 3))
			im.resize(560, 315, Image.INTERPOLATE_BILINEAR)
			anh.append(im)
	_soat(ra, ten + ": khong ra chieu")
	_soat(not thay.has("sai_hinh"), ten + ": sai hinh nguoi")
	_soat(lau < (200 if bo.begins_with("tho_riu") and k == 4 else 120), ten + ": dung chieu qua lau %d" % lau)      # Khai Thiên Phủ giơ rìu rồi ghì xuống; bấm đi thì cắt được sớm, xem bài riêng
	_soat(nv.trang_thai != nv.KY_NANG, ten + ": ket trong chieu")
	if (k < 4 or bo.begins_with("kim_")) and not "buff" in co or xa < 3.0 and co != ["buff", "hoi"] and not co == ["hoi"] and not co == ["khien"]:
		if not (k == 1 and "khieu" in co and xa > 6.5):          # Gầm Đất chỉ với tới 6 m
			_soat(q.mau < mau0, ten + ": quai khong mat mau")
	for c: String in co:
		if c == "khieu" and xa > 6.5 and bo.begins_with("tho_riu") or c == "doc" and xa > 3.0 and nv.ban_xa == false:
			continue
		if k == 4 and c in ["doc", "cham", "chay"] and xa > 3.0:
			continue
		if k == 4 and c == "hoi" or c != "":
			_soat(thay.has(c), ten + ": thieu " + c)
	if xa == 2.5 and h == "phai":
		print("%s %s  mat %.1f suc danh  %s  khoa %.2f giay" % [bo, ten, (mau0 - q.mau) / TV.chi_so()[nv.loai_dam(k)], thay, lau / 60.0])
	if CHUP != "" and not anh.is_empty():
		var to := Image.create(1680, 945, false, Image.FORMAT_RGB8)
		for i in anh.size():
			to.blit_rect(anh[i], Rect2i(0, 0, 560, 315), Vector2i(i % 3 * 560, i / 3 * 315))
		to.save_png("%s/%s_%d.png" % [CHUP, bo, k + 1])


func bo_combo(k: int) -> String:
	var tt: Dictionary = nv.tu_the()
	if not tt.is_empty():      # chiêu có thể đổi tấm hình giữa chừng (Gậy 5)
		if bo.begins_with("kim_giao") and nv.ten_dang == bo + "_mot_tay" and k == 3:      # Truy Phong cầm thương một tay
			return nv.ten_dang + ".png"
		return "%s_kn%d.png" % [bo, (nv.tam_kn if (tt.chieu[k].truoc + tt.chieu[k].sau).any(func(d: Array) -> bool: return d.size() > 2) else tt.chieu[k].tam) + 1]
	return nv.ten_combo + ".png"


func _ra(k: int) -> void:
	nv.hoi_kn[bo] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv.noi_luc = nv.noi_luc_toi_da
	nv.cho_bam = "kn%d" % k
	nv.gio_bam = 0.3


func _doi_(n: int) -> void:
	for i in n:
		await physics_frame


## Các luật riêng từng phái: lan, để lại giọt, khiên vỡ, đổi nhân vật thì buff tắt...
func _rieng(phai: String, p0: Vector3) -> void:
	_sach()
	nv.position = p0
	nv.bat_tu = 0.0
	nv.mau = nv.mau_toi_da
	match phai:
		"kiem", "dao", "cung", "gay", "quat", "tieu", "riu", "dan":
			_ra(2 if phai in ["kiem", "cung", "gay", "quat", "dao", "tieu", "riu", "dan"] else 4)
			await _doi_(40)
			_soat(is_instance_valid(nv.buff_j), "buff phai bat")
			var he: float = nv.he_sat
			nv._nap_hinh("tho_riu" if phai != "riu" else "kim_kiem")
			await _doi_(4)
			_soat(not is_instance_valid(nv.buff_j) and is_equal_approx(nv.he_sat, 1.0) and is_equal_approx(nv.he_danh, 1.0) and is_equal_approx(nv.he_toc, 1.0) and nv.bao_them == 0, "doi nhan vat ma buff con (he %.2f)" % he)
			nv._nap_hinh(bo)
	if phai == "kiem":
		_sach()
		nv._nap_hinh(bo)
		nv.bat_tu = 9999.0          # bài này dài, đứng cho quái đánh thì gục mất
		var a := _quai(p0 + Vector3(3, 0, 0))
		nv.position = p0
		nv._quay(Vector2.RIGHT)
		await _doi_(4)
		nv.khoa = a
		_soat(KT.cua(nv).so() == 0, "chua danh da co kiem bay")
		_ra(0)
		await _doi_(45)
		var xa_ := nv.position.distance_to(p0)
		var m: float = a.mau
		var nl: float = nv.noi_luc
		_soat(xa_ > 3.0, "Xuyen Liem khong xuyen qua (%.1f m)" % xa_)
		nv.cho_bam = "kn0"
		nv.gio_bam = 0.3
		await _doi_(50)
		_soat(nv.position.distance_to(p0) < 0.8, "bam lan hai khong ve cho kiem (con %.1f m)" % nv.position.distance_to(p0))
		_soat(a.mau < m and nv.noi_luc >= nl, "lan hai khong chem hoac ton chan khi")
		_soat(KT.cua(nv).so() == 1, "thu kiem ve khong co kiem sau lung")
		m = a.mau
		nv.cho_bam = "kn0"
		nv.gio_bam = 0.3
		await _doi_(40)
		_soat(is_equal_approx(a.mau, m), "bam lan ba van ra chieu du chua hoi")
		_ra(1)
		await _doi_(95)
		_soat(KT.cua(nv).so() == 3, "Loan Vu khong nuoi them hai kiem (%d)" % KT.cua(nv).so())
		_soat(nv.position.distance_to(a.position) < 3.0 and not nv.chieu_nay.an, "Loan Vu khong hien ra sau lung dich")
		_ra(3)
		await _doi_(35)
		_soat(nv.trang_thai != nv.KY_NANG or nv.chieu_nay.roi, "Phong Luan giu chan nguoi")
		var c := _quai(nv.position + Vector3(12, 0, 0))
		nv.position += Vector3(11, 0, 0)
		m = c.mau
		await _doi_(40)
		_soat(c.mau < m, "vong kiem khong di theo nguoi")
		_ra(4)
		await _doi_(20)
		_soat(KT.cua(nv).so() == 0, "Phan Son khong lay het kiem")
		await _doi_(120)
		var mat := []
		for n: int in [0, 6]:
			KT.cua(nv).lay_het(nv.position, 0.1)
			KT.cua(nv).giu(9.0)
			for i in n:
				KT.cua(nv).them(nv.position)
			c.position = nv.position + Vector3(3, 0, 0)
			nv.khoa = c
			nv.bao_kich = 0
			await _doi_(3)
			m = c.mau
			_ra(4)
			await _doi_(150)
			mat.append(m - c.mau)
		_soat(mat[1] > mat[0] * 2.2, "nhieu kiem ma Phan Son khong manh hon %s" % [mat])
		KT.cua(nv).lay_het(nv.position, 0.1)
		c.position = nv.position + Vector3(6, 0, 0)
		nv.khoa = null
		nv.dich = null
		m = c.mau
		_ra(2)
		await _doi_(60)
		_soat(KT.cua(nv).so() == 4, "Kiem Anh goi %d kiem" % KT.cua(nv).so())
		await _doi_(90)
		_soat(c.mau < m, "kiem khong tu bay di danh")
		_soat(KT.cua(nv).dem.visible and KT.cua(nv).con > 8.0 and KT.cua(nv).con < 11.0, "khong dem gio (con %.1f)" % KT.cua(nv).con)
		var truoc: float = KT.cua(nv).suc()
		c.position = nv.position + Vector3(1.6, 0, 0)
		for i in 160:
			if i % 12 == 0:
				nv.cho_bam = "chem"
				nv.gio_bam = 0.3
			await physics_frame
		_soat(KT.cua(nv).so() == 6 and KT.cua(nv).suc() > truoc, "danh J khong goi du sau kiem (%d)" % KT.cua(nv).so())
		var hien: Node3D = _quai(nv.position + Vector3(0, 0, 3))
		hien.so = hien.so.duplicate()
		hien.so["hien"] = true
		m = hien.mau
		await _doi_(60)
		_soat(is_equal_approx(hien.mau, m), "kiem tu danh thu hien")
		hien.free()
		await _doi_(500)
		_soat(KT.cua(nv).so() == 0 and not is_instance_valid(nv.buff_j), "het gio ma kiem con (%d)" % KT.cua(nv).so())
		_ra(2)
		await _doi_(70)
		_ra(4)
		await _doi_(90)
		_soat(KT.cua(nv).so() == 0 and not is_instance_valid(nv.buff_j) and not KT.cua(nv).dem.visible, "chieu 5 xong van con kiem")
		KT.cua(nv).giu(5.0)
		KT.cua(nv).them(nv.position)
		var dan: Node3D = KT.cua(nv)
		nv._nap_hinh("tho_riu")
		await _doi_(5)
		_soat(not is_instance_valid(dan) or dan.tan_roi, "doi nhan vat ma kiem con bay theo")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	else:
		xong_rieng = true
	if phai == "cung":
		xong_rieng = false
		_sach()
		nv.bat_tu = 9999.0
		nv.bao_kich = 0
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		nv.position = p0
		nv._quay(Vector2.RIGHT)
		var a := _quai(p0 + Vector3(5, 0, 0))
		var b := _quai(p0 + Vector3(6.5, 0, 0.8))
		var x := _quai(p0 + Vector3(-7, 0, 5))
		for q: Node3D in [a, b, x]:
			q.nghi = 90.0
		await _doi_(3)
		nv.khoa = a
		# bắn liên thanh: năm lần trúng con đang nhắm, mũi chót xuyên trúng cả con đứng sau, con ngoài đường tên không sao; trúng thì ngấm độc
		var luc := [a.mau, b.mau, x.mau]
		var may := [0, 0]
		var luon := 0
		_ra(0)
		for i in 80:
			a.position = p0 + Vector3(5, 0, 0)
			b.position = p0 + Vector3(6.5, 0, 0.8)
			x.position = p0 + Vector3(-7, 0, 5)
			var cu := [a.mau, b.mau]
			await physics_frame
			for j in 2:
				may[j] += int(cu[j] - [a, b][j].mau > don_vi * 0.2)      # độc ngấm mỗi lần chỉ 0,05
			luon += nv.tran.get_children().filter(func(n_: Node) -> bool: return n_.get_script() == TL).size()
		_soat(may == [5, 1] and is_equal_approx(x.mau, luc[2]), "Ban Lien Thanh trung %s lan, muon [5, 1]" % [may])
		_soat(a.doc_giay > 0.0 and b.doc_giay > 0.0 and x.doc_giay <= 0.0, "Ban Lien Thanh khong lam ngam doc dung con")
		_soat(luon == 0, "ten con luon vong")
		var phu: ShaderMaterial = a.vl.next_pass
		await _doi_(230)
		_soat(phu != null and a.doc_giay <= 0.0 and a.vl.next_pass == null, "het doc ma nhua con phu tren nguoi")
		# hết độc thì J chỉ trúng con trước mặt, không còn tên tự tìm con khác
		var mb: float = b.mau
		b.position = p0 + Vector3(-6, 0, -4)
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		await _doi_(70)
		_soat(is_equal_approx(b.mau, mb), "khong co buff ma J trung con sau lung")
		# bắn xuyên: cả hàng trúng hai lần và bị choáng, con đứng lệch thì không
		nv.position = p0
		nv.khoa = a
		var ngoai := _quai(p0 + Vector3(7, 0, 3))
		var cho := [Vector3(4, 0, 0), Vector3(8, 0, 0.6), Vector3(12, 0, -0.6), Vector3(7, 0, 3)]
		var hang := [a, b, x, ngoai]
		for j in 4:
			hang[j].position = p0 + cho[j]
		await _doi_(3)
		var lan := [0, 0, 0, 0]
		var choang := [false, false, false, false]
		var no_luc := [0, 0, 0]
		_ra(1)
		for i in 130:
			for j in 4:
				hang[j].position = p0 + cho[j]
			var truoc := hang.map(func(q: Node3D) -> float: return q.mau)
			await physics_frame
			for j in 4:
				if truoc[j] - hang[j].mau > don_vi * 0.2:
					lan[j] += 1
					if j < 3:
						no_luc[j] = i
				choang[j] = choang[j] or hang[j].pu_giay > 0.0 and hang[j].pu_dau == 2
		_soat(lan == [2, 2, 2, 0], "Ban Xuyen trung %s lan, muon [2, 2, 2, 0]" % [lan])
		_soat(choang == [true, true, true, false], "Ban Xuyen khong lam choang ca hang %s" % [choang])
		_soat(no_luc[0] < no_luc[1] and no_luc[1] < no_luc[2], "chum ten khong no tu gan ra xa %s" % [no_luc])
		ngoai.free()
		# mưa tên: ghim cả bầy tại chỗ, nổ xong thì loạng choạng
		nv.position = p0
		var bay := [Vector3(5, 0, 0), Vector3(6, 0, 2), Vector3(6, 0, -2)]
		for j in 3:
			hang[j].position = p0 + bay[j]
			hang[j].nghi = 0.0
		await _doi_(3)
		var dau := [a.mau, b.mau, x.mau]
		_ra(3)
		await _doi_(60)
		_soat(a.troi > 0.0 and b.troi > 0.0 and x.troi > 0.0, "mua ten khong ghim ca bay")
		await _doi_(75)
		for j in 3:
			_soat(hang[j].loang > 0.0, "mua ten no xong con %d khong loang choang" % j)
			_soat((dau[j] - hang[j].mau) / don_vi > 2.0, "mua ten danh con %d nhe qua (%.1f)" % [j, (dau[j] - hang[j].mau) / don_vi])
		await _doi_(120)
		for q: Node3D in [a, b, x]:
			q.nghi = 90.0
		# sức từng chiêu lên một con; chiêu 5 mạnh nhất, đông quái thì con nào cũng lãnh đòn phóng cuối
		var suc := {}
		for k: int in [0, 1, 3, 4]:
			nv.position = p0
			a.position = p0 + Vector3(5, 0, 0)
			b.position = p0 + Vector3(0, 0, 40)
			x.position = p0 + Vector3(0, 0, -40)
			await _doi_(3)
			var m: float = a.mau
			_ra(k)
			await _doi_(260)
			suc[k] = (m - a.mau) / don_vi
		print("   suc %s" % [suc])
		_soat(suc[4] > suc[0] * 1.8 and suc[4] > suc[1] * 1.8 and suc[4] > suc[3] * 1.8 and suc[4] < 10.0, "chieu 5 khong manh nhat, hay manh qua")
		nv.position = p0
		var dong := [a, b, x]
		for i in 5:
			dong.append(_quai(p0))
		for i in 8:
			dong[i].position = p0 + Vector3(4 + 1.2 * (i % 4), 0, -1.5 + 3.0 * (i / 4))
			dong[i].nghi = 90.0
		await _doi_(3)
		var m8 := dong.map(func(q: Node3D) -> float: return q.mau)
		_ra(4)
		await _doi_(260)
		var it := 99.0
		for i in 8:
			it = minf(it, (m8[i] - dong[i].mau) / don_vi)
		print("   chieu 5 vao tam con: con it nhat %.1f" % it)
		_soat(it > 3.8, "chieu 5 bo sot con trong bay (%.1f)" % it)
		_soat(nv.get_meta("ve_cung_doc").dan_.is_empty(), "phong het ma dan ten con sau lung")
		for i in 5:
			dong[3 + i].free()
		# đàn tên: 16 mũi sau lưng, mỗi J thêm ba mũi, đủ ba mũi thì ăn mòn; chiêu 5 xong thì đàn tên về lại
		nv.position = p0
		a.position = p0 + Vector3(4, 0, 0)
		b.position = p0 + Vector3(-4, 0, 3)
		x.position = p0 + Vector3(-4, 0, -3)
		await _doi_(3)
		_ra(2)
		await _doi_(75)
		var g: Node3D = DT.cua(nv)
		_soat(g != null and g.ve.dan_.size() == 16 and g.dem.visible, "Dan Ten khong hien, khong dem gio")
		dau = [a.mau, b.mau, x.mau]
		a.doc_giay = 0.0
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		var ngam := false
		for i in 60:
			await physics_frame
			ngam = ngam or a.doc_giay > 0.0
		_soat((dau[0] - a.mau) / don_vi > 1.4 and ngam, "Dan Ten khong ban kem, khong an mon (%.1f)" % ((dau[0] - a.mau) / don_vi))
		_soat(is_equal_approx(b.mau, dau[1]) and is_equal_approx(x.mau, dau[2]), "Dan Ten ban ca con sau lung")
		_ra(4)
		await _doi_(190)
		_soat(DT.cua(nv) != null and g.ve.dan_.size() == 16, "chieu 5 xong dan ten cua chieu 3 khong ve lai")
		await _doi_(480)
		_soat(DT.cua(nv) == null and nv.buff_j == null and g_het(nv), "het 12 giay ma dan ten con")
		_ra(2)
		await _doi_(70)
		var ve: Node3D = nv.get_meta("ve_cung_doc")
		a.position = nv.position + Vector3(4, 0, 0)
		ve.trung_doc(a, Vector3.RIGHT, 6)
		await _doi_(3)
		nv._nap_hinh("tho_riu")
		await _doi_(5)
		_soat(DT.cua(nv) == null and nv.buff_j == null and ve.dan_.is_empty(), "doi nhan vat ma dan ten con")
		nv._nap_hinh("moc_cung_nu" if bo == "moc_cung" else "moc_cung")
		VD.lay(nv)
		await _doi_(5)
		_soat(not is_instance_valid(ve) and a.vl.next_pass == null, "doi sang cung kia ma nhua cua but cu con dinh tren quai")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "truong":
		_sach()
		var ht: Node3D = nv.hoi_tho
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		_soat(ht != null, "phai Truong khong co hoi tho")
		nv.position = p0
		nv._quay(Vector2.RIGHT)
		var a := _quai(p0 + Vector3(5, 0, 0))
		var b := _quai(p0 + Vector3(6, 0, 1.2))
		var c := _quai(p0 + Vector3(6, 0, -1.2))
		var x := _quai(p0 + Vector3(-8, 0, 0))
		var xep := func() -> void:
			a.position = p0 + Vector3(5, 0, 0)
			b.position = p0 + Vector3(6, 0, 1.2)
			c.position = p0 + Vector3(6, 0, -1.2)
			x.position = p0 + Vector3(-8, 0, 0)
			for q: Node3D in [a, b, c, x]:
				q.nghi = 30.0
		await _doi_(3)
		nv.khoa = a
		# 1: vỡ hai bọt của đúng một con, bọt về tới người thì hồi máu
		nv.mau = nv.mau_toi_da * 0.3
		var m: float = nv.mau
		_ra(0)
		await _doi_(35)
		_soat(ht.con_bot(a) == 1 and not ht.ds.has(b), "chieu 1 khong vo hai bot cua mot con (con %d)" % ht.con_bot(a))
		await _doi_(60)
		_soat(nv.mau > m + nv.mau_toi_da * 0.02, "bot vo ma khong hoi mau")
		# J vỡ nốt bọt cuối: sặc nước
		xep.call()
		var ma: float = a.mau
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		var choang := false
		for i in 70:
			await physics_frame
			choang = choang or a.pu_giay > 0.0 and a.pu_dau == 2
		_soat(choang and ht.ds.has(a) and ht.ds[a].nghi > 0.0 and ma - a.mau > don_vi * 1.3, "het bot ma khong sac nuoc")
		await _doi_(230)
		_soat(not ht.ds.has(a), "sac xong ba giay ma chua lay lai hoi")
		# để yên thì bọt tự hết
		xep.call()
		ht.dinh(b)
		_soat(b.get_children().filter(func(s: Node) -> bool: return s is Sprite3D and s.texture.resource_path.ends_with("bt_bot.png")).size() == 3, "khong thay ba bot tren dau")
		await _doi_(490)
		_soat(not ht.ds.has(b), "tam giay khong danh ma bot con")
		# 2: cả bầy chậm rồi sặc
		xep.call()
		_ra(1)
		var sac := {}
		for i in 230:
			await physics_frame
			for q: Node3D in [a, b, c, x]:
				if ht.ds.has(q) and ht.ds[q].sac > 0.0:
					sac[q] = true
		_soat(sac.has(a) and sac.has(b) and sac.has(c) and not sac.has(x), "Dim Xuong Day khong lam ca bay sac nuoc (%d)" % sac.size())
		# 4: nhấc lên, bóng vỡ thì sặc, con bên cạnh vỡ một bọt
		_sach_bot()
		xep.call()
		await _doi_(5)
		_ra(3)
		var cao := 0.0
		sac.clear()
		for i in 200:
			await physics_frame
			cao = maxf(cao, a.cao)
			b.position = p0 + Vector3(6, 0, 1.2)      # giữ con bên cạnh đứng yên cạnh bóng
			if ht.ds.has(a) and ht.ds[a].sac > 0.0:
				sac[a] = true
			if ht.ds.has(b) and ht.ds[b].con == 2:
				sac[b] = true
		_soat(cao > 1.0 and sac.has(a) and sac.has(b), "Bong Bong Giam: cao %.1f, sac %s" % [cao, sac.size()])
		_soat(a.cao < 0.1 and a.mang <= 0.0, "bong vo ma quai con lo lung")
		# sức từng chiêu lên một con; chiêu 5 mạnh nhất, đông quái thì mạnh hơn
		nv.bao_them = -99999.0      # không bạo kích cho khỏi so lệch
		var suc := {}
		for k: int in [0, 1, 3, 4]:
			_sach_bot()
			nv.position = p0
			xep.call()
			b.position = p0 + Vector3(0, 0, 40)
			c.position = p0 + Vector3(0, 0, -40)
			await _doi_(3)
			m = a.mau
			_ra(k)
			await _doi_(240)
			suc[k] = (m - a.mau) / don_vi
		print("   suc %s" % [suc])
		_soat(suc[4] > suc[0] and suc[4] > suc[1] and suc[4] > suc[3], "chieu 5 khong manh nhat")
		_sach_bot()
		nv.position = p0
		xep.call()
		var them := []
		for i in 5:
			them.append(_quai(p0 + Vector3(4 + 0.6 * i, 0, 2.2 if i % 2 == 0 else -2.2)))
			them[i].nghi = 30.0
		await _doi_(3)
		m = a.mau
		nv.mau = nv.mau_toi_da * 0.2
		var mn: float = nv.mau
		_ra(4)
		await _doi_(240)
		_soat((m - a.mau) / don_vi > suc[4] * 1.15, "dong quai ma chieu 5 khong manh hon (%.1f)" % ((m - a.mau) / don_vi))
		for q: Node3D in them:
			q.free()
		var h1: float = nv.mau - mn
		_soat(h1 > nv.mau_toi_da * 0.08 and h1 < nv.mau_toi_da * 0.5, "chieu 5 hoi mau %.0f%%" % (h1 / nv.mau_toi_da * 100.0))
		nv.bao_them = 0.0
		# 3: đỡ bớt đòn, bọt hồi gấp đôi, đếm giờ, hết giờ thì tắt
		_sach_bot()
		xep.call()
		nv.mau = nv.mau_toi_da * 0.2
		_ra(2)
		await _doi_(70)
		_soat(nv.buff_j == ht and ht.dem.visible and is_instance_valid(ht.man), "Nin Tho khong bat, khong dem gio")
		nv.bat_tu = 0.0
		m = nv.mau
		nv.trung_don(100.0, Vector3.ZERO, null)
		_soat(is_equal_approx(m - nv.mau, 65.0), "man nuoc khong do bot don (mat %.0f)" % (m - nv.mau))
		m = nv.mau
		ht.vo(a, 2)
		await _doi_(80)
		_soat(nv.mau - m > nv.mau_toi_da * 0.045, "Nin Tho ma bot khong hoi gap doi")
		await _doi_(560)
		_soat(nv.buff_j == null and ht.man == null and not ht.dem.visible, "het gio ma Nin Tho chua tat")
		# gục: hơi còn lại trôi về người; đổi nhân vật thì sạch bọt
		ht.dinh(c)
		m = nv.mau
		nv.bat_tu = 99.0
		c.trung_don(99999999.0, Vector3.ZERO, false, "chuan")
		await _doi_(100)
		_soat(nv.mau > m, "quai guc ma hoi khong troi ve")
		ht.dinh(b)
		nv._nap_hinh("tho_riu")
		await _doi_(5)
		_soat(nv.hoi_tho == null and b.get_children().filter(func(s: Node) -> bool: return s is Sprite3D and s.texture.resource_path.ends_with("bt_bot.png")).is_empty(), "doi nhan vat ma bot con")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "dao":
		nv.bao_them = -99999
		nv.bao_kich = -9999
		nv.bat_tu = 9999.0
		var bl: Node3D = nv.bien_lua
		_soat(bl != null, "khong co bien lua")
		# cháy tối đa 5 tầng, cháy chết được
		_sach()
		var a := _quai(p0 + Vector3(3, 0, 0))
		for i in 9:
			a.bi_chay(1, 5.0)
		_soat(a.chay_tang == 5, "chay qua 5 tang")
		var c := _quai(p0 + Vector3(9, 0, 0), 30.0)
		c.bi_chay(5, 40.0)
		await _doi_(60)
		_soat(not is_instance_valid(c) or not c.con_song(), "chay ma khong chet duoc")
		# chiêu 1: để lại vệt lửa; người đứng trong lửa nhanh hơn, không mất máu; quái đứng trong lửa bỏng dần
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(3, 0, 0))
		a.nghi = 9.0
		await _doi_(4)
		nv.khoa = a
		_ra(0)
		await _doi_(60)
		_soat(bl.o.size() >= 5, "Buoc Qua Lua khong de vet lua (%d dom)" % bl.o.size())
		nv.position = p0 + Vector3(1.5, 0, 0)
		nv.van = Vector3.ZERO
		var mau: float = nv.mau
		await _doi_(3)
		_soat(bl.trong_lua and bl.toc() > 1.1, "dung trong lua ma khong nhanh hon")
		await _doi_(60)
		_soat(nv.mau >= mau, "lua dot ca nguoi choi")
		_sach()
		nv.position = p0 - Vector3(8, 0, 0)
		a = _quai(p0 + Vector3(3, 0, 0))
		a.nghi = 9.0
		await _doi_(3)
		bl.duong(p0 + Vector3(2, 0, 0), p0 + Vector3(4, 0, 0), 5.0)
		var m: float = a.mau
		await _doi_(70)
		_soat(a.chay_tang > 0 and a.mau < m, "quai dung trong lua ma khong bong")
		await _doi_(300)
		_soat(bl.o.is_empty(), "het gio ma lua con (%d)" % bl.o.size())
		# J quệt lửa xuống đất
		_sach()
		nv.position = p0
		bl.vet_dao(Vector3.RIGHT, 0)
		_soat(bl.o.size() >= 3, "J khong quet lua")
		# cung hở thì không bùng, khép vòng thì bùng, chỉ bùng một lần
		_sach()
		a = _quai(p0 + Vector3(0.2, 0, 0))
		a.nghi = 9.0
		nv.position = p0 - Vector3(8, 0, 0)
		await _doi_(4)
		bl.cung(p0, 3.0, 0.0, TAU * 0.6, 5.0)
		m = a.mau
		await _doi_(20)
		_soat(a.mau == m, "vong con ho ma da bung")
		bl.cung(p0, 3.0, TAU * 0.6, TAU * 0.4, 5.0)
		await _doi_(20)
		_soat(a.mau < m, "khep vong ma khong bung")
		_soat(bl.co_lua(p0, 1.0), "khep vong ma ben trong khong chay")
		m = a.mau
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		await _doi_(60)
		_soat(m - a.mau < don_vi * 2.0, "mot vong lua bung nhieu lan")
		# không bao giờ quá TOI_DA đốm
		_sach()
		for i in 60:
			bl.duong(p0 + Vector3(-9, 0, -9 + i * 0.3), p0 + Vector3(9, 0, -9 + i * 0.3), 5.0)
		_soat(bl.o.size() <= bl.TOI_DA, "qua nhieu dom lua (%d)" % bl.o.size())
		# chiêu 2: con đứng xa trong vòng cũng trúng cú bùng
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(2.2, 0, 0))
		a.nghi = 9.0
		await _doi_(4)
		nv.khoa = a
		m = a.mau
		_ra(1)
		await _doi_(80)
		_soat(m - a.mau > don_vi * 2.8, "Khep Vong khong bung (%.1f)" % ((m - a.mau) / don_vi))
		_ra(1)      # bên trong đang cháy sẵn mà khép lần nữa vẫn bùng
		m = a.mau
		await _doi_(80)
		_soat(m - a.mau > don_vi * 2.8, "Khep Vong lan hai khong bung (%.1f)" % ((m - a.mau) / don_vi))
		# chiêu 3: đi tới đâu lửa mọc tới đó, hết giờ thì thôi
		_sach()
		nv.position = p0
		_ra(2)
		await _doi_(50)
		_soat(bl.buff > 0.0, "chieu 3 khong bat")
		bl.o.clear()
		for i in 60:
			nv.position += Vector3(0.08, 0, 0)
			await _doi_(1)
		_soat(bl.o.size() >= 6, "di ma lua khong moc (%d)" % bl.o.size())
		bl.buff = 0.02
		await _doi_(5)
		_soat(bl.buff <= 0.0 and nv.buff_j == null and not bl.dem.visible, "het gio ma buff con")
		# chiêu 4: chạm vệt cũ thì vệt ấy cháy lại; tới được con ở 9 m
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(9, 0, 0))
		a.nghi = 9.0
		bl.duong(p0 + Vector3(5, 0, -2), p0 + Vector3(5, 0, 2), 2.6)
		await _doi_(60)
		nv.khoa = a
		m = a.mau
		_ra(3)
		await _doi_(100)
		_soat(a.mau < m, "Lua Bo khong toi con o 9 m")
		_soat(bl.co_lua(p0 + Vector3(5, 0, 2), 0.7), "Lua Bo khong lam vet cu chay lai")
		# chiêu 5: gom hết lửa; nhiều lửa thì đau hơn
		var dau := []
		for co_: bool in [false, true]:
			_sach()
			nv.position = p0
			a = _quai(p0 + Vector3(2.5, 0, 0))
			a.nghi = 9.0
			await _doi_(4)
			if co_:
				for i in 8:
					bl.duong(p0 + Vector3(-7, 0, -4 + i), p0 + Vector3(-2, 0, -4 + i), 9.0)
				await _doi_(4)
			nv.khoa = a
			m = a.mau
			_ra(4)
			await _doi_(20)
			if co_:
				_soat(not bl.co_lua(p0 + Vector3(-5, 0, 0), 1.5), "chieu 5 khong gom lua")
			await _doi_(45)
			dau.append((m - a.mau) / don_vi)
			await _doi_(60)
		print("   chieu 5: khong lua %.1f, nhieu lua %.1f" % dau)
		_soat(dau[1] > dau[0] * 1.35, "nhieu lua ma khong dau hon")
		# đổi nhân vật thì hết lửa
		nv._nap_hinh("tho_riu")
		await _doi_(3)
		_soat(nv.bien_lua == null, "doi nhan vat ma con bien lua")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "riu" and nv.dung_da == null:      # bản "dựng đá" đang cất kho
		xong_rieng = false
		_sach()
		nv.bat_tu = 9999.0
		nv.bao_them = -99999
		nv.bao_kich = -9999
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		var MQ: Node3D = nv.tran.may_quay
		var den: DirectionalLight3D = current_scene.find_children("*", "DirectionalLight3D", true, false)[0]
		var nang0: float = den.light_energy
		var nen0: float = nv.tran.moi_truong.ambient_light_energy if nv.tran.moi_truong else 0.0
		var sang_lai := func() -> bool:
			return is_equal_approx(den.light_energy, nang0) and (nv.tran.moi_truong == null or is_equal_approx(nv.tran.moi_truong.ambient_light_energy, nen0)) and MQ.xa_chieu == 1.0 and MQ.ngo_chieu == Vector3.ZERO and nv.tran.get_meta("so_toi", {}).is_empty()
		# chiêu nào bấm lẻ cũng trọn một đòn, trúng cả con đứng cạnh, nổ sớm; chiêu 5 mạnh nhất. Làm cả lúc máy chạy chậm (30 nhịp vẽ)
		var can := {0: [4.0, 1.2, 1.2], 1: [1.8, 1.8, 0.9], 3: [3.4, 3.4, 1.0], 4: [6.0, 6.0, 2.0]}      # chiêu: [con chính, con cạnh, nổ muộn nhất sau mấy giây]
		var le := {}
		for k: int in can:
			_sach()
			nv.position = p0
			nv._quay(Vector2.RIGHT)
			var a := _quai(p0 + Vector3(2.5, 0, 0))
			var ke := _quai(p0 + Vector3(3.0, 0, 0.9))
			await _doi_(4)
			nv.khoa = a
			var m: float = a.mau
			var mk: float = ke.mau
			nv.khien = 0.0
			_ra(k)
			var no := -1
			var kh := 0.0
			var kk := false
			var toi := false
			var lui := false
			for i in 260:
				for q: Node3D in [a, ke]:
					q.nghi = 9.0
				await physics_frame
				if no < 0 and a.mau < m:
					no = i
				kh = maxf(kh, nv.khien)
				kk = kk or a.khieu > 0.0
				toi = toi or den.light_energy < nang0 * 0.5
				lui = lui or MQ.xa_chieu > 1.2
				if i == 122 and k == 4 and nv.trang_thai == nv.KY_NANG:
					_soat(nv.chieu_nay.roi, "chieu 5 bo xong ma chua cho di")
			le[k] = (m - a.mau) / don_vi
			print("   chieu %d: con chinh %.1f, con canh %.1f suc danh, no sau %.2f giay, khien %.0f%%" % [k + 1, le[k], (mk - ke.mau) / don_vi, no / 60.0, kh / nv.mau_toi_da * 100.0])
			_soat(le[k] > can[k][0], "chieu %d bam le yeu (%.1f)" % [k + 1, le[k]])
			_soat((mk - ke.mau) / don_vi > can[k][1], "chieu %d khong trung con canh (%.1f)" % [k + 1, (mk - ke.mau) / don_vi])
			_soat(no >= 0 and no < can[k][2] * 60.0, "chieu %d no cham (%d nhip)" % [k + 1, no])
			_soat(kh > 0.0 or k == 3, "chieu %d khong co khien" % (k + 1))
			_soat(kk or k != 1, "Thanh Da khong khieu khich")
			_soat(toi == (k == 4) and lui == (k == 4), "chieu %d lam toi troi / lui may quay sai" % (k + 1))
			_soat(sang_lai.call(), "chieu %d xong ma troi, may quay chua ve cu" % (k + 1))
			_soat(a.do_bay == 0.0 and a.mang <= 0.0 and a.cao < 0.05, "chieu %d xong ma quai con lun hay lo lung" % (k + 1))
		_soat(le[4] > maxf(le[0], maxf(le[1], le[3])), "chieu 5 khong phai manh nhat")
		# vực chạy tới con ở xa, không đụng con đứng lệch hẳn sang bên
		_sach()
		nv.position = p0
		nv._quay(Vector2.RIGHT)
		var b := _quai(p0 + Vector3(9.4, 0, 0))
		var lech := _quai(p0 + Vector3(5.0, 0, 3.4))
		await _doi_(4)
		nv.khoa = b
		var mx: float = b.mau
		var ml: float = lech.mau
		_ra(3)
		for i in 130:
			b.nghi = 9.0
			lech.nghi = 9.0
			await physics_frame
		_soat(mx - b.mau > don_vi * 3.4, "vuc khong toi con o xa (%.1f)" % ((mx - b.mau) / don_vi))
		_soat(is_equal_approx(lech.mau, ml), "vuc trung ca con dung lech")
		# giáp đá: bớt đau, ai đánh thì đá đánh lại, bấm lại thì giáp mới còn nguyên, hết giờ nổ tung
		_sach()
		nv.position = p0
		nv.mau = nv.mau_toi_da
		b = _quai(p0 + Vector3(1.8, 0, 0))
		await _doi_(4)
		_ra(2)
		for i in 70:
			b.nghi = 9.0
			await physics_frame
		var VRI: Node3D = nv.get_meta("ve_riu")
		_soat(VRI.giap.size() == 12, "giap da co %d phien" % VRI.giap.size())
		_soat(b.khieu > 0.0 and nv.khien > nv.mau_toi_da * 0.2, "Giap Da khong khieu khich hoac khong co khien")
		b.khieu = 0.0
		_soat(is_equal_approx(nv.buff_j.do_nuoc(100.0), 60.0), "giap khong do bot")
		var m3: float = b.mau
		nv.bat_tu = 0.0
		nv.trung_don(100.0, Vector3.ZERO, b)
		for i in 30:
			nv.bat_tu = 9999.0
			b.nghi = 9.0
			await physics_frame
		_soat(b.mau < m3 - don_vi * 0.7, "bi danh ma da khong danh lai")
		nv._doi(nv.THUONG)
		_ra(2)
		for i in 60:
			b.nghi = 9.0
			await physics_frame
		_soat(VRI.giap.size() == 12 and is_instance_valid(nv.buff_j), "bam lai chieu 3 thi mat giap (%d)" % VRI.giap.size())
		m3 = b.mau
		for i in 640:
			b.nghi = 9.0
			b.position = nv.position + Vector3(1.8, 0, 0)
			await physics_frame
		_soat(m3 - b.mau > don_vi * 1.4 and not is_instance_valid(nv.buff_j) and VRI.giap.is_empty(), "het gio giap khong no (%.1f)" % ((m3 - b.mau) / don_vi))
		# đang mặc giáp mà đổi nhân vật: đá trên người mất ngay
		_sach()
		nv.position = p0
		_ra(2)
		await _doi_(60)
		nv._nap_hinh("kim_kiem")
		await _doi_(5)
		_soat(not is_instance_valid(VRI) or VRI.giap.is_empty(), "doi nhan vat ma giap da con")
		nv._nap_hinh(bo)
		# chiêu 5 bị cắt lúc cây rìu đang dựng (gục, đổi người): rìu vỡ, trời sáng, máy quay về chỗ
		_sach()
		nv.position = p0
		await _doi_(4)
		_ra(4)
		await _doi_(60)
		VRI = nv.get_meta("ve_riu")
		_soat(VRI.riu3.size() == 1 and den.light_energy < nang0 * 0.5, "chieu 5 chua dung riu")
		nv._doi(nv.THUONG)
		await _doi_(50)
		_soat(VRI.riu3.is_empty(), "chieu 5 bi cat ma cay riu con dung")
		_soat(sang_lai.call(), "chieu 5 bi cat ma troi con toi")
		# đang chạy vực mà đổi nhân vật: quái vẫn lên lại mặt đất
		_sach()
		nv.position = p0
		nv._quay(Vector2.RIGHT)
		b = _quai(p0 + Vector3(4.0, 0, 0))
		await _doi_(4)
		nv.khoa = b
		_ra(3)
		await _doi_(55)
		nv._nap_hinh("kim_kiem")
		await _doi_(120)
		_soat(b.do_bay == 0.0 and b.mang <= 0.0, "doi nhan vat ma quai ket duoi vuc")
		# để lâu thì dọn sạch hết đá
		await _doi_(500)
		_soat(not is_instance_valid(VRI), "doi nhan vat lau roi ma da chua don")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "riu" and nv.dung_da != null:      # chỉ chạy khi bật lại bản dựng đá (RIU_BAN3)
		nv.bao_them = -99999
		nv.bao_kich = -9999
		nv.bat_tu = 9999.0
		var dd: Node3D = nv.dung_da
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		_soat(dd != null, "khong co dung da")
		# bốn chiêu đánh bấm LẺ, chưa có cột nào: chiêu nào cũng phải trọn một đòn, trúng cả con đứng cạnh, để lại cột đá
		var can := {0: [2.8, 1.2, 1, 3.0], 1: [1.8, 1.8, 5, 2.0], 3: [3.2, 1.3, 1, 5.0], 4: [4.0, 4.0, 0, 2.5]}      # chiêu: [con chính, con cạnh, số cột, quái cách mấy mét]
		var le := {}
		for k: int in can:
			_sach()
			nv.position = p0
			var a := _quai(p0 + Vector3(can[k][3], 0, 0))
			var ke := _quai(p0 + Vector3(can[k][3] + 1.3, 0, 0.6))
			for q: Node3D in [a, ke]:
				q.nghi = 9.0
			await _doi_(4)
			nv.khoa = a
			var m: float = a.mau
			var mk: float = ke.mau
			_ra(k)
			await _doi_(110)
			le[k] = (m - a.mau) / don_vi
			print("   chieu %d bam le: con chinh %.1f, con canh %.1f suc danh, %d cot, khien %.0f%%" % [k + 1, le[k], (mk - ke.mau) / don_vi, dd.so_cot(), nv.khien / nv.mau_toi_da * 100.0])
			_soat(le[k] > can[k][0], "chieu %d bam le yeu (%.1f)" % [k + 1, le[k]])
			_soat((mk - ke.mau) / don_vi > can[k][1], "chieu %d khong trung con canh" % (k + 1))
			_soat(dd.so_cot() == can[k][2], "chieu %d de lai %d cot" % [k + 1, dd.so_cot()])
		# đường xẻ tới tận xa, chẻ cột đá nằm trên đường, không đụng con đứng lệch hẳn sang bên
		_sach()
		nv.position = p0
		var b := _quai(p0 + Vector3(11.5, 0, 0))
		var lech := _quai(p0 + Vector3(6.0, 0, 3.0))
		for q: Node3D in [b, lech]:
			q.nghi = 9.0
		dd.dung(p0 + Vector3(5.0, 0, 0))
		await _doi_(40)
		b.position = p0 + Vector3(11.5, 0, 0)
		lech.position = p0 + Vector3(6.0, 0, 3.0)
		nv.khoa = b
		nv._quay(Vector2.RIGHT)
		var mx: float = b.mau
		var ml: float = lech.mau
		_ra(3)
		await _doi_(90)
		_soat(mx - b.mau > don_vi * 3.2, "duong xe khong toi con o xa (%.1f)" % ((mx - b.mau) / don_vi))
		_soat(is_equal_approx(lech.mau, ml), "duong xe trung ca con dung lech")
		_soat(dd.so_cot() == 1 and dd.cot[0].p.x - p0.x > 10.0, "cot nam tren duong khong bi che (%d)" % dd.so_cot())
		# J, J làm nứt, J thứ ba bổ vỡ cột: quái cạnh cột ăn thêm đá văng, người dày khiên
		var mat_j := []
		for co_: bool in [false, true]:
			_sach()
			nv.position = p0
			b = _quai(p0 + Vector3(1.6, 0, 0))
			b.nghi = 9.0
			if co_:
				dd.dung(p0 + Vector3(1.9, 0, 0.9))
				dd.dung(p0 + Vector3(1.9, 0, -0.9))
			await _doi_(20)
			nv.khoa = b
			nv.khien = 0.0
			var m2: float = b.mau
			for i in 100:
				b.nghi = 9.0
				b.position = p0 + Vector3(1.6, 0, 0)
				nv.position = p0
				if i < 60:
					nv.cho_bam = "chem"
					nv.gio_bam = 0.3
				await physics_frame
			nv.cho_bam = ""
			await _doi_(30)
			mat_j.append((m2 - b.mau) / don_vi)
		print("   danh thuong: khong cot %.1f, canh hai cot %.1f" % mat_j)
		_soat(dd.so_cot() == 0, "chem mai cot khong vo (%d)" % dd.so_cot())
		_soat(mat_j[1] > mat_j[0] + 0.7, "cot vo ma quai khong dau them")
		_soat(nv.khien > 0.0, "cot vo ma khong co khien")
		# cột đứng gần thì đỡ bớt sát thương; nhiều cột cũng chỉ tới mức trần
		_sach()
		nv.position = p0
		for i in 12:
			dd.dung(p0 + Vector3(-3.0 + (i % 4) * 1.6, 0, -2.0 + (i / 4) * 1.6))
		await _doi_(20)
		_soat(dd.so_cot() <= dd.TOI_DA, "qua nhieu cot (%d)" % dd.so_cot())
		_soat(is_equal_approx(dd.do_don(100.0), 70.0), "cot da do sai (%.0f)" % dd.do_don(100.0))
		nv.position = p0 + Vector3(12, 0, 0)
		_soat(is_equal_approx(dd.do_don(100.0), 100.0), "cot o xa van do")
		nv.position = p0
		# có cột sẵn thì chiêu 5 đau hơn, cột bay đi hết
		b = _quai(p0 + Vector3(2.5, 0, 0))
		b.nghi = 9.0
		await _doi_(4)
		nv.khoa = b
		var m5: float = b.mau
		_ra(4)
		await _doi_(130)
		var co_cot: float = (m5 - b.mau) / don_vi
		print("   chieu 5: khong cot %.1f, tam cot %.1f" % [le[4], co_cot])
		_soat(co_cot > le[4] + 1.5 and dd.so_cot() == 0, "chieu 5 khong keo cot ve (%.1f, con %d)" % [co_cot, dd.so_cot()])
		# buff: bớt đau, ai đánh thì gai đâm lại, hết giờ đất trả lại
		_sach()
		nv.position = p0
		nv.mau = nv.mau_toi_da
		b = _quai(p0 + Vector3(2.0, 0, 0))
		b.nghi = 99.0
		await _doi_(4)
		_ra(2)
		await _doi_(70)
		_soat(b.khieu > 0.0 and nv.khien > nv.mau_toi_da * 0.2, "Dung Cho Vung khong khieu khich hoac khong co khien")
		var k0: float = nv.khien
		var m3: float = b.mau
		nv.bat_tu = 0.0
		nv.trung_don(100.0, Vector3.ZERO, b)
		await _doi_(3)
		_soat(k0 - nv.khien < 70.0 and k0 - nv.khien > 20.0, "khien mat sai (%.0f)" % (k0 - nv.khien))
		_soat(b.mau < m3 - don_vi * 0.7, "bi danh ma gai khong dam lai")
		nv.bat_tu = 9999.0
		m3 = b.mau
		for i in 560:
			b.nghi = 9.0
			b.position = nv.position + Vector3(2.0, 0, 0)
			await physics_frame
		_soat(m3 - b.mau > don_vi * 1.5 and not is_instance_valid(nv.buff_j), "het gio dat khong tra lai (%.1f)" % ((m3 - b.mau) / don_vi))
		# cột để yên thì lún xuống; đổi nhân vật thì hết cột
		_sach()
		dd.dung(p0)
		await _doi_(int(dd.T_COT * 60.0) + 40)
		_soat(dd.cot.is_empty(), "cot dung mai khong lun")
		dd.dung(p0)
		await _doi_(5)
		nv._nap_hinh("kim_kiem")
		await _doi_(4)
		_soat(nv.dung_da == null, "doi nhan vat ma con cot da")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "giao" and KN.BO[bo].has("da"):      # bản "lấy đà" đang cất kho
		xong_rieng = false
		_sach()
		nv.bat_tu = 9999.0
		nv.bao_kich = 0
		nv.position = p0
		_soat(DG.cua(nv).so() == 0, "chua chay da co da")
		nv.chay_nhanh = true
		await _chay_bo(KEY_D, 100)
		nv.chay_nhanh = false
		_soat(DG.cua(nv).so() >= 2, "chay ma khong tich da (%d)" % DG.cua(nv).so())
		_soat(DG.cua(nv).dem.visible, "co da ma khong hien chu")
		DG.cua(nv).them(5.0)
		await _doi_(420)
		_soat(DG.cua(nv).so() < 5, "dung yen lau ma da khong roi")
		# Phá Quan: lao xa đau hơn, đẩy quái đi một đoạn
		var a := _quai(p0 + Vector3(2.5, 0, 0))
		var mat := []
		for xa: float in [1.5, 7.0]:
			DG.cua(nv).muc = 0.0
			nv.position = p0
			a.position = p0 + Vector3(xa, 0, 0)
			await _doi_(3)
			nv.khoa = a
			var m: float = a.mau
			_ra(0)
			await _doi_(80)
			mat.append(m - a.mau)
			_soat(a.position.x - p0.x - xa > 1.5, "Pha Quan khong day quai di (%.1f m)" % (a.position.x - p0.x - xa))
		_soat(mat[1] > mat[0] * 1.2, "Pha Quan lao xa khong dau hon %s" % [mat])
		_soat(DG.cua(nv).so() >= 1, "trung quai ma khong them da")
		# Chống giáo: bấm lần nữa thì rơi sớm, lái được, trên không không trúng đòn
		await _doi_(60)
		var lau := []
		for som: bool in [false, true]:
			nv.position = p0
			a.position = p0 + Vector3(4, 0, 0)
			await _doi_(3)
			nv.khoa = a
			_ra(1)
			await _doi_(24)
			var c: Node3D = nv.chieu_nay
			_soat(c.cao > 2.5 and c.mien, "khong bay len (cao %.1f)" % c.cao)
			var n := 0
			if som:
				nv.cho_bam = "kn1"
				nv.gio_bam = 0.3
			while c.t < c.tc and n < 200:
				n += 1
				await physics_frame
			lau.append(n)
			_soat(nv.position.distance_to(a.position) < 1.6, "khong roi dung dich (lech %.1f m)" % nv.position.distance_to(a.position))
			await _doi_(70)
			_soat(is_zero_approx(nv.hinh_danh.rotation.z) and not nv.cho_lai.has(1), "dap xuong roi ma nguoi con nghieng")
		_soat(lau[1] < lau[0] - 20, "bam lan nua khong roi som %s" % [lau])
		nv.position = p0
		a.position = p0 + Vector3(4, 0, 0)
		await _doi_(3)
		nv.khoa = a
		_ra(1)
		await _doi_(10)
		await _chay_bo(KEY_A, 45)
		await _doi_(60)
		_soat(nv.position.x < p0.x - 2.0, "khong lai duoc cho roi (%.1f)" % (nv.position.x - p0.x))
		# Đảo Thiên: cả bầy lên trời
		var bay := []
		nv.position = p0
		a.position = p0 + Vector3(1.8, 0, 0)
		for i in 3:
			bay.append(_quai(p0 + Vector3(1.5 + 0.8 * i, 0, 1.0 - i)))
		await _doi_(3)
		nv.khoa = a
		_ra(3)
		await _doi_(42)
		for q in bay:
			_soat(q.cao > 1.5, "Dao Thien khong hat len (cao %.1f)" % q.cao)
		await _doi_(100)
		for q in bay:
			_soat(q.cao < 0.3 and q.mang <= 0.0, "Dao Thien xong quai con treo (%.1f)" % q.cao)
			q.free()
		# Xuyên Vân: nhiều đà mạnh hơn, xài hết đà, cuốn quái đi
		mat.clear()
		for n: int in [0, 5]:
			nv.position = p0
			a.position = p0 + Vector3(5, 0, 0)
			DG.cua(nv).muc = n
			await _doi_(3)
			nv.khoa = a
			var m: float = a.mau
			_ra(4)
			await _doi_(130)
			mat.append(m - a.mau)
			_soat(DG.cua(nv).so() == 0, "Xuyen Van khong xai het da")
			_soat(a.position.x - p0.x > 6.5, "Xuyen Van khong cuon quai di (%.1f)" % (a.position.x - p0.x))
		_soat(mat[1] > mat[0] * 2.0, "nhieu da ma Xuyen Van khong manh hon %s" % [mat])
		print("   Xuyen Van khong da / day da: ", mat.map(func(x: float) -> float: return snappedf(x / TV.chi_so()[nv.loai_dam(4)], 0.1)))
		# Chiến Ý: đà luôn đầy, J đâm xa, hết giờ thì thôi
		nv.position = p0
		a.position = p0 + Vector3(1.6, 0, 0)
		var xa_: Node3D = _quai(p0 + Vector3(4.6, 0, 0))
		await _doi_(3)
		nv.khoa = a
		_ra(2)
		await _doi_(75)
		_soat(DG.cua(nv).so() == 5 and nv.he_toc > 1.2 and DG.cua(nv).dem.visible, "Chien Y khong day da")
		nv.position = p0
		a.position = p0 + Vector3(1.6, 0, 0)
		xa_.position = p0 + Vector3(4.6, 0, 0)
		var mx: float = xa_.mau
		for i in 60:
			if i % 12 == 0:
				nv.cho_bam = "chem"
				nv.gio_bam = 0.3
			await physics_frame
		_soat(xa_.mau < mx, "J khong phong mui giao sang")
		await _doi_(620)
		_soat(not is_instance_valid(nv.buff_j) and is_equal_approx(nv.he_toc, 1.0) and DG.cua(nv).con <= 0.0, "Chien Y het gio ma con")
		var cu: Node3D = DG.cua(nv)
		nv._nap_hinh("tho_riu")
		await _doi_(5)
		_soat(not is_instance_valid(cu) or cu.bo_roi, "doi nhan vat ma da con")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "giao" and not KN.BO[bo].has("da"):
		xong_rieng = false
		_sach()
		nv.bat_tu = 9999.0
		nv.bao_kich = 0
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		nv.position = p0
		var a := _quai(p0 + Vector3(4, 0, 0))
		var b := _quai(p0 + Vector3(4, 0, 1.2))
		await _doi_(3)
		var mat := {}
		for k: int in [0, 1, 3, 4]:      # bốn chiêu đánh: trúng cả con đứng cạnh, chiêu 5 mạnh nhất
			nv.position = p0
			a.position = p0 + Vector3(4, 0, 0)
			b.position = p0 + Vector3(4, 0, 1.2)
			await _doi_(3)
			nv.khoa = a
			var m: float = a.mau
			var mb: float = b.mau
			_ra(k)
			var cao := 0.0
			for i in 200:
				await physics_frame
				cao = maxf(cao, a.cao)
			mat[k] = (m - a.mau) / don_vi
			print("   chieu %d: %.1f" % [k + 1, mat[k]])
			_soat(b.mau < mb, "chieu %d khong trung con dung canh" % (k + 1))
			_soat(nv.hinh_danh.position.y < 6.0 and nv.trang_thai == nv.THUONG, "chieu %d xong nguoi con lo lung" % (k + 1))
			_soat(k != 4 or cao > 2.0, "Pha Giap khong hat quai len (%.1f)" % cao)
			_soat(k == 4 or mat[k] > 0.0, "chieu %d khong mat mau" % (k + 1))
		for k: int in [0, 1, 3]:
			_soat(mat[4] > mat[k], "chieu 5 khong manh nhat")
		# Thương Phá Giáp để lại cây thương mang sét: J là sát thương chuẩn, hết giờ thì thôi
		_soat(LT.cua(nv) != null and nv.loai_dam() == "chuan" and nv.hinh.material_override.next_pass != null, "xong chieu 5 thuong khong mang set")
		a.so = a.so.duplicate()
		a.so["thu"] = 0.5
		var j := {}
		for co_set: bool in [true, false]:
			if not co_set:
				LT.cua(nv).con = 0.05
				await _doi_(8)
				_soat(LT.cua(nv) == null and nv.loai_dam() == "vat_li" and nv.hinh.material_override.next_pass == null, "het gio thuong con mang set")
			var m: float = a.mau
			for i in 6:
				a.trung_don(1000.0, Vector3.ZERO)
				a.trung_nhe(1000.0)
			j[co_set] = m - a.mau
			await _doi_(40)
		_soat(j[true] >= 11990.0 and j[false] < j[true] * 0.7, "thuong mang set khong bo qua giap %s" % [j])
		# chí mạng: đúng 1.5 lần, cả đòn thường lẫn nhát nhẹ; sát thương chuẩn không chí mạng
		a.so["thu"] = 0.0
		nv.bao_kich = 100000
		for loai: String in ["", "chuan"]:
			var m: float = a.mau
			a.trung_nhe(1000.0, loai)
			_soat(absf(m - a.mau - (1500.0 if loai == "" else 1000.0)) < 1.0, "chi mang sai (%s: %.0f)" % [loai, m - a.mau])
		nv.bao_kich = 0
		# đòn thường: J, JJ đứng yên, chỉ JJJ lướt một đoạn ngắn; J chọc, JJ quét cả con bên hông, JJJ sáu nhát
		var di := {}
		var nhat := {}
		nv.position = p0
		b.position = p0 + Vector3(0.9, 0, 1.6)
		await _doi_(3)
		nv.khoa = a
		var ma: float = a.mau
		var mb := 0.0
		for i in 130:
			a.nghi = 5.0
			b.nghi = 5.0
			a.position = p0 + Vector3(3.0, 0, 0)
			b.position = p0 + Vector3(0.9, 0, 1.6)
			nv.cho_bam = "chem"
			nv.gio_bam = 0.1
			var x: Vector3 = nv.position
			var bb: float = b.mau
			await physics_frame
			if nv.trang_thai == nv.CHEM:
				di[nv.don] = di.get(nv.don, 0.0) + nv.position.distance_to(x)
				if a.mau < ma:
					nhat[nv.don] = nhat.get(nv.don, 0) + 1
				if nv.don == 1 and b.mau < bb:
					mb += 1.0
			ma = a.mau
			if nhat.get(2, 0) >= 6:
				break
		_soat(di.get(0, 9.0) < 0.15 and di.get(1, 9.0) < 0.15, "J, JJ con luot %s" % [di])
		_soat(di.get(2, 0.0) > 0.3 and di.get(2, 0.0) < 2.5, "JJJ luot sai %s" % [di])
		_soat(nhat.get(2, 0) == 6 and nhat.get(0, 0) == 1 and mb >= 1.0, "J choc 1, JJ quet, JJJ 6 nhat: %s, quet %d" % [nhat, mb])
		# Thần Tốc: nhanh hơn, có đếm giờ, hết giờ trả lại đúng tốc cũ; đổi nhân vật thì tắt
		await _doi_(60)
		var danh: float = nv.he_danh
		var toc: float = nv.he_toc
		for lan in 2:      # bấm lần hai lúc đang bật: không nhân chồng
			_ra(2)
			await _doi_(90)
			_soat(TT_.cua(nv) != null and is_equal_approx(nv.he_danh, danh * TT_.DANH) and is_equal_approx(nv.he_toc, toc * TT_.CHAY) and TT_.cua(nv).dem.visible, "Than Toc khong tang toc dung")
		LT.bat(nv)
		await _doi_(2)
		_soat(TT_.cua(nv) != null and LT.cua(nv) != null, "hai lop cuong hoa khong cung bat duoc")
		TT_.cua(nv).con = 0.05
		await _doi_(8)
		_soat(TT_.cua(nv) == null and is_equal_approx(nv.he_danh, danh) and is_equal_approx(nv.he_toc, toc), "het gio Than Toc toc khong ve cu")
		TT_.bat(nv, 9.0)
		LT.bat(nv)
		await _doi_(5)
		nv._nap_hinh("tho_riu")
		await _doi_(5)
		_soat(TT_.cua(nv) == null and LT.cua(nv) == null and nv.loai_dam() != "chuan", "doi nhan vat ma cuong hoa con theo")
		_soat(nv.hinh.material_override.next_pass == null and nv.hinh_danh.material_override.next_pass == null, "doi nhan vat ma set con tren hinh")
		nv._nap_hinh(bo)
		await _doi_(3)
		_soat(is_equal_approx(nv.he_danh, danh) and is_equal_approx(nv.he_toc, toc), "doi qua lai toc bi lech %.2f %.2f" % [nv.he_danh, nv.he_toc])
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "gay":
		_sach()
		nv._nap_hinh(bo)
		nv.bat_tu = 9999.0
		await _doi_(3)
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		var bay := []
		for i in 4:
			bay.append(_quai(p0 + Vector3(1.6, 0, -1.2 + 0.8 * i)))
		_soat(nv.gay != null and nv.gay.bac() == 0, "gay chua danh da lon")
		# đánh thường trúng thì lớn dần qua từng bậc, ngừng thì nhỏ lại
		nv.khoa = bay[1]
		nv.position = p0
		var bac := [0]
		for i in 420:
			nv.position = p0
			for j in 4:
				bay[j].position = p0 + Vector3(1.6, 0, -1.2 + 0.8 * j)
			if i % 6 == 0:
				nv.cho_bam = "chem"
				nv.gio_bam = 0.3
			await _doi_(1)
			if nv.gay.bac() != bac.back():
				bac.append(nv.gay.bac())
		_soat(bac == [0, 1, 2], "gay khong lon dan %s" % [bac])
		_soat(nv.gay.cay.visible and nv.gay.hien > 0, "gay lon ma khong thay cay")
		for q in bay:
			q.position = p0 + Vector3(60, 0, 0)
		await _doi_(960)
		_soat(nv.gay.bac() == 0 and nv.gay.nhua <= 0.0 and not nv.gay.cay.visible, "ngung danh ma gay khong nho lai (%.0f)" % nv.gay.nhua)
		# gậy lớn thì với xa thật: mỗi bậc đứng yên một chỗ, đánh con đứng ngay ngoài và ngay trong tầm
		for e: Array in [[0.0, 2.5, true], [0.0, 3.4, false], [50.0, 3.4, true], [50.0, 4.4, false], [100.0, 4.4, true], [100.0, 5.4, false]]:
			_sach()
			nv.van = Vector3.ZERO
			var c := _quai(p0 + Vector3(e[1], 0, 0))
			await _doi_(50)
			nv.gay.nhua = e[0]
			nv.gay.lau = 0.0
			nv.khoa = c
			nv.cho_bam = "chem"
			nv.gio_bam = 0.3
			for i in 40:
				nv.position = p0
				c.position = p0 + Vector3(e[1], 0, 0)
				await _doi_(1)
			_soat((c.mau < 9999999.0) == e[2], "nhua %d, quai cach %.1f m: J %s" % [e[0], e[1], "khong toi" if e[2] else "van trung"])
		# từng chiêu: gậy trơn rồi gậy lớn. Mỗi đòn dao động 8% nên đo ba lần lấy trung bình.
		var mat := {}
		for lan_lon in 6:
			var lon := lan_lon % 2 == 1
			for k: int in [0, 1, 3, 4]:
				_sach()
				nv.position = p0
				nv.van = Vector3.ZERO
				var a := _quai(p0 + Vector3(2.4, 0, 0))
				var b := _quai(p0 + Vector3(1.6, 0, 1.8))
				await _doi_(4)
				nv.khoa = a
				nv.gay.nhua = 100.0 if lon else 0.0
				nv.gay.lau = 0.0
				nv.bao_kich = -9999.0
				_ra(k)
				await _doi_(150)
				mat[[k, lon]] = mat.get([k, lon], 0.0) + (9999999.0 - a.mau) / don_vi / 3.0
				_soat((b.mau < 9999999.0) == (k in [0, 4]), "chieu %d: con dung canh %s" % [k + 1, "khong trung" if k in [0, 4] else "cung trung"])
		for k: int in [0, 1, 3, 4]:
			print("   chieu %d: %.1f, gay lon %.1f" % [k + 1, mat[[k, false]], mat[[k, true]]])
			_soat(mat[[k, true]] > mat[[k, false]] * 1.1, "gay lon ma chieu %d khong manh hon" % (k + 1))
			_soat(k == 4 or mat[[4, false]] > mat[[k, false]], "chieu 5 khong manh nhat")
		# Vươn Cành lôi con ở xa về trước mặt
		_sach()
		nv.position = p0
		var x := _quai(p0 + Vector3(7.5, 0, 0))
		await _doi_(4)
		nv.khoa = x
		_ra(3)
		await _doi_(75)
		_soat(x.position.distance_to(nv.position) < 2.6, "Vuon Canh khong loi ve (%.1f m)" % x.position.distance_to(nv.position))
		# Ra Lá: đứng ngoài tầm gậy vẫn ăn cành quất, hết mười giây thì tắt
		_sach()
		nv.position = p0
		var gan := _quai(p0 + Vector3(1.6, 0, 0))
		var ngoai := _quai(p0 + Vector3(5.2, 0, 0.3))
		await _doi_(4)
		nv.khoa = gan
		nv.gay.nhua = 0.0
		_ra(2)
		await _doi_(60)
		_soat(nv.gay.bac() == 2, "Ra La ma gay khong lon het co")
		nv.position = p0
		gan.position = p0 + Vector3(1.6, 0, 0)
		ngoai.position = p0 + Vector3(5.2, 0, 0.3)
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		await _doi_(40)
		_soat(ngoai.mau < 9999999.0, "Ra La khong quat canh toi con dung xa")
		await _doi_(620)
		_soat(not is_instance_valid(nv.buff_j) and nv.gay.ep <= 0.0, "het gio ma Ra La con")
		_ra(2)
		await _doi_(40)
		nv._nap_hinh("tho_riu")
		await _doi_(4)
		_soat(nv.gay == null, "doi nhan vat ma cay gay con theo")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "quat":
		nv.bao_them = -99999
		nv.bao_kich = -9999
		var mx: Node3D = nv.mat_xoay
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		_soat(mx != null, "khong co mat xoay")
		nv.bat_tu = 999.0
		# chiêu 1: bị cuốn, quay đủ vòng quanh người, theo người khi người đi, không đánh được, rồi văng ra
		_sach()
		nv.position = p0
		var a := _quai(p0 + Vector3(3.0, 0, 0))
		await _doi_(4)
		nv.khoa = a
		_ra(0)
		await _doi_(50)
		_soat(mx.quay_quanh(a), "Phay Quat khong cuon")
		var qua := {}
		var xa_nhat := 0.0
		for i in 130:
			nv.position += Vector3(0.05, 0, 0) if i > 60 else Vector3.ZERO
			await _doi_(1)
			if mx.quay_quanh(a):
				var v: Vector3 = a.position - nv.position
				qua[int(floor((atan2(v.z, v.x) + PI) / TAU * 7.99))] = true
				xa_nhat = maxf(xa_nhat, Vector2(v.x, v.z).length())
				_soat(a.trang_thai != a.DANH, "dang quay ma van danh")
		_soat(qua.size() == 8, "khong quay du vong (%d/8)" % qua.size())
		_soat(xa_nhat < 3.4, "nguoi di ma quai khong theo (%.1f m)" % xa_nhat)
		await _doi_(120)
		_soat(not mx.co(a) and a.loang > 0.0 or not mx.co(a), "quay mai khong tha")
		_soat(a.do_bay < 0.1 and a.cao < 0.1, "van ra ma con lo lung")
		# chiêu 2: cả bầy; đông hơn thì hồi nhiều hơn; va nhau mất máu thêm
		var hoi := []
		var mat_ := []
		for so_con: int in [1, 5]:
			_sach()
			await _doi_(110)
			nv.position = p0
			nv.mau = nv.mau_toi_da * 0.2
			var ds := []
			for i in so_con:
				var g := TAU * i / 5.0
				ds.append(_quai(p0 + Vector3(cos(g), 0, sin(g)) * 3.4))
				ds[-1].nghi = 9.0
			await _doi_(3)
			nv.khoa = ds[0]
			nv.mau = nv.mau_toi_da * 0.2
			_ra(1)
			await _doi_(120)
			_soat(mx.so_con() == so_con, "Thuan Dong cuon %d/%d con" % [mx.so_con(), so_con])
			await _doi_(90)
			hoi.append(nv.mau / nv.mau_toi_da - 0.2)
			mat_.append((9999999.0 - ds[0].mau) / don_vi)
		print("   hoi 1 con %.3f, 5 con %.3f; mat mau 1 con %.1f, 5 con %.1f" % [hoi[0], hoi[1], mat_[0], mat_[1]])
		_soat(hoi[1] > hoi[0] * 1.4, "dong quai ma khong hoi nhieu hon")
		_soat(mat_[1] > mat_[0] * 1.15, "quai khong va nhau")
		# trùm đứng yên, chỉ bị nước cứa
		_sach()
		nv.position = p0
		var trum := _quai(p0 + Vector3(2.5, 0, 0))
		trum.so = trum.so.duplicate()
		trum.so["trum"] = true
		await _doi_(4)
		nv.khoa = trum
		_ra(1)
		await _doi_(60)
		var cu: Vector3 = trum.position
		var mt: float = trum.mau
		trum.nghi = 9.0
		await _doi_(60)
		_soat(mx.co(trum) and not mx.quay_quanh(trum), "trum bi quay")
		_soat(trum.mau < mt, "trum khong bi cua")
		# chiêu 3: tự hút con lại gần, đi đâu theo đó, hết giờ thì thôi
		_sach()
		await _doi_(100)
		nv.position = p0
		_ra(2)
		await _doi_(50)
		var x := _quai(nv.position + Vector3(4.0, 0, 0))
		await _doi_(40)
		_soat(mx.quay_quanh(x), "Mat Bao khong tu hut")
		_soat(mx.buff > 0.0 and nv.buff_j == mx, "Mat Bao khong bat")
		await _doi_(400)
		_soat(mx.quay_quanh(x), "Mat Bao chua het ma quai van ra")
		await _doi_(260)
		_soat(mx.buff <= 0.0 and nv.buff_j == null, "Mat Bao khong het")
		# chiêu 4: đang có con quay thì ném nó vào con ở xa; chưa có thì bắt con ở xa về
		_sach()
		await _doi_(100)
		nv.position = p0
		var da_ := _quai(p0 + Vector3(2.0, 0, 0))
		await _doi_(4)
		nv.khoa = da_
		_ra(0)
		await _doi_(45)
		var xa_ := _quai(nv.position + Vector3(8.0, 0, 0))
		xa_.nghi = 9.0
		await _doi_(2)
		nv.khoa = xa_
		var m0: float = da_.mau
		_ra(3)
		await _doi_(75)
		_soat(xa_.mau < 9999999.0, "Buong Tay nem khong trung con o xa")
		_soat((m0 - da_.mau) / don_vi > 2.0 and da_.position.distance_to(nv.position) > 4.0, "con bi nem khong bay di (%.1f m)" % da_.position.distance_to(nv.position))
		_sach()
		await _doi_(100)
		nv.position = p0
		xa_ = _quai(p0 + Vector3(9.0, 0, 0))
		await _doi_(4)
		nv.khoa = xa_
		_ra(3)
		await _doi_(120)
		_soat(mx.quay_quanh(xa_) and xa_.position.distance_to(nv.position) < 3.6, "xoay nho khong loi ve")
		# chiêu 5: cuốn lên thật rồi rơi xuống; đông thì mỗi con ăn đau hơn; mạnh nhất bộ
		var nam := []
		for so_con: int in [1, 5]:
			_sach()
			await _doi_(100)
			nv.position = p0
			var ds := []
			for i in so_con:
				ds.append(_quai(p0 + Vector3(2.2 + 0.5 * i, 0, 1.2 * (i % 3) - 1.2)))
			await _doi_(4)
			nv.khoa = ds[0]
			_ra(4)
			var len_ := 0.0
			for i in 170:
				await _doi_(1)
				len_ = maxf(len_, ds[-1].cao)
			_soat(len_ > 0.9, "Loc khong cuon len (%.1f)" % len_)
			_soat(mx.so_con() == 0 and ds[-1].cao < 0.1, "het Loc ma quai con lo lung")
			nam.append(ds.reduce(func(s: float, q: Node3D) -> float: return s + (9999999.0 - q.mau) / don_vi, 0.0) / ds.size())
		_soat(nam[1] > nam[0] * 1.12, "Loc dong quai khong manh hon %s" % [nam])
		for k: int in [0, 1, 3]:
			_sach()
			await _doi_(100)
			nv.position = p0
			var q := _quai(p0 + Vector3(2.4, 0, 0))
			await _doi_(4)
			nv.khoa = q
			_ra(k)
			await _doi_(110)
			var m: float = (9999999.0 - q.mau) / don_vi
			print("   chieu %d: %.1f, chieu 5: %.1f, dong quai %.1f" % [k + 1, m, nam[0], nam[1]])
			_soat(m < nam[0], "chieu 5 khong manh nhat (chieu %d)" % (k + 1))
		# J ba nhát thì cuốn; đổi nhân vật giữa lúc quái đang quay thì tha hết
		_sach()
		await _doi_(100)
		nv.position = p0
		var j := _quai(p0 + Vector3(1.8, 0, 0))
		await _doi_(4)
		nv.khoa = j
		var cuon_ := false
		for i in 150:
			if i % 6 == 0:
				nv.cho_bam = "chem"
				nv.gio_bam = 0.3
			await _doi_(1)
			cuon_ = cuon_ or mx.quay_quanh(j)
		_soat(cuon_, "J lien tiep khong cuon quai")
		nv.cho_bam = ""
		await _doi_(80)
		_ra(4)
		await _doi_(60)
		_soat(mx.loc > 0.0 and mx.quay_quanh(j), "Loc khong cuon con dang quay")
		nv._doi(nv.THUONG)
		nv._nap_hinh("tho_riu")
		await _doi_(60)
		_soat(nv.mat_xoay == null and j.cao < 0.1 and nv.buff_j == null, "doi nhan vat ma xoay con theo")
		nv._nap_hinh(bo)
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "tieu":
		nv.bao_them = -99999
		nv.bao_kich = -9999
		nv.bat_tu = 9999.0
		var ht: Node3D = nv.hoi_tieu
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)]
		_soat(ht != null, "khong co hoi tieu")
		# mỗi chiêu 1, 2 bấm LẺ, không có phi tiêu nào sẵn, vẫn phải trọn một đòn
		_sach()
		nv.position = p0
		var a := _quai(p0 + Vector3(5, 0, 0))
		var ke := _quai(p0 + Vector3(5, 0, 1.4))
		for q: Node3D in [a, ke]:
			q.nghi = 9.0
		await _doi_(4)
		nv.khoa = a
		var m: float = a.mau
		var mk: float = ke.mau
		_ra(0)
		await _doi_(100)
		print("   chieu 1 bam le: %.1f suc danh" % ((m - a.mau) / don_vi))
		_soat(m - a.mau > don_vi * 2.8, "Ghim Lua bam le yeu (%.1f)" % ((m - a.mau) / don_vi))
		_soat(ke.mau < mk, "Ghim Lua no khong lan sang con dung canh")
		_soat(ht.so_cam() == 2, "Ghim Lua de lai %d phi tieu" % ht.so_cam())
		_sach()
		nv.position = p0
		var bay: Array[Node3D] = []
		for z: float in [-2.6, -1.3, 0.0, 1.3, 2.6]:
			bay.append(_quai(p0 + Vector3(5, 0, z)))
			bay[-1].nghi = 9.0
		await _doi_(4)
		nv.khoa = bay[2]
		var truoc_: Array = bay.map(func(q: Node3D) -> float: return q.mau)
		_ra(1)
		await _doi_(100)
		var mat_: Array = range(5).map(func(i: int) -> float: return snappedf((truoc_[i] - bay[i].mau) / don_vi, 0.1))
		print("   chieu 2 bam le, nam con dan ngang: ", mat_)
		_soat(mat_.min() > 0.7, "Nam Nga Cung Ve sot con: %s" % [mat_])
		_soat(mat_[2] > 1.7, "Nam Nga Cung Ve: con giua khong an du hai luot (%.1f)" % mat_[2])
		_soat(ht.tieu.is_empty(), "phi tieu xoe ra ma khong ve (%d)" % ht.tieu.size())
		# có cái cắm sẵn thì chiêu 2 kéo về cùng, đau hơn
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(5, 0, 0))
		a.nghi = 9.0
		await _doi_(4)
		for i in 4:
			ht.nem(null, p0 + Vector3(8, 0, -0.6 + 0.4 * i), 0.0)
		await _doi_(40)
		nv.khoa = a
		m = a.mau
		_ra(1)
		await _doi_(100)
		_soat(m - a.mau > don_vi * (mat_[2] + 0.8), "keo them bon phi tieu ma khong dau hon (%.1f)" % ((m - a.mau) / don_vi))
		_soat(ht.tieu.is_empty(), "goi ve ma con %d phi tieu" % ht.tieu.size())
		_soat(ht.nhat == 4, "keo bon phi tieu duoi dat ve ma tinh %d" % ht.nhat)      # năm cái vừa ném tự về, không tính
		# không có quái nào: ném vào khoảng không, vẫn về hết, không lỗi
		_sach()
		await _doi_(5)
		_ra(0)
		await _doi_(110)
		_ra(1)
		await _doi_(100)
		_soat(ht.tieu.is_empty(), "nem khong ai trung ma phi tieu con ngoai kia")
		# con không nằm giữa đường thì không trúng
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(4, 0, 0))
		var b := _quai(p0 + Vector3(0, 0, 5))
		for q: Node3D in [a, b]:
			q.nghi = 9.0
		await _doi_(3)
		ht.nem(null, p0 + Vector3(7, 0, 0), 0.0)
		await _doi_(40)
		m = a.mau
		var mb: float = b.mau
		ht.goi_ve(0.9)
		await _doi_(45)
		_soat(a.mau < m and b.mau == mb, "goi ve trung sai con")
		# đứng sát phi tiêu đang cắm thì bỏng; để lâu thì tự về; không quá TOI_DA
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(6, 0, 0))
		a.nghi = 9.0
		await _doi_(3)
		ht.nem(null, p0 + Vector3(6, 0, 0.6), 0.0)
		await _doi_(30)
		a.position = p0 + Vector3(6, 0, 0)      # nó đã đi về phía mình, đặt lại bên phi tiêu
		m = a.mau
		await _doi_(60)
		_soat(a.mau < m and a.chay_tang > 0, "phi tieu cam khong dot quai dung canh")
		await _doi_(700)
		_soat(ht.tieu.is_empty() and ht.nhat == 0, "cam mai khong tan, hay tan ma van tinh la nhat (%d)" % ht.nhat)
		# đi ngang thì nhặt lên; nhặt càng nhiều chiêu càng đau; lâu không nhặt thêm thì mất
		var don_le := []
		for co_: int in [0, 1, 4, 8]:
			_sach()
			nv.position = p0
			for i in co_:
				ht.nem(null, p0 + Vector3(-4, 0, -0.7 + 0.2 * i), 0.0)
			await _doi_(40)
			_soat(ht.nhat == 0, "phi tieu xa 4 m ma da tu nhat")
			nv.position = p0 + Vector3(-3.2, 0, 0)
			await _doi_(45)
			_soat(ht.nhat == co_ and ht.tieu.is_empty(), "di ngang %d phi tieu ma nhat duoc %d" % [co_, ht.nhat])
			_soat(co_ == 0 or ht.dem_nhat.visible, "nhat duoc ma khong hien so")
			nv.position = p0
			a = _quai(p0 + Vector3(5, 0, 0))
			a.nghi = 9.0
			await _doi_(4)
			nv.khoa = a
			m = a.mau
			_ra(0)
			await _doi_(60)
			don_le.append(snappedf((m - a.mau) / don_vi, 0.01))
		print("   chieu 1 khi nhat 0, 1, 4, 8 phi tieu: ", don_le)
		_soat(don_le[3] > don_le[0] * 1.4 and don_le[2] > don_le[0] * 1.15, "nhat nhieu ma chieu khong manh len")
		_soat(is_equal_approx(ht.nhan_chieu(), 1.64), "tam phi tieu phai la +64%")
		ht.nhat_con = 0.02
		await _doi_(5)
		_soat(ht.nhat == 0 and not ht.dem_nhat.visible, "het gio ma van con manh")
		_sach()
		for i in 14:
			ht.nem(null, p0 + Vector3(3.0 + 0.4 * i, 0, 2), 0.0)
			await _doi_(12)
		await _doi_(50)
		_soat(ht.so() <= ht.TOI_DA, "qua nhieu phi tieu (%d)" % ht.so())
		# J thứ ba để lại một phi tiêu
		_sach()
		ht.nem_them(Vector3.RIGHT)
		await _doi_(40)
		_soat(ht.so_cam() == 1, "J thu ba khong de lai phi tieu")
		# chiêu 3: lúc bật quét quanh người; rồi mỗi đòn J có thêm phi tiêu, đánh J đau hơn hẳn; hết giờ thì thôi
		var suc := []
		for bat: bool in [false, true]:
			_sach()
			nv.position = p0
			a = _quai(p0 + Vector3(3, 0, 0))
			a.nghi = 99.0
			await _doi_(4)
			nv.khoa = a
			m = a.mau
			if bat:
				for i in 2:      # hai cái nằm sẵn dưới đất: bật chiêu 3 thì gọi về, tính là nhặt
					ht.nem(null, p0 + Vector3(-4, 0, i - 0.5), 0.0)
				await _doi_(40)
				_ra(2)
				var bay_ := 0
				for i in 70:
					await _doi_(1)
					bay_ = maxi(bay_, ht.tieu.filter(func(d: Dictionary) -> bool: return d.tu_ve).size())
				_soat(bay_ == 3, "chieu 3 nem %d phi tieu" % bay_)
				_soat(ht.nhat == 2, "chieu 3 khong goi phi tieu duoi dat ve (%d)" % ht.nhat)
				_soat(m - a.mau > don_vi * 0.5, "bat chieu 3 ma khong quet trung con dung gan (%.1f)" % ((m - a.mau) / don_vi))
				_soat(ht.buff > 0.0 and ht.tieu.is_empty(), "vong phi tieu luc bat khong ve")
			a.position = p0 + Vector3(5, 0, 0)
			m = a.mau
			for i in 240:
				nv.cho_bam = "chem"
				nv.gio_bam = 0.3
				await _doi_(1)
			suc.append((m - a.mau) / don_vi / 4.0)
			nv.cho_bam = ""
			await _doi_(60)      # đòn J cuối đánh nốt, khỏi lẫn sang lượt sau
		print("   danh J moi giay: thuong %.2f, dang bat chieu 3 %.2f suc danh" % suc)
		_soat(suc[0] > 0.3, "bai thu khong danh duoc J")
		_soat(suc[1] > suc[0] * 1.4, "bat chieu 3 ma J khong manh hon")
		ht.buff = 0.02
		await _doi_(5)
		_soat(ht.buff <= 0.0 and nv.buff_j == null and not ht.dem.visible, "het gio ma buff con")
		await _doi_(60)
		# chiêu 4: lượn trọn vòng, để lại bốn phi tiêu bốn phía
		_sach()
		nv.position = p0
		a = _quai(p0 + Vector3(6, 0, 0))
		b = _quai(p0 + Vector3(7.5, 0, 1))
		for q: Node3D in [a, b]:
			q.nghi = 9.0
		await _doi_(4)
		nv.khoa = a
		m = a.mau
		mb = b.mau
		_ra(3)
		await _doi_(150)
		_soat(a.mau < m - don_vi and b.mau < mb - don_vi, "Tron Mot Vong khong trung ca bay")
		_soat(ht.so_cam() == 4, "Tron Mot Vong de lai %d phi tieu" % ht.so_cam())
		# chiêu 5: có sẵn nhiều phi tiêu thì đau hơn; nổ xong cắm lại quanh đó
		var dau := []
		for co_: int in [0, 8]:
			_sach()
			nv.position = p0
			a = _quai(p0 + Vector3(5, 0, 0))
			a.nghi = 9.0
			await _doi_(4)
			for i in co_:
				ht.nem(null, p0 + Vector3(-4, 0, -4 + i), 0.0)
			await _doi_(40)
			nv.khoa = a
			m = a.mau
			_ra(4)
			await _doi_(75)
			dau.append((m - a.mau) / don_vi)
			await _doi_(40)
			_soat(ht.so_cam() + maxi(ht.nhat - co_, 0) >= 6, "chieu 5 xong khong cam lai (%d)" % ht.so_cam())      # cái rơi sát chân thì được nhặt luôn
		print("   chieu 5: khong co san %.1f, co san tam %.1f" % dau)
		_soat(dau[1] > dau[0] * 1.35, "nhieu phi tieu ma khong dau hon")
		# đang bay lên vây mà đổi nhân vật
		_ra(4)
		await _doi_(25)
		nv._doi(nv.THUONG)
		nv._nap_hinh("tho_riu")
		await _doi_(60)
		_soat(nv.hoi_tieu == null, "doi nhan vat ma con hoi tieu")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "dan" and nv.day_dan == null:      # bản "nối dây" đang cất kho
		xong_rieng = false
		nv.bao_them = -99999
		nv.bao_kich = -9999
		nv.bat_tu = 9999.0
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)] * 0.75      # con "ma" kháng 25% sát thương phép
		# bốn chiêu đánh bấm lẻ: [con chính, con cạnh, nổ muộn nhất sau mấy giây]
		var can := {0: [4.5, 0.0, 1.0], 1: [1.5, 1.5, 1.0], 3: [4.0, 4.0, 1.0], 4: [6.5, 6.5, 1.0]}
		var le := {}
		for k: int in can:
			_sach()
			nv.position = p0
			nv._quay(Vector2.RIGHT)
			var a := _quai(p0 + Vector3(5.0, 0, 0))
			var ke := _quai(p0 + Vector3(6.0, 0, 0.8))
			await _doi_(4)
			nv.khoa = a
			var m: float = a.mau
			var mk: float = ke.mau
			nv.khien = 0.0
			_ra(k)
			var no := -1
			var kh := 0.0
			var dung_yen := true
			for i in 330:
				for q: Node3D in [a, ke]:
					q.nghi = 9.0
				await physics_frame
				if no < 0 and a.mau < m:
					no = i
				kh = maxf(kh, nv.khien)
				dung_yen = dung_yen and Vector2(nv.position.x - p0.x, nv.position.z - p0.z).length() < 0.3
			le[k] = (m - a.mau) / don_vi
			print("   chieu %d: con chinh %.1f, con canh %.1f suc danh, no sau %.2f giay, khien %.0f%%" % [k + 1, le[k], (mk - ke.mau) / don_vi, no / 60.0, kh / nv.mau_toi_da * 100.0])
			_soat(le[k] > can[k][0], "chieu %d bam le yeu (%.1f)" % [k + 1, le[k]])
			_soat((mk - ke.mau) / don_vi > can[k][1] or k == 0, "chieu %d khong trung con canh (%.1f)" % [k + 1, (mk - ke.mau) / don_vi])
			_soat(no >= 0 and no < can[k][2] * 60.0, "chieu %d no cham (%d nhip)" % [k + 1, no])
			_soat(dung_yen, "chieu %d vua danh vua luot" % (k + 1))
			_soat(a.visible and ke.visible and a.mang <= 0.0 and a.cao < 0.05, "chieu %d xong ma quai con an hay lo lung" % (k + 1))
			_soat((nv.get_meta("ve_dan_da") as Node3D).not_.is_empty(), "chieu %d xong ma not da con (%d)" % [k + 1, (nv.get_meta("ve_dan_da") as Node3D).not_.size()])
		_soat(le[4] > maxf(le[0], maxf(le[1], le[3])), "chieu 5 khong phai manh nhat")
		# khuông nhạc: đỡ bớt, đánh thì nốt bay kèm, bị đánh thì ném trả, bấm lại thì khuông mới còn nguyên, hết giờ nổ
		_sach()
		nv.position = p0
		nv.mau = nv.mau_toi_da
		var b := _quai(p0 + Vector3(1.8, 0, 0))
		await _doi_(4)
		nv.khoa = b
		_ra(2)
		for i in 70:
			b.nghi = 9.0
			await physics_frame
		var V: Node3D = (nv.get_meta("ve_dan_da") as Node3D)
		_soat(V.not_.size() == 6, "khuong nhac co %d not" % V.not_.size())
		_soat(b.khieu > 0.0 and nv.khien > nv.mau_toi_da * 0.2, "Khuong Nhac Da khong khieu khich hoac khong co khien")
		b.khieu = 0.0
		_soat(is_equal_approx(nv.buff_j.do_nuoc(100.0), 65.0), "khuong khong do bot")
		var m3: float = b.mau
		nv.bat_tu = 0.0
		nv.trung_don(100.0, Vector3.ZERO, b)
		for i in 30:
			nv.bat_tu = 9999.0
			b.nghi = 9.0
			await physics_frame
		_soat(b.mau < m3 - don_vi * 0.7, "bi danh ma not da khong nem tra")
		b.position = nv.position + Vector3(1.8, 0, 0)
		await _doi_(3)
		var tinh := {"n": 0}
		var ban0: int = V.not_.size()
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		for i in 40:
			await physics_frame
			tinh.n = maxi(tinh.n, V.not_.size() - ban0)
		_soat(tinh.n > 0, "danh J ma khong co not da bay kem")
		nv._doi(nv.THUONG)
		_ra(2)
		for i in 60:
			b.nghi = 9.0
			await physics_frame
		_soat(V.not_.size() == 6 and is_instance_valid(nv.buff_j), "bam lai chieu 3 thi khuong sai (%d)" % V.not_.size())
		m3 = b.mau
		for i in 640:
			b.nghi = 9.0
			b.position = nv.position + Vector3(1.8, 0, 0)
			await physics_frame
		_soat(m3 - b.mau > don_vi * 1.4 and not is_instance_valid(nv.buff_j) and V.not_.is_empty(), "het gio khuong khong no (%.1f)" % ((m3 - b.mau) / don_vi))
		# đứng trong khuông mà đổi nhân vật: đá mất ngay
		_ra(2)
		await _doi_(60)
		nv._nap_hinh("kim_kiem")
		await _doi_(5)
		_soat(V.not_.is_empty() and not is_instance_valid(nv.buff_j), "doi nhan vat ma khuong nhac con")
		nv._nap_hinh(bo)
		# chiêu 4, 5 đang chạy mà đổi nhân vật: quái không kẹt trong chuông, trên đàn, không bị ẩn luôn
		for k: int in [3, 4]:
			for sau: int in [45, 152]:
				_sach()
				nv.position = p0
				nv._quay(Vector2.RIGHT)
				b = _quai(p0 + Vector3(4.0, 0, 0))
				await _doi_(4)
				nv.khoa = b
				_ra(k)
				await _doi_(sau)
				nv._nap_hinh("kim_kiem")
				await _doi_(260)
				_soat(b.visible and b.mang <= 0.0 and b.cao < 0.05, "chieu %d doi nhan vat luc %d ma quai ket" % [k + 1, sau])
				nv._nap_hinh(bo)
		# nút chiêu bị xoá ngang lúc bầy quái đang nằm dưới tay: quái hiện lại, đá dọn sạch
		_sach()
		nv.position = p0
		b = _quai(p0 + Vector3(4.0, 0, 0))
		await _doi_(4)
		nv.khoa = b
		_ra(4)
		for i in 300:
			await physics_frame
			if not b.visible:
				break
		_soat(not b.visible, "chieu 5 giang tay ma quai khong nam duoi tay")
		V = (nv.get_meta("ve_dan_da") as Node3D)
		for x in nv.tran.get_children():
			if x.get_script() and "/chieu_" in x.get_script().resource_path:
				x.queue_free()
		await _doi_(6)
		_soat(b.visible and V.not_.is_empty(), "chieu 5 bi xoa ngang ma quai con an")
		await _doi_(60)
		_soat(b.mang <= 0.0 and b.cao < 0.05, "chieu 5 bi xoa ngang ma quai con lo lung")
		nv._nap_hinh("kim_kiem")
		await _doi_(560)
		_soat(not is_instance_valid(V), "doi nhan vat lau roi ma da chua don")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true
	if phai == "dan" and nv.day_dan != null:      # chỉ chạy khi bật lại bản nối dây (DAN_BAN2)
		nv.bao_them = -99999
		nv.bao_kich = -9999
		nv.bat_tu = 9999.0
		var dd: Node3D = nv.day_dan
		var don_vi: float = TV.chi_so()[nv.loai_dam(0)] * 0.75      # con "ma" kháng 25% sát thương phép
		_soat(dd != null, "khong co day dan")
		# bốn chiêu đánh bấm LẺ: con chính, con đứng cạnh, rồi lúc chỉ có một con
		var can := {0: [2.8, 1.2, 4.2], 1: [2.8, 2.8, 2.8], 3: [3.3, 3.3, 3.3], 4: [5.8, 5.8, 5.8]}
		for k: int in can:
			for hai: bool in [true, false]:
				_sach()
				nv.position = p0
				var a := _quai(p0 + Vector3(6.0, 0, 0))
				var ke := _quai(p0 + (Vector3(7.3, 0, 0.6) if hai else Vector3(-40, 0, 0)))
				for q: Node3D in [a, ke]:
					q.nghi = 9.0
				await _doi_(4)
				nv.khoa = a
				var m: float = a.mau
				var mk: float = ke.mau
				_ra(k)
				await _doi_(110)
				var x: float = (m - a.mau) / don_vi
				var y: float = (mk - ke.mau) / don_vi
				print("   chieu %d bam le%s: con chinh %.1f, con canh %.1f suc danh, buoc %d con" % [k + 1, "" if hai else " (mot con)", x, y, dd.so_con()])
				_soat(x > can[k][0 if hai else 2], "chieu %d bam le yeu (%.1f)" % [k + 1, x])
				_soat(not hai or y > can[k][1], "chieu %d khong trung con canh (%.1f)" % [k + 1, y])
				_soat(dd.so_con() == (2 if hai else 1), "chieu %d khong buoc day (%d)" % [k + 1, dd.so_con()])
				if k == 1:
					_soat(_xa_nguoi(a) < 3.6 and (not hai or _xa_nguoi(ke) < 3.6), "chieu 2 khong giat ve (%.1f)" % _xa_nguoi(a))
					_soat(a.khieu > 0.0 and a.mang <= 0.0, "chieu 2 giat ve ma khong khieu khich, hay con bi mang")
		# đánh J một con thì cả chuỗi đau, người được thêm khiên; con không bị buộc thì không
		_sach()
		nv.position = p0
		var j := _quai(p0 + Vector3(3.0, 0, 0))
		var chuoi := _quai(p0 + Vector3(-6.0, 0, 2.0))
		var ngoai := _quai(p0 + Vector3(-6.0, 0, -3.0))
		for q: Node3D in [j, chuoi, ngoai]:
			q.nghi = 9.0
		await _doi_(3)
		dd.noi(j)
		dd.noi(chuoi)
		nv.khoa = j
		var truoc := [j.mau, chuoi.mau, ngoai.mau]
		nv.cho_bam = "chem"
		nv.gio_bam = 0.3
		await _doi_(60)
		var mat_: Array = [(truoc[0] - j.mau) / don_vi, (truoc[1] - chuoi.mau) / don_vi, (truoc[2] - ngoai.mau) / don_vi]
		print("   danh J: trung %.2f, cung chuoi %.2f, ngoai chuoi %.2f" % mat_)
		_soat(mat_[0] > 0.0 and absf(mat_[1] / mat_[0] - dd.LAN) < 0.03, "tieng dan khong chay theo day")
		_soat(mat_[2] == 0.0, "con khong bi buoc ma cung dau")
		_soat(nv.khien > 0.0, "danh chuoi ma khong co khien")
		await _doi_(int(dd.T_DAY * 60.0))
		_soat(dd.so_con() == 0, "het gio ma day con")
		# buff: ai đánh mình thì vòng âm hất ra, J đánh ai cũng buộc dây, chuỗi đau hơn
		_sach()
		nv.position = p0
		var b := _quai(p0 + Vector3(2.0, 0, 0))
		b.nghi = 9.0
		await _doi_(3)
		_ra(2)
		await _doi_(50)
		_soat(dd.lan > dd.LAN and nv.khien > nv.mau_toi_da * 0.25, "chieu 3 khong bat (%.2f)" % dd.lan)
		b.position = p0 + Vector3(2.0, 0, 0)
		var mb: float = b.mau
		var mn: float = nv.mau
		nv.bat_tu = 0.0
		nv.trung_don(20.0, Vector3.ZERO, b)
		nv.bat_tu = 9999.0
		_soat(b.mau < mb - don_vi * 0.7 and is_equal_approx(nv.mau, mn), "bi danh ma vong am khong hat, hay khien khong do")
		await _doi_(620)
		_soat(not is_instance_valid(nv.buff_j) and is_equal_approx(dd.lan, dd.LAN), "chieu 3 khong tat")
		# giật dây giữa chừng mà đổi nhân vật: quái phải được thả ra
		_sach()
		nv.position = p0
		var c := _quai(p0 + Vector3(8.0, 0, 0))
		c.nghi = 9.0
		await _doi_(3)
		nv.khoa = c
		_ra(1)
		await _doi_(20)
		nv._nap_hinh("kim_kiem")
		await _doi_(90)
		_soat(nv.day_dan == null and c.mang <= 0.0, "doi nhan vat ma day con giu quai")
		nv._nap_hinh(bo)
		nv.bao_them = 0
		nv.bat_tu = 0.0
		xong_rieng = true


func _xa_nguoi(q: Node3D) -> float:
	return Vector2(q.position.x - nv.position.x, q.position.z - nv.position.z).length()


## Giữ một phím đi trong n khung.
func _chay_bo(k: Key, n: int) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)
		await _doi_(n if b else 2)


func _sach_bot() -> void:
	nv.hoi_tho.tan_het()
	nv.hoi_tho.kho = nv.hoi_tho.KHO
	nv.hoi_tho.cho_hoi = 0.0


func g_het(n: CharacterBody3D) -> bool:
	return n.get_meta("ve_cung_doc").dan_.is_empty()
