extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Phượng Hoàng Sơn, đại đao (Hỏa), nam nữ chung: đánh gần ba chiêu, một chiêu xa, một chiêu buff. Lối chơi riêng: BIỂN LỬA, theo truyện Đan Hà và Chu Dã
## (docs/truyen_nhan_vat/vung_hoa.md): nhát đao nào cũng để lại vệt lửa trên đất, quái giẫm vào thì cháy, mình đi trong lửa thì nhanh và mạnh hơn (bien_lua.gd).
## 1 lướt chém xuyên một con, kéo theo vệt lửa · 2 quét một vòng lửa, khép lại thì bên trong bùng lên · 3 (buff) đi tới đâu lửa mọc tới đó, cháy gấp đôi
## 4 bổ đao xuống đất, lửa bò tới con ở xa, chạm vệt cũ thì vệt ấy cháy lại · 5 (mạnh nhất) gom hết lửa về lưỡi đao, bổ xuống nổ tung, chém thêm nhát chữ thập
## Hiệu ứng: nét mực đen mép than đỏ, mực bắn, tàn ảnh đen viền cam (net_muc.gd); lửa dưới đất ở bien_lua.gd.
## Hai hướng để dành làm nhánh tiến hóa: Chung Một Sợi Xích, Lửa Cũng Thở (docs/ky_nang/chieu_moi.md).

const NM := preload("res://chien_dau/net_muc.gd")
const TAM := ["kn_dm_chem", "kn_dm_chem2", "kn_dm_cheo", "kn_dm_cheo2", "kn_dm_no", "kn_dm_no_nho", "kn_dm_no_to", "kn_dm_vong", "kn_dm_vong_nho", "kn_dm_vong_to",
		"kn_dm_bo", "kn_dm_bo_to", "kn_dm_song", "kn_dm_song_doc", "kn_dm_hao", "hoa_dai_dao_vet_muc"]
const T_BUFF := 10.0
const R_VONG := 3.1          # chiêu 2
const T_VONG := 0.42
const TAM_XA := 11.0         # chiêu 4
const TOC_LUA := 21.0
const R_BO := 4.8            # chiêu 5

var lua_manh := 1.0
var vong_luc := -1.0
var vong_tam := Vector3.ZERO
var vong_goc := 0.0
var song: Array[Sprite3D] = []      # chiêu 4: sóng đao chạy sát đất, hai bóng nhỏ dần theo sau
var bo_cho := Vector3.ZERO   # chiêu 4: lửa đang bò tới đâu
var bo_di := 0.0
var bo_luc := -1.0
var cuoi_vet := Vector3.INF
var gom_duoc := 0            # chiêu 5
var hao: Sprite3D
var hao_tu := 0.0
var nhip_bong := 0.0


func _init() -> void:
	mau_vai = DO
	bong_dam = true
	bong_muc = true
	# Chu Dã dùng khung đòn J, JJ, JJJ, K, hất (lưỡi đao vẽ liền trong hình); Đan Hà: tu_the_dao.gd
	dong_tac = [[[J, -4, 6, 1.15]], [[JJ, -7, 7, 1.15]], [[HAT, -99, 8, 0.95]], [[JJJ, -7, 7, 1.0]], [[K, -7, -3, 0.75], [JJJ, -6, 9, 0.95]]]
	doan_chinh = [0, 0, 0, 0, 1]
	nghi = [0.22, 0.5, 0.35, 0.32, 0.5]
	dai_tong = [1.0, 1.4, T_BUFF + 0.6, 1.8, 2.0]


func _bl() -> Node3D:
	return nguoi.bien_lua if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau and is_instance_valid(nguoi.bien_lua) else null


func _chay_no(q: Variant, tang: int) -> void:
	if is_instance_valid(q) and q.con_song():
		q.bi_chay(tang, sat * 0.1 * (2.0 if _bl() and _bl().buff > 0.0 else 1.0))


