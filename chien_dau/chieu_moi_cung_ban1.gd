extends "res://chien_dau/chieu_moi.gd"
## BẢN CẤT KHO, bản chơi thử đầu tiên của phái Cung (Tên Rễ, Tên Ký Sinh, Mưa Phấn Mê, Rừng Gai, Mắt Rừng). Đang dùng: chieu_moi_cung.gd.
## Truy Phong Trại (Mộc), nam nữ chung: đánh xa cả bốn chiêu, khống chế và gây khó chịu.

const TAM := ["ten_bay", "ten_khi", "moc_cung_k_day", "moc_gay_k_re", "kn_cu_bui", "kn_cu_hat", "kn_cu_la", "song"]
const DOC := Color(0.62, 1.0, 0.35)

var mam: Array[Dictionary] = []      # hạt ký sinh đang bám: q, het, toi, cho, hinh
var lan_toi := 4                     # còn lan được mấy lần nữa
var phan: Dictionary = {}
var toi_phan := 0.0


func _init() -> void:
	mau_vai = LUC
	dong_tac = [[[J, -99, 99, 1.2]], [[JJ, -99, 99, 1.2]], [[K, -99, 99, 1.1]], [[JJJ, -99, 99, 1.1]], [[HAT, -99, 99, 1.3]]]
	nghi = [0.25, 0.25, 0.3, 0.3, 0.2]
	dai_tong = [2.5, 26.0, 6.0, 5.5, 11.0]


func _lam(delta: float) -> void:
	match so:
		1: _nuoi_mam()
		2: _roi_phan(delta)
		4:
			if _con_buff():
				_vong_quanh("kn_cu_la", 8, 1, 8, 6, 1.1, 0.9, 1.0, LUC, 0.0)


# ---------------- 1. Tên Rễ: trúng thì rễ mọc lên trói chân

func _chieu_1() -> void:
	_ban({"anh": "ten_bay", "co": Vector2(2.3, 0.77), "toc": 27.0, "mau": LUC}, func(q: Node3D) -> void:
		tran.no(q.position + Vector3(0, 0.7, 0.2), 0.8, LUC)
		if _danh(q, 2.8, 1.0) and q.con_song():
			q.troi_chan(2.2)
			tran.day_leo(q, 2.2)
			tran.rung(0.15))


# ---------------- 2. Tên Ký Sinh: hạt bám vào người, hút dần; địch gục thì nhảy sang con bên cạnh

func _chieu_2() -> void:
	_ban({"anh": "ten_bay", "co": Vector2(2.3, 0.77), "toc": 25.0, "mau": DOC, "nhuom": 0.5}, func(q: Node3D) -> void:
		tran.no(q.position + Vector3(0, 0.7, 0.2), 0.7, DOC)
		var p: Vector3 = q.position
		_danh(q, 1.0, 1.0)
		_bam(q, 6.0, p))


func _bam(q: Node3D, giay: float, p: Vector3) -> void:
	var m := {"q": q, "het": t + giay, "toi": t + 0.5, "cho": p, "hinh": null}
	if is_instance_valid(q) and q.con_song():
		m.hinh = _hinh_lap("kn_cu_bui", 4, 2, 0, 8, 26.0, Vector3(0, q.so.cao - 0.55, 0.12), giay, 4.0, 1.5, q)
		_nhuom(m.hinh, DOC, 0.35)
	mam.append(m)


func _nuoi_mam() -> void:
	for m in mam.duplicate():
		var q = m.q
		var song: bool = is_instance_valid(q) and q.con_song()
		if song:
			m.cho = q.position
			if t >= m.toi:
				m.toi += 0.5
				_ngam_mau(q, 0.5, DOC)
				song = q.con_song()
		if t >= m.het:
			mam.erase(m)
		elif not song:
			mam.erase(m)
			if is_instance_valid(m.hinh):
				m.hinh.queue_free()
			_lan(m)


