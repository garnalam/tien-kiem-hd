extends "res://chien_dau/chieu_dao_chung.gd"
## Một lần ra chiêu 1-5 của rìu nam (Nghiêm Thạch, Thổ). Hình hiệu ứng, dáng người và ĐƯỜNG BAY của từng con quái phát lại y như ảnh động đã duyệt (tools/gif_chieu_riu_nam.py),
## tools/ghep_riu_nam.py ghi sẵn từng nhịp 0,03 giây (chien_dau/riu_nam_hu<n>.gd). Quái thật được phân vai theo chỗ đứng gần nhất rồi bay, ngã theo đúng đường của vai ấy; hiệu ứng trên mình quái đi theo quái thật.
## 1 Trọng Sơn: cả bầy mất trọng lượng, bị vòng rìu hất, rồi cột trọng lực dập xuống. 2 Thiên Địa Quy Nhất: hút khí trời đất, tóc hóa bạc: chạy và đánh nhanh hơn, thỉnh thoảng tự né, có nhát chí mạng.
## 3 Từ Thạch: rìu cắm thành nam châm, bầy bị hút lên hai cánh từ trường, đảo cực hai lần rồi đập vào nhau. 4 Trống Đồng: mặt trống hất cả bầy theo nhịp. 5 Lạn Kha: bàn cờ dừng thời gian, mọi nhát chém nổ cùng lúc khi thời gian chạy lại.

const KHUNG := preload("res://chien_dau/tho_riu_kn.gd").CHIEU
const HU := [preload("res://chien_dau/riu_nam_hu1.gd"), preload("res://chien_dau/riu_nam_hu2.gd"), preload("res://chien_dau/riu_nam_hu3.gd"),
	preload("res://chien_dau/riu_nam_hu4.gd"), preload("res://chien_dau/riu_nam_hu5.gd")]
const TAM := ["kn_rn1_0", "kn_rn2_0", "kn_rn3_0", "kn_rn3_1", "kn_rn4_0", "kn_rn5_0", "kn_rn_hao", "kn_rn_chem", "tho_riu_combo_bac", "tho_riu_kn1_bac", "tho_riu_kn3_bac", "tho_riu_kn4_bac", "tho_riu_kn5_bac"]      # giữ sẵn trong bộ nhớ
const TAM_HU := {"kn_rn_chem": Vector2(10, 3)}
const MAU := [Color(0.68, 0.48, 1.0), Color(0.82, 0.9, 1.0), Color(1.0, 0.78, 0.35), Color(1.0, 0.8, 0.38), Color(1.0, 0.86, 0.5)]
const BAC := Color(0.82, 0.9, 1.0)

# nhắm: giữa bầy trong ảnh động cách chỗ ra chiêu bao xa; co giãn tới đâu; người tới xa nhất; tới giây nào thì thôi nhắm lại (chiêu 2 không dời; chiêu 5 cả bàn cờ dời theo con quái đang nhắm, anh quỳ giữa bàn cờ nên dời theo cùng)
const GIUA := [4.6, 1.0, 4.2, 6.6, 5.0]
const CO := [Vector2(0.62, 1.4), Vector2(1, 1), Vector2(0.6, 1.4), Vector2(0.45, 1.25), Vector2(0.6, 1.4)]
const XA := [3.6, 1.6, 5.2, 8.6, 1.0]
const NHAM := [0.5, 0.0, 0.45, 0.14, 0.0]
const TOI_DU := [2.7, 1.0, 2.9, 0.0, 2.5]      # người tới bao xa thì đã dời đủ (chiêu 4 tính theo giờ chạy)
const TAM_BAT := [5.4, 0.0, 6.0, 5.4, 6.6]    # bắt quái trong bao xa quanh giữa thế trận
const LECH_GIU := [99.0, 0.0, 0.35, 0.45, 0.85]      # quái thật được đứng lệch chỗ của vai bao nhiêu m

