extends "res://chien_dau/chieu_truong_chung.gd"
## Một lần ra chiêu 1-5 của Hỏa phi tiêu nữ (Nhật Sa). Hình hiệu ứng và dáng người phát lại y như ảnh động đã duyệt (tools/gif_chieu_tieu_nu.py):
## tools/ghep_tieu_nu.py ghi sẵn từng nhịp 0,03 giây hình nào nằm đâu (chien_dau/tieu_nu_hu<n>.gd), chân cô đi đâu, lúc nào quái trúng đòn.
## 1 Lưu Ly Vũ, 2 Tứ Phương Tiếp Tiêu, 3 Ảo Ảnh Hoàng Sa, 4 Kim Tiêu Vũ (múa cầm tiêu len giữa bầy, mỗi con một nhát, vệt vàng bừng sáng cùng lúc), 5 Nhật Thực: mặt trăng che mặt trời, trời tối, bóng thật của mọi con quái
## trong vùng nhật thực đứng dậy sau lưng chúng (bóng làm theo quái thật, tấm kn_tnu_bong.png), một nhát tiêu là cả vùng cùng trúng.

const KHUNG := preload("res://chien_dau/hoa_tieu4_kn.gd").CHIEU
const HU := [preload("res://chien_dau/tieu_nu_hu1.gd"), preload("res://chien_dau/tieu_nu_hu2.gd"), preload("res://chien_dau/tieu_nu_hu3.gd"),
	preload("res://chien_dau/tieu_nu_hu4.gd"), preload("res://chien_dau/tieu_nu_hu5.gd")]
const BONG := preload("res://chien_dau/tieu_nu_bong.gd")
const NGHI := [0.5, 0.5, 0.6, 0.6, 0.9]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp
const NANG := Color(1.0, 0.72, 0.32)
const TAM := ["kn_tnu1_0", "kn_tnu2_0", "kn_tnu3_0", "kn_tnu4_0", "kn_tnu5_0", "kn_tnu_bong"]      # giữ sẵn trong bộ nhớ
const VUNG5 := 3.4          # m: bán kính vùng nhật thực
const LOAI_BONG := {"ma": 0, "khi": 1, "coc": 2}

const GAN := preload("res://chien_dau/tieu_nu_gan.gd")      # hình nào, đòn nào của ảnh động duyệt thuộc về con quái ảo thứ mấy (tools/gan_tieu_nu.py)
const BAY := 4.5            # m: quái đứng quanh con đang nhắm bấy nhiêu thì cùng dính chiêu 1-4
const VAI_SAU := 0.35       # một con nhận nhiều vai: từ vai thứ hai trở đi sát thương còn bấy nhiêu
const NAY := 3.5            # trúng nhát cuối thì nảy lên khỏi đất (m/giây)
const SAU_DICH := 1.2       # chiêu 3: thành mọc sau lưng con quái bấy nhiêu mét

var gan: Dictionary         # bảng GAN của chiêu này, hướng này
var con: Array = []         # quái thật đang nhận vai: {q, p: chỗ đứng, vai, dau: vai đầu tiên trúng, giu: chỗ bị khựng, xong}
var chu := {}               # vai -> con nào giữ
var tha := {}               # chiêu 2: lúc thả tay ở chặng này người đang dời bao nhiêu
var thanh_cho := Vector2.ZERO     # chiêu 3: chân thành ở đâu
var buoc_toi := 1.0         # chiêu 3: cô bước tới bao nhiêu phần của ảnh động
var bong: Array = []        # chiêu 5: [quái, lớp bóng, giờ bắt đầu đứng dậy]


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_tnu"
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 4.0]
	mau_sang = NANG
	gan_sat = []


func _vao(cach: float) -> void:
	super._vao(cach)
	trong_mo = true
	gan = GAN.GAN[so][mat]
	var dai: float = {"trai": [1.0, 1.0, 1.0, 1.45], "xuong": [1.35, 1.35, 9.0 / 8.4 * 1.35, 1.55], "len": [1.35, 1.35, 7.5 / 8.4 * 1.35, 1.55]}[mat][mini(so, 3)]
	match so:
		0: _dat_giua(_diem_toi(5.4 * dai), 5.4, 0.0, true, 0.48)
		1: _dat_giua(_diem_toi(3.8 * dai), 3.8, 0.0, true, 0.28)
		2:
			thanh_cho = _diem_toi(8.4 * dai)
			_dat_giua(_diem_toi(8.4 * dai - SAU_DICH), 8.4 - SAU_DICH, 4.0, false, 0.5)
		3: _dat_giua(_diem_toi(3.7 * dai), 3.7 * 1.45, 0.0, true, 0.6)
		4: _dat_giua(GAN.CHO[4][mat][0], 2.0, 0.0, false, hu.MOC[2])


