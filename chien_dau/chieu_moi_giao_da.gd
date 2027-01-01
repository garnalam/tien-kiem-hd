extends "res://chien_dau/chieu_moi_giao_chung.gd"
## BẢN CẤT KHO (30/12/2026, người chơi chọn bản Quân Trận: chieu_moi_giao.gd). Muốn dùng lại: kho_chieu_moi.gd đổi GIAO thành GIAO_DA.
## Thiên Cương Môn (Kim), nam nữ chung. Lối chơi: LẤY ĐÀ (da_giao.gd) và đánh trên không.
## 1 cắm đầu lao tới, xiên quái vào mũi giáo đẩy đi một đoạn rồi hất lên trời · 2 chống giáo bật lên cao, tự lái chỗ rơi, bấm lần nữa thì cắm xuống ngay
## 3 (buff) đà luôn đầy, chạy nhanh, đòn J phóng thêm mũi giáo sáng · 4 hất cả bầy lên trời, đâm ngược lên bốn nhát rồi đập xuống
## 5 (mạnh nhất) lùi lấy đà, dồn hết đà phóng cây giáo khổng lồ, cuốn cả hàng quái tới cuối đường rồi nổ

const TAM := ["kn_gn_lao", "kn_gn_vong", "kn_gn_no", "kn_gn_rong", "kim_giao_k_giao", "kim_giao_k_no", "song", "vet_dam", "kn_dan_nut", "kn_rn_chem"]
const DG := preload("res://chien_dau/da_giao.gd")
const TOC_XIEN := 20.0          # chiêu 1: lao nhanh bao nhiêu
const DAY_XIEN := 2.8           # chiêu 1: xiên xong còn đẩy đi mấy mét
const T_DAY := 0.24
const T_BAY := 0.95             # chiêu 2: ở trên không bao lâu nếu không bấm lần nữa
const CAO_BAY := 3.8
const T_BUFF := 10.0
const TOC_PHONG := 27.0         # chiêu 5

var dg: Node3D
var he := 1.0
var bay: Array = []             # chiêu 1: quái đang bị xiên; 4: đang bị hất; 5: đang bị cuốn
var quang := 0.0                # chiêu 1: quãng lao; 5: giáo bay bao xa
var lau := 0.1
var t0 := 0.0
var dich_toi: Sprite3D          # chiêu 2: vòng báo chỗ rơi
var t_roi := 0.0
var cao_roi := CAO_BAY
var som := false
var cho_mui := 0.0
var lon: Sprite3D               # chiêu 5: cây giáo khổng lồ
var rong: Sprite3D
var n_da := 0
var di := 0.0


func _init() -> void:
	mau_vai = VANG_KIM
	dong_tac = [[], [[HAT, -2, 0, 1.4], [JJJ, -2, -2, 1.0, T_BAY], [JJJ, -1, 6, 1.3]], [[K, -1, 99, 1.1, 0.1]],
		[[HAT, -3, 1, 1.4], [J, -2, 0, 1.1], [J, -2, 0, 1.1], [J, -2, 0, 1.1], [J, -2, 0, 1.1], [JJJ, -2, 99, 1.25]],
		[[JJJ, -99, -3, 1.4], [JJJ, -2, -2, 1.0, 0.5], [JJJ, -1, 99, 1.1]]]
	doan_chinh = [2, 2, 0, 0, 2]
	nghi = [0.25, 0.25, 0.2, 0.3, 0.3]
	dai_tong = [1.0, 1.0, T_BUFF + 1.0, 1.4, 1.8]


func _ready() -> void:
	dg = DG.cua(nguoi)
	he = dg.he()
	if so == 0:
		quang = 4.5
		if _co_dich():
			quang = clampf(_phang(dich.position - nguoi.position).length() - 1.3, 0.0, 8.0)
		lau = maxf(quang / TOC_XIEN, 0.05)
		dong_tac[0] = [[J, -3, -1, 1.5], [J, 0, 0, 1.0, lau + T_DAY], [HAT, -1, 99, 1.15]]
	super()


