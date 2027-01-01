extends "res://chien_dau/chieu_dao_chung.gd"
## Một lần ra chiêu 1-5 của rìu nữ (Kiều Mãn, Thổ). Hiệu ứng, dáng người và đường đi của từng con quái phát lại y như ảnh động đã duyệt; tools/ghep_riu_nu.py ghi sẵn từng nhịp 0,03 giây (chien_dau/riu_nu_hu<n>.gd).
## Quái thật được phân vai theo chỗ đứng gần nhất rồi đi, bay, ngã theo đúng đường của vai ấy.
## 1 Múa Rìu: bốn đường rìu nối nhau, nhát cuối gọi trâu vàng húc cả bầy. 2 Kim Ngưu Giáp: khoác giáp sừng trâu vàng: chịu nửa đòn, không bị đẩy lùi, đánh đau hơn, chém trúng thì hồi máu.
## 3 Lên Mây: đánh lên từng bậc mây tới cổng trời rồi bổ cả bầy xuống. 4 Búng Rìu: năm nhát lấy năm viên ngũ sắc, búng lưỡi rìu: kẻ địch mất nửa máu đang còn, con yếu tan thành bụi.
## 5 Đèn Kéo Quân: vòng đèn quây sân, bóng kỵ binh nối nhau xông ra theo từng nhát rìu, vị tướng chém nhát cuối.

const KHUNG := preload("res://chien_dau/tho_riu_nu_kn.gd").CHIEU
const HU := [preload("res://chien_dau/riu_nu_hu1.gd"), preload("res://chien_dau/riu_nu_hu2.gd"), preload("res://chien_dau/riu_nu_hu3.gd"),
	preload("res://chien_dau/riu_nu_hu4.gd"), preload("res://chien_dau/riu_nu_hu5.gd")]
const TAM := ["kn_rnu1_0", "kn_rnu2_0", "kn_rnu3_0", "kn_rnu4_0", "kn_rnu4_1", "kn_rnu5_0", "kn_rnu5_1", "kn_rnu_bui", "kn_rnu_hoi", "kn_rnu_huc",
	"tho_riu_nu_giap_combo", "tho_riu_nu_giap_combo_khoi"]      # giữ sẵn trong bộ nhớ
const TAM_HU := {"kn_rnu_bui": Vector2(12, 6), "kn_rnu_hoi": Vector2(8, 1), "kn_rnu_huc": Vector2(4, 1)}
const VANG_KIM := Color(1.0, 0.8, 0.36)
const NGOC := Color(0.5, 1.0, 0.62)

const NHAM := [0.24, 0.0, 0.4, 0.5, 0.28]           # tới giây nào thì thôi nhắm lại
const TAM_BAT := [5.0, 0.0, 5.4, 5.6, 6.2]          # bắt quái trong bao xa quanh giữa thế trận
const LECH_GIU := [0.7, 0.0, 0.35, 0.5, 0.6]        # quái thật được đứng lệch chỗ của vai bao nhiêu m
const NGHI := [0.42, 0.45, 0.4, 0.85, 0.6]          # sau đòn kết bao lâu thì được đi tiếp

# chiêu 2
const GIAY_GIAP := 10.0
const DO_BOT := 0.5          # chỉ còn chịu bấy nhiêu phần sát thương
const MANH := 1.4            # mọi đòn mạnh gấp bấy nhiêu
const HOI := 0.04            # mỗi nhát trúng hồi bấy nhiêu phần máu tối đa
const NGHI_HOI := 0.22       # hai lần hồi cách nhau ít nhất bấy lâu (giây)
# chiêu 4
const TAN_BUI := 0.35        # búng xong còn dưới bấy nhiêu phần máu tối đa thì tan thành bụi

