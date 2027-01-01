extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Truy Phong Trại (Mộc), nam nữ chung: mộc độc cung, tên gỗ tẩm nhựa độc, đánh xa cả bốn chiêu, tên luôn bay thẳng (người dùng chốt 31/12/2026).
## Trúng tên thì dính nhựa, bị ăn mòn mất máu dần trong 3 giây. Hình (cung, tên, nhựa) do ve_cung_doc.gd vẽ.
## 1 bốn mũi liền tay vào một con, mũi thứ năm xuyên qua trúng cả con phía sau · 2 một mũi xuyên cả hàng, để lại chùm tên cắm trên người quái rồi nổ nối nhau từ gần ra xa
## 3 (buff) đàn tên chờ sau lưng, mỗi đòn J, K phóng thêm ba mũi (dan_ten.gd) · 4 bắn lên trời, tên rơi như mưa ghim cả bầy, rồi mọi mũi cùng phụt nhựa, quái đi loạng choạng
## 5 (mạnh nhất) cả vòm tên hiện ra sau lưng, xả liên thanh rồi phóng hết một lượt
## Bản bồ công anh cất kho: chieu_moi_cung_ban3.gd; bản tên lượn vòng: chieu_moi_cung_ban2.gd.

const TAM := []                # mọi hình do ve_cung_doc.gd giữ, không có tấm riêng cần nạp trước
const TT := preload("res://chien_dau/ten_thang.gd")
const VD := preload("res://chien_dau/ve_cung_doc.gd")
const DT := preload("res://chien_dau/dan_ten.gd")
const NHUA := Color("b2e236")
const T_BUFF := 12.0
const TAM_BAN := 11.0
const TOC := 36.0              # tên bay mấy mét mỗi giây
const NHIP := 0.1               # chiêu 1: bấy lâu một mũi (khớp tay nạp tên trong tu_the_cung.gd)
const DAI_XUYEN := 14.0         # chiêu 2
const RONG_XUYEN := 1.3
const R_MUA := 4.2              # chiêu 4: ghim quái trong vòng này
const MUI_MUA := 26             # bấy nhiêu mũi rơi xuống
const T_MUA := 1.35             # bao lâu sau khi bắn thì mọi mũi cùng nổ
const DAN5 := 48                # chiêu 5: số mũi lơ lửng sau lưng
const LIEN5 := 56               # xả liên thanh bấy nhiêu mũi rồi mới phóng cả đàn
const TAM5 := 13.0

var ve: Node3D
var giua4 := Vector3.ZERO      # chiêu 4: giữa bầy
var ghim: Array = []            # chiêu 4: các con bị ghim
var dem5 := {}                  # chiêu 5: con nào ăn mấy mũi rồi
var luc_lui := -1.0             # chiêu 5: đàn tên bắt đầu lùi lấy đà


func _init() -> void:
	mau_vai = LUC
	# khung người: tu_the_cung.gd; dong_tac chỉ còn để phòng khi thiếu bảng ấy
	dong_tac = [[[J, -99, 99, 1.25]], [[JJ, -99, 99, 1.2]], [[HAT, -99, 99, 1.35]], [[K, -99, 99, 1.15]], [[JJJ, -99, 99, 1.1]]]
	nghi = [0.66, 0.4, 0.2, 0.3, 1.44]      # chiêu 1, chiêu 5 đứng bắn hết loạt mới đi được
	dai_tong = [2.0, 6.0, 1.0, 3.0, 4.0]


func _ready() -> void:
	ve = VD.lay(nguoi)
	super()


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)


func _lam(_delta: float) -> void:
	if luc_lui >= 0.0:
		var k := clampf((t - luc_lui) / 0.3, 0.0, 1.0)
		ve.dan_lui = 0.55 * (1.0 - pow(1.0 - k, 2.0))
		ve.dan_sang = k
	if so >= 3 and not da.has("thoi_nhin") and t > tc + (1.1 if so == 3 else 1.9):
		da["thoi_nhin"] = true
		_nhin(Vector3.ZERO)


## Chỗ tay cầm cung trên hình: tên xuất phát, nhựa tụ lại ở đây.
func _tay_ve() -> Vector3:
	return nguoi.position + huong * 0.7 + Vector3(0, 1.45 + cao, 0)