func _truoc(cach: float) -> void:
	match so:
		0:
			t0 = gio_trung[0]
			for i in 3:
				_hen(t0 * i / 3.0, tran.bui.bind(goc))
		1:
			t0 = 0.12
			t_roi = tc - 0.15
			mien = true
			nguoi.cho_lai[1] = self
			_chong_giao()
		3: _tinh_lao(minf(cach, 7.8), 1.7, 0.4)
		4: _nang_giao()


func _lam(delta: float) -> void:
	match so:
		0: _xien(delta)
		1: _bay_len(delta)
		2: _chien_y(delta)
		3:
			_lao(delta)
			_giu_bay()
		4: _phong(delta)


func _exit_tree() -> void:
	super()
	if is_instance_valid(nguoi):
		if so == 1 or so == 4:
			nguoi.hinh_danh.rotation.z = 0.0
		if nguoi.cho_lai.get(1) == self:
			nguoi.cho_lai.erase(1)
	for x in [dich_toi, lon, rong]:
		if is_instance_valid(x):
			x.queue_free()


## Trúng quái thì được thêm một nấc đà (mỗi lần ra chiêu một lần).
func _them_da() -> void:
	if is_instance_valid(dg) and not dg.bo_roi and _mot_lan("da"):
		dg.them(1.0)


# ---------------- 1. Phá Quan: lao tới, con nào nằm trên đường thì bị xiên vào mũi giáo đẩy đi, cuối đường hất cả xâu lên trời. Lao càng xa càng đau

func _xien(delta: float) -> void:
	if t < t0 or t >= tc:
		return
	var u := t - t0
	var toc := TOC_XIEN if u < lau else DAY_XIEN / T_DAY if u < lau + T_DAY else 0.0
	if quang <= 0.0 and u < lau:
		toc = 0.0
	van = huong * toc
	_bong_luot(delta, 0.025, 0.28, true)
	if u < lau and _mot_lan("vet%d" % int(u / 0.05)):
		_vet_dam(nguoi.position + huong * 0.3, huong, 3.0, 1.0, 0.16)
	for q: Node3D in _quai():
		var w := _phang(q.position - nguoi.position)
		var doc := w.dot(huong)
		var to_: float = float(q.so.get("than", 0.4)) - 0.4
		if doc < -0.4 or doc > 1.9 + to_ or (w - huong * doc).length() > 0.85 + to_ or da.has(["xien", q]):
			continue
		da[["xien", q]] = true
		bay.append(q)
		tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 0.8)
		tran.rung(0.2)
		_danh(q, 1.4 * he * _xa_dau(), 0.0)
	for i in bay.size():
		if _mang_duoc(bay[i]):
			bay[i].mang_di(nguoi.position + huong * (1.45 + 0.4 * mini(i, 4)), 0.45, -18.0 * ben)


## Lao xa thì đau: thêm 7% mỗi mét.
func _xa_dau() -> float:
	return 1.0 + 0.07 * quang


func _chieu_1() -> void:
	var p := nguoi.position + huong * 1.5
	_mui_sang(p + Vector3(0, 0.3, 0.1), (Vector3.UP * 2.0 + huong).normalized(), 1.8, 1.0, 0.26)
	_vong_song(p, 1.8, VANG_KIM, 0.25)
	tran.rung(0.35)
	for q in _quai():      # con đứng ngay sau xâu cũng dính mũi giáo
		if q not in bay and _tren_duong_giao(q, 3.2):
			bay.append(q)
	for q in bay:
		if _mang_duoc(q):
			tran.no_vang(q.position + Vector3(0, 1.0, 0.3), 1.0)
			_danh(q, 2.2 * he * _xa_dau(), 3.0, true)
			_buong(q, 8.5)
			_them_da()


func _tren_duong_giao(q: Node3D, dai: float) -> bool:
	var w := _phang(q.position - nguoi.position)
	var doc := w.dot(huong)
	return doc > 0.0 and doc < dai and (w - huong * doc).length() < 0.8


