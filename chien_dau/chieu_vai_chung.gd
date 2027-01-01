extends "res://chien_dau/chieu_dao_chung.gd"
## Phần chung của các bộ chiêu ghi bằng tools/ghep_canh.py (kiếm nữ, ...): hiệu ứng, dáng người và đường đi của quái phát lại y như ảnh động đã duyệt, từng nhịp 0,03 giây.
## Quái thật được phân vai theo chỗ đứng gần nhất rồi đi, bay, ngã theo đúng đường của vai ấy. Cả thế trận dời tới chỗ bầy quái thật ngay lúc vào chiêu.

# bộ chiêu điền trong _init (mỗi mảng 5 số, theo chiêu)
var vao_the: Array          # tới giây nào thì dời xong thế trận
var tam_bat: Array          # bắt quái trong bao xa quanh giữa thế trận (m)
var lech_giu: Array         # quái thật được đứng lệch chỗ của vai bao nhiêu m

const LUI_XA := 3.4         # quái đứng sát quá thì cô nhảy lùi lấy đà xa nhất bấy nhiêu

var D := Vector2.ZERO         # cả thế trận dời đi (m tới, m ngang)
var giua0 := Vector2.ZERO     # giữa bầy trong ảnh động lúc nhát đầu trúng (m tới, m ngang)
var truoc_ := 99.0            # phía trước, phía sau còn trống bao nhiêu m thì vướng tường
var sau_ := -99.0
var vai: Array = []           # quái đang giữ vai: {q, j, a: lệch lúc bắt, b: lệch sau khi vào vai, lech: đang lệch, tha: nhịp thả, xong}
var p_quai: Array = []
var da_bat := false


func _vao(cach: float) -> void:
	tc = ds_hu[so].MOC[mat][2]      # trước đòn kết mà gục thì cả chiêu tan
	hy = 1.0 if mat == "trai" else signf(huong.z)
	super._vao(cach)
	ke = 0.0
	for a: Array in hu.QUAI[mat]:
		p_quai.append(PackedInt32Array(a))
	var g: float = hu.DANH[mat][0][0]
	for j in p_quai.size():
		var w: Vector3 = _vai(j, g)[0] - goc
		giua0 += (Vector2(w.x * ben, w.z) if mat == "trai" else Vector2(w.z * hy, w.x)) / p_quai.size()
	truoc_ = maxf(_trong_truoc(14.0) - 0.2, 0.0)
	sau_ = minf(_trong_truoc(-10.0) + 0.2, 0.0)
	D = _tinh_dich()


# ---------------------------------------------------------------- nhắm

## Dời cả thế trận tới giữa bầy quái thật. Quái đứng sát quá thì nhảy lùi lấy đà rồi mới đánh.
func _tinh_dich() -> Vector2:
	var tong_ := Vector2.ZERO
	var n := 0
	var co_dich: bool = is_instance_valid(dich) and dich.con_song()
	var moc_ := _do(dich) if co_dich else Vector2.ZERO
	for q: Node3D in _quai():
		var p := _do(q)
		if p.x < -1.0 or p.x > 10.5 or absf(p.y) > 4.0 or (co_dich and (p - moc_).length() > 4.5):
			continue
		tong_ += p
		n += 1
	if co_dich:      # đang nhắm con nào thì giữa thế trận rơi đúng vào con đó
		tong_ = moc_
		n = 1
	var c := Vector2(giua0.x, 0.0)
	if n > 0:
		c = tong_ / n
	elif mat == "trai":
		c.y = clampf(huong.z / maxf(absf(huong.x), 0.01), -0.6, 0.6) * c.x
	else:
		c.y = clampf(huong.x / maxf(absf(huong.z), 0.01), -0.6, 0.6) * c.x
	var v := c - giua0
	v.x = clampf(v.x, -giua0.x, 9.5 - giua0.x if co_dich else 3.2)
	v.y = clampf(v.y, -9.0 if co_dich else -3.2, 9.0 if co_dich else 3.2)
	return v


## Thế trận đang dời bao nhiêu (m tới, m ngang). Cô chạm tường thì cả thế trận đứng lại cùng cô.
## s: chỗ đang xét cách chỗ ra chiêu bao nhiêu mét. Lấy đà lùi được tới LUI_XA; quái còn đứng gần hơn nữa thì quãng từ người tới nó ngắn lại.
func _doi(g: float, s: float) -> Vector2:
	var con := minf(D.x + LUI_XA, 0.0)
	var w := clampf(s / maxf(giua0.x - 1.8, 1.0), 0.0, 1.0)
	var v := Vector2(D.x - con + con * w, D.y) * _em(g / vao_the[so])
	var h := _di_goc(g) + con * clampf(_di_goc(g) / maxf(giua0.x - 1.8, 1.0), 0.0, 1.0) - con * w
	v.x = clampf(v.x, minf(sau_ - h, 0.0), maxf(truoc_ - h, minf(v.x, 0.0)))
	return v


