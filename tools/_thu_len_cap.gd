extends SceneTree
## Bài thử cấp, kinh nghiệm, điểm tiềm năng, hai loại sát thương (nhan_vat/tu_vi.gd). Chạy:
## godot --headless --fixed-fps 60 --path . -s res://tools/_thu_len_cap.gd -- so      (hoặc: bang; bỏ trống là chạy cả hai)
const TV := preload("res://nhan_vat/tu_vi.gd")
var dat := 0
var hong := 0
var nv: Node3D
var tui: Control

func _initialize() -> void:
	seed(5)
	_chay()

func _kiem(ten: String, dung: bool) -> void:
	if dung:
		dat += 1
	else:
		hong += 1
		print("HỎNG: ", ten)

func _phim(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)
		await process_frame
	await process_frame

func _bam(r: Rect2, shift := false) -> void:
	var p := root.get_final_transform() * r.get_center()
	var m := InputEventMouseMotion.new()
	m.position = p
	m.global_position = p
	Input.parse_input_event(m)
	await process_frame
	for b in [true, false]:
		var e := InputEventMouseButton.new()
		e.button_index = MOUSE_BUTTON_LEFT
		e.position = p
		e.global_position = p
		e.shift_pressed = shift
		e.pressed = b
		Input.parse_input_event(e)
		await process_frame

func _doi(khung: int) -> void:
	for i in khung:
		await physics_frame

func _quai(loai: String, cho: Vector3) -> Node3D:
	var q: Node3D = preload("res://chien_dau/quai.gd").new()
	q.loai = loai
	q.tran = nv.tran
	q.nguoi = nv
	q.position = cho
	nv.tran.add_child(q)
	return q

func _dat_cap(c: int, d := {}) -> void:
	TV.cap = c
	TV.kn = 0
	for l: String in TV.LOAI:
		TV.cong[l] = d.get(l, 0)
	nv.tinh_chi_so()

## Sát thương trung bình của một đòn 1000 lên con quái loại này (tách riêng phần bạo kích).
func _do(loai: String, kieu: String) -> Dictionary:
	var q := _quai(loai, nv.position + Vector3(30, 0, 0))
	var thuong := 0.0
	var chi := 0
	for i in 2000:
		q.mau = 1e6
		q.cao = 0.0
		q.trang_thai = q.DAO
		q.trung_don(1000.0, Vector3.ZERO, false, kieu)
		var m: float = 1e6 - q.mau
		if thuong == 0.0 or m < thuong - 0.5:
			thuong = m
		if m > thuong * 1.2:
			chi += 1
	q.free()
	for c in nv.tran.get_children():
		if c is Label3D:
			c.queue_free()
	await process_frame
	return {"thuong": thuong, "chi": chi / 2000.0}

func _chay() -> void:
	await process_frame
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	while current_scene == null:
		await process_frame
	await _doi(30)
	nv = current_scene.get_node("NhanVat")
	for c in root.find_children("*", "Control", true, false):
		if c.has_method("_ve_tiem_nang"):
			tui = c
	for q in get_nodes_in_group("quai"):
		q.queue_free()
	await _doi(2)
	_kiem("dùng tệp thử, không đụng bản lưu thật", TV.tep == "user://tu_vi_thu.json" and TV.cap == 1)

	var phan := OS.get_cmdline_user_args()
	if phan.is_empty() or "so" in phan:
		await _phan_so()
	if phan.is_empty() or "bang" in phan:
		TV.tep = "user://tu_vi_thu_bang.json"      # hai phần chạy cùng lúc không ghi đè tệp của nhau
		await _phan_bang()
	print("đạt ", dat, ", hỏng ", hong)
	quit(1 if hong > 0 else 0)