func _truoc(cach: float) -> void:
	if _bl() and _bl().trong_lua:
		lua_manh = _bl().MANH
	match so:
		0:
			_tinh_lao(cach, -1.7, 4.2)
			_hen(maxf(tc - 0.05, 0.0), func() -> void: _net("chem", _cho_chem(), 0.74, 1.7))
		1: _tinh_lao(minf(cach, 6.0), 1.4, 0.0)
		4:
			_tinh_lao(minf(cach, 7.0), 2.0, 0.0)
			_nhin(Vector3(0, 0, -1.0))
			if _bl():
				gom_duoc = _bl().gom(13.0, tc, _mui_dao)
			_hen(maxf(tc - 0.083, 0.0), func() -> void: _net("bo_to", _cho_bo() - _ngang() * 1.6 + Vector3(0, 2.1, 0.3), 1.0, 0.9))
		3:
			if nguoi.tu_the().size() > 0:      # khung của Chu Dã đã vẽ sẵn vệt bổ
				_hen(maxf(tc - 0.067, 0.0), func() -> void: _net("bo", nguoi.position + _ngang() * 0.2 + Vector3(0, 1.35, 0.2), 1.0, 0.6))


func _nhin(v: Vector3) -> void:
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _mui_dao() -> Vector3:
	return _cho_nguoi() - huong * 0.3 + Vector3(0, 2.4, 0.05) if is_instance_valid(nguoi) else goc2


func _exit_tree() -> void:
	super()
	if so == 4:
		_nhin(Vector3.ZERO)
	for x: Variant in [hao] + song:
		if is_instance_valid(x):
			x.queue_free()


func _chieu(nhan: float) -> float:
	return nhan * lua_manh


## Có mực bắn riêng rồi, tắt chớp chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


## Phía trước mặt nhìn trên màn hình: chém lên hay xuống thì nét bút vẫn nằm chéo sang bên một chút.
func _ngang() -> Vector3:
	return huong if absf(huong.x) > 0.5 else huong * 0.25 + Vector3(ben * 0.75, 0, 0)


func _net(ten: String, p: Vector3, co := 1.0, gan := 1.0, nguoc_ := false) -> void:
	_bao_san(NM.hinh(tran, ten, p, co, (ben < 0.0) != nguoc_, gan))


func _muc_ban(q: Node3D, ten := "no", co := 1.0) -> void:
	_net(ten, q.position + Vector3(0, 0.95, 0.3), co, 1.0)


## Tàn ảnh lúc nhảy bổ (chiêu 4, 5).
func _bong_nhay(delta: float) -> void:
	nhip_bong -= delta
	if t < tc and nhip_bong <= 0.0 and _trong_chieu():
		nhip_bong = 0.13
		nguoi._de_bong(0.34, 0.4, mau_sang, 1.3, true, true)


func _lam(delta: float) -> void:
	if _trong_chieu():
		nguoi.vet.visible = false      # vệt đao cam của đòn thường
	match so:
		0:
			_lao(delta)
			if _bl() and t > tc * 0.25 and t < tc + 0.05 and (cuoi_vet == Vector3.INF or _phang(nguoi.position - cuoi_vet).length() > 0.4):
				if cuoi_vet != Vector3.INF:
					_bl().duong(cuoi_vet, nguoi.position, 6.0)
				cuoi_vet = nguoi.position
		1:
			_lao(delta)
			_quet_vong()
		2:
			if is_instance_valid(hao):
				hao.frame = int(maxf(t - hao_tu, 0.0) * 13.3) % 8
				hao.scale = Vector3(0.88, 1.05, 1.0) * clampf((t - hao_tu) / 0.25, 0.01, 1.0)
				var con: float = _bl().buff if _bl() else 0.0
				hao.visible = con > 0.0 and nguoi.trang_thai != nguoi.KY_NANG or t < 1.0
				if t > hao_tu + 0.3:
					hao.material_override.set_shader_parameter("tan", 1.0 - clampf(con / 0.5, 0.0, 1.0))
				if con <= 0.0 and t > tc + 0.1:
					hao.queue_free()
		3:
			_bong_nhay(delta)
			_lua_bo(delta)
		4:
			_lao(delta)
			_bong_nhay(delta)
			# Đan Hà nhảy bổ xuống (khung của Chu Dã đã vẽ sẵn cú nhảy)
			if t < tc:
				cao = (1.5 if nguoi.tu_the().size() > 0 else 0.0) * sin(PI * clampf((t / tc - 0.45) / 0.55, 0.0, 1.0))
			else:
				cao = 0.0
				if t > tc + 0.6 and _mot_lan("thoi_nhin"):
					_nhin(Vector3.ZERO)