# chiêu 2
const GIAY_BUFF := 9.0
const NHANH_CHAY := 1.3
const NHANH_DANH := 1.35
const TI_LE_NE := 0.4        # né được bao nhiêu phần đòn tới, và né xong phải nghỉ bấy lâu mới né tiếp: đối thủ dồn đòn vẫn trúng
const NGHI_NE := 0.9
const TI_LE_CHI_MANG := [0.25, 0.25, 0.6]      # J, JJ, JJJ
const NHAN_CHI_MANG := 1.9

var D := Vector2.ZERO         # cả thế trận dời đi (m tới, m ngang)
var vai: Array = []           # quái đang giữ vai: {q, j, a: lệch lúc bắt, b: lệch sau khi vào vai, lech: đang lệch, tha: nhịp thả, xong}
var p_quai: Array = []
var da_bat := false
var t_ne := -9.0
var hao: Array = []
var khi_mo := 0.0


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_rn"
	tam_hu = TAM_HU
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = [0.0, 0.0, 0.0, 0.0, 0.0]
	dai_tong = [4.0, 4.0, 4.0, 4.0, 4.0]
	giua_bay = GIUA
	co_duong = CO
	xa_nhat = XA
	nham_toi = NHAM


func _vao(cach: float) -> void:
	mau_sang = MAU[so]
	var m: Array = HU[so].MOC[mat]
	tc = m[0] if so == 1 else m[2]      # trước đòn kết mà gục thì cả chiêu tan
	hy = 1.0 if mat == "trai" else signf(huong.z)
	super._vao(cach)
	nghi = [0.38, 0.1, 0.35, 0.42, 0.12]
	if so == 1:
		dai_tong[so] = GIAY_BUFF + 9.0
	for a: Array in hu.QUAI[mat]:
		p_quai.append(PackedInt32Array(a))
	if so in [0, 2, 3, 4]:
		_nham(1.0)
	ke = 0.0
	D = _dich(GIUA[so]) if so in [0, 2, 3] or so == 4 and _co_dich() else Vector2.ZERO


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	if so != 1:
		super._physics_process(delta)
		return
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang_ := _trong_chieu()
	if (not dang_ and t < tc) or nguoi.bo_hinh != "tho_riu" or nguoi.trang_thai == nguoi.CHET or t > tc + GIAY_BUFF:
		queue_free()
		return
	t += delta
	while khung < gio.size() - 1 and t >= moc[khung + 1]:
		khung += 1
	xong = t >= tong
	roi = t >= tc + nghi[so]
	if t < so_nhip * NHIP + 0.1:
		_chay(delta)
	_buff(delta)
	_ve_no()


func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	if t < NHAM[so] and not da_bat:
		_nham(1.0 - exp(-10.0 * delta))
		D = _dich(GIUA[so])
	super._chay(delta)
	var toi := 0.0
	var con: bool = t < so_nhip * NHIP
	if con:
		var f := t / NHIP
		var k := mini(int(f), so_nhip - 1)
		toi = lerpf(hu.TOI[mat][k], hu.TOI[mat][mini(k + 1, so_nhip - 1)], f - k) * 0.01
	_toi_troi(toi)
	if so == 1:
		return
	if not da_bat and t >= m[0]:
		da_bat = true
		_bat_quai()
	_dan_quai()
	_danh_quai()
	if van.length() > 8.0 and t < m[2] and cao < 0.6:
		_bong_luot(delta, 0.05, 0.22)
	if t >= m[2] and _mot_lan("ket"):
		var p := _giua_tran()
		_den(p + Vector3(0, 1.6, 0.4), 7.0, 10.0, 0.6)
		tran.rung(0.55)
	if so == 4 and t >= m[3] and _mot_lan("chay_lai"):
		_den(_cho_nguoi() + Vector3(0, 1.2, 0.4), 4.0, 7.0, 0.4)
	_ve_no()
	t_cu = t
	var nhin_ := [2.0, 0.0, 1.8, 0.0, 0.0][so] as float
	if so == 3:      # trống, bàn cờ: máy quay ngó giữa thế trận
		nhin_ = clampf((_giua_tran() - _cho_nguoi()).length() * 0.5, 0.0, 2.6)
	elif so == 4:
		_nhin(((_giua_tran() - _cho_nguoi()) * 0.55).limit_length(3.2) if con and t < m[2] + 0.6 and _trong_chieu() else Vector3.ZERO)
		return
	_nhin(nhin_truoc() * nhin_ if con and t < m[2] + 0.6 and _trong_chieu() else Vector3.ZERO)


