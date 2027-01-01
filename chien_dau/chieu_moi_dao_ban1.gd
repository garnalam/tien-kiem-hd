extends "res://chien_dau/chieu_moi.gd"
## Phượng Hoàng Sơn, đại đao (Hỏa), nam nữ chung: chồng tầng cháy (tối đa 5) rồi cho nổ.

const TAM := ["hoa_dai_dao_k_cot", "kn_dn_chay", "kn_dnu_hoa", "kn_rn_chem", "hoa_khi", "song"]
const CHAY := 0.1          # một tầng cháy, mỗi nửa giây = bấy nhiêu lần sức đánh

var he_cu := 1.0


func _init() -> void:
	mau_vai = DO
	dong_tac = [[[J, -99, 99, 1.25]], [[JJ, -99, 99, 1.2]], [[K, -99, 99, 1.2]], [[JJJ, -99, 99, 1.2]], [[HAT, -99, 99, 1.4]]]
	nghi = [0.25, 0.3, 0.35, 0.3, 0.2]
	dai_tong = [1.5, 4.0, 2.0, 4.8, 11.0]


func _truoc(cach: float) -> void:
	match so:
		0: _tinh_lao(cach, 1.7)
		1: _tinh_lao(minf(cach, 5.0), 2.2, 0.0)


func _lam(delta: float) -> void:
	match so:
		0, 1: _lao(delta)
		4:
			if _con_buff():
				_vong_quanh("kn_dn_chay", 3, 1, 3, 5, 0.42, 0.45, 0.8, DO, 0.0)


func _dot(q: Node3D, tang: int) -> void:
	if is_instance_valid(q) and q.con_song():
		q.bi_chay(tang, sat * CHAY)


# ---------------- 1. Nung Đao: một nhát nặng, thêm hai tầng cháy

func _chieu_1() -> void:
	var q := _con_don(3.2)
	var p := q.position if q else _cho_nguoi() + huong * 1.8
	_vet_chem(p + Vector3(0, 0.95, 0.25), 0.85, DO, 0.5 * ben)
	tran._cot_lua(p, 0.85, false)
	tran.rung(0.32)
	if q:
		_danh(q, 3.0, 7.0, true)
		tran.no(p + Vector3(0, 0.9, 0.3), 1.2, DO)
		_dot(q, 2)


# ---------------- 2. Vòng Than: quét một vòng, để lại vành than cháy ba giây

func _chieu_2() -> void:
	var p := MatCao.san(goc2)
	_vong_song(p, 3.3, DO)
	tran.rung(0.25)
	for q in _vung(p, 3.3, 1.9, 5.0, true):
		_dot(q, 1)
	for i in 14:
		var g := TAU * i / 14.0
		_lua_dat(p + Vector3(cos(g), 0, sin(g)) * 2.8, 3.2, 0.72)
	_dat_khu([p], 3.3, 3.2, 1.0, func(q: Node3D) -> void:
		_ngam_mau(q, 0.3, DO)
		_dot(q, 1))


# ---------------- 3. Bùng Tro: mọi tầng cháy quanh đây nổ một lượt, nhiều tầng thì đau hơn

func _chieu_3() -> void:
	var dang_chay := _quai().filter(func(q: Node3D) -> bool: return q.chay_tang > 0 and _phang(q.position - goc2).length() < 10.0)
	dang_chay.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a == dich or (b != dich and a.position.distance_to(goc2) < b.position.distance_to(goc2)))
	if dang_chay.is_empty():          # không ai đang cháy: một cú nổ nhỏ quanh con đang nhắm, châm cho nó một tầng
		var p := MatCao.san(_cho_danh(2.0))
		tran._cot_lua(p, 0.9, false)
		for q in _vung(p, 1.9, 1.3, 4.0):
			_dot(q, 1)
		return
	_vong_song(goc2, 3.0, DO)
	for i in dang_chay.size():
		_hen(0.07 * i, _no_tro.bind(dang_chay[i]))


func _no_tro(q) -> void:
	if not is_instance_valid(q) or not q.con_song():
		return
	var n: int = q.het_chay()
	if n <= 0:
		return
	var p: Vector3 = q.position
	var s: Sprite3D = tran.hinh_dong("kn_dnu_hoa", 5, 2, 9, 98, 112, Vector2(49, 50), p + Vector3(0, 0.9, 0.3), 20.0, false, 0.55 + 0.13 * n, 1.25)
	s.rotation.z = randf() * 0.6
	tran._cot_lua(p, 0.6 + 0.12 * n, false)
	_den(p + Vector3(0, 1.2, 0.6), 2.0 + n, 5.0, 0.4)
	tran.rung(0.16 + 0.05 * n)
	_danh(q, 1.0 + 0.95 * n, 6.0, true)
	for b: Node3D in _quai():
		if b != q and _cach(b, p) < 1.9:
			_trung(b, 0.6, _phang(b.position - p).normalized() * 4.0)


# ---------------- 4. Lưỡi Lửa Dài: sóng lửa bay xa, đường nó qua cháy ba giây

func _chieu_4() -> void:
	tran.rung(0.25)
	var diem: Array = []
	var k := _dat_khu(diem, 1.1, 3.8, 1.0, func(q: Node3D) -> void:
		_ngam_mau(q, 0.25, DO)
		_dot(q, 1))
	k.toi = t + 1.0
	_ban({"anh": "hoa_khi", "co": Vector2(3.5, 3.5), "toc": 18.0, "tam_xa": 10.5, "ban_kinh": 1.3, "xuyen": true, "mau": DO, "buoc": 0.85,
		"di_qua": func(p: Vector3) -> void:
			diem.append(MatCao.san(p))
			_lua_dat(p + Vector3(randf_range(-0.3, 0.3), 0, randf_range(-0.35, 0.35)), 3.2, 0.78)},
		func(q: Node3D) -> void:
			_danh(q, 2.4, 6.0, true)
			_dot(q, 1)
			tran.no(q.position + Vector3(0, 0.8, 0.2), 0.9, DO)
			tran.rung(0.15))


# ---------------- 5. Máu Sôi: mười giây, đánh mạnh hơn một phần tư, đòn J thêm một tầng cháy

func _chieu_5() -> void:
	_bat_buff("Máu Sôi", 10.0)
	nguoi.he_sat *= 1.25
	da["he"] = true
	tran._cot_lua(nguoi.position - Vector3(0, 0, 0.3), 0.9, false)
	_vong_song(nguoi.position, 2.0, DO)


func _het_buff() -> void:
	if da.has("he") and is_instance_valid(nguoi):
		da.erase("he")
		nguoi.he_sat /= 1.25


func trung_j(q: Node3D) -> void:
	_dot(q, 1)