## Đi tới m mét (theo hướng đánh) là điểm duyệt nào.
func _diem_toi(m: float) -> Vector2:
	return Vector2(m * KX, 0.0) if mat == "trai" else Vector2(0.0, m * KZ * signf(huong.z))


## Con quái đang nhắm phải nằm đúng điểm g của thế đánh gốc (g_ngang: điểm đó ở hướng ngang cách người mấy mét). Xem _dat_tam (chieu_giao.gd).
func _dat_giua(g: Vector2, g_ngang: float, quanh: float, chan: bool, chot: float) -> void:
	tam_goc = g
	tam_cach = _toi_goc(g)
	keo_quanh = quanh
	keo_chan = chan
	keo_chot = chot
	if mat != "trai":
		var b: Array = hu.BUOC.trai
		var v: Array = hu.VE.trai
		for k in b.size() - 1:
			for j in range(b[k], b[k + 1]):
				var s: float = v[j * 6 + 1] / KX * tam_cach / g_ngang
				keo_noi[k * 100000 + int(v[j * 6])] = s
				keo_noi_tb[int(v[j * 6])] = s
	_bam_dich(1.0)


## Chỗ trong cảnh -> điểm duyệt (ngược lại của _the_gioi).
func _ve_diem(p: Vector3) -> Vector2:
	var w := p - goc
	if mat == "trai":
		var f := w.x * ben
		return Vector2(f * KX - lech.x * 2.0, (w.z - f * ke) * KZ)
	return Vector2((w.x - absf(w.z) * ke) * KX - lech.x * 2.0, w.z * KZ)


## Giao vai cho quái thật: con đang nhắm và mấy con quanh nó. Vai xếp theo thứ tự cô đi tới, quái cũng vậy; một mình thì nhận hết các vai.
func _giao_vai() -> void:
	if not _mot_lan("vai"):
		return
	var giua := _the_gioi(tam_goc.x + keo_dich.x, tam_goc.y + keo_dich.y, 0.0)
	var ds := _quai().filter(func(q: Node3D) -> bool: return ((q.position - giua) * Vector3(1, 0, 1)).length() < BAY)
	ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.distance_squared_to(giua) < b.position.distance_squared_to(giua))
	ds = ds.slice(0, 8)
	if so != 2:
		ds.sort_custom(func(a: Node3D, b: Node3D) -> bool: return (a.position - goc).dot(huong) < (b.position - goc).dot(huong))
	for q: Node3D in ds:
		con.append({"q": q, "p": q.position, "vai": [], "dau": -1, "giu": null, "xong": false, "cao": 0.0})
	if con.is_empty() or so == 2:
		return
	var thu_tu := [0, 1, 2, 3, 4]
	thu_tu.sort_custom(func(a: int, b: int) -> bool: return _toi_goc(GAN.CHO[so][mat][a]) < _toi_goc(GAN.CHO[so][mat][b]))
	for i in maxi(5, con.size()):
		var m: Dictionary = con[i * con.size() / 5 if con.size() < 5 else i]
		m.vai.append(thu_tu[i % 5])
		if i < 5:
			chu[thu_tu[i]] = m


