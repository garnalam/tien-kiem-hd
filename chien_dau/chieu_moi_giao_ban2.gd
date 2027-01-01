extends "res://chien_dau/chieu_moi_giao_chung.gd"
## BẢN CẤT KHO (31/12/2026), bật lại bằng GIAO_BAN2 trong kho_chieu_moi.gd. Thiên Cương Môn (Kim), nam nữ chung. Lối chơi riêng: QUÂN TRẬN, đánh như một vị tướng, có bóng lính (bong_linh.gd) đánh cùng.
## 1 hai lính hiện ra hai bên, cả hàng đâm cùng một nhịp · 2 sáu lính vây quanh địch, khoá lại, đâm vào giữa (bấm xong là đi được ngay)
## 3 (buff) bốn lính theo sau, mình ra đòn nào thì đâm theo đòn ấy (doi_linh.gd), có đếm giờ · 4 hàng lính sau lưng ném giáo lên trời, giáo rơi như mưa
## 5 (mạnh nhất) mấy hàng lính tràn qua, đẩy cả bầy tới cuối đường rồi đâm một nhát chung
## Đang có đội lính của chiêu 3 thì chiêu nào cũng đông lính hơn.

const TAM := ["nv_thien_cuong", "kn_gn_lao", "kn_gn_no", "kim_giao_k_no", "song", "vet_dam", "kn_dan_nut", "kn_gn_vong"]
const BL := preload("res://chien_dau/bong_linh.gd")
const DL := preload("res://chien_dau/doi_linh.gd")
const T_BUFF := 12.0
const DAI := 5.0                # chiêu 1: hàng giáo đâm tới bao xa
const R_VAY := 2.7              # chiêu 2
const R_MUA := 3.0              # chiêu 4
const TOC_XUNG := 15.0          # chiêu 5
const DAI_XUNG := 12.0
const CACH_LINH := 1.25

var dong := false               # đang có đội lính của chiêu 3
var linh: Array = []
var bay: Array = []
var tam_vay := Vector3.ZERO
var vong: Sprite3D
var hang_xung: Array = []       # chiêu 5: mỗi hàng {lui, linh}
var di := 0.0


func _init() -> void:
	mau_vai = VANG_KIM
	dong_tac = [[[J, -4, 99, 1.15]], [[HAT, -2, 99, 1.3]], [[K, -1, 99, 1.1, 0.12]], [[JJJ, -4, -2, 1.2], [JJJ, -1, 99, 1.2]],
		[[JJJ, -99, -3, 1.3], [JJJ, -2, -2, 1.0, 0.3], [JJJ, -1, 99, 1.1]]]
	doan_chinh = [0, 0, 0, 1, 2]
	nghi = [0.2, 0.12, 0.2, 0.2, 0.35]
	dai_tong = [0.9, 1.7, 0.8, 2.4, 2.4]


func _ready() -> void:
	dong = DL.cua(nguoi) != null
	super()


func _truoc(cach: float) -> void:
	match so:
		0:
			_tinh_lao(cach, 2.0, 0.8)
			_hang_dam()


func _lam(delta: float) -> void:
	match so:
		0:
			_lao(delta)
			for i in linh.size():      # hai bên đi ngang hàng với người tới lúc chạm
				if t < tc and is_instance_valid(linh[i]):
					linh[i].position = MatCao.san(_cho_hang(i))
		1: _giu_vay()
		4: _xung(delta)


func _exit_tree() -> void:
	super()
	for l in linh:
		if is_instance_valid(l):
			l.bien()
	if is_instance_valid(vong):
		vong.queue_free()


func _ngang() -> Vector3:
	return Vector3(-huong.z, 0, huong.x)


# ---------------- 1. Nhất Tề: hai lính hiện ra hai bên (có đội thì bốn), cả hàng cùng đâm một nhịp

func _cho_hang(i: int) -> Vector3:
	var ben_ := 1.0 if i % 2 == 0 else -1.0
	return nguoi.position + _ngang() * ben_ * (1.25 + 1.1 * (i / 2)) - huong * (0.15 + 0.35 * (i / 2))


func _hang_dam() -> void:
	for i in (4 if dong else 2):
		var l := BL.tha(tran, _cho_hang(i), huong, 0.75)
		l.trinh = true
		linh.append(l)
		_hen(maxf(tc - BL.CHAM, 0.0), l.dam.bind(huong, 0.7))