# ---------------- 1. Bước Qua Lửa: lướt chém xuyên qua một con, sau lưng là một đường lửa dài

func _cho_chem() -> Vector3:
	var p := dich.position if _co_dich() and _cach(dich, _cho_nguoi()) < 4.2 else _cho_nguoi() + huong * 0.3
	return p - _ngang() * 0.45 + Vector3(0, 1.3, 0.3)


func _chieu_1() -> void:
	var q := _con_don(4.2)
	var p: Vector3 = q.position if q else _cho_nguoi() - huong * 0.6
	NM.tan(tran, p + Vector3(0, 1.0, 0.6), 2.2, 16)
	_hen(0.033, func() -> void: _net("chem2", p - _ngang() * 0.3 + Vector3(0, 1.2, 0.3), 0.76, 1.8))
	tran.rung(0.28)
	if _bl():
		_bl().duong(nguoi.position, nguoi.position + huong * 0.9, 6.0)
	if q:
		_muc_ban(q, "no", 0.9)
		_danh(q, _chieu(2.3), 0.0, true)
		_dung_hinh(0.05)
		_chay_no(q, 2)


# ---------------- 2. Khép Vòng: mũi đao kéo lửa chạy một vòng quanh mình, vòng khép lại thì bên trong bùng lên

func _chieu_2() -> void:
	vong_tam = MatCao.san(nguoi.position)
	vong_goc = atan2(huong.z, huong.x)
	vong_luc = t
	tran.rung(0.2)
	_bao_san(NM.vong(tran, "vong", vong_tam + Vector3(0, 0.75, 0), 1.0, vong_goc, ben))
	for q in _vung(vong_tam, R_VONG + 0.4, _chieu(1.1), -2.5):
		_muc_ban(q, "no_nho")
		_chay_no(q, 1)


func _quet_vong() -> void:
	if vong_luc < 0.0:
		return
	var u := clampf((t - vong_luc) / T_VONG, 0.0, 1.0)
	var g := vong_goc + ben * TAU * u
	if _bl():
		_bl().cung(vong_tam, R_VONG, g - ben * minf(TAU * u, 0.9), ben * minf(TAU * u, 0.9), 5.0, 0.0, 1)
	if u >= 1.0:
		vong_luc = -1.0
		if _bl():
			_bl().bung_tron(vong_tam, R_VONG - 1.0)


# ---------------- 3. Lần Thứ Mười (buff)