var D := Vector2.ZERO         # cả thế trận dời đi (m tới, m ngang)
var giua0 := Vector2.ZERO     # giữa bầy trong ảnh động lúc nhát đầu trúng (m tới, m ngang)
var toi0 := 0.0               # lúc ấy cô đã đi tới bao xa
var xa0 := 0.0                # chỗ xa nhất cô đi tới
var vai: Array = []           # quái đang giữ vai: {q, j, a: lệch lúc bắt, b: lệch sau khi vào vai, lech: đang lệch, tha: nhịp thả, xong}
var p_quai: Array = []
var da_bat := false
var dai_hoi: Array = []       # hai lớp dải hồi máu trên người
var t_hoi := -9.0
var hoi_dai := 0.5


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_rnu"
	tam_hu = TAM_HU
	mau_sang = VANG_KIM
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = NGHI
	dai_tong = [4.0, 4.0, 4.0, 4.0, 4.0]


func _vao(cach: float) -> void:
	tc = HU[so].MOC[mat][2]      # trước đòn kết mà gục thì cả chiêu tan
	hy = 1.0 if mat == "trai" else signf(huong.z)
	super._vao(cach)
	ke = 0.0
	if so == 1:
		dai_tong[so] = GIAY_GIAP + 9.0
		return
	for a: Array in hu.QUAI[mat]:
		p_quai.append(PackedInt32Array(a))
	var g: float = hu.MOC[mat][0]
	for j in p_quai.size():
		var w: Vector3 = _vai(j, g)[0] - goc
		giua0 += (Vector2(w.x * ben, w.z) if mat == "trai" else Vector2(w.z * hy, w.x)) / p_quai.size()
	toi0 = _di_goc(g)
	for k in so_nhip:
		xa0 = maxf(xa0, _di_goc(k * NHIP))
	D = _tinh_dich()


# ---------------------------------------------------------------- nhắm

## Dời cả thế trận tới giữa bầy quái thật. Quái đứng sát quá thì cô đánh tại chỗ, bầy bị nhát đầu đẩy vào thế.
func _tinh_dich() -> Vector2:
	var tong_ := Vector2.ZERO
	var n := 0
	var co_dich: bool = is_instance_valid(dich) and dich.con_song()
	var moc_ := _do(dich) if co_dich else Vector2.ZERO
	for q: Node3D in _quai():
		var p := _do(q)
		if p.x < -1.0 or p.x > 9.5 or absf(p.y) > 4.0 or (co_dich and (p - moc_).length() > 4.5):
			continue
		tong_ += p
		n += 1
	if co_dich:      # đang nhắm con nào thì giữa thế trận rơi đúng vào con đó
		tong_ = moc_
		n = 1
	var c := Vector2(minf(giua0.x, 5.0), 0.0)
	if n > 0:
		c = tong_ / n
	elif mat == "trai":
		c.y = clampf(huong.z / maxf(absf(huong.x), 0.01), -0.6, 0.6) * c.x
	else:
		c.y = clampf(huong.x / maxf(absf(huong.z), 0.01), -0.6, 0.6) * c.x
	var v := c - giua0
	v.x = clampf(v.x, -giua0.x, 9.5 - giua0.x if co_dich else 3.2)
	v.x = minf(v.x, maxf(_trong_truoc(12.0) - 0.2 - xa0, -toi0 - 0.6))
	v.y = clampf(v.y, -9.0 if co_dich else -3.2, 9.0 if co_dich else 3.2)
	return v


## Chỗ cách chỗ ra chiêu s mét thì dời bao nhiêu. Cô lùi lại được một ít; quái còn đứng gần hơn nữa thì quãng từ cô tới nó ngắn lại.
func _doi_o(s: float) -> Vector2:
	var con := minf(D.x + toi0 * 0.65, 0.0)
	return Vector2(D.x - con + con * clampf(s / maxf(giua0.x - 1.8, 1.0), 0.0, 1.0), D.y)


## Cô dời dần theo thế trận: tới nhát đầu là dời đủ.
func _doi_nguoi() -> Vector2:
	return Vector2.ZERO if so == 1 else _dd(_doi_o(_di_goc(t)) * _em(t / maxf(hu.MOC[mat][0], 0.1)))