func _chieu_1() -> void:
	tran.rung(0.32)
	_mui_sang(nguoi.position + huong * 1.6 + Vector3(0, 0.95, 0.1), huong, 2.6, 1.25, 0.24)
	_vet_dam(nguoi.position + huong * 0.6, huong, DAI, 1.2)
	for i in linh.size():
		var p := _cho_hang(i)
		_mui_sang(p + huong * 1.6 + Vector3(0, 0.95, 0.1), huong, 2.2, 1.0, 0.22)
		_vet_dam(p + huong * 0.6, huong, DAI - 0.5, 0.8)
	var rong := 0.75 + 1.2 * (linh.size() / 2)
	var chinh := _con_don(DAI)
	for q: Node3D in _quai():
		var w := _phang(q.position - nguoi.position)
		var doc := w.dot(huong)
		var to_: float = float(q.so.get("than", 0.4)) - 0.4
		if q != chinh and (doc < -0.3 or doc > DAI + to_ or (w - huong * doc).length() > rong + to_):
			continue
		tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 1.1 if q == chinh else 0.7)
		_danh(q, (2.4 if q == chinh else 1.2) + 0.7 * linh.size() * (1.0 if q == chinh else 0.4), 8.0, true)


# ---------------- 2. Vây Giáo: sáu lính hiện quanh địch, chĩa giáo khoá nó lại, đâm lần lượt rồi cùng đâm một nhát hất lên

func _chieu_2() -> void:
	tam_vay = MatCao.san(_cho_danh(3.0))
	var n := 8 if dong else 6
	_vong_song(tam_vay, R_VAY, VANG_KIM, 0.3)
	for i in n:
		var a := TAU * (i + 0.5) / n
		var ra := Vector3(cos(a), 0, sin(a) * 0.85)
		var l := BL.tha(tran, tam_vay + ra * 2.5, -ra, 1.35, 0.015 * i)
		l.trinh = true
		linh.append(l)
		_hen(0.2 + 0.075 * i, _vay_dam.bind(l, i))
	for q: Node3D in _quai():
		if _cach(q, tam_vay) <= R_VAY:
			bay.append(q)
			_danh(q, 0.5, 0.0)
	_hen(0.88 - BL.CHAM, func() -> void:
		for l in linh:
			if is_instance_valid(l):
				l.dam(tam_vay - l.position, 0.9))
	_hen(0.88, _vay_cuoi)


## Khoá cả bầy ở giữa vòng cho tới nhát cuối.
func _giu_vay() -> void:
	if t < tc or da.has("vay_xong"):
		return
	for i in bay.size():
		if _mang_duoc(bay[i]):
			var a := i * 2.4
			var cho_ := tam_vay + Vector3(cos(a), 0, sin(a) * 0.7) * 0.4 * sqrt(float(i))
			bay[i].mang_di(bay[i].position.lerp(cho_, 0.15), 0.0)


func _vay_dam(l: Node3D, i: int) -> void:
	if not is_instance_valid(l):
		return
	var h := tam_vay - l.position
	l.dam(h, 0.7)
	_hen(BL.CHAM * 0.7, func() -> void:
		if not is_instance_valid(l):
			return
		_mui_sang(l.position + h.normalized() * 0.9 + Vector3(0, 0.95, 0.1), h, 1.2, 0.85, 0.18)
		for q in bay:
			if _mang_duoc(q):
				tran.no_vang(q.position + Vector3(randf_range(-0.3, 0.3), 0.6 + 0.12 * (i % 5), 0.3), 0.4)
				_ngam_mau(q, 0.25, Color(1.0, 0.86, 0.4)))


func _vay_cuoi() -> void:
	da["vay_xong"] = true
	tran.rung(0.42)
	for l in linh:
		if is_instance_valid(l):
			var h: Vector3 = tam_vay - l.position
			_mui_sang(l.position + h.normalized() * 1.0 + Vector3(0, 0.9, 0.1), h, 1.3, 1.1, 0.22)
	_nut(tam_vay, 0.75)
	_vong_song(tam_vay, R_VAY, VANG_KIM, 0.25)
	_den(tam_vay + Vector3(0, 1.0, 0.5), 5.0, 6.0, 0.35)
	for q in bay:
		if _mang_duoc(q):
			tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 1.0)
			_danh(q, 1.8, 0.0, true)
			_buong(q, 7.0)


