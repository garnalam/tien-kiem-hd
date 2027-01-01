extends SceneTree
## Thử quê của 20 nhân vật (nhan_vat/que.gd) và xe đi giữa các vùng (ui/hoi_thoai/di_xe.gd). Chạy song song được:
##   Godot --headless --fixed-fps 60 --path . -s res://tools/_thu_que.gd -- kim | moc | thuy | hoa | tho | xe1 | xe2 | chon
## Thêm "chup <thư mục>" để chụp lúc vừa vào game (bỏ --headless, thêm --rendering-driver vulkan). Có dòng SAI hoặc mã thoát 1 là hỏng.

const QUE := preload("res://nhan_vat/que.gd")
const DX := preload("res://ui/hoi_thoai/di_xe.gd")
const HN := preload("res://ui/than_mat/hoi_nhoc.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const DAU := {"kim": "kim_", "moc": "moc_", "thuy": "thuy_", "hoa": "hoa_", "tho": "tho_"}
var nv: Node
var CC: Node
var sai := 0
var dung_ := 0
var chay_het := false
var chup := ""


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var phan: String = a[0] if a.size() > 0 else "kim"
	if a.size() > 2 and a[1] == "chup":
		chup = a[2]
	for k in [HN, TV, NV]:
		k.nap()
	HN.tep = "user://hoi_nhoc_thu_que_%s.json" % phan
	TV.tep = "user://tu_vi_thu_que_%s.json" % phan
	NV.tep = "user://nhiem_vu_thu_que_%s.json" % phan
	_chay(phan)


func _chay(phan: String) -> void:
	await process_frame
	CC = root.get_node("ChuyenCanh")
	match phan:
		"xe1": await _xe(["kim", "moc", "thuy"])
		"xe2": await _xe(["hoa", "tho"])
		"chon": await _chon_nv()
		_: await _que(phan)
	_kiem("chạy hết phần " + phan, chay_het)
	for t in [HN.tep, TV.tep, NV.tep]:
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


## Đợi tới bản đồ `canh`, màn hình sáng hẳn.
func _den(canh: String) -> bool:
	for i in 900:
		await physics_frame
		if current_scene and current_scene.scene_file_path == canh and not CC.dang:
			break
	if current_scene == null or current_scene.scene_file_path != canh:
		return false
	nv = current_scene.get_node("NhanVat")
	await _cho(6)
	return true


## Đi bộ qua các cổng từ `tu` có tới được `toi` không.
func _di_bo(tu: String, toi: String) -> bool:
	var re := RegEx.create_from_string("(?m)^toi = \"(.+?)\"")
	var qua := {}
	var hang := [tu]
	while not hang.is_empty():
		var c: String = hang.pop_back()
		if c == toi:
			return true
		if not qua.has(c):
			qua[c] = true
			for m in re.search_all(FileAccess.get_file_as_string(c)):
				hang.append(m.get_string(1))
	for n: Dictionary in NV.TUYEN.kim_kiem_nam.NGUOI.values():      # chưa có đường xuống núi: Thẩm Tùng đưa đi
		if n.has("dua") and n.canh == tu:
			return _di_bo(n.dua.canh, toi)
	return false


## Chỗ trống cách `p` 2 m, xa các cổng nhất (lệch bừa có khi rơi trúng cổng rồi bị đưa sang bản đồ khác).
func _xa_cong(p: Vector3) -> Vector3:
	var hay := p
	var diem := -1.0
	for d: Vector3 in [Vector3(2, 0, 0), Vector3(-2, 0, 0), Vector3(0, 0, 2), Vector3(0, 0, -2)]:
		var gan := INF
		for c in current_scene.get_node("Cong").get_children():
			gan = minf(gan, c.global_position.distance_to(p + d))
		if nv.be.trong(p + d) and gan > diem:
			diem = gan
			hay = p + d
	return hay


func _que(vung: String) -> void:
	var ds: Array = load("res://nhan_vat/nhan_vat.gd").BO_HINH.keys()
	_kiem("đủ 20 người có quê", QUE.QUE.size() == 20 and ds.all(func(b: String) -> bool: return QUE.QUE.has(b)))
	ds = ds.filter(func(b: String) -> bool: return b.begins_with(DAU[vung]))
	_kiem("vùng có 4 người", ds.size() == 4)
	for b: String in ds:
		var canh: String = QUE.cua(b)[0]
		_kiem(b + ": quê đúng vùng", DX.vung_cua(canh) == vung)
		_kiem(b + ": bản đồ có tên trên bảng", HN.ten_ban_do(canh) != canh.get_file().get_basename().capitalize())
		CC.bo_hinh = b
		CC.ve_que()
		if not await _den(canh):
			_kiem(b + ": vào game ở quê", false)
			continue
		_kiem(b + ": đúng nhân vật", nv.bo_hinh == b)
		var cho := QUE.cho_dung(nv, b)
		_kiem(b + ": đứng đúng chỗ", NV.may.kich != null or Vector2(nv.position.x - cho.x, nv.position.z - cho.z).length() < 0.5)      # việc đầu mở ngay tại quê thì cảnh diễn tự đặt chỗ đứng
		_kiem(b + ": chỗ đứng trống", nv.be.trong(nv.global_position))
		_kiem(b + ": đi ra được (%d ô)" % nv.be.loang(nv.global_position)[0].size(), nv.be.loang(nv.global_position)[0].size() > 400)
		var gan := INF
		for q in get_nodes_in_group("quai"):
			if not (NV.may.kich != null and q == NV.may.kich.get("bong")):      # cái bóng dạy Thẩm Dạ thì đứng sẵn trước mặt
				gan = minf(gan, q.global_position.distance_to(nv.global_position))
		_kiem(b + ": quái gần nhất cách %.1f" % gan, gan > 7.5)
		var cam: Node3D = current_scene.get_node("MayQuay")
		_kiem(b + ": máy quay ở sẵn chỗ nhân vật", absf(cam.global_position.x - nv.global_position.x) < 6.0)
		if chup != "":
			await _cho(25)
			await RenderingServer.frame_post_draw
			root.get_texture().get_image().save_png("%s/que_%s.png" % [chup, b])
			print("%s\t%s" % [b, HN.ten_ban_do(canh)])
			continue
		await _cho(420)                       # đứng yên 7 giây đầu: không bị kéo sang bản đồ khác, không bị đánh
		if NV.nay().has("dua_toi") and NV.nay().dua_toi[0] != canh:      # việc đầu là chuyện nhớ lại ở nơi khác: tự đưa sang đúng nơi ấy
			_kiem(b + ": được đưa tới chỗ việc đầu", await _den(NV.nay().dua_toi[0]))
			change_scene_to_file("res://canh/trung_chau/cho_dong/cho_dong.tscn")      # người sau có khi quê ở đúng bản đồ này
			await _den("res://canh/trung_chau/cho_dong/cho_dong.tscn")
			continue
		_kiem(b + ": đứng yên thì ở yên", current_scene.scene_file_path == canh and (nv.mau == nv.mau_toi_da or NV.may.kich != null))
		_kiem(b + ": đi bộ tới được chỗ đi xe", _di_bo(canh, DX.NOI[vung][1]))
	if chup == "":
		# gục ở nơi khác thì về quê, giữ đúng người, đầy máu; gục ngay ở quê cũng vậy
		var b: String = ds[0]
		for noi in ["res://canh/trung_chau/quang_truong/quang_truong.tscn", QUE.cua(b)[0]]:
			CC.bo_hinh = b
			change_scene_to_file(noi)
			_kiem("tới " + noi.get_file(), await _den(noi))
			nv.position = _xa_cong(nv.position)
			nv.bat_tu = 0.0
			nv.trung_don(99999.0, Vector3.ZERO)
			_kiem("gục", nv.trang_thai == nv.CHET)
			await _cho(90)
			var bang: Control = nv.bang_hoi_sinh
			_kiem("bảng ghi tên quê: " + bang.cac_cach()[0][3], bang.cac_cach()[0][3] == "Về " + HN.ten_ban_do(QUE.cua(b)[0]))
			bang._chon(0)
			_kiem("về quê", await _den(QUE.cua(b)[0]))
			var cho := QUE.cho_dung(nv, b)
			_kiem("đứng dậy ở quê, đầy máu", nv.trang_thai == nv.THUONG and nv.mau == nv.mau_toi_da and nv.bo_hinh == b and Vector2(nv.position.x - cho.x, nv.position.z - cho.z).length() < 0.6)
	chay_het = true


## Đi thật bằng xe: Kinh Thành -> vùng -> Kinh Thành.
func _xe(vung: Array) -> void:
	CC.bo_hinh = "kim_giao"
	change_scene_to_file(DX.TRAM)
	_kiem("tới Dịch Trạm", await _den(DX.TRAM))
	for v: String in vung:
		await _hoi_nguoi(DX.TRAM)
		_chon("xe:hoi")
		await _doc()
		if not _co("xe:ve_" + v):
			_chon("xe:nua")
			await _doc()
		_chon("xe:ve_" + v)
		await _doc()
		_chon("xe:di_" + v)
		_kiem("xe tới " + v, await _den(DX.NOI[v][1]))
		_kiem(v + ": xuống xe ở chỗ trống", nv.be.trong(nv.global_position) and nv.be.loang(nv.global_position)[0].size() > 400)
		await _cho(120)
		_kiem(v + ": xuống xe rồi không bị kéo đi đâu", current_scene.scene_file_path == DX.NOI[v][1])
		var bang: String = DX.huong_dan(DX.NOI[v][1], "trung_chau")
		_kiem(v + ": bảng nhiệm vụ chỉ người chở: " + bang, bang.begins_with("Đi xe: ") and bang.length() <= 28)
		await _hoi_nguoi(DX.NOI[v][1])
		_chon("xe:hoi")
		await _doc()
		_chon("xe:di_trung_chau")
		_kiem(v + ": về tới Kinh Thành", await _den(DX.TRAM))
		_kiem(v + ": đứng chỗ trống ở Dịch Trạm", nv.be.trong(nv.global_position))
	_kiem("cùng vùng thì không nhắc đi xe", DX.huong_dan(DX.TRAM, "trung_chau") == "" and DX.huong_dan("res://canh/hac_vuc/pho_ma/pho_ma.tscn", "kim") == "")
	_kiem("từ vùng này sang vùng kia cũng chỉ ra chỗ xe", DX.huong_dan("res://canh/tho/cho_gom/cho_gom.tscn", "kim") == "Đi xe ở Đài Tuyển Người")
	chay_het = true


func _hoi() -> Control:
	return nv.be.hud.hoi


func _co(cau: String) -> bool:
	return _hoi().doan.chon.any(func(c: Array) -> bool: return c[2] == cau)


## Đi tới người chở (phải có chỗ đứng đi bộ tới được) rồi mở lời.
func _hoi_nguoi(canh: String) -> void:
	var ten: String = DX.BEN[canh].keys()[0]
	var n: Node3D = current_scene.get_node_or_null(ten)
	_kiem("%s có mặt" % ten, n != null and n.is_in_group("nguoi_cho"))
	_kiem("%s: đứng gần nói chuyện được" % ten, nv.be._toi_duoc(n))
	_hoi().noi(n)
	await _doc()
	_kiem("%s có câu đi xe, còn câu tạm biệt" % ten, _co("xe:hoi") and _hoi().doan.chon[-1][2] == "" and _hoi().doan.chon.size() <= 4)


func _doc() -> void:
	var h := _hoi()
	h.trang = h.doan.loi.size() - 1
	h.chu_hien = 9999.0
	await physics_frame


func _chon(cau: String) -> void:
	for i in _hoi().doan.chon.size():
		if _hoi().doan.chon[i][2] == cau:
			_hoi()._tra_loi(i)
			return
	_kiem("có câu " + cau, false)


## Từ màn hình chọn nhân vật bấm Chọn, như người chơi.
func _chon_nv() -> void:
	for b in ["tho_dan_nu", "thuy_quat_nam"]:
		CC.bo_hinh = b
		change_scene_to_file("res://ui/chon_nv/chon_nv.tscn")
		await _cho(20)
		current_scene._vao_game()
		_kiem(b + ": chọn xong thì vào quê", await _den(QUE.cua(b)[0]) and nv.bo_hinh == b)
	chay_het = true