func _lan(m: Dictionary) -> void:
	var gan: Node3D = null
	var xa_ := 5.5
	for q: Node3D in _quai():
		var x := _phang(q.position - m.cho).length()
		if x < xa_ and not mam.any(func(k: Dictionary) -> bool: return is_instance_valid(k.q) and k.q == q):
			xa_ = x
			gan = q
	if gan == null or lan_toi <= 0:
		return
	lan_toi -= 1
	var con_: float = maxf(m.het - t, 3.5)
	var h := DAN.new()
	h.tran = tran
	h.dich = gan
	h.toc = 9.0
	h.cung = 1.2
	h.mau = DOC
	h.tam = ["kn_cu_hat", 8, 3, 8, 12.0, 1.5, false]
	h.trung = func(q: Node3D) -> void: _bam(q, con_, q.position)
	h.position = m.cho + Vector3(0, 1.0, 0)
	tran.add_child(h)
	h.reset_physics_interpolation()


# ---------------- 3. Mưa Phấn Mê: phấn hoa rơi một vùng, địch bên trong đi loạng choạng

func _chieu_3() -> void:
	var p := _cho_danh(5.5)
	tran.vong_phep(p, 6.0, 4.0, Color(0.75, 1.0, 0.45))
	_vong_song(p, 2.8, LUC)
	for q in _vung(p, 2.8, 1.0, 0.0):
		if q.con_song():
			q.loang_choang(1.2)
	phan = _dat_khu([p], 2.8, 4.0, 0.5, func(q: Node3D) -> void:
		q.loang_choang(0.9)
		_ngam_mau(q, 0.35, DOC))


func _roi_phan(delta: float) -> void:
	if phan.is_empty() or t > phan.het - 0.4:
		return
	toi_phan -= delta
	if toi_phan <= 0.0:
		toi_phan = 0.06
		var g := randf() * TAU
		_roi_xuong("kn_cu_hat", phan.diem[0] + Vector3(cos(g), 0, sin(g)) * sqrt(randf()) * 2.7, Color(0.85, 1.0, 0.5), 0.5, 0.9, 3.2, 1.1, 8, 3, randi() % 24)


# ---------------- 4. Rừng Gai: gai mọc dọc đường tên bay, ai đứng trong thì đau và chậm

func _chieu_4() -> void:
	var diem: Array = []
	var k := _dat_khu(diem, 1.15, 4.0, 0.5, func(q: Node3D) -> void:
		q.lam_cham(0.8, LUC)
		_ngam_mau(q, 0.35, DOC))
	k.toi = t + 0.6
	var moc_gai := func(p: Vector3) -> void:
		var d_ := MatCao.san(p)
		diem.append(d_)
		for i in 3:
			_hen(1.05 * i, func() -> void: tran._re_cay(d_ + Vector3(randf_range(-0.3, 0.3), 0, randf_range(-0.3, 0.3)), randf() < 0.5))
	_ban({"anh": "ten_khi", "co": Vector2(3.4, 1.4), "toc": 24.0, "tam_xa": 11.0, "ban_kinh": 1.1, "xuyen": true, "mau": LUC, "buoc": 1.3, "di_qua": moc_gai},
		func(q: Node3D) -> void:
			_danh(q, 2.6, 3.0, true)
			q.lam_cham(1.0, LUC)
			tran.no(q.position + Vector3(0, 0.7, 0.2), 0.8, LUC)
			tran.rung(0.14))


# ---------------- 5. Mắt Rừng: mười giây, đòn J làm chậm và ngấm độc

func _chieu_5() -> void:
	_bat_buff("Mắt Rừng", 10.0)
	tran.vong_phep(nguoi.position, 3.4, 0.9, LUC)
	_den(nguoi.position + Vector3(0, 1.4, 0.5), 4.0, 5.0, 0.6)


func trung_j(q: Node3D) -> void:
	if q.con_song():
		q.lam_cham(1.5, LUC)
		q.bi_doc(4.0, sat * 0.3)