func _chieu_3() -> void:
	tran.hien_so(nguoi.position + Vector3(0, 0.7, 0), "Lần Thứ Mười", DO.lightened(0.3), 1.2)
	tran.rung(0.3)
	var p := MatCao.san(nguoi.position)
	NM.song_dat(tran, p, 2.6, 0.4)
	NM.tan(tran, p + Vector3(0, 1.2, 0.3), 2.2, 18)
	_bao_san(NM.vong(tran, "vong_nho", p + Vector3(0, 0.5, 0), 1.0, 0.0, 1.0))
	_hen(0.1, func() -> void: _bao_san(NM.vong(tran, "vong_nho", p + Vector3(0, 1.3, 0), 0.8, 0.0, -1.0)))
	_hen(0.18, func() -> void: NM.tan(tran, nguoi.position + Vector3(0, 1.4, 0.2), 1.5, 10, 0.08, 2.4, true))
	_den(nguoi.position + Vector3(0, 1.4, 0.5), 3.5, 5.0, 0.7)
	if _bl():
		_bl().bat_buff(T_BUFF)
		for i in 7:
			var g := TAU * i / 7.0
			_bl().them(nguoi.position + Vector3(cos(g), 0, sin(g)) * 0.9, 5.0, 0.04 * i)
	hao = NM.tam_hinh("hao")      # lửa bốc sau lưng, hai bên người
	hao.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_INHERIT
	hao.position = Vector3(0, 0.12, -0.5)
	hao.scale *= 0.01
	hao_tu = t + 0.067
	nguoi.add_child(hao)


# ---------------- 4. Lửa Bò: bổ đao xuống đất, lửa chạy sát đất tới con ở xa; chạm vệt cũ thì cả vệt ấy bùng lại

func _chieu_4() -> void:
	tran.rung(0.32)
	bo_cho = MatCao.san(_cho_nguoi() + huong * 1.3)
	bo_luc = t
	cuoi_vet = bo_cho
	_net("no", bo_cho + Vector3(0, 0.35, 0.3), 0.8, 0.8)
	NM.song_dat(tran, bo_cho, 2.0, 0.35)
	var doc := absf(huong.z) > absf(huong.x) * 1.4      # chạy lên, chạy xuống màn hình thì dùng hình sóng nhìn dọc
	for i in 3:
		var s := NM.tam_hinh("song_doc" if doc else "song", 1.0 - 0.17 * i)
		s.visible = i == 0
		tran.add_child(s)
		_bao_san(s)
		song.append(s)


func _lua_bo(delta: float) -> void:
	if bo_luc < 0.0:
		return
	var toi := bo_cho + huong * 10.0
	if _co_dich() and _cach(dich, nguoi.position) < TAM_XA + 2.0:
		toi = dich.position
	var v := _phang(toi - bo_cho)
	var h := v.normalized() if v.length() > 0.05 else huong
	var buoc := minf(TOC_LUA * delta, v.length())
	bo_cho = MatCao.san(bo_cho + h * buoc)
	bo_di += buoc
	for i in song.size():
		var s := song[i]
		var lui_ := 0.91 * i      # bóng sau chậm hơn 2,6 nhịp
		s.visible = bo_di >= lui_
		s.frame = (int((t - bo_luc) * 18.0) + i) % 4
		s.position = MatCao.san(bo_cho - h * lui_) + NM.MAY * (0.5 - 0.1 * i)
		if s.hframes == 4 and s.texture.resource_path.ends_with("_doc.png"):
			s.flip_v = h.z > 0.0
			s.position.y += 0.35
			s.rotation.z = -atan2(h.x, absf(h.z) * 0.6) * (1.0 if h.z < 0.0 else -1.0) * 0.8
		else:
			s.flip_h = h.x < 0.0
			s.offset.x = absf(s.offset.x) * (1.0 if s.flip_h else -1.0)
			s.position += Vector3(0, 0.05, 0.25 - 0.05 * i)
			s.rotation.z = atan2(-h.z * 0.6, absf(h.x)) * (1.0 if h.x >= 0.0 else -1.0)
	if _bl() and _phang(bo_cho - cuoi_vet).length() > 0.4:
		_bl().duong(cuoi_vet, bo_cho, 5.0)
		if not da.has("lai") and _bl().chay_lai(bo_cho, 5.0) > 2:
			da["lai"] = true
			tran.rung(0.2)
		cuoi_vet = bo_cho
	for q: Node3D in _quai():
		if q != dich and _cach(q, bo_cho) < 1.0 and _mot_lan("qua%d" % q.get_instance_id()):
			_muc_ban(q, "no_nho")
			_danh(q, _chieu(1.3), 3.0, true)
			_chay_no(q, 1)
	if _phang(toi - bo_cho).length() > 0.35 and bo_di < TAM_XA:
		return
	bo_luc = -1.0
	for x in song:
		x.queue_free()
	song.clear()
	tran.rung(0.4)
	var p := bo_cho
	_net("chem", p - _ngang() * 0.45 + Vector3(0, 1.3, 0.3), 0.7, 1.5)
	_hen(0.083, func() -> void: _net("chem2", p - _ngang() * 0.3 + Vector3(0, 1.2, 0.3), 0.72, 1.6))
	_net("no", p + Vector3(0, 0.95, 0.3))
	NM.tan(tran, p + Vector3(0, 1.0, 0.6), 2.4, 18)
	if _bl():
		_bl().them(bo_cho, 5.0, 0.0, 1.0)
		for i in 6:
			var g := TAU * i / 6.0
			_bl().them(bo_cho + Vector3(cos(g), 0, sin(g)) * 0.95, 5.0, 0.05, 1.0)
	for q: Node3D in _quai():
		if _cach(q, bo_cho) < 1.9:
			_danh(q, _chieu(2.6 if q == dich else 1.6), 3.0, true, 4.5)
			_chay_no(q, 2)