## Đòn của vai nào thì con quái giữ vai đó trúng. Trúng nhát đầu thì khựng tại chỗ tới nhát cuối; một con giữ nhiều vai thì các vai sau nhẹ hơn.
func _don_vai() -> void:
	var ds: Array = hu.DON[mat]
	var vai_don: Array = GAN.DON[so][mat]
	for i in ds.size():
		var e: Array = ds[i]
		if t < e[0] or not _mot_lan("don%d" % i):
			continue
		for m: Dictionary in con:
			if not m.vai.has(vai_don[i]) or not is_instance_valid(m.q) or not m.q.con_song():
				continue
			if m.dau < 0:
				m.dau = vai_don[i]
				m.giu = m.q.position
			var het := true
			for k in ds.size():
				if m.vai.has(vai_don[k]) and not da.has("don%d" % k):
					het = false
			var nhan: float = (0.9 if so == 3 and e[0] > 2.5 else e[4]) * (1.0 if m.dau == vai_don[i] else VAI_SAU)
			_ghi_tam(m.q.position, 1.0, nhan)
			if _trung(m.q, nhan, huong * (1.5 if het else 0.0), het):
				_dung_hinh(0.1 if het else 0.03)
				tran.rung(0.12 + 0.12 * nhan)
			if het:
				m.xong = true
				if m.q.con_song():
					m.q.tung_len(NAY)
	for m: Dictionary in con:
		if not is_instance_valid(m.q):
			continue
		m.p = m.q.position
		if m.giu != null and not m.xong and m.q.con_song():
			m.q.mang_di(m.giu + Vector3(0.03 if int(t * 40.0) % 2 == 0 else -0.03, 0, 0), 0.0)
			m.p = m.giu


## Chiêu 3: quái lóa mắt vì thành ảo ảnh, bị hút tuột vào cổng thành (nhỏ dần rồi khuất), thành bị chém đôi thì ăn đòn, sụp xuống thì văng ra rơi lại chỗ cũ.
func _hut_thanh() -> void:
	for i in hu.DON[mat].size():
		da["don%d" % i] = true
	var cong := _the_gioi(thanh_cho.x + keo_dich.x, thanh_cho.y + keo_dich.y, 0.0)
	var cao_cong := 2.1 if mat == "trai" else 1.84
	for i in con.size():
		var m: Dictionary = con[i]
		if m.xong or not is_instance_valid(m.q):
			continue
		var q: Node3D = m.q
		if not q.con_song():
			m.xong = true
			continue
		var tre := 0.1 * mini(i, 4)
		var t0 := 0.94 + tre                # bị lóa, giãy
		var ra := 3.35 + 0.09 * mini(i, 4)  # văng ra
		var to_: bool = q.so.has("nang")    # con quá to: đứng run tại chỗ
		if t < t0:
			m.p = q.position
			continue
		if _mot_lan("hut%d" % i):
			m.p = q.position
			_ghi_tam(q.position, 1.0, 0.45)
			_trung(q, 0.45, Vector3.ZERO)
		if t >= 3.1 and _mot_lan("chem%d" % i) and _trung(q, 1.3, Vector3.ZERO, true):
			_dung_hinh(0.05)
		if not q.con_song():
			q.tha_ra()
			m.xong = true
			continue
		if t >= ra + 0.4:
			_ghi_tam(m.p, 1.0, 1.0)
			q.thu = 0.99
			q.mang_di(m.p, 0.0)
			_trung(q, 1.0, Vector3.ZERO, true)
			tran.rung(0.25)
			m.xong = true
			if q.con_song():
				q.tung_len(NAY)
			continue
		var giay := t - t0 - 0.2
		var rung := Vector3(0.05 if int(t * 40.0) % 2 == 0 else -0.05, 0, 0)
		if to_ or giay < 0.0:
			q.mang_di(m.p + rung, 0.0)
			continue
		var cao_ := maxf(0.0, cao_cong - q.so.cao * 0.4)
		if t < ra:
			var u := minf(1.0, giay / 0.38)
			u *= u
			q.thu = 1.0 - 0.75 * u
			q.mang_di((m.p as Vector3).lerp(cong, u), cao_ * u, 0.0)
		else:
			var u := (t - ra) / 0.4
			q.thu = minf(0.99, 0.3 + 0.7 * _em(u / 0.4))
			q.mang_di(cong.lerp(m.p, u), cao_ * (1.0 - u) + 1.1 * sin(PI * u), 360.0 * u * ben)


func _em(u: float) -> float:
	return 1.0 - pow(1.0 - clampf(u, 0.0, 1.0), 3.0)


## Chiêu 3: con quái đứng gần thì cô bước tới ít lại, không đi xuyên qua nó.
func _keo_nguoi(chan_: float) -> Vector2:
	if so != 2:
		return super._keo_nguoi(chan_)
	if t < 1.2 and _co_dich():
		buoc_toi = clampf((((dich.position - goc) * Vector3(1, 0, 1)).length() - 1.4) / 1.95, 0.0, 1.0)
	return _diem_toi(-(1.0 - buoc_toi) * chan_)


