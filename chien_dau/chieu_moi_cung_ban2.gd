extends "res://chien_dau/chieu_moi_giao_chung.gd"
## BẢN CẤT KHO (kho_chieu_moi.gd CUNG_BAN2): tên bay lượn vòng (Tên Đi Vòng, Qua Ba Thân Cây). Đang dùng: chieu_moi_cung.gd, tên bay thẳng.
## Truy Phong Trại (Mộc), nam nữ chung: đánh xa cả bốn chiêu. Lối chơi riêng: HỎI GIÓ, theo truyện Thanh Nha (docs/truyen_nhan_vat/vung_moc.md):
## thả hạt bồ công anh xem gió rồi bắn cho tên bay vòng. Chiêu nào cũng gieo hạt lên quái (gio_hat_ban2.gd); con nào dính hạt thì tên sau tự lượn tới (ten_luon.gd).
## 1 tên lượn ra sau lưng rồi mới đâm, hạt bám sang mấy con bên cạnh · 2 một mũi luồn từ con này sang con khác, con nào bị luồn thì choáng
## 3 (buff) mỗi phát bắn thường tách thêm một mũi cho mỗi con dính hạt · 4 gió cuốn cả bầy dồn về một phía, đi loạng choạng không đánh được
## 5 (mạnh nhất) bông khổng lồ mọc giữa bầy, vỡ tung, hạt hoá thành tên lao xuống mọi con dính hạt; càng nhiều con dính càng đau

const TAM := ["kn_cu_ten", "kn_cu_hat", "kn_cu_bnho", "kn_cu_lon", "kn_cu_no", "kn_cu_bao", "kn_cu_xoay", "song",
	"kn_cu_la", "kn_cu_tla", "kn_cu_tlon", "kn_cn_vong", "kn_cn_gio", "kn_cn_no", "kn_cn_tnho", "kn_cn_tcuoi"]
const PG := preload("res://chien_dau/phep_gio.gd")
const TL := preload("res://chien_dau/ten_luon.gd")
const GH := preload("res://chien_dau/gio_hat_ban2.gd")
const NGOC := Color(0.8, 1.0, 0.86)
const T_BUFF := 12.0
const TAM_BAN := 11.0
const SO_LUON := 6              # chiêu 2: luồn qua mấy lần
const R_GIO := 4.2              # chiêu 4
const T_GIO := 0.75
const R_BONG := 4.2             # chiêu 5

var gh: Node3D
var qua := {}                   # chiêu 2: quái -> đã bị luồn mấy lần
var bi_cuon: Array = []             # chiêu 4: {q, tu, toi}
var tam_gio := Vector3.ZERO
var gom := Vector3.ZERO
var bat_gio := -1.0


func _init() -> void:
	mau_vai = LUC
	# khung người: tu_the_cung_ban2.gd; dong_tac chỉ còn để phòng khi thiếu bảng ấy
	dong_tac = [[[J, -99, 99, 1.25]], [[JJ, -99, 99, 1.2]], [[HAT, -99, 99, 1.35]], [[K, -99, 99, 1.15]], [[JJJ, -99, 99, 1.1]]]
	nghi = [0.2, 0.22, 0.2, 0.3, 0.35]
	dai_tong = [2.0, 6.0, 1.0, 3.0, 4.0]


func _ready() -> void:
	super()
	gh = GH.lay(nguoi, sat)


## Lúc giương cung: gió khép lại quanh đầu mũi tên, lá bị hút về tay.
func _truoc(_cach: float) -> void:
	if so in [2, 3]:
		PG.tu_gio(tran, _tay(), huong, tc, 0.9)
	else:
		PG.tu_gio(tran, _tay(), huong, tc, [1.2, 1.1, 1.0, 1.0, 1.6][so])
	if so >= 3:      # hai chiêu rộng: máy quay ngó theo chỗ đánh cho thấy trọn
		_nhin(huong * (1.4 if mat == "trai" else 2.0) + Vector3(0, 0, -1.0 if so == 4 else 0.0))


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


## Thả hạt lên con quái, có mấy hạt bay lên cho thấy.
func _gieo(q: Node3D) -> void:
	if not is_instance_valid(gh) or gh.tan_roi:
		if not is_instance_valid(nguoi) or nguoi.bo_hinh != bo_dau:
			return
		gh = GH.lay(nguoi, sat)
	gh.bam(q)
	for i in 3:
		TL.hat_bay(tran, q.position + Vector3(randf_range(-0.3, 0.3), 0.8, 0.15), Vector3(randf_range(-0.8, 0.8), randf_range(0.6, 1.3), 0), 0.9)


