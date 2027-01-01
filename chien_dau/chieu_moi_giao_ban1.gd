extends "res://chien_dau/chieu_moi.gd"
## BẢN CẤT KHO, bản chơi thử đầu tiên của phái Giáo (Phá Quan, Bão Mũi Thương, Quét Trận, Truy Tinh Thương, Chiến Ý). Đang dùng: chieu_moi_giao.gd.
## Phái giáo (Kim), nam nữ chung: đâm mạnh, đâm nhanh, sát thương trực tiếp lớn.

const TAM := ["kn_gn_mui", "kn_gn_lao", "kn_gn_xoay", "kn_gn_vong", "kn_rn_chem", "kim_giao_k_no", "song", "kiem_khi", "vet_dam"]
const TAM_BAO := 3.6          # Bão Mũi Thương với tới bao xa
const HE_DANH := 1.4
const BAO := 250              # Chiến Ý: thêm 25% bạo kích


func _init() -> void:
	mau_vai = VANG_KIM
	var bao := []
	for i in 6:
		bao.append([J, -2, 1, 1.5])
	bao[0][1] = -4
	bao.append([DAM, -3, 99, 1.3])
	dong_tac = [[[DAM, -99, 99, 1.0]], bao, [[JJ, -99, 99, 1.15]], [[K, -99, 99, 1.25]], [[HAT, -99, 99, 1.3]]]
	nghi = [0.25, 0.3, 0.3, 0.25, 0.15]
	dai_tong = [1.0, 1.6, 1.2, 2.5, 9.0]


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.9, 2.0)
		1: _tinh_lao(cach, 2.0, 0.6)
		2: _tinh_lao(minf(cach, 6.0), 1.8, 0.0)


func _lam(delta: float) -> void:
	match so:
		0, 2: _lao(delta)
		1:
			_lao(delta)
			for i in range(1, gio_trung.size()):
				if t >= gio_trung[i] and _mot_lan("mui%d" % i):
					_mui(i)
		4:
			if _con_buff():
				_vong_quanh("kn_gn_lao", 1, 1, 1, 3, 0.5, 1.15, 0.95, VANG_KIM, 0.55)


## Một vệt đâm nằm theo hướng h, từ người tới xa `dai` mét.
func _vet_dam(h: Vector3, dai: float, rong: float, cao_: float) -> void:
	var m: MeshInstance3D = _nhuom(tran.mat_phang("vet_dam", tran, h, Vector2(dai, rong), 0.5), VANG_KIM)
	m.position = _cho_nguoi() + h * (dai * 0.5 + 0.4) + Vector3(0, cao_, 0)
	var tw := m.create_tween()
	tw.tween_property(m, "position", m.position + h * 0.5, 0.1)
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.16)
	tw.tween_callback(m.queue_free)


# ---------------- 1. Phá Quan: một mũi đâm cực mạnh, địch càng ít máu càng đau (tới gần gấp đôi)

func _chieu_1() -> void:
	_vet_dam(huong, 5.4, 1.3, 0.95)
	var q := _con_don(3.4)
	tran.rung(0.35)
	for b: Node3D in _quai():          # con đứng sau, cùng một hàng thì bị xuyên theo
		var w := _phang(b.position - goc)
		var doc := w.dot(huong)
		if b != q and doc > 0.3 and doc < quang_lao + 5.6 and (w - huong * doc).length() < 0.8:
			_danh(b, 1.5, 4.0)
	if q == null:
		return
	var thieu := 1.0 - clampf(q.mau / float(q.so.mau), 0.0, 1.0)
	var p := q.position + Vector3(0, 0.95, 0.3)
	tran.no_vang(p, 1.1 + 0.6 * thieu)
	_vong_song(q.position, 1.6 + thieu, VANG_KIM, 0.22)
	_danh(q, 4.0 * (1.0 + 0.9 * thieu), 9.0, true)
	_den(p, 3.0 + 3.0 * thieu, 5.0, 0.35)


# ---------------- 2. Bão Mũi Thương: bảy mũi đâm liên tục xoè hình quạt, mũi cuối đẩy lùi

func _chieu_2() -> void:
	_mui(0)


