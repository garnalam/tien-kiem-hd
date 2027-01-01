extends "res://chien_dau/chieu_moi.gd"
## Phái tiêu (Hỏa), nam nữ chung: đánh xa cả bốn chiêu, chồng tầng cháy (tối đa 5), để đất cháy.

const TAM := ["kn_dn_chay", "kn_dn_no", "kn_dnu_hoa", "tieu4_xoay", "tieu4_nam_xoay", "tieu4_banh", "tieu4_nam_banh", "song"]
const CHAY := 0.1          # một tầng cháy, mỗi nửa giây = bấy nhiêu lần sức đánh
const HE_TOC := 1.3

var ghim: Dictionary = {}          # Tiêu Mặt Trời đang ghim: q, het, toi, hinh, cho
var buoc_cu := Vector3.INF
var dat_nong: Array = []           # Hơi Nóng: các chỗ đất đang cháy [chỗ, hết lúc nào]
var toi_nong := 0.0


func _init() -> void:
	mau_vai = DO
	dong_tac = [[[J, -4, 1, 1.4], [JJ, -4, 1, 1.4], [J, -4, 99, 1.3]], [[JJJ, -99, 99, 1.2]], [[JJ, -99, 99, 1.15]], [[K, -99, 99, 1.25]], [[HAT, -99, 99, 1.4]]]
	nghi = [0.25, 0.3, 0.25, 0.3, 0.15]
	dai_tong = [2.5, 9.5, 5.0, 6.0, 13.5]


func _lam(delta: float) -> void:
	match so:
		0:
			for i in range(1, gio_trung.size()):
				if t >= gio_trung[i] and _mot_lan("tieu%d" % i):
					_nem()
		1: _giu_ghim()
		4: _hoi_nong(delta)


func _dot(q: Node3D, tang: int) -> void:
	if is_instance_valid(q) and q.con_song():
		q.bi_chay(tang, sat * CHAY)


# ---------------- 1. Châm Ngòi: ba phi tiêu liên tiếp, mỗi cái thêm một tầng cháy

func _chieu_1() -> void:
	_nem()


func _nem() -> void:
	_nham_lai()
	_ban({"tam": [nguoi._bo_tieu() + "_xoay", 16, 1, 16, 34.0, 0.8, false], "mau": DO, "toc": 25.0, "ban_kinh": 0.8}, func(q: Node3D) -> void:
		tran.no(q.position + Vector3(0, 0.9, 0.3), 0.8, DO)
		_danh(q, 1.0, 1.0)
		_dot(q, 1)
		tran.rung(0.1))


# ---------------- 2. Tiêu Mặt Trời: phi tiêu lớn ghim vào người, thiêu sáu giây rồi nổ

func _chieu_2() -> void:
	var ten: String = nguoi._bo_tieu() + "_banh"
	_ban({"tam": [ten, 16, 1, 16, 26.0, 0.8, false], "mau": DO, "toc": 17.0, "ban_kinh": 1.0}, func(q: Node3D) -> void:
		tran.rung(0.22)
		var p := q.position
		_danh(q, 1.4, 1.0)
		_dot(q, 1)
		var s := DUNG_HINH.tao(ten, 16, 1, false)
		s.material_override.set_shader_parameter("phat", 1.25)
		s.scale *= 0.5
		s.top_level = true
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s)
		s.global_position = p + Vector3(0, 1.0, 0.3)
		ghim = {"q": q, "het": t + 6.0, "toi": t + 0.5, "hinh": s, "cho": p, "nhip": 0})


func _giu_ghim() -> void:
	if ghim.is_empty():
		return
	var q = ghim.q
	var con: bool = is_instance_valid(q) and q.con_song()
	if con:
		ghim.cho = q.position
	var con_lau: float = ghim.het - t
	var s: Sprite3D = ghim.hinh
	s.global_position = ghim.cho + Vector3(0, 1.0 + (q.cao if con else 0.0), 0.3)
	s.frame = int(t * 26.0) % 16
	s.material_override.set_shader_parameter("trang", 0.6 if con_lau < 1.0 and int(t * 12.0) % 2 == 0 else 0.0)      # sắp nổ thì chớp
	if con and t >= ghim.toi:
		ghim.toi += 0.5
		ghim.nhip += 1
		_ngam_mau(q, 0.22, DO)
		if ghim.nhip % 4 == 0:
			_dot(q, 1)
	if con_lau <= 0.0 or not is_instance_valid(q) or not q.con_song():
		var p := MatCao.san(ghim.cho)
		s.queue_free()
		ghim = {}
		_no_lon(p)


func _no_lon(p: Vector3) -> void:
	var s: Sprite3D = tran.hinh_dong("kn_dnu_hoa", 5, 2, 9, 98, 112, Vector2(49, 50), p + Vector3(0, 0.9, 0.3), 18.0, false, 1.25, 1.25)
	s.rotation.z = randf() * 0.6
	tran._cot_lua(p, 1.1, false)
	_vong_song(p, 2.4, DO)
	_den(p + Vector3(0, 1.2, 0.6), 6.0, 6.0, 0.5)
	tran.rung(0.4)
	for q in _vung(p, 2.4, 2.6, 7.0, true):
		_dot(q, 1)