func _dinh() -> Array:
	return gh.con_dinh() if is_instance_valid(gh) and not gh.tan_roi else []


func _luon(tu_: Vector3, q: Node3D, cuoi_: Vector3, ben_: float, vong_: float, sau_: float, co: float, trung_: Callable, het_ := Callable()) -> void:
	var xa := _phang(cuoi_ - tu_).length()
	TL.ban(tran, tu_, q, cuoi_, {"huong": huong, "ben": ben_, "vong": vong_, "sau": sau_, "giay": clampf(xa / 18.0, 0.22, 0.6) + 0.14, "co": co, "trung": trung_, "het": het_})


func _tay() -> Vector3:
	return nguoi.position + huong * 0.6 + Vector3(0, 1.0, 0.05)


## Bông bồ công anh nhỏ nở bung rồi rụng hạt.
func _no_bong(p: Vector3, co: float) -> void:
	var s: Sprite3D = tran.hinh_dong("kn_cu_bnho", 8, 2, 14, 90, 77, Vector2(41, 74), p, 20.0, randf() < 0.5, co, 1.1, 5)
	DUNG_HINH.nen(s, _mat_san())


# ---------------- 1. Tên Đi Vòng

func _chieu_1() -> void:
	PG.pha_ten(tran, _tay(), huong, 1.4, true)
	var q := _con_don(TAM_BAN)
	var cuoi_ := q.position if q else MatCao.san(nguoi.position + huong * 7.0)
	_luon(_tay(), q, cuoi_ + Vector3(0, 0.9, 0), 1.0 if randf() < 0.5 else -1.0, 2.0, 1.9, 1.8, _dam_lung, func(p: Vector3) -> void: _no_bong(MatCao.san(p), 0.7))
	for i in range(mini(_dinh().size(), 6)):      # con nào đang dính hạt sẵn thì cũng có tên tìm tới
		var k: Node3D = _dinh()[i]
		if k != q:
			_luon(_tay(), k, k.position, 1.0 if i % 2 == 0 else -1.0, randf_range(1.3, 2.2), 1.3, 1.2, func(x: Node3D) -> void:
				PG.no_la(tran, x.position + Vector3(0, 0.8, 0.25), 0.7)
				_ngam_mau(x, 0.9, NGOC))


func _dam_lung(q: Node3D) -> void:
	var p := q.position
	tran.rung(0.18)
	PG.no_la(tran, p + Vector3(0, 0.85, 0.3), 1.7, -huong)
	_danh(q, 2.6, 0.5, true)
	_no_bong(p + Vector3(0, 0.1, 0.12), 0.8)
	_vong_song(p, 2.4, LUC, 0.28)
	_gieo(q)
	for k: Node3D in _quai():
		if k != q and _cach(k, p) <= 2.6:
			_gieo(k)
			_ngam_mau(k, 0.4, NGOC)


# ---------------- 2. Qua Ba Thân Cây

func _chieu_2() -> void:
	PG.pha_ten(tran, _tay(), huong, 1.25, true)
	var q := _con_don(TAM_BAN)
	if q:
		_luon(_tay(), q, q.position, 1.0, 1.0, 0.9, 1.6, _qua_than.bind(0, 1.0))
	else:
		_luon(_tay(), null, MatCao.san(nguoi.position + huong * 8.0) + Vector3(0, 0.9, 0), 1.0, 1.6, 0.4, 1.6, Callable())


func _qua_than(q: Node3D, i: int, ben_: float) -> void:
	var p := q.position
	qua[q] = qua.get(q, 0) + 1
	PG.no_la(tran, p + Vector3(0, 0.85, 0.3), 1.1)
	tran.rung(0.1)
	_danh(q, 1.25, 0.5)
	_choang(q, 1.3)
	_gieo(q)
	if i + 1 >= SO_LUON:
		return
	# con tiếp theo: con ít bị luồn nhất, gần nhất; chỉ còn một con thì tên vòng lại chính nó
	var ke: Node3D = null
	var diem := INF
	for k: Node3D in _quai():
		var x := _phang(k.position - p).length()
		if k == q or x > 6.5 or qua.get(k, 0) >= 3 or _phang(k.position - nguoi.position).length() > 15.0:
			continue
		if x + qua.get(k, 0) * 10.0 < diem:
			diem = x + qua.get(k, 0) * 10.0
			ke = k
	if ke == null and q.con_song() and qua[q] < 3:
		ke = q
	if ke:
		_luon(p + Vector3(0, 0.9, 0.05), ke, ke.position, -ben_, 1.1 if ke != q else 1.9, 0.8 if ke != q else 1.6, 1.6, _qua_than.bind(i + 1, -ben_))