# ---------------- 3. Điểm Binh (buff): bốn lính trồi lên sau lưng, mình ra đòn nào thì cả đội đâm theo

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Điểm Binh", VANG_KIM.lightened(0.3), 1.2)
	var d_ := DL.goi(nguoi, T_BUFF, sat)
	_vong_song(nguoi.position, 2.6, VANG_KIM)
	_nut(nguoi.position, 0.55)
	_den(nguoi.position + Vector3(0, 1.2, 0.5), 5.0, 6.0, 0.5)
	tran.rung(0.3)
	for e in d_.linh:
		if is_instance_valid(e.l):
			_mui_sang(e.l.position + Vector3(0, 0.4, 0.1), Vector3.UP, 2.0, 0.8, 0.4)
	_vung(nguoi.position, 2.6, 1.0, 8.0, true)


# ---------------- 4. Vũ Thương: hàng lính sau lưng ném giáo lên trời, một nhịp sau giáo rơi như mưa xuống chỗ địch, cắm lại một lúc

func _chieu_4() -> void:
	var n := 7 if dong else 5
	for i in n:
		var p := nguoi.position - huong * 1.4 + _ngang() * (i - (n - 1) * 0.5) * CACH_LINH
		var l := BL.tha(tran, p, huong, 0.8, 0.0)
		l.trinh = true
		linh.append(l)
		_hen(0.12 + 0.02 * i, func() -> void:
			if is_instance_valid(l):
				l.dam(huong, 0.35)
				_mui_sang(l.position + Vector3(0, 1.6, 0.1), Vector3.UP * 1.6 + huong, 6.0, 1.0, 0.36))
	var p := _cho_danh(6.0)
	tam_vay = MatCao.san(p)
	vong = _tam_hinh("kn_gn_vong", 5, 4, 8)
	vong.scale *= R_MUA / 2.7
	vong.position = tam_vay + Vector3(0, 0.05, 0.05)
	var so_mui := 22 if dong else 16
	for i in so_mui:
		_hen(0.5 + 0.055 * i, _mui_roi.bind(i))
	_hen(0.5 + 0.055 * so_mui + 0.2, func() -> void:
		if is_instance_valid(vong):
			vong.queue_free())


func _mui_roi(i: int) -> void:
	if _co_dich() and _phang(dich.position - tam_vay).length() < 4.0:      # địch chạy thì mưa giáo dời theo
		tam_vay = MatCao.san(tam_vay.lerp(dich.position, 0.35))
		if is_instance_valid(vong):
			vong.position = tam_vay + Vector3(0, 0.05, 0.05)
	var a := i * 2.4
	var p := MatCao.san(tam_vay + Vector3(cos(a), 0, sin(a) * 0.8) * (0.0 if i % 4 == 0 else R_MUA * 0.85 * sqrt(fmod(i * 0.37, 1.0))))
	var nghieng := Vector3(huong.x * 0.3, -1, 0).normalized()
	var s := _tam_hinh("kn_gn_lao", 1, 1)
	_nhuom(s, VANG_KIM, 0.35)
	var cam := p - nghieng * 1.25 + Vector3(0, 0, 0.05)      # mũi ngập đất, cán chổng lên
	_dat_ngang(s, cam - nghieng * 7.0, nghieng, 0.85)
	var tw := s.create_tween()
	tw.tween_property(s, "position", cam, 0.13)
	tw.tween_callback(_mui_cham.bind(p, i))
	tw.tween_interval(0.55)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.3)
	tw.tween_callback(s.queue_free)


func _mui_cham(p: Vector3, i: int) -> void:
	if not is_instance_valid(nguoi):
		return
	tran.no_vang(p + Vector3(0, 0.25, 0.2), 0.45)
	if i % 3 == 0:
		_vong_song(p, 1.0, VANG_KIM, 0.2)
		tran.rung(0.12)
	for q: Node3D in _quai():
		if _cach(q, p) > 1.25:
			continue
		if i % 4 == 0:
			_danh(q, 0.75, 1.0)
		else:
			_ngam_mau(q, 0.45, Color(1.0, 0.86, 0.4))


# ---------------- 5. Thiên Quân Xung Trận (mạnh nhất): giơ giáo hạ lệnh, hai hàng lính (có đội thì ba) tràn qua đẩy cả bầy đi, cuối đường đâm một nhát chung