func _giua_tran() -> Vector3:
	return _o(GIUA[so] + D.x, D.y)


## Người dời dần theo thế trận: tới chỗ đánh là dời đủ.
func _doi_nguoi() -> Vector2:
	if so == 1:
		return Vector2.ZERO
	var u: float = clampf(absf(_di_goc(t)) / TOI_DU[so], 0.0, 1.0) if so != 3 else _em(clampf((t - hu.MOC[mat][4]) / maxf(hu.MOC[mat][3] - hu.MOC[mat][4], 0.1), 0.0, 1.0))
	return _dd(D * u)


# ---------------------------------------------------------------- đặt hình

## Nhãn mỗi hình: lit + 2 * dính người + 4 * neo + 1000 * tầng (xem đầu tệp tools/ghep_riu_nam.py).
func _ve_nhip(k: int) -> void:
	theo.clear()
	var n := 0
	if k >= 0:
		var chan_ := _chan_goc(t)
		var doi := _doi_nguoi()
		dich_den = goc + Vector3((chan_.x + doi.x) / MX * (ben if mat == "trai" else 1.0), 0, (chan_.y + doi.y) / MZ)
		var theo_ng := doi + chan_ - Vector2(p_nguoi[k * 3], p_nguoi[k * 3 + 2])
		var tran_doi := _dd(D)
		var trong_c := _trong_chieu()
		for j in range(p_buoc[k], p_buoc[k + 1]):
			var o := j * 6
			var nhan := p_ve[o + 5]
			var m := nhan % 1000
			var neo := m >> 2
			if m & 2 and not trong_c:
				continue
			if neo < 10:
				n = _dat_mot(n, o, theo_ng if neo == 0 else tran_doi if neo == 1 or so == 4 else Vector2.ZERO, Vector3.ZERO, m, nhan / 1000, neo == 0 and trong_c)
				continue
			for v: Dictionary in vai:
				if v.j == neo - 10:
					n = _dat_mot(n, o, tran_doi, v.lech, m, nhan / 1000, false)
	for i in range(n, lop.size()):
		lop[i].visible = false


func _dat_mot(n: int, o: int, dj: Vector2, them: Vector3, m: int, tang: int, dinh_nguoi: bool) -> int:
	var id := p_ve[o] * 5
	var s := _lop_moi(n)
	var vl: ShaderMaterial = s.material_override
	var tx: Texture2D = tam[p_anh[id]]
	if s.texture != tx:
		s.texture = tx
		vl.set_shader_parameter("anh", tx)
	s.region_rect = Rect2(p_anh[id + 1], p_anh[id + 2], p_anh[id + 3], p_anh[id + 4])
	s.flip_h = mat == "trai" and ben < 0.0
	var mo := p_ve[o + 4]
	var sh: Shader = SHADER_MO if mo < 97 else DUNG_HINH.SHADER
	if vl.shader != sh:
		vl.shader = sh
	vl.render_priority = clampi(-60 + tang, -60, -1) if tang > 0 else 0      # hình mờ nằm trên đất: vẽ trước mọi hình mờ đang đứng, tầng dưới trước tầng trên
	vl.set_shader_parameter("phat", 0.0 if m & 1 and mo >= 97 else 1.0)
	vl.set_shader_parameter("san", 0.05 + 0.005 * tang if tang > 0 else 0.06)
	vl.set_shader_parameter("tan", 1.0 - mo / 100.0)
	var dk := float(p_ve[o + 3])
	var p := _the_gioi(p_ve[o + 1] + dj.x, dk + dj.y, (dk - p_ve[o + 2]) / MY, dinh_nguoi) + them
	s.global_position = p
	s.visible = true
	if dinh_nguoi:
		theo.append([s, p - dich_den])
	return n + 1