func _phan_so() -> void:
	# --- công thức
	_kiem("cấp 1: 1000 máu, 120 công, K 400, kiếm khí 240", nv.mau_toi_da == 1000.0 and nv.mau == 1000.0 and nv.sat_thuong == 120.0 and is_equal_approx(nv.sat_thuong_chieu, 400.0) and nv.sat_kiem_khi == 240.0)
	_dat_cap(20)
	_kiem("cấp 20 chưa cộng: 253 công, 3280 máu, 57 điểm", TV.chi_so().vat_li == 253 and TV.chi_so().mau == 3280 and TV.con_lai() == 57)
	_kiem("cấp 20 dồn lực 424", TV.chi_so({"ngoai": 57}).vat_li == 424)
	_kiem("cấp 20 cân bằng 367 / 4040", TV.chi_so({"ngoai": 38, "the": 19}).vat_li == 367 and TV.chi_so({"ngoai": 38, "the": 19}).mau == 4040)
	_dat_cap(60)
	_kiem("cấp 60: 533 / 8080, dồn lực 1064, trâu bò 12800, 177 điểm", TV.chi_so().phep == 533 and TV.chi_so().mau == 8080 and TV.chi_so({"noi": 177}).phep == 1064 and TV.chi_so({"the": 118}).mau == 12800 and TV.con_lai() == 177)
	_kiem("cấp 60 lên tiếp được", TV.them_kn(TV.can(60)) == 1 and TV.cap == 61)
	_dat_cap(99)
	_kiem("cấp 99 lên 100, phần dư bỏ", TV.them_kn(999999999) == 1 and TV.cap == 100 and TV.kn == 0)
	_kiem("cấp 100: 813 / 12880, dồn lực 1704, trâu bò 24760, 297 điểm", TV.chi_so().phep == 813 and TV.chi_so().mau == 12880 and TV.chi_so({"noi": 297}).phep == 1704 and TV.chi_so({"the": 297}).mau == 24760 and TV.con_lai() == 297)
	_kiem("cấp 100 không lên nữa", TV.them_kn(999999999) == 0 and TV.cap == 100 and TV.phan() == 1.0)
	var tong := [0]
	for c in range(1, 100):
		tong.append(tong[-1] + TV.can(c))
		_kiem("cấp %d cần nhiều hơn cấp trước" % c, c == 1 or TV.can(c) > TV.can(c - 1))
	print("kinh nghiệm: cấp 1 cần ", TV.can(1), ", 2 cần ", TV.can(2), ", tới cấp 5 ", tong[4], ", 20 ", tong[19], ", 30 ", tong[29], ", 60 ", tong[59], ", 100 ", tong[99])
	for v in [[1, "Luyện Khí tầng 1"], [15, "Luyện Khí tầng 9"], [16, "Trúc Cơ sơ kỳ"], [30, "Trúc Cơ hậu kỳ"], [31, "Kim Đan sơ kỳ"], [46, "Nguyên Anh sơ kỳ"], [60, "Nguyên Anh hậu kỳ"], [61, "Hóa Thần sơ kỳ"], [68, "Hóa Thần trung kỳ"], [80, "Hóa Thần hậu kỳ"], [81, "Luyện Hư sơ kỳ"], [100, "Luyện Hư hậu kỳ"]]:
		_kiem("cảnh giới cấp %d" % v[0], TV.canh_gioi(v[0]) == v[1])

	# --- loại sát thương theo phái, tất cả 20 nhân vật
	_dat_cap(10, {"ngoai": 10, "noi": 3})
	for bo: String in nv.BO_HINH:
		nv._nap_hinh(bo)
		var phep := bo.begins_with("thuy") or bo.begins_with("tho_dan")
		_kiem(bo + " đúng loại và đúng công", nv.loai_dam() == ("phep" if phep else "vat_li") and nv.sat_thuong == (192.0 if phep else 213.0))
		for so in 5:
			_kiem("%s chiêu %d có loại" % [bo, so + 1], nv.loai_dam(so) == nv.loai_dam())
		var g := TV.goi_y(bo, 12)
		_kiem(bo + " gợi ý hết 12 điểm vào đúng chỉ số", g.ngoai + g.noi + g.than + g.the == 12 and g[TV.chinh(bo)] == 8 and g.the >= 2)
	nv.he_sat = 1.4
	_kiem("tiếp sức nhân công", is_equal_approx(nv.sat_thuong, TV.chi_so()[nv.loai_dam()] * 1.4))
	nv.tinh_chi_so()
	nv.he_sat = 1.0
	_kiem("hết tiếp sức trả đúng như cũ", nv.sat_thuong == float(TV.chi_so()[nv.loai_dam()]))

	# --- giảm sát thương và bạo kích của quái
	nv._nap_hinh("kim_giao")
	_dat_cap(1)
	for v in [["cua_da", "vat_li", 750.0], ["cua_da", "phep", 1000.0], ["ma", "vat_li", 1000.0], ["ma", "phep", 750.0], ["khi", "", 1000.0]]:
		var d: Dictionary = await _do(v[0], v[1])
		_kiem("%s ăn %s: %.0f" % [v[0], v[1], d.thuong], absf(d.thuong - v[2]) < 1.0)
		_kiem("bạo kích khoảng 5%%: %.3f" % d.chi, absf(d.chi - 0.05) < 0.02)
	var ch: Dictionary = await _do("cua_da", "chuan")
	_kiem("đòn chuẩn trừ đúng số, không bạo kích", ch.thuong == 1000.0 and ch.chi == 0.0)
	_dat_cap(60, {"than": 100})
	var cao: Dictionary = await _do("khi", "vat_li")
	_kiem("100 Thân pháp: bạo kích khoảng 35%%: %.3f" % cao.chi, absf(cao.chi - 0.35) < 0.04)
	# --- dồn hết 297 điểm vào Thân pháp: đánh nhanh gần gấp đôi, đòn J vẫn phải trúng
	_dat_cap(100, {"than": 297})
	for bo: String in nv.BO_HINH:
		nv._nap_hinh(bo)
		nv.tinh_chi_so()
		await _doi(30)
		var q := _quai("khi", nv.position + Vector3(1.6, 0, 0))
		q.mau = 1e7
		nv.huong = "trai"
		nv.hinh.flip_h = true
		await _doi(4)
		nv.bat_tu = 5.0
		await _phim(KEY_J)
		await _doi(75)
		_kiem("%s đánh nhanh nhất vẫn trúng" % bo, is_instance_valid(q) and q.mau < 1e7)
		if is_instance_valid(q):
			q.queue_free()


