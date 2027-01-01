extends "res://chien_dau/chieu_moi_giao_chung.gd"
## BẢN CẤT KHO 31/12/2026: bộ bồ công anh, tên bay thẳng (CUNG_BAN3 trong kho_chieu_moi.gd). Người dùng thay bằng bộ mộc độc cung chung cho nam nữ.
## Truy Phong Trại (Mộc), nam nữ chung: đánh xa cả bốn chiêu, tên luôn bay thẳng (người dùng chốt 31/12/2026: bắn liên thanh, bắn xuyên, không bay lượn vòng).
## Chiêu nào cũng gieo hạt bồ công anh lên quái (gio_hat_ban3.gd); con nào dính hạt thì đòn J, K sau có thêm tên tìm tới. Hình (cung, tên, mực, hạt) do ve_cung.gd vẽ.
## 1 bốn mũi liền tay vào một con, mũi thứ năm xuyên qua trúng cả con phía sau · 2 một mũi xuyên cả hàng, con trúng bị choáng, vệt xuyên nổ thêm lần nữa
## 3 (buff) ba mũi tên chờ sau lưng, mỗi phát bắn thường phóng ra cả loạt · 4 gió cuốn cả bầy dồn về một phía, đi loạng choạng không đánh được
## 5 (mạnh nhất) bông khổng lồ mọc giữa bầy, vỡ tung, hạt hoá thành tên lao xuống mọi con dính hạt; càng nhiều con dính càng đau
## Bản cũ tên lượn vòng cất kho: chieu_moi_cung_ban2.gd.

const TAM := ["kn_cu_ten", "kn_cu_hat", "kn_cu_la", "kn_cu_tla", "kn_cu_tlon", "kn_cn_vong", "kn_cn_gio", "kn_cn_no", "kn_cn_tnho", "kn_cn_tcuoi"]      # hình của đòn J, K (phep_gio.gd), nạp sẵn
const TT := preload("res://chien_dau/ten_thang.gd")
const VC := preload("res://chien_dau/ve_cung.gd")
const GH := preload("res://chien_dau/gio_hat_ban3.gd")
const NGOC := Color(0.8, 1.0, 0.86)
const T_BUFF := 12.0
const TAM_BAN := 11.0
const TOC := 36.0              # tên bay mấy mét mỗi giây
const NHIP := 0.1               # chiêu 1: bấy lâu một mũi (khớp tay nạp tên trong tu_the_cung.gd)
const DAI_XUYEN := 14.0         # chiêu 2
const RONG_XUYEN := 1.3
const R_GIO := 4.2              # chiêu 4
const T_GIO := 0.75
const R_BONG := 4.2             # chiêu 5

var gh: Node3D
var ve: Node3D
var bi_cuon: Array = []             # chiêu 4: {q, tu, toi}
var tam_gio := Vector3.ZERO
var gom := Vector3.ZERO
var bat_gio := -1.0


func _init() -> void:
	mau_vai = LUC
	# khung người: tu_the_cung.gd; dong_tac chỉ còn để phòng khi thiếu bảng ấy
	dong_tac = [[[J, -99, 99, 1.25]], [[JJ, -99, 99, 1.2]], [[HAT, -99, 99, 1.35]], [[K, -99, 99, 1.15]], [[JJJ, -99, 99, 1.1]]]
	nghi = [0.66, 0.4, 0.2, 0.3, 0.35]      # chiêu 1 đứng bắn hết loạt mới đi được
	dai_tong = [2.0, 6.0, 1.0, 3.0, 4.0]


func _ready() -> void:
	ve = VC.lay_ve(nguoi)
	super()
	gh = GH.lay(nguoi, sat)


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)


func _lam(_delta: float) -> void:
	if so == 3:
		_cuon()
	if so >= 3 and not da.has("thoi_nhin") and t > tc + (1.1 if so == 3 else 1.9):
		da["thoi_nhin"] = true
		_nhin(Vector3.ZERO)


func _tay_cung() -> Vector3:
	return nguoi.position + huong * 0.55 + Vector3(0, 1.0 + cao, 0)


## Chỗ tay cầm cung trên hình, để đặt bóng cung và gió tụ.
func _tay_ve() -> Vector3:
	return nguoi.position + huong * 0.7 + Vector3(0, 1.45 + cao, 0)


## Có nét xuyên riêng rồi, tắt chớp xanh chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