## Có vết toé nhựa riêng rồi, tắt chớp xanh chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


func _truoc(_cach: float) -> void:
	var ngang := mat == "trai"
	match so:
		0, 1, 3:
			_hen(maxf(tc - 0.26, 0.0), func() -> void:
				ve.tu(_tay_ve(), huong, 0.25, 1.0 if so < 2 else 1.3)
				ve.cung_bong(_tay_ve(), huong, so != 0, 0.26, 0.28 if so != 1 else 0.4))
			if so == 3:
				_nhin(huong * (1.4 if ngang else 2.0))
		4:
			_nhin(huong * (0.2 if ngang else 2.2))      # đàn tên nằm sau lưng, đừng đẩy nó ra ngoài màn hình
			ve.goi_dan(DAN5, 4.0)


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


## Độc ngấm 3 giây, mỗi nửa giây 0,05 sức đánh.
func _ngam_doc(q: Node3D) -> void:
	q.bi_doc(3.0, sat * 0.05)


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
	_thang(tay, q, q.position + Vector3(0, 0.9, 0) if q else tay + h * 9.0, {"o": 1, "bong": 2, "trung": func(x: Node3D) -> void:
		ve.trung_doc(x, h, i + 1)
		tran.rung(0.07)
		_danh(x, 0.35, 0.3)
		_ngam_doc(x)})


func _mui_chot() -> void:
	var q := _con_don(TAM_BAN)
	var h := _huong_toi(q)
	var tay := _tay_ve()
	ve.buong(tay, h, 1.3)
	ve.khi(tay + h * 0.9, h, 1.1, 0.25)
	_thang(tay + h * 1.8, null, tay + h * 12.0 - Vector3(0, 0.4, 0), {"o": 2, "bong": 2})
	for x: Array in _tren_vach(h, 11.0, 1.0):
		_hen(x[0] / TOC, _trung_chot.bind(x[1], h, x[1] == q))


func _trung_chot(q: Variant, h: Vector3, chinh: bool) -> void:
	if not _mang_duoc(q):
		return
	ve.trung_doc(q, h, 5 if chinh else 6)
	if chinh:
		tran.rung(0.24)
		_danh(q, 1.2, 1.0, true)
	else:
		_danh(q, 0.9, 0.5)
	_ngam_doc(q)


# ---------------- 2. Bắn Xuyên: giương lâu, một mũi lớn đâm thủng cả hàng, chùm tên cắm lại nổ nối nhau

func _chieu_2() -> void:
	var q := _con_don(TAM_BAN)
	var h := _huong_toi(q)
	var tay := _tay_ve()
	tran.rung(0.25)
	ve.buong(tay, h, 1.8)
	ve.khi(tay + h * 1.1, h, 1.5, 0.3)
	_thang(tay + h * 2.5, null, tay + h * DAI_XUYEN - Vector3(0, 0.4, 0), {"o": 2, "bong": 2})
	var i := 0
	for x: Array in _tren_vach(h, DAI_XUYEN, RONG_XUYEN):
		var no := 0.66 + 0.13 * i
		_hen(x[0] / TOC, _trung_xuyen.bind(x[1], h))
		_hen(x[0] / TOC + 0.02, _cam_chum.bind(x[1], h, no - x[0] / TOC - 0.02))
		_hen(no, _no_chum.bind(x[1]))
		i += 1
	for j in 5:      # dọc đường tên cũng có mũi cắm xuống đất
		var d := 2.2 + 2.0 * j
		_hen(d / TOC + 0.03, ve.chum_ten.bind(null, MatCao.san(nguoi.position + h * d + Vector3(0, 0, 0.55 if j % 2 else -0.45)), h, 0.55 + 0.11 * j))


func _trung_xuyen(q: Variant, h: Vector3) -> void:
	if not _mang_duoc(q):
		return
	ve.trung_doc(q, h, 6)
	ve.sao(q.position + Vector3(0, 0.9, 0.3) + MAY * 0.4, 0.7, 8, 0.1)
	tran.rung(0.14)
	_danh(q, 1.6, 1.2, true)
	_choang(q, 1.3)
	_ngam_doc(q)