# ---------------- 3. Hai Ngón Tay (buff)

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Hai Ngón Tay", NGOC, 1.2)
	gh = GH.lay(nguoi, sat)
	gh.bat_buff(T_BUFF)
	_vong_song(nguoi.position, 2.6, LUC)
	PG.loc(tran, nguoi.position, Vector3(0, 0.4, 0), 0.75, 0.8, -0.3)      # sau lưng, không che người
	for i in 6:
		var a := TAU * i / 6.0
		_no_bong(MatCao.san(nguoi.position + Vector3(cos(a) * 1.5, 0, sin(a) * 1.0)), 0.6)
	for i in 14:
		TL.hat_bay(tran, nguoi.position + Vector3(randf_range(-1.2, 1.2), randf_range(0.4, 1.4), 0.2), huong * randf_range(1.0, 4.0) + Vector3(0, randf_range(0.5, 1.6), 0), randf_range(0.8, 1.4), 1.2)
	for q: Node3D in _quai():      # gió đưa hạt tới mấy con quanh đây
		if _cach(q, nguoi.position) <= 8.0 and not q.so.has("hien"):
			_hen(0.25, _gieo_neu.bind(q))


func _gieo_neu(q: Variant) -> void:
	if _mang_duoc(q):
		_gieo(q)


# ---------------- 4. Gió Đổi Chiều

func _chieu_4() -> void:
	tam_gio = MatCao.san(_cho_danh(6.0))
	gom = MatCao.san(tam_gio + huong * 2.4)
	bat_gio = t
	tran.rung(0.25)
	PG.pha_ten(tran, _tay(), huong, 1.5, true)
	_loc(tam_gio, gom - tam_gio)
	for i in 3:
		_hen(0.14 * i, _luoi_gio.bind(i))
	for i in 26:
		_hen(0.02 * i, _hat_theo_gio)
	for q: Node3D in _quai():
		if _cach(q, tam_gio) <= R_GIO:
			var a := bi_cuon.size() * 2.4
			bi_cuon.append({"q": q, "tu": q.position, "toi": gom + Vector3(cos(a), 0, sin(a) * 0.7) * 0.45 * sqrt(float(bi_cuon.size()))})
			_danh(q, 1.0, 0.0)
			_gieo(q)
	_hen(T_GIO, _gio_dap)


## Cột gió lá quay tròn đi từ chỗ bầy quái tới chỗ dồn, dưới chân là xoáy hạt sát đất.
func _loc(p: Vector3, di_: Vector3) -> void:
	PG.loc(tran, p, di_, T_GIO + 0.1, 1.05)
	var s: Sprite3D = tran.hinh_dong("kn_cu_bao", 7, 5, 34, 224, 136, Vector2(112, 68), p + Vector3(0, 0.25, 0.05), 36.0, huong.x < 0.0, 1.05, 0.95)
	s.material_override.set_shader_parameter("lui", 1.3)
	_nhuom(s, PG.XANH, 0.45)
	s.create_tween().tween_property(s, "position", s.position + di_, T_GIO)


## Lưỡi gió lá trúc quét từ người tới bầy quái.
func _luoi_gio(i: int) -> void:
	var s := PG.hinh(tran, "kn_cn_gio", 5, 3, tam_gio - huong * 2.6 + Vector3(0, 0.5 + 0.35 * i, 0.4), 0.7 + 0.12 * i, 1.0)
	s.flip_h = huong.x > 0.0
	s.create_tween().tween_property(s, "position", s.position + (gom - tam_gio) + huong * 2.2, 0.36).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	PG.chay(s, 8 if i % 2 == 0 else 0, 14 if i % 2 == 0 else 13, 0.4)


func _hat_theo_gio() -> void:
	var ng := Vector3(-huong.z, 0, huong.x)
	var p := tam_gio - huong * randf_range(2.0, 4.0) + ng * randf_range(-3.0, 3.0) + Vector3(0, randf_range(0.3, 1.8), 0.1)
	TL.hat_bay(tran, p, gom - p + Vector3(randf_range(-0.8, 0.8), randf_range(0.5, 1.6), 0), randf_range(0.45, 0.7), 1.2)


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
	_vong_song(gom, 2.6, LUC, 0.3)
	PG.no_la(tran, gom + Vector3(0, 0.9, 0.4), 2.6)
	for e: Dictionary in bi_cuon:
		if _mang_duoc(e.q):
			_danh(e.q, 1.7, 0.0, true)
			e.q.tha_ra()
			if e.q.con_song():
				e.q.loang_choang(2.6)      # hạt bay vào mắt: đi loạng choạng, không ra đòn