# ---------------------------------------------------------------- bầy quái

## Chỗ của vai j lúc giây g: [chỗ đứng trên đất, cao (m), góc xoay, dáng].
func _vai(j: int, g: float) -> Array:
	var a: PackedInt32Array = p_quai[j]
	var f := clampf(g / NHIP, 0.0, so_nhip - 1.0)
	var k := int(f)
	var k2 := mini(k + 1, so_nhip - 1)
	var u := f - k
	k *= 5
	k2 *= 5
	var dj := _dd(D)
	return [_the_gioi(lerpf(a[k], a[k2], u) + dj.x, lerpf(a[k + 1], a[k2 + 1], u) + dj.y, 0.0, false), lerpf(a[k + 2], a[k2 + 2], u) / MY, lerpf(a[k + 3], a[k2 + 3], u), a[k + 4]]


## Phân vai cho quái đứng trong thế trận: ai gần chỗ của vai nào nhất thì giữ vai ấy; nhiều quái hơn vai thì mấy con giữ chung một vai, đứng lệch nhau.
func _bat_quai() -> void:
	var g: float = hu.MOC[mat][0]
	var cho_vai: Array = []
	var giua_ := Vector3.ZERO
	for j in p_quai.size():
		cho_vai.append(_vai(j, g)[0])
		giua_ += cho_vai[j] / p_quai.size()
	var con: Array = _quai().filter(func(q: Node3D) -> bool: return _cach(q, giua_) < TAM_BAT[so] and q.mang <= 0.0)
	var luot := 0
	while not con.is_empty() and luot < 5:
		var trong_ := range(cho_vai.size())
		while not con.is_empty() and not trong_.is_empty():
			var tot := INF
			var cq: Node3D
			var cj := 0
			for q: Node3D in con:
				for j: int in trong_:
					var x := _cach(q, cho_vai[j])
					if x < tot:
						tot = x
						cq = q
						cj = j
			con.erase(cq)
			trong_.erase(cj)
			var a: Vector3 = cq.position - cho_vai[cj]
			a.y = 0.0
			var b := a.limit_length(LECH_GIU[so] + 0.45 * luot)
			if luot > 0 and b.length() < 0.5:
				b = Vector3.RIGHT.rotated(Vector3.UP, luot * 2.1 + cj) * 0.5
			var v := {"q": cq, "j": cj, "a": a, "b": b, "lech": a, "tha": _nhip_tha(cj), "xong": false, "so": vai.size(), "nhip": cq.nhip}
			vai.append(v)
			if so == 4:      # thời gian dừng: phủ màu lạnh
				cq.vl.set_shader_parameter("bong_mau", Color(0.45, 0.58, 1.0))
		luot += 1


## Nhịp thả vai j ra: đã rạp xuống đất sau đòn kết.
func _nhip_tha(j: int) -> int:
	var a: PackedInt32Array = p_quai[j]
	var cuoi := 0.0
	for e: Array in hu.DANH[mat]:
		if int(e[1]) == j:
			cuoi = maxf(cuoi, e[0])
	for k in range(int(cuoi / NHIP) + 2, so_nhip):
		if a[k * 5 + 4] == -9 or (a[k * 5 + 4] == 9 and a[k * 5 + 2] == 0):
			return mini(k + 3, so_nhip - 1)
	return so_nhip - 1