func _mui(i: int) -> void:
	var cuoi_ := i == gio_trung.size() - 1
	if cuoi_:
		for j in 5:
			_vet_dam(huong.rotated(Vector3.UP, (j - 2) * 0.27), TAM_BAO, 0.8, 0.95)
		tran.rung(0.3)
	else:
		for j in 2:
			_vet_dam(huong.rotated(Vector3.UP, randf_range(-0.55, 0.55)), TAM_BAO * randf_range(0.8, 1.0), 0.6, randf_range(0.6, 1.3))
	for q: Node3D in _quai():
		var v := _phang(q.position - _cho_nguoi())
		if _cach(q, _cho_nguoi()) > TAM_BAO or (v.length() > 0.9 and v.normalized().dot(huong) < 0.5):
			continue
		_danh(q, 1.5 if cuoi_ else 0.55, 10.0 if cuoi_ else 0.3, cuoi_)
		_vet_chem(q.position + Vector3(randf_range(-0.2, 0.2), randf_range(0.6, 1.2), 0.25), 0.55 if cuoi_ else 0.3, VANG_KIM)


# ---------------- 3. Quét Trận: quét giáo trọn một vòng, hất ngã cả bầy

func _chieu_3() -> void:
	var p := goc2
	var r := 3.5
	_vong_song(p, r, VANG_KIM, 0.26)
	for j in 8:          # lưỡi giáo chạy vòng quanh người
		var g := -TAU * j / 8.0 * ben
		_hen(0.02 * j, func() -> void:
			var h := Vector3.RIGHT.rotated(Vector3.UP, g)
			var m: MeshInstance3D = _nhuom(tran.mat_phang("kiem_khi", tran, h, Vector2.ONE * 2.1), VANG_KIM)
			m.position = p + h * r * 0.7 + Vector3(0, 0.6, 0)
			var tw := m.create_tween()
			tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.22)
			tw.tween_callback(m.queue_free))
	for q in _vung(p, r, 2.7, 7.0, true, 7.5):
		_vet_chem(q.position + Vector3(0, 0.9, 0.25), 0.55, VANG_KIM)
	tran.rung(0.35)


# ---------------- 4. Truy Tinh Thương: phóng cây giáo đuổi theo địch, trúng rồi giáo bay về tay

func _chieu_4() -> void:
	_ban({"anh": "kn_gn_lao", "co": Vector2(2.9, 0.78), "mau": VANG_KIM, "nhuom": 0.25, "toc": 26.0, "tam_xa": 11.0, "ban_kinh": 0.9,
		"buoc": 0.8, "di_qua": _sao_roi, "het": _giao_ve}, func(q: Node3D) -> void:
			tran.no_vang(q.position + Vector3(0, 0.95, 0.3), 1.25)
			tran.rung(0.3)
			var p := q.position + Vector3(0, 1.0, 0)
			_danh(q, 4.0, 8.0, true)
			_giao_ve(p))


func _sao_roi(p: Vector3) -> void:
	tran.no(p, 0.35, VANG_KIM)


func _giao_ve(p: Vector3) -> void:
	var h := _phang(p - nguoi.position)
	h = h.normalized() if h.length() > 0.1 else huong
	var m: MeshInstance3D = _nhuom(tran.mat_phang("kn_gn_lao", tran, h, Vector2(2.6, 0.7), 0.5), VANG_KIM, 0.25)
	_ve_tay(m, p, clampf(_phang(p - nguoi.position).length() / 24.0, 0.15, 0.6), Callable(), func() -> void:
		tran.no(nguoi.position + Vector3(0, 1.0, 0.3), 0.6, VANG_KIM))


# ---------------- 5. Chiến Ý Kim Thân: tám giây đánh thường nhanh hơn, dễ bạo kích hơn

func _chieu_5() -> void:
	_bat_buff("Chiến Ý Kim Thân", 8.0)
	nguoi.he_danh *= HE_DANH
	nguoi.bao_them += BAO
	da["he"] = true
	_vong_song(nguoi.position, 2.2, VANG_KIM)
	tran.no_vang(nguoi.position + Vector3(0, 1.0, 0.3), 1.3)
	tran.vong_phep(nguoi.position, 3.0, 0.9, VANG_KIM)


func _het_buff() -> void:
	if da.has("he") and is_instance_valid(nguoi):
		da.erase("he")
		nguoi.he_danh /= HE_DANH
		nguoi.bao_them -= BAO


func trung_j(q: Node3D) -> void:
	_vet_chem(q.position + Vector3(0, 0.95, 0.3), 0.3, VANG_KIM)