# ---------------- 5. Một Trời Bồ Công Anh

func _chieu_5() -> void:
	var c := MatCao.san(_cho_danh(6.0))
	tam_gio = c
	tran.rung(0.2)
	PG.pha_ten(tran, _tay() + Vector3(0, 0.3, 0), (huong + Vector3(0, 1.1, 0)).normalized(), 1.7, true)
	_vong_song(c, R_BONG, LUC, 0.35)
	PG.loc(tran, c, Vector3.ZERO, 0.5, 0.7)
	var s := _tam_hinh("kn_cu_lon", 8, 5, 0, 1.1)
	s.offset = Vector2(174 * 0.5 - 73, 179 * 0.5)
	s.scale *= 0.74
	s.position = c + Vector3(0, 0.02, -0.25)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 12, 0.55).from(0)
	tw.tween_property(s, "frame", 28, 0.4)
	tw.tween_property(s, "frame", 39, 0.45)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)
	for q: Node3D in _quai():
		if _cach(q, c) <= R_BONG:
			_danh(q, 0.8, 0.0)
			if q.con_song():
				q.troi_chan(2.2)
				tran.day_leo(q, 2.2)
	_hen(0.95, _vo_tung)


func _vo_tung() -> void:
	tran.rung(0.4)
	_den(tam_gio + Vector3(0, 3.0, 3.0), 1.2, 9.0, 0.6)
	PG.no_la(tran, tam_gio + Vector3(0, 4.6, 0.5), 4.2)
	for i in 3:
		PG.vong(tran, tam_gio + Vector3(0, 0.35 + 0.5 * i, 0.3), Vector3(0, 1, 0.01), 0.4, 2.1 - 0.35 * i, 0.5 + 0.08 * i, 0.42, 5, 17)
	var s: Sprite3D = tran.hinh_dong("kn_cu_no", 6, 6, 33, 218, 158, Vector2(109, 79), tam_gio + Vector3(0, 0.3, 0.05), 40.0, false, 1.15)
	s.material_override.set_shader_parameter("lui", 1.3)
	_nhuom(s, PG.XANH, 0.3)
	_vong_song(tam_gio, R_BONG + 0.8, LUC, 0.35)
	for i in 40:
		var a := randf() * TAU
		TL.hat_bay(tran, tam_gio + Vector3(cos(a) * 0.9, 3.8 + sin(a) * 0.9, 0.2), Vector3(cos(a) * randf_range(1.5, 6.0), randf_range(0.5, 3.0), sin(a) * 1.5), randf_range(0.6, 1.2), randf_range(1.0, 1.7))
	for q: Node3D in _vung(tam_gio, R_BONG, 1.6, 2.0, true):
		_gieo(q)
	_hen(0.35, _mua_ten)


## Hạt hoá thành tên: mỗi con dính hạt (kể cả con ở xa) lãnh năm mũi, càng nhiều con dính thì mũi nào cũng đau hơn.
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
	PG.no_la(tran, q.position + Vector3(randf_range(-0.2, 0.2), 0.7, 0.3), 0.6 if k < 4 else 1.5)
	if k < 4:
		_ngam_mau(q, 0.75 * he, NGOC)
	else:
		_danh(q, 1.6 * he, 1.0, true)
		tran.rung(0.2)


func _cam_xuong(p: Vector3, toi_noi: Callable) -> void:
	var h := Vector3(randf_range(-0.3, 0.3), -1, 0).normalized()
	var s := TL.hinh_ten(randi() % 8, bo_dau, true)
	tran.add_child(s)
	DUNG_HINH.nen(s, _mat_san())
	var cam := MatCao.san(p) - h * 1.0 + Vector3(0, 0, 0.08)
	s.transform = Transform3D(TL.huong_theo(h, 1.05), cam - h * 6.5)
	var tw := s.create_tween()
	tw.tween_property(s, "position", cam, 0.16)
	if toi_noi.is_valid():
		tw.tween_callback(toi_noi)
	tw.tween_interval(0.25)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.25)
	tw.tween_callback(s.queue_free)