func _doi_nguoi() -> Vector2:
	return _dd(_doi(t, _di_goc(t)))


func _giua_tran() -> Vector3:
	var v := _doi(t, giua0.x)
	return _o(giua0.x + v.x, giua0.y + v.y)


# ---------------------------------------------------------------- mỗi nhịp

func _chay(delta: float) -> void:
	var m: Array = hu.MOC[mat]
	if t < vao_the[so] * 0.6:
		D = D.lerp(_tinh_dich(), 1.0 - exp(-10.0 * delta))
	super._chay(delta)
	var con: bool = t < so_nhip * NHIP
	var toi := 0.0
	if con:
		var f := t / NHIP
		var k := mini(int(f), so_nhip - 1)
		toi = lerpf(hu.TOI[mat][k], hu.TOI[mat][mini(k + 1, so_nhip - 1)], f - k) * 0.01
	_toi_troi(toi)
	if not da_bat and t >= m[0]:
		da_bat = true
		_bat_quai()
	_dan_quai()
	_danh_quai()
	mien = _trong_chieu() and t < m[2] and (van.length() > 9.0 or cao > 0.8)      # đang lao đi hoặc ở trên không thì khó trúng
	if van.length() > 8.0 and t < m[2] and cao < 0.6:
		_bong_luot(delta, 0.05, 0.22)
	if t >= m[2] and _mot_lan("ket"):
		_den(_giua_tran() + Vector3(0, 1.6, 0.4), 7.0, 10.0, 0.6)
		tran.rung(0.55)
		_dung_hinh(0.05)
	_ve_no()
	_nhin(((_giua_tran() - _cho_nguoi()) * 0.5).limit_length(2.6) if con and t < m[2] + 0.6 and _trong_chieu() else Vector3.ZERO)


# ---------------------------------------------------------------- đặt hình

func _ve_nhip(k: int) -> void:
	var n := 0
	if k >= 0:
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
			var doi := _dd(_doi(t, p_ve[o + 1] / MX if mat == "trai" else dk / MZ * hy))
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
	var dj := _dd(_doi(g, a[k] / MX if mat == "trai" else a[k + 1] / MZ * hy))
	return [_the_gioi(lerpf(a[k], a[k2], u) + dj.x, lerpf(a[k + 1], a[k2 + 1], u) + dj.y, 0.0, false), lerpf(a[k + 2], a[k2 + 2], u) / MY, lerpf(a[k + 3], a[k2 + 3], u), a[k + 4]]


## Phân vai: ai gần chỗ của vai nào nhất thì giữ vai ấy; nhiều quái hơn vai thì mấy con giữ chung một vai, đứng lệch nhau.
func _bat_quai() -> void:
	var cho_vai: Array = []
	for j in p_quai.size():
		cho_vai.append(_vai(j, t)[0])
	var giua_ := Vector3.ZERO
	for p: Vector3 in cho_vai:
		giua_ += p / cho_vai.size()
	var con: Array = _quai().filter(func(q: Node3D) -> bool: return (_cach(q, giua_) < tam_bat[so] or q == dich and _cach(q, giua_) < tam_bat[so] + 1.5) and q.mang <= 0.0)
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
			var b := a.limit_length(lech_giu[so] + 0.45 * luot)
			if luot > 0 and b.length() < 0.5:
				b = Vector3.RIGHT.rotated(Vector3.UP, luot * 2.1 + cj) * 0.5
			vai.append({"q": cq, "j": cj, "a": a, "b": b, "lech": a, "tha": _nhip_tha(cj), "xong": false})
		luot += 1


## Nhịp thả vai j ra: đã rạp xuống đất sau đòn kết.
func _nhip_tha(j: int) -> int:
	var a: PackedInt32Array = p_quai[j]
	for k in range(int(hu.MOC[mat][2] / NHIP) + 2, so_nhip):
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


func _exit_tree() -> void:
	super._exit_tree()
	if is_instance_valid(tran):
		_toi_troi(0.0)
	for v: Dictionary in vai:
		if not v.xong:
			_tha_vai(v)
