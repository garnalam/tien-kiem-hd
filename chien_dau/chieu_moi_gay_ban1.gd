extends "res://chien_dau/chieu_moi.gd"
## BẢN ĐẦU của bộ chiêu mới phái gậy, cất lại để dành (không dùng nữa, đừng xoá): trói chân, kéo gom, độc ngấm. Bản đang dùng: chieu_moi_gay.gd (Gậy Sống).

const TAM := ["moc_gay_k_re", "moc_cung_k_day", "moc_nho", "kn_cu_bui", "kn_cu_hat", "kn_cu_xoay", "kn_cu_la", "song", "kn_rn_chem"]
const DOC := Color(0.62, 1.0, 0.35)


func _init() -> void:
	mau_vai = LUC
	dong_tac = [[[JJJ, -99, 99, 1.2]], [[JJ, -99, 99, 1.15]], [[K, -99, 99, 1.25]], [[J, -99, 99, 1.1]], [[HAT, -99, 99, 1.3]]]
	nghi = [0.3, 0.55, 0.3, 0.25, 0.2]
	dai_tong = [1.0, 1.6, 6.0, 6.5, 11.0]


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.7)
		2: _tinh_lao(minf(cach, 7.0), 2.6, 0.0)


func _lam(delta: float) -> void:
	match so:
		0, 2: _lao(delta)
		4:
			if _con_buff():
				_vong_quanh("moc_nho", 1, 1, 1, 4, 0.75, 0.75, 0.95, LUC, 0.0)


func _troi(q: Node3D, giay: float) -> void:
	if is_instance_valid(q) and q.con_song():
		q.troi_chan(giay)
		tran.day_leo(q, giay)


# ---------------- 1. Chấn Căn: dộng gậy thật mạnh, rễ mọc lên trói chân

func _chieu_1() -> void:
	var q := _con_don(3.2)
	var p := MatCao.san(q.position if q else _cho_nguoi() + huong * 1.7)
	tran._re_cay(p, randf() < 0.5)
	_vong_song(p, 1.7, LUC)
	tran.rung(0.4)
	if q:
		if _danh(q, 3.2, 0.5, true):
			_troi(q, 2.6)


# ---------------- 2. Dây Quấn: quăng dây leo ra, lôi cả bầy về trước mặt

func _chieu_2() -> void:
	var gan := _quai().filter(func(q: Node3D) -> bool:
		var v := _phang(q.position - goc2)
		return _cach(q, goc2) < 8.0 and (q == dich or v.length() < 4.0 or v.normalized().dot(huong) > 0.0))
	gan.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a == dich or (b != dich and a.position.distance_to(goc2) < b.position.distance_to(goc2)))
	_vong_song(goc2, 2.4, LUC)
	for i in mini(gan.size(), 7):
		_danh(gan[i], 0.8, 0.0)
		if gan[i].con_song():
			_keo(gan[i], 1.5 + 0.12 * i, 0.42, ["kn_cu_bui", 4, 2, 8, 0.8], _sau_keo)


func _sau_keo(q: Node3D) -> void:
	tran.no(q.position + Vector3(0, 0.7, 0.2), 0.8, LUC)
	_danh(q, 1.5, 0.0)
	if q.con_song():
		q.lam_cham(2.5, LUC)
	tran.rung(0.2)


# ---------------- 3. Bào Tử Độc: đám khói độc năm giây, đứng trong đó độc ngấm dần

func _chieu_3() -> void:
	var p := MatCao.san(_cho_danh(2.4))
	if _phang(p - goc2).length() > 4.5:
		p = MatCao.san(goc2 + _phang(p - goc2).normalized() * 4.5)
	var r := 3.0
	tran.vong_phep(p, r * 2.0, 5.0, DOC)
	_vong_song(p, r, DOC)
	for q in _vung(p, r, 1.0, 1.0):
		if q.con_song():
			q.bi_doc(4.0, sat * 0.22)
	for i in 9:
		var g := TAU * i / 9.0
		var x := r * (0.72 if i % 3 else 0.25)
		var s := _hinh_lap("kn_cu_xoay", 6, 3, 3, 8, 27.0, p + Vector3(cos(g) * x, 0.35 + 0.5 * randf(), sin(g) * x * 0.8), 5.0, 8.0, randf_range(0.75, 1.05))
		_nhuom(s, DOC, 0.55)
	_dat_khu([p], r, 5.0, 0.5, func(q: Node3D) -> void: q.bi_doc(4.0, sat * 0.22))


# ---------------- 4. Ném Mầm: hạt rơi xuống chỗ xa, mọc bụi gai giữ chân bốn giây

func _chieu_4() -> void:
	_ban({"tam": ["kn_cu_hat", 8, 3, 8, 14.0, 2.4, false], "toc": 15.0, "cung": 2.4, "tam_xa": 7.5, "ban_kinh": 0.0, "mau": LUC,
		"het": _moc_gai}, func(q: Node3D) -> void: _moc_gai(q.position))


func _moc_gai(cho: Vector3) -> void:
	var p := MatCao.san(cho)
	var r := 2.6
	_vong_song(p, r, LUC)
	tran.rung(0.25)
	tran._re_cay(p, false)
	for i in 7:
		var g := TAU * i / 7.0
		_hen(0.03 * i, func() -> void: tran._re_cay(p + Vector3(cos(g) * r * 0.75, 0, sin(g) * r * 0.6), i % 2 == 0))
	for i in 11:          # bụi gai còn lại trên đất
		var g := TAU * i / 11.0 + 0.3
		var x := r * randf_range(0.3, 0.95)
		_nhuom(_hinh_lap("kn_cu_bui", 4, 2, 0, 8, 26.0, MatCao.san(p + Vector3(cos(g) * x, 0, sin(g) * x * 0.85)) + Vector3(0, 0.02, 0.02), 4.0, 3.0, 1.4), Color(0.35, 0.75, 0.25), 0.55)
	for q in _vung(p, r, 1.9, 0.5):
		_troi(q, 1.8)
	_dat_khu([p], r, 4.0, 0.8, func(q: Node3D) -> void:
		_ngam_mau(q, 0.3, LUC)
		q.lam_cham(1.2, LUC))


# ---------------- 5. Vỏ Cây Cổ: mười giây, con nào đánh mình thì bị rễ trói ngay

func _chieu_5() -> void:
	_bat_buff("Vỏ Cây Cổ", 10.0)
	_vong_song(nguoi.position, 2.0, LUC)
	tran._re_cay(nguoi.position - Vector3(0, 0, 0.35), false)


func bi_danh(ai: Node3D, _luong: float) -> void:
	if ai == null or not ai.has_method("troi_chan") or not ai.con_song():
		return
	_troi(ai, 2.0)
	tran._re_cay(ai.position, randf() < 0.5)
	_ngam_mau(ai, 0.6, LUC)
