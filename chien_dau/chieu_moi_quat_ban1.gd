extends "res://chien_dau/chieu_moi.gd"
## Phái quạt (Thủy), nam nữ chung: đánh gần, đánh tới đâu hồi máu tới đó.

const TAM := ["thuy_quat_nam_bay", "thuy_khi", "kn_qu_trung", "kn_qu_mua", "kn_qu_canh", "kn_qu_toe", "kn_rn_chem", "song"]


func _init() -> void:
	mau_vai = LAM
	dong_tac = [[[DAM, -99, 99, 1.0]], [[JJ, -99, 99, 1.2]], [[J, -4, 1, 1.4], [JJ, -4, 1, 1.4], [HAT, -4, 99, 1.4]], [[J, -99, 99, 1.1]], [[K, -99, 99, 1.4]]]
	nghi = [0.2, 0.45, 0.3, 0.3, 0.2]
	dai_tong = [1.0, 1.2, 1.6, 2.5, 7.0]


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.3, 3.0)
		1: _tinh_lao(minf(cach, 6.5), 1.6, 0.0)
		2: _tinh_lao(minf(cach, 6.0), 1.8, 0.6)


func _lam(delta: float) -> void:
	match so:
		0, 1: _lao(delta)
		2:
			_lao(delta)
			for i in range(1, gio_trung.size()):
				if t >= gio_trung[i] and _mot_lan("song%d" % i):
					_song(i)
		4:
			if _con_buff():
				_vong_quanh("kn_qu_canh", 19, 1, 19, 8, 1.2, 0.85, 0.85, LAM, 0.0)
				if t >= da.get("hoi", INF):
					da["hoi"] += 1.0
					nguoi.hoi_mau(nguoi.mau_toi_da * 0.015)


func _hoi(phan_: float) -> void:
	if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau:
		nguoi.hoi_mau(nguoi.mau_toi_da * phan_)


func _nuoc_no(p: Vector3, co: float) -> void:
	tran.hinh_dong("kn_qu_trung", 5, 2, 9, 132, 122, Vector2(66, 61), p + Vector3(0, 0.9, 0.3), 28.0, randf() < 0.5, co)


# ---------------- 1. Rẽ Nước: lướt tới chém một nhát, hút ít máu

func _chieu_1() -> void:
	var q := _con_don(3.0)
	var p := q.position if q else _cho_nguoi() + huong * 1.4
	_vet_chem(p + Vector3(0, 0.95, 0.25), 0.8, LAM, 0.4 * ben)
	tran.rung(0.25)
	if q:
		_nuoc_no(p, 0.45)
		_danh(q, 3.2, 5.0, true)
		_hoi(0.05)


# ---------------- 2. Xoáy Lụa: xoay người ba vòng quạt, trúng càng nhiều con hồi càng nhiều

func _chieu_2() -> void:
	var p := goc2
	var s: Sprite3D = _hinh_lap("kn_qu_mua", 4, 2, 0, 4, 70.0, p + Vector3(0, 0.75, -0.2), 0.55, 14.0, 1.25)
	s.material_override.set_shader_parameter("phat", 1.1)
	for i in 3:
		_hen(0.14 * i, _vong_lua.bind(p, i))


func _vong_lua(p: Vector3, i: int) -> void:
	var r := 3.3
	_vong_song(p, r - 0.5 * (2 - i), LAM, 0.22)
	for j in 4:
		var g := TAU * j / 4.0 + i * 0.7
		_vet_chem(p + Vector3(cos(g) * 1.8, 0.8, sin(g) * 1.4), 0.6, LAM, -g)
	var n := _vung(p, r, 0.85, 1.0 if i < 2 else 7.0, i == 2).size()
	if n > 0:
		_hoi(0.012 * mini(n, 6))
		tran.rung(0.12)


# ---------------- 3. Sóng Vỗ: ba nhịp quạt, mỗi nhịp một lớp sóng, nhịp cuối hất ngã

func _chieu_3() -> void:
	_song(0)


func _song(i: int) -> void:
	var cuoi_ := i == gio_trung.size() - 1
	_nham_lai()
	tran.rung(0.3 if cuoi_ else 0.14)
	var lop := 3 if cuoi_ else 1
	for j in lop:
		var dau_ := j == lop / 2
		var k := _ban({"anh": "thuy_khi", "co": Vector2.ONE * (3.6 if cuoi_ else 2.6), "mau": LAM, "toc": 17.0, "tam_xa": 5.2 if cuoi_ else 4.6,
			"ban_kinh": 1.4 if cuoi_ else 1.2, "xuyen": true, "huong": huong.rotated(Vector3.UP, (j - lop / 2) * 0.5)}, func(q: Node3D) -> void:
				if da.has([i, q]):
					return
				da[[i, q]] = true
				_nuoc_no(q.position, 0.4 if cuoi_ else 0.26)
				_danh(q, 2.0 if cuoi_ else 0.95, 8.0 if cuoi_ else 0.8, cuoi_, 8.0 if cuoi_ else 0.0))
		if not dau_:
			k.position -= Vector3(0, 0.1, 0)


# ---------------- 4. Quạt Én: quạt bay ra rồi lượn về, về tay thì hồi máu

func _chieu_4() -> void:
	_ban({"tam": ["thuy_quat_nam_bay", 6, 4, 21, 30.0, 0.85, false], "mau": LAM, "toc": 20.0, "tam_xa": 9.0, "ban_kinh": 0.9,
		"het": _quat_ve}, func(q: Node3D) -> void:
			var p := q.position + Vector3(0, 1.0, 0)
			_nuoc_no(q.position, 0.42)
			_danh(q, 2.6, 2.0)
			tran.rung(0.18)
			_quat_ve(p))


func _quat_ve(p: Vector3) -> void:
	var s := DUNG_HINH.tao("thuy_quat_nam_bay", 6, 4, false)
	s.scale *= 0.85
	s.material_override.set_shader_parameter("phat", 1.15)
	_ve_tay(s, p, clampf(_phang(p - nguoi.position).length() / 17.0, 0.2, 0.7), func(cho: Vector3) -> void:
		s.frame = int(Time.get_ticks_msec() * 0.03) % 21
		for q: Node3D in _quai():          # trên đường về chém thêm mỗi con một nhát
			if _cach(q, cho) < 0.9 and not da.has(["ve", q]):
				da[["ve", q]] = true
				_danh(q, 1.2, -2.0), func() -> void:
		_hoi(0.06)
		tran.no(nguoi.position + Vector3(0, 1.0, 0.3), 0.7, LAM))


# ---------------- 5. Áo Sương: hồi ngay một phần máu, sáu giây sau còn hồi thêm. Người chơi chưa có hiệu ứng xấu nào để xoá.

func _chieu_5() -> void:
	_bat_buff("Áo Sương", 6.2)
	da["hoi"] = t + 1.0
	_hoi(0.22)
	nguoi.day = Vector3.ZERO
	_vong_song(nguoi.position, 2.2, LAM, 0.5)
	tran.hieu_ung_dat("kn_qu_toe", 8, 2, 8, 60, 84, Vector2(30, 76), nguoi.position + Vector3(0, 0, -0.15), 14.0)
	_den(nguoi.position + Vector3(0, 1.3, 0.5), 3.0, 4.5, 0.8)