func _dan_quai() -> void:
	var m: Array = hu.MOC[mat]
	var u := _em(clampf((t - m[0]) / maxf(m[1] - m[0], 0.05), 0.0, 1.0))
	var k := mini(int(t / NHIP), so_nhip - 1)
	for v: Dictionary in vai:
		if not is_instance_valid(v.q):
			v.xong = true
		if v.xong:
			continue
		var q: Node3D = v.q
		var c := _vai(v.j, t)
		v.lech = v.a.lerp(v.b, u)
		q.mang_di(c[0] + v.lech, c[1], c[2] * (ben if mat == "trai" else 1.0), false)
		var dung_lai: bool = so == 4 and t < m[3] + 0.06 + 0.045 * v.j
		if so == 4:
			q.vl.set_shader_parameter("bong", (0.42 * _em((t - m[0] - 0.05 * v.j) / 0.2)) if t < m[2] else 0.0)
			if t < m[2]:
				q.nhip = v.nhip      # đứng sững: không nhún nhảy nữa
				if not dung_lai or t > m[3]:
					q.position.x += 0.05 * sin(t * 190.0 + v.j)
		var d_: int = c[3]
		if d_ >= 0 and q.con_song():
			if d_ < 2:
				q.dang("cung", d_, 0.12)
			elif d_ < 5:
				q.dang("sung", d_ - 2, 0.12)
			else:
				q.dang("guc", (d_ - 4.5) / 5.0, 0.12)
		if k >= v.tha:
			_tha_vai(v)


func _tha_vai(v: Dictionary) -> void:
	v.xong = true
	if not is_instance_valid(v.q):
		return
	var q: Node3D = v.q
	if so == 4:
		q.vl.set_shader_parameter("bong", 0.0)
	if q.cao < 0.2:
		q.mang_di(q.position, 0.0)
	q.tha_ra()
	if q.con_song():
		q.dang("guc", 1.0, 0.9, true)


func _danh_quai() -> void:
	var ds: Array = hu.DANH[mat]
	for i in ds.size():
		var e: Array = ds[i]
		if t < e[0]:
			break
		if not _mot_lan("d%d" % i):
			continue
		for v: Dictionary in vai:
			if v.j == int(e[1]) and is_instance_valid(v.q) and v.q.con_song():
				_trung(v.q, e[2], huong * 0.12, e[3] > 0.0)


# ---------------------------------------------------------------- chiêu 2: hút sinh khí trời đất

func _buff(delta: float) -> void:
	if t < tc:
		return
	if _mot_lan("thuc"):
		nguoi.buff = self
		nguoi.he_toc = NHANH_CHAY
		nguoi.he_danh = NHANH_DANH
		nguoi.doi_bac(true)
		_den(_cho_nguoi() + Vector3(0, 1.2, 0.4), 6.0, 8.0, 0.5)
		for i in 2:
			var s := Sprite3D.new()
			s.texture = load("res://chien_dau/kn_rn_hao.png")
			s.region_enabled = true
			s.pixel_size = 0.0416667
			s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			var vl := ShaderMaterial.new()
			vl.shader = SHADER_MO
			vl.set_shader_parameter("anh", s.texture)
			s.material_override = vl
			nguoi.add_child(s)
			hao.append(s)
	# hào quang: bùng to lúc thức tỉnh rồi thu lại ôm người, sắp hết thì lụi dần
	var w := t - tc
	var z := (0.5 + 0.5 * exp(-pow((w - 0.1) / 0.13, 2.0))) * _em(w / 0.07)
	var con := clampf((GIAY_BUFF - w) / 0.7, 0.0, 1.0)
	var k := int(t * 13.0) % 8
	var nang_: float = maxf(nguoi.hinh_danh.position.y - nguoi.cao_kn, 0.0) if _trong_chieu() or nguoi.trang_thai == nguoi.KY_NANG else 0.0
	for i in 2:
		var s: Sprite3D = hao[i]
		var h := 224.0 if i == 0 else 46.0
		s.region_rect = Rect2(k % 4 * 160, k / 4 * 224 + 224 - h, 160, h)
		s.scale = Vector3(0.88, 1.05, 1.0) * z
		s.position = Vector3(0, (h * 0.5 * z - 7.0 - 23.0 * maxf(0.0, z - 0.5)) * NY + 0.08 + nang_, -0.05 if i == 0 else 0.05)
		s.material_override.set_shader_parameter("tan", 1.0 - [0.8, 0.45][i] * con)
		s.visible = not nguoi.cuoi and (nguoi.hinh.visible or nguoi.hinh_danh.visible)
	if nguoi.trang_thai in [nguoi.CHEM, nguoi.LUOT] and nguoi.van.length() > 3.0:
		khi_mo -= delta
		if khi_mo <= 0.0:
			khi_mo = 0.05
			nguoi._de_bong(0.22, 0.3, BAC, 1.3)