# ---------------- 5. Cả Biển Cùng Cháy: mọi vệt lửa bay về lưỡi đao, bổ xuống nổ tung, rồi hai nhát chữ thập

func _cho_bo() -> Vector3:
	return MatCao.san(dich.position if _co_dich() and _cach(dich, _cho_nguoi()) < 3.4 else _cho_nguoi() + huong * 1.8)


func _chieu_5() -> void:
	var p := _cho_bo()
	var to := 1.0 + 0.004 * mini(gom_duoc, 70)      # gom được nhiều lửa thì nổ to hơn
	var them_ := 0.045 * mini(gom_duoc, 70)
	tran.rung(0.75)
	_dung_hinh(0.06)
	_den(p + Vector3(0, 2.5, 1.5), 5.0, 9.0, 0.9)
	_net("no_to", p + Vector3(0, 0.9, 0.4), to, 1.4)
	NM.song_dat(tran, p, (R_BO + 0.6) * to, 0.5)
	NM.tan(tran, p + Vector3(0, 1.0, 0.8), 4.0, 34, 0.12, 0.9)
	_hen(0.067, func() -> void: _bao_san(NM.vong(tran, "vong_to", p + Vector3(0, 0.7, 0), 1.0, vong_goc, ben, 1.25)))
	_hen(0.4, func() -> void: _net("cheo", p - _ngang() * 0.9 + Vector3(0, 1.9, 0.4), 1.0, 1.8))
	_hen(0.483, func() -> void: _net("cheo2", p - _ngang() * 0.8 + Vector3(0, 1.8, 0.4), 1.0, 1.9))
	for q in _vung(p, R_BO, _chieu(4.4 + them_), 5.0, true, 6.5):
		_chay_no(q, 3)
	_hen(0.45, func() -> void:      # nhát chữ thập: thêm một luồng lửa
		tran.rung(0.3)
		_net("no", p + Vector3(0, 1.1, 0.4), 1.0, 1.5)
		NM.song_dat(tran, p, R_BO + 0.2, 0.45)
		for q in _vung(p, R_BO, _chieu(0.9), 2.0):
			_chay_no(q, 1))
	if _bl():      # chỗ vừa bổ xuống lại thành một vũng lửa mới
		for i in 22:
			var g := i * 2.4
			var r := 0.75 * sqrt(float(i) + 0.3)
			_bl().them(p + Vector3(cos(g), 0, sin(g)) * r, 4.5, 0.1 + r * 0.05, 1.0)