# ---------------- 2. Chống Giáo Vượt Không: cắm giáo xuống đất bật lên trời; trên không bấm đi để lái chỗ rơi, bấm 2 lần nữa thì cắm xuống ngay

func _r_roi() -> float:
	return 2.6 + 0.12 * dg.so() if is_instance_valid(dg) else 2.6


func _chong_giao() -> void:
	var s := _tam_hinh("kn_gn_lao", 1, 1)
	var h := (Vector3.UP * 1.0 + huong * 0.25).normalized()
	_dat_ngang(s, MatCao.san(goc) + huong * 0.5 + Vector3(0, 1.5, 0.05), -h, 1.05)
	var tw := s.create_tween()
	tw.tween_interval(0.22)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.25)
	tw.tween_callback(s.queue_free)
	_vong_song(goc, 1.4, VANG_KIM, 0.25)
	dich_toi = _tam_hinh("kn_gn_vong", 5, 4, 5)
	dich_toi.scale *= _r_roi() / 2.7
	dich_toi.position = goc + Vector3(0, 0.05, 0.05)


## Bấm 2 lúc đang trên không (nhan_vat.gd gọi).
func bam_giua() -> void:
	if so == 1 and t < t_roi:
		som = true


func bam_lai() -> bool:
	bam_giua()
	return som


func _bay_len(delta: float) -> void:
	if t >= tc:
		if _trong_chieu():
			nguoi.hinh_danh.rotation.z = 0.0
		return
	if som and t < t_roi and t > t0 + 0.24:
		t = t_roi
	var p := nguoi.position
	if t < t0:
		return
	var u := clampf((t - t0) / 0.3, 0.0, 1.0)
	if t < t_roi:
		cao = CAO_BAY * (1.0 - pow(1.0 - u, 2.4)) + 0.1 * sin(t * 6.0) * u
		cao_roi = cao
	else:
		var v := clampf((t - t_roi) / (tc - t_roi), 0.0, 1.0)
		cao = cao_roi * (1.0 - v * v)
		if _mot_lan("lao_xuong"):
			_mui_sang(p + Vector3(0, cao + 0.4, 0.1), Vector3.DOWN + huong * 0.15, 3.2, 1.25, 0.26)
	# Lộn một vòng lúc bật lên, lúc rơi thì chúi đầu
	nguoi.hinh_danh.rotation.z = -ben * TAU * smoothstep(0.1, 1.0, (t - t0) / 0.42) if t < t0 + 0.42 else -ben * 0.55 * smoothstep(t_roi - 0.05, t_roi + 0.05, t) * float(mat == "trai")
	_bong_luot(delta, 0.04, 0.22)
	var lai: Vector2 = nguoi._doc_phim()
	if lai != Vector2.ZERO:
		da["lai"] = true
		van = Vector3(lai.x, 0, lai.y) * 9.0
	elif da.has("lai"):      # đã tự lái thì buông phím là đứng yên trên không
		van = Vector3.ZERO
	elif _co_dich():
		var w := _phang(dich.position - p)
		van = w.normalized() * minf(maxf(w.length() - 0.7, 0.0) / delta, 12.0)
	else:
		van = huong * 4.5
	if is_instance_valid(dich_toi):
		dich_toi.position = p + Vector3(0, 0.05, 0.05)
		dich_toi.frame = 5 + int(t * 16.0) % 15


