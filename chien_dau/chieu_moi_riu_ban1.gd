extends "res://chien_dau/chieu_moi.gd"
## Bản chơi thử đầu của phái Rìu, CẤT KHO (kho_chieu_moi.gd RIU_BAN1). Thạch Sơn Phái, rìu (Thổ), nam nữ chung: đỡ đòn, khiêu khích, khiên.

const TAM := ["tho_riu_k_coc", "kn_dan_nut", "tho_dan_vong", "kn_dan_da", "kn_dan_manh", "kn_rn_chem", "song", "kn_dan_khien"]

var bi_keo: Node3D
var keo_tu := Vector3.ZERO
var keo_luc := -1.0
var manh: Array[Sprite3D] = []


func _init() -> void:
	mau_vai = DAT
	dong_tac = [[[JJJ, -99, 99, 1.15]], [[K, -99, 99, 1.1]], [[JJ, -99, 99, 1.1]], [[J, -99, 99, 1.0]], [[HAT, -99, 99, 1.2]]]
	nghi = [0.25, 0.3, 0.3, 0.3, 0.2]
	dai_tong = [2.2, 1.6, 1.8, 3.0, 9.4]


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.6)
		2: _tinh_lao(cach, 2.0, 0.0)


func _lam(delta: float) -> void:
	match so:
		0, 2: _lao(delta)
		3: _keo_ve()
		4:
			if da.has("giap") and (t >= da.giap or nguoi.khien <= 0.0):
				da.erase("giap")
				_no_giap()


func _nut(p: Vector3, co := 1.0) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("kn_dan_nut", 4, 1, 4, 128, 64, Vector2(64, 32), p, 5.0, randf() < 0.5, 0.9)
	s.scale *= co


# ---------------- 1. Bổ Núi: bổ thật nặng, choáng

func _chieu_1() -> void:
	var q := _con_don(3.0)
	var p := MatCao.san(q.position if q else _cho_nguoi() + huong * 1.7)
	_nut(p, 1.05)
	tran._coc_da(p, 1.05, randf() < 0.5)
	tran.rung(0.45)
	if q:
		_danh(q, 3.8, 1.0, true)
		_choang(q, 1.4)


# ---------------- 2. Gầm Đất: cả bầy quanh đây bỏ hết mà lao vào mình, mình có thêm khiên

func _chieu_2() -> void:
	var p := goc2
	for i in 3:
		_hen(0.1 * i, func() -> void:
			var s: Sprite3D = tran.hieu_ung_dat("tho_dan_vong", 4, 4, 14, 96, 48, Vector2(48, 24), p, 22.0)
			s.scale *= 2.6 + i * 0.7)
	_nut(p, 1.2)
	tran.rung(0.4)
	var ds := _vung(p, 6.0, 0.9, 0.0)
	for q in ds:
		if q.con_song():
			q.khieu_khich(4.0)
	nguoi.them_khien(nguoi.mau_toi_da * (0.08 + 0.02 * mini(ds.size(), 5)), 6.0)


# ---------------- 3. Lật Đất: hất tung mặt đất trước mặt, trúng mỗi con thì khiên dày thêm

func _chieu_3() -> void:
	var p := MatCao.san(goc2 + huong * 1.6 if not _co_dich() else goc2.lerp(dich.position, clampf(1.9 / maxf(_phang(dich.position - goc2).length(), 0.1), 0.0, 1.0)))
	for i in 4:
		var g := TAU * i / 4.0 + 0.5
		tran._coc_da(p + Vector3(cos(g) * 1.5, 0, sin(g) * 1.1), 0.95, i % 2 == 0)
	tran._coc_da(p, 1.15, false)
	_vong_song(p, 2.9, DAT)
	tran.rung(0.4)
	var ds := _vung(p, 2.9, 2.5, 2.0, true, 7.5)
	if not ds.is_empty():
		nguoi.them_khien(nguoi.mau_toi_da * 0.06 * mini(ds.size(), 5), 6.0)


# ---------------- 4. Ném Tảng: quăng tảng đá trúng địch ở xa rồi kéo nó về trước mặt

func _chieu_4() -> void:
	_ban({"tam": ["kn_dan_da", 6, 1, 6, 12.0, 1.25, false], "toc": 17.0, "tam_xa": 11.0, "cung": 1.3, "mau": DAT,
		"di_qua": func(p: Vector3) -> void: tran.bui(MatCao.san(p))}, func(q: Node3D) -> void:
			tran.rung(0.35)
			tran.no(q.position + Vector3(0, 0.9, 0.3), 1.2, DAT)
			_vong_song(q.position, 1.6, DAT)
			if _danh(q, 2.9, 0.0, true) and q.con_song():
				bi_keo = q
				keo_tu = q.position
				keo_luc = t + 0.12)


func _keo_ve() -> void:
	if keo_luc < 0.0 or t < keo_luc:
		return
	var u := (t - keo_luc) / 0.42
	if not is_instance_valid(bi_keo) or not bi_keo.con_song() or u >= 1.0:
		keo_luc = -1.0
		for s in manh:
			s.queue_free()
		manh.clear()
		if is_instance_valid(bi_keo) and bi_keo.con_song():
			bi_keo.tha_ra()
			_choang(bi_keo, 0.7)
		return
	var v := _phang(keo_tu - nguoi.position)
	var toi := nguoi.position + (v.normalized() if v.length() > 0.1 else huong) * minf(1.6, v.length())
	bi_keo.mang_di(keo_tu.lerp(toi, smoothstep(0.0, 1.0, u)), sin(u * PI) * 0.35)
	if manh.is_empty():                        # dây đá nối từ tay tới con quái
		for i in 9:
			var s := DUNG_HINH.tao("kn_dan_manh", 6, 1, false)
			s.frame = i % 6
			s.top_level = true
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			add_child(s)
			manh.append(s)
	for i in manh.size():
		manh[i].global_position = (nguoi.position + Vector3(0, 0.95, 0.1)).lerp(bi_keo.position + Vector3(0, 0.8, 0.1), (i + 0.5) / manh.size())


# ---------------- 5. Giáp Hoàng Thổ: khiên lớn tám giây, vỡ hoặc hết giờ thì nổ ra quanh mình

func _chieu_5() -> void:
	nguoi.them_khien(nguoi.mau_toi_da * 0.35, 8.0, 0.6)
	da["giap"] = t + 7.9
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Giáp Hoàng Thổ", DAT.lightened(0.3), 1.2)
	_vong_song(nguoi.position, 2.2, DAT)
	_nut(nguoi.position, 0.9)
	tran.rung(0.25)


func _no_giap() -> void:
	if nguoi.mau <= 0.0 or nguoi.bo_hinh != bo_dau:
		return
	var p := MatCao.san(nguoi.position)
	for i in 6:
		var g := TAU * i / 6.0
		tran._coc_da(p + Vector3(cos(g) * 2.2, 0, sin(g) * 1.7), 0.8, i % 2 == 0)
	_vong_song(p, 3.5, DAT)
	tran.rung(0.45)
	_vung(p, 3.5, 2.2, 13.0, true)