func _keo_hinh(k: int, id: int, cx: float, cy: float, dk: int, chan_: float) -> Vector2:
	if tam_goc == Vector2.INF:
		return Vector2.ZERO
	var v: int = gan.get(o_ve, -1)
	if v >= 0 and v < 20 and not con.is_empty():      # hình nằm trên con quái ảo: đem sang con quái thật
		if so == 4:
			return Vector2(INF, 0.0)      # nhát cắt, chớp trên bóng: _nhat_thuc tự vẽ trên bóng thật
		if so == 2:
			if v % 10 >= con.size():
				return Vector2(INF, 0.0)
			return _ve_diem(con[v % 10].p) - (GAN.CHO_LOA[mat][v - 10] if v >= 10 else GAN.CHO[2][mat][v])
		return _ve_diem(chu[v].p) - GAN.CHO[so][mat][v]
	if v >= 20 and v < 40:
		return _keo_cung(v, chan_)
	var s := cx / KX
	if mat != "trai":
		s = dk / KZ * signf(huong.z) if dk < 9000 else keo_noi.get(k * 100000 + id, keo_noi_tb.get(id, (cy + 70.0) / KZ * signf(huong.z)))
	if not keo_chan:
		return _keo_o(s, chan_)
	if absf(s - chan_) < 1.2 and (dk >= 9000 or absi(dk - p_nguoi[k * 3 + 2]) <= 4):      # hình đi theo người
		return _keo_nguoi(chan_)
	return keo_dich * clampf(s / tam_cach, 0.0, 1.0)      # hình nằm yên trên đất: người đi qua rồi cũng không trôi theo


## Chiêu 2: bốn chặng tiêu bay xuyên giữa bầy. v 20-23: vệt lửa của chặng, 30-33: chiếc tiêu; tiêu rời tay thì ngoặt vào con quái, tới nơi rồi lượn về chỗ cô đón.
func _keo_cung(v: int, chan_: float) -> Vector2:
	var c: Array = GAN.CUNG[mat][v % 10]
	if not tha.has(v % 10):
		tha[v % 10] = _keo_nguoi(chan_)
	var dich_ := keo_dich + (Vector2(c[0], c[1]) if _co_con() else Vector2.ZERO)
	var d: Vector2 = (tha[v % 10] as Vector2).lerp(dich_, smoothstep(0.0, 0.14, t - c[2]))
	if v >= 30:
		d = d.lerp(_keo_nguoi(chan_), smoothstep(c[3], maxf(c[4], c[3] + 0.2), t))
	return d


func _co_con() -> bool:
	return not con.is_empty()


func _sau_hinh(gk: float, dk: int, hk: int) -> float:
	if gan.get(o_ve, -1) == 40:      # vầng sáng quanh cô: nằm sau lưng, không trùm lên người
		return gk - 4.0
	if so == 2 and mat == "len" and dk < 9000 and absi(dk - hk + 70) <= 2:      # đánh lên trên: thành ở sau lưng quái
		return minf(gk, thanh_cho.y + keo_dich.y - 14.0)
	return gk


func _chay(delta: float) -> void:
	if t >= [0.5, 0.3, 0.55, 0.62, 99.0][so]:
		_giao_vai()
	if so == 4:
		_don_nhat_thuc()
	elif _co_con():
		if so == 2:
			_hut_thanh()
		else:
			_don_vai()
	super._chay(delta)
	if so == 4:
		_nhat_thuc()


## Chiêu 5: con nào trong bóng nhật thực (quanh cô và quanh con quái đang nhắm) đều trúng.
func _trong_bong(q: Node3D) -> bool:
	for p: Vector3 in [_cho_nguoi(), _the_gioi(tam_goc.x + keo_dich.x, tam_goc.y + keo_dich.y, 0.0)]:
		if ((q.position - p) * Vector3(1, 0, 1)).length() <= VUNG5:
			return true
	return false