# ---------------- 3. Dẫn Hỏa: phi tiêu nảy qua năm con, chép tầng cháy của con trước sang con sau

func _chieu_3() -> void:
	_ban({"tam": [nguoi._bo_tieu() + "_xoay", 16, 1, 16, 34.0, 0.95, false], "mau": DO, "toc": 22.0, "ban_kinh": 0.9}, func(q: Node3D) -> void: _nay(q, [], 1))


func _nay(q: Node3D, qua: Array, tang: int) -> void:
	qua = qua + [q]
	var p := q.position
	tran.no(p + Vector3(0, 0.9, 0.3), 1.0, DO)
	tran.hinh_dong("kn_dn_no", 8, 1, 8, 118, 98, Vector2(59, 49), p + Vector3(0, 0.9, 0.3), 28.0, false, 0.8)
	_danh(q, 1.7, 1.5)
	tang = maxi(tang, q.chay_tang + 1)
	_dot(q, maxi(tang - q.chay_tang, 1))
	tran.rung(0.12)
	if qua.size() >= 5:
		return
	var sau: Node3D = null
	var gan := 6.0
	for b: Node3D in _quai():
		var x := _phang(b.position - p).length()
		if x < gan and b not in qua:
			gan = x
			sau = b
	if sau == null:
		return
	var k := DAN.new()
	k.tran = tran
	k.dich = sau
	k.mau = DO
	k.toc = 18.0
	k.cung = 0.7
	k.tam = [nguoi._bo_tieu() + "_xoay", 16, 1, 16, 34.0, 0.95, false]
	k.trung = func(b: Node3D) -> void: _nay(b, qua, mini(tang, 5))
	k.position = p + Vector3(0, 1.0, 0)
	tran.add_child(k)
	k.reset_physics_interpolation()


# ---------------- 4. Mưa Tàn Lửa: tàn lửa rơi xuống một vùng, mặt đất cháy năm giây

func _chieu_4() -> void:
	var p := MatCao.san(_cho_danh(5.5))
	var r := 3.0
	tran.vong_phep(p, r * 2.0, 1.0, DO)
	for i in 16:
		var g := randf() * TAU
		var x := r * sqrt(randf())
		var cho := MatCao.san(p + Vector3(cos(g) * x, 0, sin(g) * x * 0.9))
		_hen(0.035 * i, func() -> void:
			_roi_xuong("kn_dn_chay", cho, DO, 0.0, 0.85, 5.5, 0.3, 3, 1, i % 3)
			_hen(0.3, func() -> void:
				tran.no(cho + Vector3(0, 0.3, 0.1), 0.5, DO)
				_lua_dat(cho, 5.0, 0.8)))
	_hen(0.38, func() -> void:
		tran.rung(0.28)
		_vong_song(p, r, DO)
		for q in _vung(p, r, 1.9, 1.0):
			_dot(q, 1)
		_dat_khu([p], r, 5.0, 1.0, func(q: Node3D) -> void:
			_ngam_mau(q, 0.32, DO)
			_dot(q, 1)))


# ---------------- 5. Hơi Nóng: mười giây chạy nhanh, bước qua đâu đất cháy đó

func _chieu_5() -> void:
	_bat_buff("Hơi Nóng", 10.0)
	nguoi.he_toc *= HE_TOC
	da["he"] = true
	_vong_song(nguoi.position, 2.0, DO)
	tran._cot_lua(nguoi.position - Vector3(0, 0, 0.3), 0.8, false)


func _hoi_nong(_delta: float) -> void:
	if _con_buff():
		_vong_quanh("kn_dn_chay", 3, 1, 3, 3, 0.35, 0.3, 0.6, DO, 0.0)
		if _phang(nguoi.position - buoc_cu).length() > 0.75:
			buoc_cu = nguoi.position
			dat_nong.append([MatCao.san(buoc_cu), t + 3.0])
			_lua_dat(buoc_cu, 3.0, 0.62)
	dat_nong = dat_nong.filter(func(o_: Array) -> bool: return o_[1] > t)
	if t < toi_nong or dat_nong.is_empty():
		return
	toi_nong = t + 0.5
	for q: Node3D in _quai():
		if dat_nong.any(func(o_: Array) -> bool: return _cach(q, o_[0]) < 0.9):
			_ngam_mau(q, 0.2, DO)
			if not da.has(["nong", q]) or t > da[["nong", q]]:
				da[["nong", q]] = t + 1.4
				_dot(q, 1)


func _het_buff() -> void:
	if da.has("he") and is_instance_valid(nguoi):
		da.erase("he")
		nguoi.he_toc /= HE_TOC