func _chieu_2() -> void:
	cao = 0.0
	mien = false
	nguoi.bat_tu = maxf(nguoi.bat_tu, 0.25)
	if nguoi.cho_lai.get(1) == self:
		nguoi.cho_lai.erase(1)
	if is_instance_valid(dich_toi):
		dich_toi.queue_free()
	var p := nguoi.position
	var r := _r_roi()
	tran.rung(0.5)
	_dung_hinh(0.04)
	_nut(p, 0.9)
	_vong_song(p, r, VANG_KIM, 0.28)
	_den(p + Vector3(0, 1.0, 0.5), 6.0, 7.0, 0.4)
	var no_: Sprite3D = tran.hinh_dong("kn_gn_no", 5, 4, 20, 240, 176, Vector2(120, 127), p + Vector3(0, 0.05, 0.1), 38.0, false, r / 3.0)
	_nhuom(no_, VANG_KIM, 0.25)
	for q in _vung(p, r, 2.0 * he, 5.0, true, 7.0):
		_them_da()
	var q := _con_don(1.8)      # con ngay dưới mũi giáo lãnh trọn
	if q:
		tran.no_vang(q.position + Vector3(0, 0.9, 0.3), 1.2)
		_danh(q, 1.6 * he, 0.0)


# ---------------- 3. Chiến Ý Kim Thân (buff): đà luôn đầy, chạy nhanh, đánh nhanh, đòn J phóng thêm mũi giáo sáng xuyên cả hàng

func _chieu_3() -> void:
	_bat_buff("Chiến Ý Kim Thân", T_BUFF)
	nguoi.he_danh *= 1.25
	nguoi.he_toc *= 1.25
	da["he"] = true
	dg.con = T_BUFF
	dg.them(5.0)
	dg.dem_tre = 0.8
	_vong_song(nguoi.position, 2.6, VANG_KIM)
	_nut(nguoi.position, 0.6)
	_den(nguoi.position + Vector3(0, 1.2, 0.5), 5.0, 6.0, 0.6)
	tran.rung(0.3)
	for i in 6:      # sáu mũi giáo sáng vọt lên quanh người
		var a := TAU * i / 6.0
		_hen(0.03 * i, func() -> void:
			_mui_sang(nguoi.position + Vector3(cos(a) * 1.3, 0.2, sin(a) * 0.9), Vector3(cos(a) * 0.25, 1, 0), 1.6, 0.75, 0.45))
	_vung(nguoi.position, 2.6, 1.0, 8.0, true)


func _chien_y(delta: float) -> void:
	cho_mui -= delta
	if not _con_buff():
		return
	if Vector2(nguoi.van.x, nguoi.van.z).length() > 3.0 and nguoi.trang_thai == nguoi.THUONG:
		t_bong -= delta
		if t_bong <= 0.0:
			t_bong = 0.05
			nguoi._de_bong(0.3, 0.2, VANG_KIM)


func _het_buff() -> void:
	if da.has("he") and is_instance_valid(nguoi):
		da.erase("he")
		nguoi.he_danh /= 1.25
		nguoi.he_toc /= 1.25
	if is_instance_valid(dg):
		dg.con = 0.0


func trung_j(q: Node3D) -> void:
	if cho_mui > 0.0:
		return
	cho_mui = 0.2
	var h := _phang(q.position - nguoi.position)
	h = h.normalized() if h.length() > 0.2 else Vector3(nguoi.ngam)
	var a := nguoi.position
	_mui_sang(a + h * 1.2 + Vector3(0, 0.95, 0.1), h, 3.6, 1.1, 0.24)
	_vet_dam(a + h * 0.6, h, 4.8, 0.8)
	for x: Node3D in _quai():
		var w := _phang(x.position - a)
		var doc := w.dot(h)
		if doc > -0.2 and doc < 5.4 and (w - h * doc).length() < 0.9:
			_danh(x, 0.5, 1.0)


# ---------------- 4. Đảo Thiên Thương: hất cả bầy lên trời, đâm ngược lên bốn nhát, nhát cuối đập xuống

func _tam_hat() -> Vector3:
	return nguoi.position + huong * 1.5