## Nhân vật hỏi: đòn đang tới có né được không. Né thì để lại bóng bạc hứng đòn, người lách sang bên.
func ne(ai: Node3D) -> bool:
	if t - t_ne < NGHI_NE or randf() > TI_LE_NE:
		return false
	t_ne = t
	var v: Vector3 = (nguoi.position - ai.position) if is_instance_valid(ai) else -nguoi.nhin()
	v.y = 0.0
	v = v.normalized() if v.length() > 0.05 else Vector3.RIGHT
	var ngang_ := Vector3(-v.z, 0, v.x) * (1.0 if randf() < 0.5 else -1.0)
	if nguoi.trang_thai == nguoi.THUONG:
		nguoi._khung_danh(nguoi.cb.HANG_LUOT, nguoi.THE[nguoi.huong] * 4)
	nguoi._de_bong(0.55, 0.0, BAC)
	if nguoi.trang_thai != nguoi.KY_NANG:
		nguoi.day = (ngang_ + v * 0.35).normalized() * 9.0
	nguoi.bat_tu = maxf(nguoi.bat_tu, 0.3)
	tran.hien_so(nguoi.position, "Né", BAC, 0.95)
	return true


## Nhân vật hỏi lúc chém: nhát này có chí mạng không (hệ số sát thương).
func chi_mang(don_: int) -> float:
	return NHAN_CHI_MANG if randf() < TI_LE_CHI_MANG[clampi(don_, 0, 2)] else 1.0


## Nhát chí mạng vừa trúng: vệt trăng khuyết bạc viền vàng ngay chỗ lưỡi rìu.
func vet_chi_mang(p: Vector3) -> void:
	var h: String = nguoi.huong
	var i: int = {"trai": 0, "xuong": 1, "len": 2}[h]
	_no("kn_rn_chem", i * 10, 10, 24.0, p + Vector3(0, 1.05, 0.35), 1.15, Vector2.RIGHT, h == "trai" and not nguoi.hinh.flip_h)
	_den(p + Vector3(0, 1.2, 0.5), 5.0, 6.0, 0.3)
	tran.hien_so(p + Vector3(0, 0.7, 0), "Chí mạng!", Color(0.95, 0.97, 1.0), 1.25)
	tran.rung(0.3)


func _exit_tree() -> void:
	super._exit_tree()
	if is_instance_valid(tran):
		_toi_troi(0.0)
	for v: Dictionary in vai:
		if not v.xong:
			_tha_vai(v)
	for s in hao:
		if is_instance_valid(s):
			s.queue_free()
	if so == 1 and da.has("thuc") and is_instance_valid(nguoi) and (nguoi.buff == self or not is_instance_valid(nguoi.buff)):
		nguoi.buff = null
		nguoi.he_toc = 1.0
		nguoi.he_danh = 1.0
		nguoi.doi_bac(false)