func _dinh() -> Array:
	return gh.con_dinh() if is_instance_valid(gh) and not gh.tan_roi else []


func _truoc(_cach: float) -> void:
	if so == 2:
		pass
	elif so == 4:
		_hen(maxf(tc - 0.42, 0.0), func() -> void:
			var h := (huong + Vector3(0, 1.5, 0)).normalized()
			ve.tu(_tay_ve() + Vector3(0, 0.4, 0), h, 0.4, 1.4)
			ve.cung_bong(_tay_ve() + Vector3(0, 0.35, 0), h, true, 0.42, 0.45))
	else:
		_hen(maxf(tc - 0.26, 0.0), func() -> void:
			ve.tu(_tay_ve(), huong, 0.25, 1.0 if so < 2 else 1.3)
			ve.cung_bong(_tay_ve(), huong, so in [1, 3], 0.26, 0.28 if so != 1 else 0.4))
	if so >= 3:
		_nhin(huong * (1.4 if mat == "trai" else 2.0) + Vector3(0, 0, -1.0 if so == 4 else 0.0))


func _gieo(q: Node3D) -> void:
	if not is_instance_valid(gh) or gh.tan_roi:
		if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau:
			return
		gh = GH.lay(nguoi, sat)
	gh.bam(q)
	for i in 2:
		ve.hat_bay(q.position + Vector3(randf_range(-0.3, 0.3), 0.9, 0.15), Vector3(randf_range(-1.2, 1.2), randf_range(1.0, 2.0), 0), 0.9)


func _vong_song(p: Vector3, r: float, _mau: Color, giay := 0.3) -> void:
	ve.vong(MatCao.san(p), r, giay + 0.1)


func _thang(tu_: Vector3, q: Node3D, cuoi_: Vector3, them: Dictionary) -> void:
	var e := {"giay": maxf(tu_.distance_to(cuoi_) / TOC, 0.05)}
	e.merge(them, true)
	TT.ban(ve, tu_, q, cuoi_, e)


func _huong_toi(q: Node3D) -> Vector3:
	var w := _phang(q.position - nguoi.position) if q else huong
	return w.normalized() if w.length() > 0.3 else huong


## Quái nằm trên đường thẳng từ người theo h, dài `dai_` mét, rộng mỗi bên `rong` mét: [[quãng, quái], ...] gần trước.
func _tren_vach(h: Vector3, dai_: float, rong: float) -> Array:
	var ra: Array = []
	for q: Node3D in _quai():
		var w := _phang(q.position - nguoi.position)
		var d := w.dot(h)
		if d > -0.3 and d <= dai_ and (w - h * d).length() <= rong:
			ra.append([maxf(d, 0.0), q])
	ra.sort_custom(func(x: Array, y: Array) -> bool: return x[0] < y[0])
	return ra


# ---------------- 1. Bắn Liên Thanh: bốn mũi nhanh vào một con, mũi thứ năm lớn xuyên qua nó

func _chieu_1() -> void:
	for i in 4:
		_hen(NHIP * i, _mui_nhanh.bind(i))
	_hen(NHIP * 5.0 - 0.18, func() -> void: ve.tu(_tay_ve(), huong, 0.18, 0.9))
	_hen(NHIP * 5.0, _mui_chot)


func _mui_nhanh(i: int) -> void:
	var q := _con_don(TAM_BAN)
	var h := _huong_toi(q)
	var tay := _tay_ve() + Vector3(0, [0.1, -0.12, 0.16, -0.04][i], 0)
	ve.buong(tay, h, 0.55)
	var cuoi_ := q.position + Vector3(0, 0.9, 0) if q else tay + h * 9.0
	_thang(tay, q, cuoi_, {"o": 1, "day": 6.0, "dai": 0.12, "bong": 2, "trung": func(x: Node3D) -> void:
		ve.xuyen(x.position + Vector3(0, 0.85 + randf_range(-0.2, 0.25), 0.3), h, 0.75)
		ve.khi(x.position + Vector3(0, 0.95, 0.3), h, 0.6, 0.18)
		ve.cam_quai(x, h, 0, 1.2)
		tran.rung(0.07)
		_danh(x, 0.35, 0.3)})