func _giua_tran() -> Vector3:
	return _o(giua0.x + D.x, giua0.y + D.y)


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	if so != 1:
		super._physics_process(delta)
		return
	if not is_instance_valid(nguoi):
		queue_free()
		return
	var dang_ := _trong_chieu()
	if (not dang_ and t < tc) or nguoi.bo_hinh != "tho_riu_nu" or nguoi.trang_thai == nguoi.CHET:
		queue_free()
		return
	if dang_ and nguoi.dung > 0.0:
		return
	t += delta
	if t > tc + GIAY_GIAP and nguoi.trang_thai != nguoi.KY_NANG or t > tc + GIAY_GIAP + 6.0:
		if nguoi.trang_thai != nguoi.THUONG and t < tc + GIAY_GIAP + 2.0:
			pass      # đang giữa đòn: đợi đánh xong mới cởi giáp
		else:
			if nguoi.trang_thai != nguoi.THUONG:
				nguoi._doi(nguoi.THUONG)
			nguoi._de_bong(0.4, 0.0, VANG_KIM)
			queue_free()
			return
	while khung < gio.size() - 1 and t >= moc[khung + 1]:
		khung += 1
	xong = t >= tong
	roi = t >= tc + nghi[so]
	if t < so_nhip * NHIP + 0.1:
		_chay(delta)
	_giap()
	_ve_no()


func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	if t < NHAM[so] and not da_bat:
		D = D.lerp(_tinh_dich(), 1.0 - exp(-10.0 * delta))
	super._chay(delta)
	var con: bool = t < so_nhip * NHIP
	var toi := 0.0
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
		_den(_giua_tran() + Vector3(0, 1.6, 0.4), 7.0, 10.0, 0.6)
		tran.rung(0.55)
		if so == 3:
			_bung()
	_ve_no()
	_nhin(((_giua_tran() - _cho_nguoi()) * 0.5).limit_length(2.6) if con and t < m[2] + 0.6 and _trong_chieu() else Vector3.ZERO)


# ---------------------------------------------------------------- đặt hình

func _ve_nhip(k: int) -> void:
	var n := 0
	if k >= 0:
		var vao_ := 1.0 if so == 1 else _em(t / maxf(hu.MOC[mat][0], 0.1))
		for j in range(p_buoc[k], p_buoc[k + 1]):
			var o := j * 6
			var id := p_ve[o] * 5
			var s := _lop_moi(n)
			var vl: ShaderMaterial = s.material_override
			var tx: Texture2D = tam[p_anh[id]]
			if s.texture != tx:
				s.texture = tx
				vl.set_shader_parameter("anh", tx)
			if vl.shader != SHADER_MO:
				vl.shader = SHADER_MO
			s.region_rect = Rect2(p_anh[id + 1], p_anh[id + 2], p_anh[id + 3], p_anh[id + 4])
			s.flip_h = mat == "trai" and ben < 0.0
			vl.render_priority = -40 + n      # vẽ đúng thứ tự trước sau của ảnh động
			vl.set_shader_parameter("tan", 1.0 - p_ve[o + 4] / 100.0)
			var dk := float(p_ve[o + 3])
			var doi := Vector2.ZERO if so == 1 else _dd(_doi_o(p_ve[o + 1] / MX if mat == "trai" else dk / MZ * hy) * vao_)
			s.global_position = _the_gioi(p_ve[o + 1] + doi.x, dk + doi.y, (dk - p_ve[o + 2]) / MY, false)
			s.visible = true
			n += 1
	for i in range(n, lop.size()):
		lop[i].visible = false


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
	var dj := _dd(_doi_o(a[k] / MX if mat == "trai" else a[k + 1] / MZ * hy))
	return [_the_gioi(lerpf(a[k], a[k2], u) + dj.x, lerpf(a[k + 1], a[k2 + 1], u) + dj.y, 0.0, false), lerpf(a[k + 2], a[k2 + 2], u) / MY, lerpf(a[k + 3], a[k2 + 3], u), a[k + 4]]


## Phân vai: ai gần chỗ của vai nào nhất thì giữ vai ấy; nhiều quái hơn vai thì mấy con giữ chung một vai, đứng lệch nhau.
func _bat_quai() -> void:
	var g: float = hu.MOC[mat][0]
	var cho_vai: Array = []
	for j in p_quai.size():
		cho_vai.append(_vai(j, g)[0])
	var giua_ := _giua_tran()
	var con: Array = _quai().filter(func(q: Node3D) -> bool: return (_cach(q, giua_) < TAM_BAT[so] or q == dich and _cach(q, giua_) < TAM_BAT[so] + 1.5) and q.mang <= 0.0)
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
			vai.append({"q": cq, "j": cj, "a": a, "b": b, "lech": a, "tha": _nhip_tha(cj), "xong": false})
		luot += 1