func _chieu_5() -> void:
	tran.rung(0.35)
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Xung trận!", VANG_KIM.lightened(0.3), 1.3)
	_vong_song(nguoi.position, 2.0, VANG_KIM, 0.25)
	for h in (3 if dong else 2):
		var ds: Array = []
		var n := 6 - h % 2
		for i in n:
			var l := BL.tha(tran, _cho_xung(h, i, n, 0.0), huong)
			l.xung = true
			linh.append(l)
			ds.append(l)
		hang_xung.append(ds)


func _cho_xung(h: int, i: int, n: int, di_: float) -> Vector3:
	var lech_ := absf(i - (n - 1) * 0.5) * 0.28      # hàng hơi cong, giữa nhô lên trước
	return goc2 + huong * (di_ - 1.4 - 1.9 * h - lech_) + _ngang() * (i - (n - 1) * 0.5) * CACH_LINH


func _xung(delta: float) -> void:
	if t < tc or da.has("xung_xong"):
		return
	di += TOC_XUNG * smoothstep(0.0, 0.25, t - tc) * delta
	for h in hang_xung.size():
		var ds: Array = hang_xung[h]
		for i in ds.size():
			if is_instance_valid(ds[i]):
				ds[i].position = MatCao.san(_cho_xung(h, i, ds.size(), minf(di, DAI_XUNG + 1.4)))
		var mui := di - 1.4 - 1.9 * h + 1.3      # mũi giáo của hàng này
		for q: Node3D in _quai():
			var w := _phang(q.position - goc2)
			var doc := w.dot(huong)
			if q in bay or doc > mui + 0.3 or doc < mui - 2.8 or absf(w.dot(_ngang())) > 3.6 + float(q.so.get("than", 0.4)) - 0.4:
				continue
			bay.append(q)
			for j in hang_xung.size():      # hàng đầu đẩy nó đi rồi, các hàng sau đâm với tới từng nhịp
				_hen(0.17 * j, _xung_dam.bind(q))
	if _mot_lan("bui%d" % int(di / 1.3)):
		for k in 3:
			tran.bui(goc2 + huong * (di - 1.6) + _ngang() * (k - 1) * 2.2)
		tran.rung(0.16)
	var day_ := di - 1.4 + 1.5
	for i in bay.size():
		if _mang_duoc(bay[i]):
			var w := _phang(bay[i].position - goc2)
			if w.dot(huong) < day_ + 0.2:      # bị hàng đầu đẩy đi
				bay[i].mang_di(goc2 + huong * day_ + _ngang() * clampf(w.dot(_ngang()), -2.6, 2.6), 0.15 + 0.15 * absf(sin(t * 18.0 + i)), -12.0 * ben)
			else:
				bay[i].mang_di(bay[i].position, 0.0)
	if di >= DAI_XUNG:
		da["xung_xong"] = true
		for l in linh:
			if is_instance_valid(l):
				l.xung = false
				l.dam(huong, 1.0)
				l.song = l.t + 0.55
		_hen(BL.CHAM, _xung_cuoi)


func _xung_dam(q: Variant) -> void:
	if _mang_duoc(q):
		tran.no_vang(q.position + Vector3(randf_range(-0.2, 0.2), 0.95, 0.3), 0.8)
		_danh(q, 1.9, 0.0)


func _xung_cuoi() -> void:
	var p := goc2 + huong * (DAI_XUNG + 0.6)
	tran.rung(0.65)
	for i in 6:
		var a := p + _ngang() * (i - 2.5) * CACH_LINH
		_mui_sang(a - huong * 0.6 + Vector3(0, 0.95, 0.1), huong, 2.4, 1.2, 0.26)
		if i % 2 == 0:
			_nut(a + huong * 0.8, 0.7)
	_vong_song(p, 3.4, VANG_KIM, 0.3)
	_den(p + Vector3(0, 1.2, 0.6), 7.0, 9.0, 0.5)
	var s: Sprite3D = tran.hinh_dong("kn_gn_no", 5, 4, 20, 240, 176, Vector2(120, 127), p + huong * 0.6 + Vector3(0, 0.05, 0.1), 32.0, false, 1.3)
	_nhuom(s, VANG_KIM, 0.25)
	for q in bay:
		if _mang_duoc(q):
			tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 1.2)
			_danh(q, 4.2, 6.0, true)
			_buong(q, 8.0)