func _don_nhat_thuc() -> void:
	var ds: Array = hu.DON[mat]
	for i in ds.size():
		if t < ds[i][0] or not _mot_lan("don%d" % i):
			continue
		var trung := false
		for e: Array in bong:
			if is_instance_valid(e[0]) and e[0].con_song():
				_ghi_tam(e[0].position, 1.0, ds[i][4])
				if _trung(e[0], ds[i][4], Vector3.ZERO, i == ds.size() - 1):
					trung = true
				if i == ds.size() - 1 and e[0].con_song():
					e[0].tung_len(NAY)
		if trung:
			_dung_hinh(0.03 if ds[i][4] < 0.8 else 0.1)
			tran.rung(0.12 + 0.12 * ds[i][4])
	if not da.has("don%d" % (ds.size() - 1)):
		for e: Array in bong:      # thấy bóng mình đứng dậy thì chết khựng, run
			if t >= e[2] and is_instance_valid(e[0]) and e[0].con_song():
				if e.size() < 5:
					e.append(e[0].position)
				e[0].mang_di(e[4] + Vector3(0.03 if int(t * 40.0) % 2 == 0 else -0.03, 0, 0), 0.0)


## Chiêu 5: trời tối theo mặt trăng che, bóng thật của từng con trong vùng đứng dậy, chớp vàng cùng lúc, bị nhát cắt rồi tan.
func _nhat_thuc() -> void:
	var M: Array = hu.MOC      # trời bắt đầu tối, tối hẳn, bóng lộ, nhát cắt, hết
	var het: float = so_nhip * NHIP
	var toi := clampf((t - M[0]) / (M[1] - M[0]), 0.0, 1.0) * 0.6
	if t > het - 0.35:
		toi *= clampf((het - t) / 0.35, 0.0, 1.0)
	_toi_troi(toi)
	if t >= M[2] and _mot_lan("bong"):
		var i := 0
		for q: Node3D in _quai():
			if not _trong_bong(q):
				continue
			var s := DUNG_HINH.tao("kn_tnu_bong", 6, 3, false)
			s.top_level = true
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			s.material_override.set_shader_parameter("phat", 1.0)
			add_child(s)
			var c := DUNG_HINH.tao("kn_tnu_bong", 6, 3, false)      # nhát cắt + chớp loé trên bóng
			c.top_level = true
			c.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			c.material_override.set_shader_parameter("phat", 1.3)
			c.visible = false
			add_child(c)
			bong.append([q, s, M[2] + 0.07 * i, c])
			i += 1
	var o: Vector2 = BONG.O
	for e: Array in bong:
		if not is_instance_valid(e[0]):
			e[1].visible = false
			e[3].visible = false
			continue
		var q: Node3D = e[0]
		var s: Sprite3D = e[1]
		var c: Sprite3D = e[3]
		var u := clampf((t - e[2]) / 0.32, 0.0, 1.0)
		var vb: float = t - M[3]
		var mo: float = 1.0 if vb < 0.1 else 1.0 - clampf((vb - 0.1) / 0.3, 0.0, 1.0)
		if u <= 0.0 or mo <= 0.0:
			s.visible = false
			c.visible = false
			continue
		var loai: int = LOAI_BONG.get(q.loai, 0)
		s.frame = loai * 2 + (1 if vb >= 0.0 and vb < 0.16 else 0)
		u = u * u * (3.0 - 2.0 * u)
		var cao_ := o.y * 0.5 - BONG.DAY      # điểm ảnh từ chân bóng tới tâm ô
		var chan := MatCao.san(q.position) + Vector3(0, 0, -0.35)
		s.global_transform = Transform3D(Basis.from_scale(Vector3(0.88, 1.05 * u, 1.0)), chan + Vector3(0, cao_ * NY * u, 0))
		s.visible = true
		_mo(s, mo * 0.97)
		# chớp loé lúc khựng, rồi nhát cắt nhật hoa chém ngang bóng
		var k := -1
		if vb >= 0.0 and vb < 0.16:
			k = 10 + mini(7, int(vb * 50.0))
		elif vb >= 0.1 and vb < 0.48:
			k = 6 + mini(3, int((vb - 0.1) * 16.0))
		if k < 0:
			c.visible = false
			continue
		c.frame = k
		c.flip_h = q.position.x < _cho_nguoi().x
		c.global_position = chan + Vector3(0, 33.0 * NY, 0.05)      # cao bằng giữa bóng như ảnh động
		c.visible = true
		_mo(c, 1.0 if k < 10 else 0.95)


func _exit_tree() -> void:
	if so == 4:
		_toi_troi(0.0)