func _chieu_4() -> void:
	var p := _tam_hat()
	_vong_song(p, 3.0, VANG_KIM, 0.25)
	tran.rung(0.3)
	for i in 5:
		var a := (i - 2) * 0.35
		_mui_sang(p + Vector3(sin(a) * 1.4, 0.1, 0.1), Vector3(sin(a), 1.0, 0), 1.6, 0.8, 0.3)
	for q in _vung(p, 3.2, 0.5 * he, 0.0):
		bay.append(q)
		_them_da()
	for i in range(1, gio_trung.size() - 1):
		_hen(gio_trung[i] - t, _dam_len.bind(i))
	_hen(gio_trung.back() - t, _dap_xuong)


func _giu_bay() -> void:
	if t < tc or da.has("dap"):
		return
	var p := _tam_hat()
	var len_ := 1.0 - pow(1.0 - clampf((t - tc) / 0.2, 0.0, 1.0), 2.0)
	for i in bay.size():
		var q: Variant = bay[i]
		if not _mang_duoc(q):
			continue
		var a := i * 2.4
		var cho_ := p + Vector3(cos(a), 0, sin(a) * 0.7) * (0.25 * sqrt(float(i)) + 0.15)
		q.mang_di(q.position.lerp(cho_, 0.18), len_ * (2.3 + 0.18 * (i % 3)) + 0.25 * absf(sin((t - tc) * 22.0 + i)), (35.0 + 10.0 * (i % 3)) * sin((t - tc) * 14.0 + i))


func _dam_len(i: int) -> void:
	var p := _tam_hat() + Vector3(randf_range(-0.5, 0.5), 0.5, 0.15)
	_mui_sang(p, Vector3(randf_range(-0.35, 0.35), 1.0, 0), 2.2, 1.0, 0.2)
	for q in bay:
		if _mang_duoc(q):
			tran.no_vang(q.position + Vector3(randf_range(-0.2, 0.2), 0.9 + q.cao, 0.3), 0.5)
			_ngam_mau(q, 0.42 * he, Color(1.0, 0.86, 0.4))      # không chớp trắng, kẻo bốn nhát liền là không thấy con quái đâu
	tran.rung(0.1 + 0.03 * i)


func _dap_xuong() -> void:
	da["dap"] = true
	var p := _tam_hat()
	_mui_sang(p + Vector3(0, 3.4, 0.2), Vector3.DOWN, 2.4, 1.5, 0.26)
	for q in bay:
		if _mang_duoc(q):
			_danh(q, 1.3 * he, 2.0, true)
			_buong(q, -16.0)
	_hen(0.1, func() -> void:
		_nut(p, 0.8)
		_vong_song(p, 2.8, VANG_KIM, 0.25)
		tran.rung(0.45))


# ---------------- 5. Nhất Thương Xuyên Vân (mạnh nhất): lùi hai bước lấy đà, nhảy lên phóng cây giáo khổng lồ. Càng nhiều đà càng to, càng đau

func _nang_giao() -> void:
	n_da = dg.lay_het()
	quang = 9.0
	if _co_dich():
		quang = clampf(_phang(dich.position - goc).length() + 3.0, 7.0, 13.0)
	t0 = tc - 0.52
	lon = _tam_hinh("kim_giao_k_giao", 4, 3)
	lon.visible = false
	tran.hut_khi(goc)


func _co_lon() -> float:
	return 0.55 + 0.13 * n_da