func _cam_chum(q: Variant, h: Vector3, no: float) -> void:
	if _mang_duoc(q):
		ve.chum_ten(q, Vector3.ZERO, h, no)


func _no_chum(q: Variant) -> void:
	if _mang_duoc(q):
		_danh(q, 0.9, 0.2)


# ---------------- 3. Đàn Tên Độc (buff): dan_ten.gd

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Đàn Tên Độc", NHUA, 1.2)
	DT.bat(nguoi, sat, T_BUFF)
	tran.rung(0.15)
	ve.sao(_tay_ve() + Vector3(0, 0.2, 0.3), 0.6, 8, 0.1)


# ---------------- 4. Mưa Tên Nhựa: tám mũi vút lên trời, cả trận mưa tên ghim bầy quái, một nhịp sau mọi mũi cùng phụt nhựa

func _chieu_4() -> void:
	var tam_ := MatCao.san(_cho_danh(6.0))
	giua4 = Vector3.ZERO
	for q: Node3D in _quai():
		if _cach(q, tam_) <= R_MUA:
			ghim.append(q)
			giua4 += q.position
	giua4 = MatCao.san(giua4 / ghim.size()) if ghim.size() > 0 else tam_
	tran.rung(0.2)
	for q: Node3D in ghim:
		q.troi_chan(T_MUA)
	for i in 8:
		_hen(0.05 * i, _mui_len.bind(i))
	var can := mini(ghim.size() * 3, MUI_MUA)      # mỗi con ba mũi, còn lại cắm quanh đó
	var cach := 2 if can * 2 <= MUI_MUA else 1
	for i in MUI_MUA:
		var luc := 0.34 + 0.022 * i
		var g := i * 2.4
		var cho := MatCao.san(giua4 + Vector3(cos(g), 0, sin(g) * 0.8) * 3.0 * sqrt((i + 0.5) / MUI_MUA))
		_hen(luc, _mui_mua.bind(ghim[i / cach % ghim.size()] if i % cach == 0 and i / cach < can else null, cho, luc))
	_hen(T_MUA, _mua_no)


func _mui_len(i: int) -> void:
	var h := (huong + Vector3(0, 1.3 + 0.25 * sin(i * 2.0), 0)).normalized()
	var tay := _tay_ve()
	ve.buong(tay, h, 0.5)
	_thang(tay + h * 0.8, null, tay + h * 9.0, {"o": 1, "giay": 0.2})


func _mui_mua(q: Variant, cho: Vector3, luc: float) -> void:
	var h := Vector3(huong.x * 0.18 + randf_range(-0.08, 0.08), -1, 0).normalized()
	var trong := not _mang_duoc(q)
	var dich_: Vector3 = cho if trong else q.position + Vector3(randf_range(-0.3, 0.3), 0, 0.15)
	_thang(dich_ - h * 7.5, null, dich_, {"o": 1, "giay": 0.15, "het": func(x: Vector3) -> void:
		ve.cam_dat(x + Vector3(0, 0.05, 0.05), h, T_MUA - luc - 0.12, trong)
		tran.rung(0.06)
		if _mang_duoc(q):
			ve.trung_doc(q, h, 3, 0.0)
			_danh(q, 0.35, 0.0)})


func _mua_no() -> void:
	tran.rung(0.35)
	ve.no_cam(giua4)
	for q: Variant in ghim:
		if not _mang_duoc(q):
			continue
		ve.trung_doc(q, huong, 6, 0.0)
		ve.no_nhua(q.position + Vector3(0, 0.9, 0.3), ve.TREN, 1.4)
		ve.ho(q.position, 0.8, 0.3)
		_ngam_doc(q)
		_danh(q, 1.7, 0.0, true)
		q.loang_choang(2.6)


# ---------------- 5. Bão Tên: cả vòm tên sau lưng, xả liên thanh rồi phóng hết một lượt

func _chieu_5() -> void:
	var h := huong
	for q: Node3D in _bay_truoc(h):
		q.troi_chan(2.2)
	for i in LIEN5:
		_hen(0.019 * i, _mui_dan.bind(i, h))
	_hen(1.08, func() -> void: luc_lui = t)
	_hen(1.41, _phong_dan.bind(h))