func _mui_chot() -> void:
	var q := _con_don(TAM_BAN)
	var h := _huong_toi(q)
	var tay := _tay_ve()
	ve.buong(tay, h, 1.3)
	ve.khi(tay + h * 0.9, h, 1.1, 0.25)
	_thang(tay + h * 1.8, null, tay + h * 12.0 - Vector3(0, 0.4, 0), {"o": 2, "day": 11.0, "dai": 0.2, "bong": 2})
	for x: Array in _tren_vach(h, 11.0, 1.0):
		_hen(x[0] / TOC, _trung_chot.bind(x[1], h, x[1] == q))


func _trung_chot(q: Variant, h: Vector3, chinh: bool) -> void:
	if not _mang_duoc(q):
		return
	var p: Vector3 = q.position + Vector3(0, 0.9, 0.3)
	ve.xuyen(p, h, 1.6 if chinh else 1.0)
	_gieo(q)
	if chinh:
		ve.gay_ten(q)
		ve.sao(p + MAY * 0.5, 0.95, 8, 0.12)
		ve.khi(p + h * 0.7, h, 1.3, 0.3)
		tran.rung(0.22)
		_danh(q, 1.2, 1.0, true)
	else:
		_danh(q, 0.9, 0.5)


# ---------------- 2. Bắn Xuyên: giương lâu, một mũi lớn đâm thủng cả hàng; vệt xuyên nổ lần nữa

func _chieu_2() -> void:
	var q := _con_don(TAM_BAN)
	var h := _huong_toi(q)
	var tay := _tay_ve()
	var cuoi_ := tay + h * DAI_XUYEN - Vector3(0, 0.4, 0)
	tran.rung(0.25)
	ve.buong(tay, h, 1.8)
	_thang(tay + h * 1.8, null, cuoi_, {"o": 2, "day": 15.0, "dai": 0.22, "bong": 3})
	_hen(0.12, ve.vach.bind(tay + h * 0.6, cuoi_, 17.0, 0.6))
	for i in 4:
		_hen(0.03 + 0.075 * i, ve.khi.bind(tay + h * (1.2 + 2.9 * i) - Vector3(0, 0.1 * i, 0), h, 1.5 - 0.2 * i, 0.34))
	for x: Array in _tren_vach(h, DAI_XUYEN, RONG_XUYEN):
		_hen(x[0] / TOC, _trung_xuyen.bind(x[1], h))
	_hen(0.45, _vet_no.bind(tay, h))


func _trung_xuyen(q: Variant, h: Vector3) -> void:
	if not _mang_duoc(q):
		return
	var p: Vector3 = q.position + Vector3(0, 0.9, 0.3)
	ve.xuyen(p, h, 1.5)
	ve.sao(p + MAY * 0.4, 0.7, 4, 0.1)
	tran.rung(0.14)
	_danh(q, 1.6, 1.2, true)
	_choang(q, 1.3)
	_gieo(q)


func _vet_no(tay: Vector3, h: Vector3) -> void:
	tran.rung(0.2)
	for i in 26:      # dọc đường tên bật lên tia và lá
		var p := tay + h * randf_range(1.0, DAI_XUYEN * 0.85)
		ve.tia(p, Vector3(randf_range(-1, 1), randf_range(2.0, 6.0) * (1.0 if i % 3 else -0.6), randf_range(-1, 1)) + h * 2.0, randf_range(0.25, 0.5), randf())
		if i % 4 == 0:
			ve.la(p, h * randf_range(1.0, 3.0) + Vector3(0, randf_range(1.0, 2.5), 0))
	for x: Array in _tren_vach(h, DAI_XUYEN, RONG_XUYEN):
		ve.xuyen(x[1].position + Vector3(0, 0.9, 0.3), Vector3(0.3 * h.x, 1.0, 0), 1.0)
		_danh(x[1], 0.9, 0.3)


# ---------------- 3. Hai Ngón Tay (buff): ba mũi tên xếp sẵn sau lưng; mỗi đòn J, K bắn kèm một loạt tên thẳng

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Hai Ngón Tay", NGOC, 1.2)
	gh = GH.lay(nguoi, sat)
	gh.bat_buff(T_BUFF)
	_vong_song(nguoi.position, 2.8, LUC, 0.35)
	ve.cung_bong(nguoi.position + Vector3(0, 1.5, -0.3), huong, true, 0.4, 0.5)
	ve.tu(nguoi.position + Vector3(0, 1.5, 0), huong, 0.35, 1.5)
	ve.san_ten(T_BUFF)
	var i := 0
	for q: Node3D in _quai():      # mỗi con quanh đây một mũi mang hạt, bắn nối nhau (chỉ gieo hạt, không mất máu)
		if _cach(q, nguoi.position) <= 8.0 and not q.so.has("hien"):
			_hen(0.4 + 0.07 * i, _mui_gieo.bind(q, i))
			i += 1