## Nhịp thả vai j ra: đã rạp xuống đất sau đòn kết.
func _nhip_tha(j: int) -> int:
	if so == 3:
		return mini(int(hu.MOC[mat][2] / NHIP) + 12, so_nhip - 1)
	var a: PackedInt32Array = p_quai[j]
	var cuoi := 0.0
	for e: Array in hu.DANH[mat]:
		if int(e[1]) == j:
			cuoi = maxf(cuoi, e[0])
	for k in range(int(cuoi / NHIP) + 2, so_nhip):
		if a[k * 5 + 4] == 9 and a[k * 5 + 2] == 0:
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
	if q.cao < 0.2:
		q.mang_di(q.position, 0.0)
	q.tha_ra()
	if q.con_song():
		if so == 3:
			q.dang("sung", 0.0, 0.8)
		else:
			q.dang("guc", 1.0, 0.9, true)


func _danh_quai() -> void:
	var ds: Array = hu.DANH[mat]
	if so == 3:      # chiêu trừ theo phần máu: không bạo kích kẻo chết trước lúc búng
		loai = "chuan"
	for i in ds.size():
		var e: Array = ds[i]
		if t < e[0]:
			break
		if not _mot_lan("d%d" % i):
			continue
		for v: Dictionary in vai:
			if v.j != int(e[1]) or not is_instance_valid(v.q) or not v.q.con_song():
				continue
			var nhan: float = e[2] * _manh()
			if so == 3:      # chưa búng thì chưa con nào chết
				nhan = minf(nhan, (v.q.mau - 1.0) / (sat * 1.35))
			if nhan > 0.0 and _trung(v.q, nhan, huong * 0.12, e[3] > 0.0):
				_bao_giap(v.q.position)


## Búng rìu: kẻ địch mất nửa số máu đang còn, con nào đã yếu thì tan thành bụi năm màu.
func _bung() -> void:
	for v: Dictionary in vai:
		if v.xong or not is_instance_valid(v.q) or not v.q.con_song():
			continue
		var q: Node3D = v.q
		var tan: bool = q.mau * 0.5 <= q.so.mau * TAN_BUI
		if not q.trung_don(q.mau if tan else q.mau * 0.5, Vector3.ZERO, true, "chuan"):
			continue
		if q.mau <= 0.0 and not q.so.has("anh"):      # loài mới chưa có hình tan thành bụi riêng: gục theo cách của nó
			q.hinh.visible = false
			q.thanh.visible = false
			q.thanh_mau.visible = false
			var lat := mat == "trai" and ben < 0.0
			_no("kn_rnu_bui", q.so.hang * 24, 24, 15.0, q.position + Vector3(63.0 * NX * (-1.0 if lat else 1.0), 45.0 * NY + q.cao, 0.05), 1.0, Vector2.RIGHT, lat)
		else:
			_no("kn_rnu_huc", 0, 4, 11.0, _than(q), 0.8)


# ---------------------------------------------------------------- chiêu 2: Kim Ngưu Giáp

func _manh() -> float:
	return MANH if is_instance_valid(nguoi) and is_instance_valid(nguoi.buff) and nguoi.buff.has_method("chem_trung") else 1.0


func _bao_giap(p: Vector3) -> void:
	if _manh() > 1.0:
		nguoi.buff.chem_trung(p, 1, 0)