func _phan_bang() -> void:
	# --- đánh thật bằng phím J tới chết, được kinh nghiệm, lên cấp
	_dat_cap(1)
	nv.mau = 400.0
	nv.noi_luc = 10.0
	var q := _quai("khi", nv.position + Vector3(1.6, 0, 0))
	await _doi(5)
	var nho: float = q.mau
	for i in 60:
		if not is_instance_valid(q) or q.mau <= 0.0:
			break
		nv.bat_tu = 1.0
		await _phim(KEY_J)
		await _doi(12)
	_kiem("J giết được Hầu Yêu %.0f máu, được 40 kinh nghiệm" % nho, nho == 400.0 and TV.kn == 40)
	TV.kn = TV.can(1) - 10
	nv.mau = 400.0
	nv.nhan_kinh_nghiem(60)
	_kiem("lên cấp 2, dư 50, đầy máu và chân khí", TV.cap == 2 and TV.kn == 50 and nv.mau == 1120.0 and nv.mau_toi_da == 1120.0 and nv.noi_luc == nv.noi_luc_toi_da and nv.sat_thuong == 127.0)
	nv.nhan_kinh_nghiem(TV.can(2) + TV.can(3))
	_kiem("nhảy hai cấp một lúc", TV.cap == 4 and TV.con_lai() == 9)
	nv.mau = 0.0
	nv.nhan_kinh_nghiem(TV.can(4))
	_kiem("đã gục mà lên cấp thì không tự sống lại", TV.cap == 5 and nv.mau == 0.0)
	nv.mau = 1.0

	# --- cửa sổ, bấm thật
	_dat_cap(5)
	nv.mau = 500.0
	await _phim(KEY_C)
	_kiem("C mở trang Tiềm Năng, game dừng", tui.mo and tui.trang == tui.TIEM_NANG and paused)
	await _phim(KEY_B)
	_kiem("B chuyển sang túi đồ", tui.mo and tui.trang == tui.TUI_DO)
	await _phim(KEY_C)
	_kiem("C chuyển lại", tui.mo and tui.trang == tui.TIEM_NANG)
	await _bam(tui._o_nut(0, 1))
	await _bam(tui._o_nut(0, 1))
	await _bam(tui._o_nut(3, 1))
	_kiem("thử 2 Ngoại lực, 1 Thể chất, chưa tính thật", tui.thu == {"ngoai": 2, "noi": 0, "than": 0, "the": 1} and TV.con_lai() == 12)
	await _bam(tui._o_nut(0, 0))
	_kiem("bấm trừ lấy lại 1", tui.thu.ngoai == 1)
	await _bam(tui._o_nut(1, 0))
	_kiem("không trừ được xuống dưới 0", tui.thu.noi == 0)
	await _bam(tui._o_lenh(2))
	_kiem("Xác nhận: công 151, máu 1520, máu đang có thêm 40", TV.con_lai() == 10 and nv.sat_thuong == 151.0 and nv.mau_toi_da == 1520.0 and nv.mau == 540.0 and tui._dang_thu() == 0)
	await _bam(tui._o_nut(2, 1), true)
	_kiem("Shift cộng 10", tui.thu.than == 10)
	await _bam(tui._o_nut(2, 1), true)
	_kiem("hết điểm thì không cộng thêm", tui.thu.than == 10)
	await _phim(KEY_ESCAPE)
	await create_timer(0.4).timeout
	_kiem("đóng, game chạy lại", not tui.mo and not paused)
	await _phim(KEY_C)
	_kiem("đóng khi chưa xác nhận thì bỏ điểm thử", tui._dang_thu() == 0 and TV.con_lai() == 10)
	await _bam(tui._o_lenh(0))
	_kiem("Gợi ý chia hết 10 điểm", tui._dang_thu() == 10 and tui.thu.noi == 0)
	await _bam(tui._o_lenh(2))
	_kiem("xác nhận gợi ý", TV.con_lai() == 0)
	await _bam(tui._o_lenh(1))
	_kiem("Tẩy điểm hỏi lại, chưa tẩy", TV.con_lai() == 0 and tui.hoi_tay > 0.0)
	await _bam(tui._o_lenh(1))
	_kiem("bấm lần hai mới tẩy: đủ 12 điểm, chỉ số về gốc", TV.con_lai() == 12 and TV.da_tay == 1 and nv.mau_toi_da == 1480.0 and nv.sat_thuong == 148.0 and nv.mau <= 1480.0)
	_kiem("không nhận quá số điểm hoặc số âm", not TV.xac_nhan({"ngoai": 13}) and not TV.xac_nhan({"ngoai": 13, "noi": -1}) and TV.con_lai() == 12)

	# --- lưu rồi nạp lại
	TV.xac_nhan({"noi": 5, "than": 2})
	TV.kn = 33
	TV.luu()
	TV.cap = 1
	TV.kn = 0
	TV._xoa_diem()
	TV.doc()
	_kiem("lưu và nạp lại đúng", TV.cap == 5 and TV.kn == 33 and TV.cong == {"ngoai": 0, "noi": 5, "than": 2, "the": 0} and TV.da_tay == 1)
	TV.cong.noi = 500
	TV.luu()
	TV.doc()
	_kiem("tệp lưu quá điểm thì trả lại điểm", TV.con_lai() == 12)
	var f := FileAccess.open(TV.tep, FileAccess.WRITE)
	f.store_string("hỏng")
	f.close()
	TV.doc()
	_kiem("tệp hỏng: giữ số đang có, để lại bản hỏng", TV.cap == 5 and FileAccess.file_exists(TV.tep + ".hong"))
	DirAccess.remove_absolute(ProjectSettings.globalize_path(TV.tep))
	DirAccess.remove_absolute(ProjectSettings.globalize_path(TV.tep + ".hong"))