func _mui_gieo(q: Variant, i: int) -> void:
	if not _mang_duoc(q):
		return
	var tu_: Vector3 = ve.lay_san(i)
	var h := _huong_toi(q)
	ve.khi(tu_ + h * 0.3, h, 0.5, 0.18)
	_thang(tu_, q, q.position + Vector3(0, 0.9, 0), {"o": 0, "day": 5.0, "dai": 0.12, "bong": 1, "trung": func(x: Node3D) -> void:
		ve.xuyen(x.position + Vector3(0, 0.9, 0.3), h, 0.6)
		_gieo(x)})


# ---------------- 4. Gió Đổi Chiều

func _chieu_4() -> void:
	tam_gio = MatCao.san(_cho_danh(6.0))
	gom = MatCao.san(tam_gio + huong * 2.4)
	bat_gio = t
	tran.rung(0.25)
	ve.buong(_tay_ve(), huong, 1.6)
	_thang(_tay_cung(), null, gom + huong * 5.0 + Vector3(0, 1.1, 0), {"o": 2, "day": 15.0, "dai": 0.3, "bong": 2, "giay": 0.36})
	ve.xoay_troi(tam_gio, gom - tam_gio, 2.3, T_GIO)
	for i in 3:
		_hen(0.12 * i, ve.thoi.bind(tam_gio - huong * 3.0, huong, 2.4, 8, 0.6, 13.0))
	for i in 24:
		_hen(0.02 * i, _hat_theo_gio)
	for q: Node3D in _quai():
		if _cach(q, tam_gio) <= R_GIO:
			var a := bi_cuon.size() * 2.4
			bi_cuon.append({"q": q, "tu": q.position, "toi": gom + Vector3(cos(a), 0, sin(a) * 0.7) * 0.45 * sqrt(float(bi_cuon.size()))})
			_danh(q, 1.0, 0.0)
			_gieo(q)
	_hen(T_GIO, _gio_dap)


func _hat_theo_gio() -> void:
	var ng := Vector3(-huong.z, 0, huong.x)
	var p := tam_gio - huong * randf_range(1.0, 4.0) + ng * randf_range(-2.4, 2.4) + Vector3(0, randf_range(0.3, 1.8), 0.1)
	if randf() < 0.5:
		ve.hat_bay(p, huong * randf_range(6.0, 11.0) + Vector3(0, randf_range(0.0, 1.6), 0), randf_range(0.6, 0.9))
	else:
		ve.la(p, huong * randf_range(6.0, 11.0) + Vector3(0, randf_range(0.5, 2.0), 0))


func _cuon() -> void:
	if bat_gio < 0.0 or da.has("dap"):
		return
	var u := clampf((t - bat_gio) / T_GIO, 0.0, 1.0)
	for i in bi_cuon.size():
		var e: Dictionary = bi_cuon[i]
		if _mang_duoc(e.q):
			var p: Vector3 = e.tu.lerp(e.toi, smoothstep(0.0, 1.0, u))
			var ng := Vector3(-huong.z, 0, huong.x) * sin(u * PI) * (0.9 if i % 2 == 0 else -0.9)      # cuốn cong chứ không đi thẳng
			e.q.mang_di(p + ng, sin(u * PI) * 0.8, 14.0 * sin(t * 16.0 + i))


func _gio_dap() -> void:
	da["dap"] = true
	tran.rung(0.32)
	_vong_song(gom, 2.6, LUC, 0.35)
	ve.van(gom + Vector3(0, 0.5, 0.3) + MAY * 0.8, 9, 2.2, 0.36)
	ve.sao(gom + Vector3(0, 0.9, 0.3) + MAY * 0.8, 1.1, 8, 0.14)
	ve.toe(gom + Vector3(0, 0.6, 0.1), 30, 3.5, 9.0, 0.0, 0.5)
	ve.vo_nho(gom + Vector3(0, 1.0, 0.2), 16, 4.0)
	for e: Dictionary in bi_cuon:
		if _mang_duoc(e.q):
			_danh(e.q, 1.7, 0.0, true)
			e.q.tha_ra()
			if e.q.con_song():
				e.q.loang_choang(2.6)