func _giap() -> void:
	if t < tc:
		return
	if _mot_lan("mac"):
		nguoi.buff = self
		nguoi.doi_giap(true)
		_den(_cho_nguoi() + Vector3(0, 1.2, 0.4), 6.0, 8.0, 0.5)
		# đầu trâu hất sừng: ai đứng gần bị húc lùi
		for q: Node3D in _quai():
			var w := q.position - _cho_nguoi()
			w.y = 0.0
			if w.length() < 3.6 and _trung(q, 0.5, (w.normalized() if w.length() > 0.1 else huong) * 13.0):
				_no("kn_rnu_huc", 0, 4, 11.0, _than(q), 0.9)
		for i in 2:
			var s := Sprite3D.new()
			s.texture = load("res://chien_dau/kn_rnu_hoi.png")
			s.region_enabled = true
			s.pixel_size = 0.0416667
			s.scale = Vector3(0.88, 1.05, 1.0)
			s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			var vl := ShaderMaterial.new()
			vl.shader = SHADER_MO
			vl.set_shader_parameter("anh", s.texture)
			s.material_override = vl
			s.visible = false
			nguoi.add_child(s)
			dai_hoi.append(s)
	# dải hồi máu xanh ngọc cuộn quanh người: một lớp sau lưng, phần chân ở trước
	var w := t - t_hoi
	var ro := _em(w / 0.08) * (1.0 - _em((w - hoi_dai * 0.55) / (hoi_dai * 0.45)))
	var k := int(t * 20.0) % 8
	for i in 2:
		var s: Sprite3D = dai_hoi[i]
		s.visible = w < hoi_dai and ro > 0.02 and not nguoi.cuoi
		if not s.visible:
			continue
		var h := 160.0 if i == 0 else 38.0
		s.region_rect = Rect2(k * 128, 160.0 - h, 128, h)
		s.position = Vector3(0, (42.0 + 13.0 * w - 80.0 + h * 0.5) * NY + 0.08, -0.05 if i == 0 else 0.05)
		s.material_override.set_shader_parameter("tan", 1.0 - ro * (1.0 if i == 0 else 0.85))
	# ra chiêu khác lúc còn giáp: người ánh vàng
	if da.has("mac"):
		var vang_: bool = nguoi.trang_thai == nguoi.KY_NANG and nguoi.chieu_nay != self
		nguoi.vl_danh.set_shader_parameter("bong_mau", VANG_KIM)
		nguoi.vl_danh.set_shader_parameter("bong", 0.2 + 0.06 * sin(t * 6.0) if vang_ else 0.0)


## Nhân vật hỏi: giáp không né, chỉ đỡ.
func ne(_ai: Node3D) -> bool:
	return false


func chi_mang(_don: int) -> float:
	return MANH


## Đòn tới chỉ còn chịu một nửa, đứng vững không lùi.
func do_bot(luong: float) -> float:
	_no("kn_rnu_huc", 0, 4, 12.0, nguoi.position + Vector3(0, 1.1, 0.3), 0.6)
	return luong * DO_BOT


## Nhát rìu vừa trúng ở p: chớp cặp sừng vàng, hồi máu.
func chem_trung(p: Vector3, _so_con: int, don_: int) -> void:
	if t - t_hoi < NGHI_HOI:
		return
	t_hoi = t
	hoi_dai = 0.6 if don_ == 2 else 0.42
	_no("kn_rnu_huc", 0, 4, 11.0, p + Vector3(0, 1.0, 0.3), 1.45 if don_ == 2 else 1.0)
	var them := minf(nguoi.mau_toi_da * HOI, nguoi.mau_toi_da - nguoi.mau)
	if them > 0.0:
		nguoi.mau += them
		tran.hien_so(nguoi.position + Vector3(0, 0.4, 0), "+%d" % roundi(them), NGOC, 0.9)


func _exit_tree() -> void:
	super._exit_tree()
	if is_instance_valid(tran):
		_toi_troi(0.0)
	for v: Dictionary in vai:
		if not v.xong:
			_tha_vai(v)
	for s in dai_hoi:
		if is_instance_valid(s):
			s.queue_free()
	if so == 1 and da.has("mac") and is_instance_valid(nguoi) and nguoi.is_inside_tree() and (nguoi.buff == self or not is_instance_valid(nguoi.buff)):
		nguoi.buff = null
		nguoi.vl_danh.set_shader_parameter("bong", 0.0)
		if nguoi.bo_hinh == "tho_riu_nu":
			nguoi.doi_giap(false)