func _phong(delta: float) -> void:
	if t < tc:
		var u := (t - t0) / (tc - t0)      # 0..0,5 lùi, 0,5..1 chạy tới nhảy lên
		if u < 0.0:
			return
		van = -huong * 7.0 if u < 0.42 else Vector3.ZERO if u < 0.55 else huong * 5.5
		cao = sin(clampf((u - 0.6) / 0.4, 0.0, 1.0) * PI * 0.62) * 1.1
		if is_instance_valid(lon):
			lon.visible = true
			lon.frame = int(t * 16.0) % 4
			_dat_ngang(lon, nguoi.position + Vector3(0, 2.1 + cao, 0.12) - huong * 0.3, huong + Vector3(0, 0.25, 0), _co_lon() * smoothstep(0.0, 0.5, u))
		if u > 0.55:
			_bong_luot(delta, 0.03, 0.25, true)
		return
	if t < tc + 0.16:
		cao = maxf(1.02 * (1.0 - (t - tc) / 0.16), 0.0)
	else:
		cao = 0.0
	if not is_instance_valid(lon) or da.has("no"):
		return
	var cu := di
	di = minf(di + TOC_PHONG * delta, quang)
	var p := goc2 + huong * (di + 0.8)
	lon.frame = 4 + int((t - tc) * 20.0) % 8
	var len_ := 0.95 + 1.1 * (1.0 - clampf(di / 2.5, 0.0, 1.0))
	_dat_ngang(lon, p + Vector3(0, len_, 0.1), huong, _co_lon() * 1.25)
	if is_instance_valid(rong):
		rong.frame = int(t * 14.0) % 8
		_dat_ngang(rong, p - huong * 1.9 + Vector3(0, len_ + 0.55 + 0.25 * sin(t * 14.0), 0.0), huong, 0.62)
	if _mot_lan("vach%d" % int(di / 1.4)):
		_vet_dam(p - huong * 2.4, huong, 3.0, 1.3 + 0.15 * n_da, 0.3)
		_nut(p, 0.4 + 0.05 * n_da)
	for q: Node3D in _quai():
		var w := _phang(q.position - goc2)
		var doc := w.dot(huong)
		var to_: float = float(q.so.get("than", 0.4)) - 0.4
		if da.has(["phong", q]) or doc < cu - 1.2 or doc > di + 1.6 + to_ or (w - huong * doc).length() > 1.05 + 0.08 * n_da + to_:
			continue
		da[["phong", q]] = true
		bay.append(q)
		tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 1.0)
		tran.rung(0.25)
		_danh(q, 1.6 + 0.35 * n_da, 0.0)
	for i in bay.size():
		if _mang_duoc(bay[i]):
			var ngang := Vector3(-huong.z, 0, huong.x) * 0.45 * ((i % 3) - 1)
			bay[i].mang_di(p + huong * 0.5 + ngang, 0.4, -25.0 * ben)
	if di >= quang:
		_no_cuoi(p)


func _chieu_5() -> void:
	tran.rung(0.4)
	_dung_hinh(0.05)
	tran.no_vang(goc2 + huong * 1.0 + Vector3(0, 1.6, 0.3), 1.2)
	_vong_song(goc2, 1.8, VANG_KIM, 0.25)
	if n_da >= DG.TOI_DA:      # đà đầy: rồng vàng cuốn theo cây giáo
		rong = _tam_hinh("kn_gn_rong", 2, 4)


func _no_cuoi(p: Vector3) -> void:
	da["no"] = true
	var r := 2.7 + 0.15 * n_da
	for q in bay:
		if _mang_duoc(q):
			_buong(q, 0.5)
	_vung(p, r, 2.0 + 0.75 * n_da, 6.0, true, 7.0)
	tran.rung(0.5 + 0.06 * n_da)
	_nut(p, 1.0 + 0.06 * n_da)
	_vong_song(p, r, VANG_KIM, 0.3)
	_den(p + Vector3(0, 1.2, 0.6), 7.0, 9.0, 0.5)
	var s: Sprite3D = tran.hinh_dong("kn_gn_no", 5, 4, 20, 240, 176, Vector2(120, 127), p + Vector3(0, 0.05, 0.1), 32.0, false, r / 2.5)
	_nhuom(s, VANG_KIM, 0.25)
	for i in 3:
		tran.no_vang(p + Vector3((i - 1) * 0.9, 0.9 + 0.4 * (i % 2), 0.3), 1.0 + 0.1 * n_da)
	for x in [lon, rong]:
		if is_instance_valid(x):
			var tw: Tween = x.create_tween()
			tw.tween_method(DUNG_HINH.chinh.bind(x.material_override, "tan"), 0.0, 1.0, 0.2)
			tw.tween_callback(x.queue_free)
	lon = null
	rong = null