func _bay_truoc(h: Vector3) -> Array:
	return _quai().filter(func(q: Node3D) -> bool:
		var w := _phang(q.position - nguoi.position)
		return w.length() < 0.9 or _cach(q, nguoi.position) < TAM5 and w.normalized().dot(h) > 0.4)


func _mui_dan(i: int, h: Vector3) -> void:
	if ve.dan_.is_empty():
		return
	var ds := _bay_truoc(h)
	var q: Node3D = ds[(i - i / 5) % ds.size()] if ds.size() > 0 and i % 5 != 4 else null
	var tay: bool = i % 4 == 0
	var tu_: Vector3 = _tay_ve() + h * 0.4 if tay else ve.lay_dan(i * 11 % ve.dan_.size())
	if tay:
		ve.buong(_tay_ve(), h, 0.35)
	_thang(tu_, q, _dich_dan(q, h, tu_), {"o": 1 if tay else 0, "bong": 0, "trung": func(x: Node3D) -> void:
		ve.trung_doc(x, _huong_toi(x), 1 + mini(i / 10, 3), 0.6)
		dem5[x] = dem5.get(x, 0) + 1
		if dem5[x] % 3 == 0:      # gộp ba mũi một số cho đỡ rối mắt
			tran.rung(0.08)
			_danh(x, 0.25, 0.08)
			_ngam_doc(x)})


## Mũi không nhắm ai thì bay thẳng qua bầy, toả ra theo chỗ nó đứng trong đàn.
func _dich_dan(q: Node3D, h: Vector3, tu_: Vector3) -> Vector3:
	if q:
		return q.position + Vector3(0, 0.9, 0)
	return nguoi.position + h * 14.0 + Vector3(-h.z, 0, h.x) * randf_range(-2.6, 2.6) + Vector3(0, 0.5 + 0.35 * clampf(tu_.y - nguoi.position.y, 0.0, 4.0), 0)


func _phong_dan(h: Vector3) -> void:
	luc_lui = -1.0
	if ve.dan_.is_empty():
		return
	tran.rung(0.4)
	ve.buong(_tay_ve(), h, 1.6)
	ve.khi(_tay_ve() + h * 1.2, h, 1.7, 0.3)
	var ds := _bay_truoc(h)
	var giua := nguoi.position + h * 5.0
	if ds.size() > 0:
		giua = Vector3.ZERO
		for q: Node3D in ds:
			giua += q.position / ds.size()
	for i: int in ve.dan_.size():
		var q: Node3D = ds[i % ds.size()] if ds.size() > 0 and i % 3 != 2 else null
		_hen(0.0022 * (i * 7 % DAN5), _mui_cuoi.bind(q, h, ve.cho_dan(i)[0]))
	ve.dan_ = []
	_hen(0.24, _bao_no.bind(giua, h, ds))
	for j in 10:
		var g := TAU * j / 10.0
		_hen(0.42 + 0.02 * j, func() -> void: ve.cot(MatCao.san(giua + Vector3(cos(g) * 2.0, 0, sin(g) * 1.5)), randf_range(9.0, 12.5), cos(g) * 0.35))


func _mui_cuoi(q: Variant, h: Vector3, tu_: Vector3) -> void:
	var x: Node3D = q if _mang_duoc(q) else null
	_thang(tu_, x, _dich_dan(x, h, tu_), {"o": 0, "bong": 0, "trung": func(y: Node3D) -> void: ve.trung_doc(y, h, 4, 0.7)})


func _bao_no(giua: Vector3, h: Vector3, ds: Array) -> void:
	tran.rung(0.6)
	ve.no_to(giua + Vector3(0, 0.8, 0.3), 1.9)
	ve.vun_go(giua + Vector3(0, 0.9, 0.3), 16)
	ve.ho(giua, 1.9, 0.25)
	for q: Node3D in _quai():
		if _cach(q, giua) <= 3.6 or q in ds:
			ve.trung_doc(q, h, 6, 0.0)
			_ngam_doc(q)
			_danh(q, 4.0, 0.3, true)
			if q.con_song():
				q.hat_tung(6.5)