# ---------------- 5. Một Trời Bồ Công Anh

func _chieu_5() -> void:
	var c := MatCao.san(_cho_danh(6.0))
	tam_gio = c
	tran.rung(0.2)
	var h := (huong + Vector3(0, 1.5, 0)).normalized()
	var tay := _tay_cung() + Vector3(0, 0.35, 0)
	ve.buong(tay, h, 1.6)
	_thang(tay, null, tay + h * 13.0, {"o": 2, "day": 13.0, "dai": 0.26, "bong": 2, "giay": 0.34})
	_vong_song(c, R_BONG, LUC, 0.45)
	ve.bong_lon(c + Vector3(0, 0.02, -0.25), 0.95)
	for q: Node3D in _quai():
		if _cach(q, c) <= R_BONG:
			_danh(q, 0.8, 0.0)
			if q.con_song():
				q.troi_chan(2.2)
				ve.troi(q, 2.2)
	_hen(0.95, _vo_tung)


func _vo_tung() -> void:
	tran.rung(0.4)
	var dinh := tam_gio + Vector3(0.25, 3.5, -0.2)
	ve.sao(dinh + MAY * 0.6, 1.8, 8, 0.14)
	ve.toe(dinh, 40, 4.0, 11.0, 0.0, 0.6)
	_vong_song(tam_gio, R_BONG + 0.8, LUC, 0.4)
	for i in 46:
		var a := randf() * TAU
		ve.hat_bay(dinh + (Vector3(cos(a), sin(a) * 0.84, -sin(a) * 0.5)) * randf_range(0.6, 1.5), Vector3(cos(a) * randf_range(3.0, 11.0), sin(a) * 5.0 + 1.0, sin(a * 3.0) * 2.0), randf_range(0.8, 1.5), randf_range(1.0, 1.4))
	for q: Node3D in _vung(tam_gio, R_BONG, 1.6, 2.0, true):
		_gieo(q)
	_hen(0.35, _mua_ten)


func _mua_ten() -> void:
	var ds := _dinh()
	var he := 1.0 + 0.1 * mini(ds.size(), 8)
	for i in ds.size():
		for k in 5:
			_hen(0.1 * k + 0.03 * (i % 4), _mui_roi.bind(ds[i], k, he))
	for i in 10:      # mấy mũi rơi quanh cho dày trời
		var a := randf() * TAU
		_hen(randf() * 0.45, _cam_xuong.bind(tam_gio + Vector3(cos(a), 0, sin(a) * 0.8) * randf_range(1.0, R_BONG), Callable()))


func _mui_roi(q: Variant, k: int, he: float) -> void:
	if not _mang_duoc(q):
		return
	_cam_xuong(q.position + Vector3(randf_range(-0.35, 0.35), 0, randf_range(-0.1, 0.25)), _trung_roi.bind(q, k, he))


func _trung_roi(q: Variant, k: int, he: float) -> void:
	if not _mang_duoc(q):
		return
	ve.xuyen(q.position + Vector3(randf_range(-0.2, 0.2), 0.7, 0.3), Vector3(randf_range(-0.3, 0.3), -1, 0), 0.6 if k < 4 else 1.4)
	if k < 4:
		_ngam_mau(q, 0.75 * he, NGOC)
	else:
		_danh(q, 1.6 * he, 1.0, true)
		tran.rung(0.2)


func _cam_xuong(p: Vector3, toi_noi: Callable) -> void:
	var h := Vector3(randf_range(-0.28, 0.28), -1, 0).normalized()
	var o := 1 if randf() < 0.45 else 0
	var cam := MatCao.san(p) + Vector3(0, 0.05, 0.08)
	_thang(cam - h * 7.5, null, cam, {"o": o, "day": 5.0, "dai": 0.12, "bong": 1, "giay": 0.16, "het": func(x: Vector3) -> void:
		ve.cam_lai(x, h, o, randf_range(0.45, 0.8))
		for i in 4:
			ve.tia(x, Vector3(randf_range(-2.5, 2.5), randf_range(1.5, 4.0), randf_range(-1, 1)), randf_range(0.25, 0.45), randf())
		if toi_noi.is_valid():
			toi_noi.call()})
