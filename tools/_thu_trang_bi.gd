extends SceneTree
## Kiểm (không cửa sổ) mặc, tháo, phối lẫn đồ. PHAN=0..3, mỗi phần 5 người.
var t := 0
var loi := 0
var dem := 0
var cham := 0
var ngan := {}
var cao := 0.0
var cam := {}
const TB := preload("res://trang_bi/trang_bi.gd")
const DL := preload("res://trang_bi/du_lieu.gd")
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func kiem(d: bool, s: String) -> void:
	dem += 1
	if not d: loi += 1; print("SAI ", s)
func _tim(ds: Array, ma: String) -> int:
	for i in ds.size():
		if ds[i].get("ma", "") == ma: return i
	return -1
func _process(_d: float) -> bool:
	t += 1
	if t < 5: return false
	var nv: Node = current_scene.get_node("NhanVat")
	var ph := int(OS.get_environment("PHAN"))
	var ds: Array = nv.BO_HINH.keys().slice(ph * 5, ph * 5 + 5)
	var ui: Control
	for c in root.find_children("*", "Control", true, false):
		if c.has_method("_nap_nguoi") and c.has_method("mo_ra"): ui = c
	kiem(ui != null, "khong thay tui do")
	var nho := root.get_node("ChuyenCanh")
	for bo: String in ds:
		kiem(TB.co_do(bo), bo + " khong co do")
		nv._nap_hinh(bo)
		var goc := "res://nhan_vat/%s_di_chuyen_8h.png" % bo
		var anh := func() -> Texture2D: return nv.hinh.material_override.get_shader_parameter("anh")
		kiem(anh.call().resource_path == goc, bo + " bo dau phai dung tam goc")
		var m0: float = nv.mau_toi_da
		var s0: Array = nv.sat_thuong.duplicate() if nv.sat_thuong is Array else [nv.sat_thuong]
		var goc_co: Vector2 = anh.call().get_size()
		var khung := {}
		for dt: String in nv.hinh.sprite_frames.get_animation_names(): khung[dt] = nv.hinh.sprite_frames.get_frame_count(dt)
		ui.mo_ra(); ui._loc(1)
		# mọi món trong túi: có tên, hình, chỉ số, bảng thông tin tính được
		for ma: String in TB.kho(bo):
			var v: Dictionary = TB.mon(bo, ma)
			kiem(v.ten != "" and v.anh != null and not v.cs.is_empty() and v.ta != "" and v.cap >= 1 and ui.PHAM.has(v.pham), bo + " thieu thong tin " + ma)
			var f: Font = ui.get_theme_default_font()      # chữ trong bảng thông tin không được tràn
			var rong := func(chu: String, co: int) -> float: return f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, co).x
			kiem(rong.call(v.ten, ui.CHU.vua(f, v.ten, 24, 278.0)) <= 278.0, bo + " ten tran " + v.ten)
			kiem(rong.call(v.kieu, 12) <= 162.0, bo + " kieu tran " + v.kieu)
			if rong.call(v.ten, 24) > 278.0: ngan[v.ten] = 1
			cao = maxf(cao, 168.0 + v.cs.size() * 20 + 18 + f.get_multiline_string_size(v.ta, HORIZONTAL_ALIGNMENT_LEFT, 278.0, 12).y + 40.0)
		kiem(ui.ds.size() + TB.dang_mac(bo).values().size() - TB.dang_mac(bo).values().count("") == TB.kho(bo).size(), bo + " so mon trong tui")
		# bấm như người chơi: 6 bộ, 6 mũ lệch bộ
		for b in range(1, 7):
			for c: String in ["giap%d" % b, "mu%d" % (b % 6 + 1), "vu_khi%d" % ((b + 1) % 6 + 1)]:
				var i := _tim(ui.ds, c)
				kiem(i >= 0, bo + " khong thay trong tui " + c)
				var g := Time.get_ticks_msec()
				ui._bam("o%d" % i)
				cham = maxi(cham, Time.get_ticks_msec() - g)
				kiem(TB.dang_mac(bo)[TB.o_cua(c)] == c and _tim(ui.ds, c) < 0, bo + " mac " + c)
			var a: Texture2D = anh.call()
			kiem(a is ImageTexture and a.get_size() == Vector2(16 * 144, 15 * 144), bo + " tam ghep %d" % b)
			kiem(nv.hinh.material_override.get_shader_parameter("khoi") is ImageTexture, bo + " khoi")
			kiem(ui.hinh.sprite_frames == nv.hinh.sprite_frames, bo + " hinh trong tui khac ngoai game")
			for dt: String in khung: kiem(nv.hinh.sprite_frames.has_animation(dt) and nv.hinh.sprite_frames.get_frame_count(dt) == khung[dt], bo + " so khung " + dt)
			var s1: Array = nv.sat_thuong if nv.sat_thuong is Array else [nv.sat_thuong]
			kiem(s1[0] > s0[0], bo + " vu khi khong tang suc danh %d" % b)
			kiem(nv.mau_toi_da > m0 - 0.1 or b < 2, bo + " sinh luc khong tang")
		# khung nào cũng phải có hình, chân đúng chỗ
		var w: Image = (anh.call() as ImageTexture).get_image()
		var h0: Image = (load(goc) as Texture2D).get_image()
		if h0.is_compressed(): h0.decompress()
		for r in 15:
			for q in (8 if r in [6, 7, 8, 13, 14] else 16):
				var u := w.get_region(Rect2i(q * 144, r * 144, 144, 144)).get_used_rect()
				kiem(u.size.x > 20 and u.size.y > 45, bo + " khung trong %d:%d" % [r, q])
				if h0.get_size() == w.get_size() and r in [0, 1, 2]:
					var u0 := h0.get_region(Rect2i(q * 144, r * 144, 144, 144)).get_used_rect()
					kiem(absi(u0.end.y - u.end.y) <= 6, bo + " chan lech %d:%d %d %d" % [r, q, u0.end.y, u.end.y])
		# tháo từng ô
		var cu: float = nv.mau_toi_da
		var ta0 := anh.call() as Texture2D
		ui._bam("mac0")
		kiem(TB.dang_mac(bo).vu_khi == "vu_khi0" and ui.mac[0].get("ma", "") == "vu_khi0" and anh.call() != ta0, bo + " cat vu khi thi cam lai cay mon phai")
		for i in range(1, 6):
			if not ui.mac[i].is_empty(): ui._bam("mac%d" % i)
			kiem(ui.mac[i].is_empty(), bo + " thao o %d" % i)
		kiem(TB.tong(bo).values().max() == 0 and nv.mau_toi_da < cu and is_equal_approx(nv.he_giay, 0.96) and nv.he_thu > 1.0, bo + " chi so khi thao het")      # mặc đồ nhập môn là mốc 1.0, trong đó giày vải đã cộng 4%
		kiem(anh.call() is ImageTexture, bo + " ao lot")
		ui._bam("mac0")
		kiem(ui.mac[0].ma == "vu_khi0", bo + " khong duoc di tay khong")
		# mặc lại đồ môn phái thì về đúng tấm gốc
		for ma: String in ["giap0", "mu0", "ngoc1", "giay1", "dai1"]:
			var i := _tim(ui.ds, ma)
			if i >= 0: ui._bam("o%d" % i)
		kiem(anh.call().resource_path == goc and is_equal_approx(nv.mau_toi_da, m0), bo + " mac lai do mon phai")
		kiem((nv.sat_thuong if nv.sat_thuong is Array else [nv.sat_thuong]) == s0, bo + " suc danh ve nhu cu")
		# áo môn phái, chỉ đổi vũ khí: người giữ nguyên từng điểm, chỉ khác ở chỗ có vũ khí
		TB.mac(bo, "vu_khi6"); nv.doi_do()
		kiem(anh.call() is ImageTexture, bo + " chi doi vu khi")
		TB.mac(bo, "vu_khi0"); nv.doi_do()
		# lật trang, đổi thẻ
		ui._loc(0); ui._sang_trang(1); ui._sang_trang(1); ui._sang_trang(-1); ui._loc(2); ui._loc(0)
		# rê vào mọi ô, vẽ bảng
		for k in ui.ds.size(): ui.tro = "o%d" % k; kiem(ui._dang_tro().size() == 3, bo + " bang")
		ui.tro = ""
		# đang mặc đồ thì đánh rồi về dáng đứng vẫn giữ đồ; đổi người rồi quay lại vẫn giữ
		TB.mac(bo, "giap3"); TB.mac(bo, "mu5"); nv.doi_do()
		var truoc: Texture2D = anh.call()
		nv._nap_hinh("kim_giao" if bo != "kim_giao" else "moc_cung"); nv._nap_hinh(bo)
		kiem(TB.dang_mac(bo).giap == "giap3" and anh.call() == truoc, bo + " doi nguoi roi quay lai")
		kiem(nho.trang_bi[bo].mu == "mu5", bo + " giu qua ban do")
		nv._gan_tam(nv.ten_combo, nv.cb.COT, nv.cb.HANG)
		kiem(nv.vl_danh.get_shader_parameter("ao_bac") == 3.0 and nv.vl_danh.get_shader_parameter("ao_cho").get_size() == nv.vl_danh.get_shader_parameter("anh").get_size(), bo + " mau ao don thuong")
		for i in 5:
			nv._gan_tam_kn(i)
			kiem(nv.vl_danh.get_shader_parameter("ao_bac") == 3.0 and nv.vl_danh.get_shader_parameter("ao_cho").get_size() == nv.vl_danh.get_shader_parameter("anh").get_size(), bo + " mau ao chieu %d" % (i + 1))
		kiem(nv.vl_danh.get_shader_parameter("ao_mau").get_size() == Vector2(256, 896), bo + " bang mau")
		for b in [1, 6]:      # vũ khí đang đeo phải cầm trên tay lúc ra đòn
			TB.mac(bo, "vu_khi%d" % b)
			nv._gan_tam(nv.ten_combo, nv.cb.COT, nv.cb.HANG)
			var gt := func(k: String) -> Variant: return nv.vl_danh.get_shader_parameter(k)
			var co_tay: bool = gt.call("tay_o") != Vector2.ZERO
			cam[bo] = co_tay
			if co_tay:
				kiem(gt.call("tay_va").get_size() == gt.call("anh").get_size() and gt.call("tay_o") == gt.call("anh").get_size() / Vector2(nv.cb.COT, nv.cb.HANG), bo + " tam cam vu khi")
				kiem(gt.call("tay_so").get_width() >= 256 and gt.call("tay_so").get_width() >= 2 * nv.cb.COT and gt.call("tay_so").get_height() == nv.cb.HANG + 1, bo + " bang the")
				kiem(gt.call("tay_cay").resource_path.ends_with("cay_%d.png" % b) or gt.call("tay_cay").get_width() < 928, bo + " cay cam tay")
		TB.mac(bo, "vu_khi0")
		nv._gan_tam(nv.ten_combo, nv.cb.COT, nv.cb.HANG)
		kiem(nv.vl_danh.get_shader_parameter("tay_o") == Vector2.ZERO, bo + " vu khi mon phai thi giu cay goc")
		TB.mac(bo, "giap0"); TB.thao(bo, "mu")
		nv._gan_tam(nv.ten_combo, nv.cb.COT, nv.cb.HANG)
		kiem(nv.vl_danh.get_shader_parameter("ao_bac") == 0.0, bo + " mau ao phai ve goc")
		if DL.NGUOI[bo].mu.has(0): TB.mac(bo, "mu0")
		ui.mo = false
	paused = false
	print("KQ trang bi: phan %d, %s, %d muc, sai %d, cham nhat %d ms, bang cao nhat %d, ten phai thu nho %s" % [ph, ds, dem, loi, cham, cao, ngan.keys()])
	print("cam vu khi moi khi ra don: ", cam)
	return true
