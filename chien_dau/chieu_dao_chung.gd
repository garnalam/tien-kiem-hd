extends "res://chien_dau/chieu_quat_chung.gd"
## Đồ nghề chung của đao nam và đao nữ: nhắm giữa bầy quái, đặt hình đã ghi (nhãn, neo, dính người), hiệu ứng chớp, bảng bay giữ dáng quái trúng đòn, lửa bén trên mình quái.

# bộ chiêu điền: trong ảnh động duyệt tiến tới bao xa thì ở giữa bầy; được co giãn tới đâu; chỗ xa nhất người tới (gặp tường thì co lại); tới lúc nào thì thôi nhắm lại
var giua_bay: Array
var co_duong: Array
var xa_nhat: Array
var nham_toi: Array
var nay_ngua := false       # quái trúng nhát thì nảy nhẹ lên (chém trên lưng ngựa)
var tha_som := 99.0         # trúng xong bao lâu thì tỉnh lại, không chờ hết chiêu
var lua_lau := 99.0         # lửa bén trên mình quái bao lâu

var hy := 1.0
var s_co := 1.0             # co giãn đường tiến
var s_ng := 0.0             # tiến 1 m thì lệch ngang bao nhiêu
var trong := 99.0
var dich_den := Vector3.ZERO
var theo: Array = []        # [hình, cách chân người bao nhiêu]: đặt lại mỗi khung vẽ cho khỏi rung
var tam_khoi: Texture2D
var bay: Array = []         # quái đang dính chiêu
var no_ds: Array = []
var kho_ten := {}
var so_ten := 0
var goc_cu := INF
var t_cu := 0.0


# ---------------------------------------------------------------- nhắm và dời chiêu theo bầy quái

## Chọn chỗ giữa bầy để dồn chiêu vào đó: co giãn đường tiến và cho lệch ngang dần theo đường đi.
func _nham(muot: float) -> void:
	ke = 0.0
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
	if co_dich:      # đang nhắm con nào thì đánh đúng vào con đó
		tong_ = moc_
		n = 1
	var s := 1.0
	var ng := clampf(huong.z / maxf(absf(huong.x), 0.01) if mat == "trai" else huong.x / maxf(absf(huong.z), 0.01), -0.45, 0.45)
	var g: float = (giua_bay[so] * ti)
	if n > 0:
		var c := tong_ / n
		s = clampf(c.x, 0.05, 9.5) / g if co_dich and co_duong[so].x < co_duong[so].y else clampf(c.x / g, co_duong[so].x, co_duong[so].y)
		ng = clampf(c.y / maxf(g * s, 0.4), -1.05, 1.05)
	ke = ng
	trong = _trong_truoc(12.0)
	ke = 0.0
	var con: float = maxf(trong - 0.2, 0.15)      # gặp tường thì co lại
	if g * s + maxf((xa_nhat[so] * ti) - g, 0.0) * _co_sau(s) > con or (xa_nhat[so] * ti) * s > con and (xa_nhat[so] * ti) <= g:
		s = minf(s, con / maxf((xa_nhat[so] * ti), g))
	s_co = lerpf(s_co, s, muot)
	s_ng = lerpf(s_ng, ng, muot)


## Chỗ cách chỗ ra chiêu d m trên ảnh động duyệt thì trong game dời thêm bao nhiêu (m tới, m ngang).
func _dich(d_: float) -> Vector2:
	if d_ <= 0.0:
		return Vector2.ZERO
	var r := _toi_ra(d_)
	return Vector2(r.x - d_, r.y)


## Chỗ đó thật ra nằm ở đâu (m tới, m ngang): từ người tới con quái thì co giãn theo chỗ nó đứng, qua khỏi nó thì vẫn dài như cũ.
func _toi_ra(d_: float) -> Vector2:
	var g: float = (giua_bay[so] * ti)
	var x := minf(d_, g) * s_co + maxf(d_ - g, 0.0) * _co_sau(s_co)
	return Vector2(x, x * s_ng)


func _co_sau(s: float) -> float:
	return clampf(s, co_duong[so].x, co_duong[so].y)


## (m tới, m ngang) -> điểm duyệt trên mặt đất.
func _dd(v: Vector2) -> Vector2:
	return Vector2(v.x * MX, v.y * MZ) if mat == "trai" else Vector2(v.y * MX, v.x * MZ * hy)


func _doi_nguoi() -> Vector2:
	return _dd(_dich(_di_goc(t)))


## Chân anh theo ảnh động duyệt lúc giây g (điểm duyệt, trên mặt đất).
func _chan_goc(g: float) -> Vector2:
	var f := clampf(g / NHIP, 0.0, so_nhip - 1.0)
	var k := int(f)
	var k2 := mini(k + 1, so_nhip - 1)
	return Vector2(lerpf(p_nguoi[k * 3], p_nguoi[k2 * 3], f - k), lerpf(p_nguoi[k * 3 + 2], p_nguoi[k2 * 3 + 2], f - k))


func nhin_truoc() -> Vector3:
	return Vector3(ben, 0, 0) if mat == "trai" else Vector3(0, 0, signf(huong.z))


# ---------------------------------------------------------------- đặt hình

func _ve_nhip(k: int) -> void:
	theo.clear()
	var n := 0
	if k >= 0:
		var chan_ := _chan_goc(t)
		var doi := _doi_nguoi()
		dich_den = goc + Vector3((chan_.x + doi.x) / MX * (ben if mat == "trai" else 1.0), 0, (chan_.y + doi.y) / MZ)
		# giữa hai nhịp ghi thì hình dính người dời theo người
		n = _dat_hinh(p_buoc, p_ve, p_anh, tam, k, 0, doi + chan_ - Vector2(p_nguoi[k * 3], p_nguoi[k * 3 + 2]))
	for i in range(n, lop.size()):
		lop[i].visible = false


## Đặt các hình của nhịp k trong một bảng, dùng các lớp từ số n trở đi; doi: hình theo người thì dời bấy nhiêu điểm duyệt. Trả về số lớp đã dùng.
## tx_: một tấm hình, hoặc mảng các tấm. Nhãn (số thứ 6): xem đầu tệp tools/ghep_dao_nam.py.
func _dat_hinh(b: PackedInt32Array, v: PackedInt32Array, a: PackedInt32Array, tx_, k: int, n: int, doi: Vector2) -> int:
	var trong_c := _trong_chieu()
	for j in range(b[k], b[k + 1]):
		var o := j * 6
		var nhan := v[o + 5]
		var m := -nhan - 1 if nhan < 0 else 0
		if m & 2 and not trong_c:
			continue
		var neo := m >> 2
		var dj := doi if neo == 0 else _dd(_dich(((neo - 1) / 10.0 - 10.0) * ti))
		var id := v[o] * 5
		var s := _lop_moi(n)
		n += 1
		var vl: ShaderMaterial = s.material_override
		var tx: Texture2D = tx_[a[id]] if tx_ is Array else tx_
		if s.texture != tx:
			s.texture = tx
			vl.set_shader_parameter("anh", tx)
		s.region_rect = Rect2(a[id + 1], a[id + 2], a[id + 3], a[id + 4])
		s.flip_h = mat == "trai" and ben < 0.0
		var mo := v[o + 4]
		var sh: Shader = SHADER_MO if mo < 97 else DUNG_HINH.SHADER
		if vl.shader != sh:
			vl.shader = sh
		var lit := m & 1 == 1 and mo >= 97
		vl.set_shader_parameter("phat", 0.0 if lit else 1.0)
		if lit and tam_khoi:
			vl.set_shader_parameter("khoi", tam_khoi)
			vl.set_shader_parameter("lat", -1.0 if s.flip_h else 1.0)
		vl.set_shader_parameter("san", nhan * 0.01 if nhan > 0 else 0.06)
		vl.set_shader_parameter("tan", 1.0 - mo / 100.0)
		var dk := float(v[o + 3])
		var p := _the_gioi(v[o + 1] + dj.x, dk + dj.y, (dk - v[o + 2]) / MY)
		s.global_position = p
		s.visible = true
		if neo == 0 and nhan < 0 and trong_c:
			theo.append([s, p - dich_den])
	return n


## Hình dính theo người: người được làm mượt giữa hai nhịp nên hình cũng phải đi theo đúng chỗ người đang hiện.
func _process(_delta: float) -> void:
	if theo.is_empty() or not is_instance_valid(nguoi) or not _trong_chieu() or nguoi.dung > 0.0:
		return
	var p: Vector3 = nguoi.get_global_transform_interpolated().origin
	p.y = goc.y
	for e: Array in theo:
		e[0].global_position = p + e[1]


## Một lớp hình đứng, phóng z lần, xoay theo hướng truc trên màn hình.
func _dung(ten: String, anh: String, k: int, p: Vector3, z: float, mo := 1.0, truc := Vector2.RIGHT, lat := false) -> Sprite3D:
	var s := _lop(ten, anh, k, p, truc, z)
	s.global_transform.basis.y *= z
	s.flip_h = lat
	var sh: Shader = SHADER_MO if mo < 0.97 else DUNG_HINH.SHADER
	if s.material_override.shader != sh:
		s.material_override.shader = sh
	_mo(s, mo)
	s.visible = mo > 0.02
	return s


## Hiệu ứng chớp một lượt: từ khung k0 chạy so_k khung, toc khung mỗi giây; sau mt giây thì mờ dần trong md giây; tre: đợi bao lâu mới hiện.
func _no(anh: String, k0: int, so_k: int, toc: float, p: Vector3, z: float, truc := Vector2.RIGHT, lat := false, mt := 99.0, md := 0.15, tre := 0.0) -> void:
	no_ds.append({"t": t + tre, "anh": anh, "k0": k0, "so": so_k, "toc": toc, "p": p, "z": z, "truc": truc, "lat": lat, "mt": mt, "md": md, "ten": ""})


func _ve_no() -> void:
	var con: Array = []
	for e: Dictionary in no_ds:
		var v: float = t - e.t
		if v < 0.0:
			con.append(e)
			continue
		var k := int(v * e.toc)
		var mo := 1.0 - _em((v - e.mt) / e.md)
		if k >= e.so or mo <= 0.02:
			if e.ten != "":
				_tat(e.ten)
				kho_ten[e.anh].append(e.ten)
			continue
		if e.ten == "":
			if not kho_ten.has(e.anh):
				kho_ten[e.anh] = []
			if kho_ten[e.anh].is_empty():
				so_ten += 1
				e.ten = "no%d" % so_ten
			else:
				e.ten = kho_ten[e.anh].pop_back()
		_dung(e.ten, e.anh, e.k0 + k, e.p, e.z, mo, e.truc, e.lat)
		con.append(e)
	no_ds = con


## Chỗ giữa thân con quái (kể cả đang ở trên không).
func _than(q: Node3D, len_ := 0.74) -> Vector3:
	return q.position + Vector3(0, q.cao + len_, 0.12)


func _cach(q: Node3D, p: Vector3) -> float:
	return Vector2(q.position.x - p.x, q.position.z - p.z).length()


func _danh(q, nhan: float, nang := false, luc := Vector3.ZERO) -> bool:
	return is_instance_valid(q) and q.con_song() and _trung(q, nhan, luc if luc != Vector3.ZERO else huong * 0.12, nang)


# ---------------------------------------------------------------- quái trúng đòn

func _muc(q: Node3D) -> Dictionary:
	for e: Dictionary in bay:
		if not e.xong and is_instance_valid(e.q) and e.q == q:
			return e
	return {}


## Một nhát trúng: mất máu, dạt đi đoạn day (m), giật mình gong giây rồi loạng choạng. xoay: bị tạt quay tít người bấy lâu.
func _chem(q: Node3D, nhan: float, day_: Vector3, gong := 0.14, xoay := 0.0, nang := false) -> Dictionary:
	if not _danh(q, nhan, nang, day_.normalized() * 0.3 if day_.length() > 0.05 else Vector3.ZERO):
		return {}
	var e := _muc(q)
	if e.is_empty():
		e = {"q": q, "n": 0, "guc": -1.0, "nhay": 0.0, "nam": 1.0, "lua": -1.0, "so": bay.size(), "xong": false}
		bay.append(e)
	day_.y = 0.0
	e.a = q.position
	e.b = q.position + day_
	e.t = t
	e.n += 1
	e.gong = gong
	e.xoay = xoay
	e.quy = -1.0
	e.nhac = 0.0
	e.nghieng = 0.0
	return e


## Khuỵu rạp xuống lúc giây g; nhay: nảy lên bao nhiêu m trước khi rạp; nam: nằm bao lâu mới gượng dậy.
func _guc(e: Dictionary, g: float, nhay_ := 0.0, nam_ := 1.0) -> void:
	if e.is_empty() or e.guc >= 0.0:
		return
	e.guc = g
	e.nhay = nhay_
	e.nam = nam_


func _tha(e: Dictionary) -> void:
	e.xong = true
	e.q.tha_ra()


func _giu_quai() -> void:
	for e: Dictionary in bay:
		if e.xong:
			continue
		if not is_instance_valid(e.q):
			e.xong = true
			continue
		var q: Node3D = e.q
		if not q.con_song():
			_tha(e)
			continue
		var v: float = t - e.t
		var p: Vector3 = e.a.lerp(e.b, _em(v / 0.26))
		if e.guc >= 0.0 and t >= e.guc:
			var w: float = t - e.guc
			if w < 0.46:
				q.mang_di(p, e.nhay * sin(PI * minf(1.0, w / 0.22)))
				q.dang("guc", maxf(0.0, w - (0.1 if e.nhay > 0.0 else 0.0)) / 0.36, 0.12, false, false, 0.07 * sin(w * 60.0) if w < 0.2 else 0.0)
			else:
				q.mang_di(p, 0.0)
				_tha(e)
				q.dang("guc", 1.0, e.nam, true)
				tran.bui(q.position)
			continue
		# nhac: bị hất bổng bao nhiêu m rồi rơi; nghieng: ngả người bao nhiêu độ (dương: ngả sang phải)
		q.mang_di(p, (0.14 * sin(PI * v / e.gong)) if nay_ngua and v < e.gong else e.nhac * sin(PI * minf(1.0, v / 0.34)) if e.nhac > 0.0 else 0.0, -e.nghieng * sin(PI * minf(1.0, v / 0.38)))
		if e.quy >= 0.0:      # bị tiếng gầm ép quỳ, run rẩy rồi gượng dậy
			if v < 0.14:
				q.dang("cung", v / 0.07, 0.12, false, false, 0.09 * sin(v * 70.0))
			elif v < e.quy:
				q.dang("guc", 0.05 if v < 0.24 or v > e.quy - 0.12 else 0.25, 0.12, false, false, 0.045 * sin(t * 40.0 + e.so))
			elif v < e.quy + 0.7:
				q.dang("sung", t * 8.0 + e.so, 0.12)
			else:
				_tha(e)
			continue
		if v > tha_som:      # Đốt Máu đánh từng nhát rời: choáng một lúc rồi tỉnh
			_tha(e)
			continue
		if v < e.xoay:
			q._nhin(1.0 if int(v / 0.07) % 2 == 0 else -1.0)
		if v < e.gong:
			q.dang("cung", v / 0.07 + e.n, 0.12, false, false, 0.09 * sin(v * 70.0))
		elif da.has("chom"):      # ngựa chồm lên: co rúm
			q.dang("cung", t * 14.0 + e.so, 0.12, false, false, 0.05 * sin(t * 60.0 + e.so))
		else:
			q.dang("sung", t * 8.0 + e.so, 0.12, false, false, 0.06 * sin(t * 9.0 + e.so * 2.0))


## Lửa bén trên mình quái: cháy từ lúc e.lua, tắt dần sau khi đã rạp xuống.
func _ve_lua() -> void:
	for j in bay.size():
		var e: Dictionary = bay[j]
		var mo := 0.0
		if e.lua >= 0.0 and is_instance_valid(e.q) and e.q.con_song():
			var het: float = e.guc + 0.7 if e.guc >= 0.0 else e.t + lua_lau
			mo = minf(1.0, (t - e.lua) / 0.15) * (1.0 - _em((t - het) / 0.5))
		for i in 2:
			var ten := "lua%d_%d" % [j, i]
			if mo <= 0.02:
				_tat(ten)
				continue
			var z: float = [0.5, 0.62][i]
			var oy: float = [-30.0, -2.0][i] * (0.2 if e.guc >= 0.0 and t > e.guc + 0.25 else 1.0)
			_dung(ten, "kn_dn_chay", [0, 1, 0, 2][int(t * 12.0 + i * 2 + j) % 4], e.q.position + Vector3([-0.13, 0.11][i] + e.q.pu_lac, e.q.cao + (62.0 * z - oy - 4.0) / MY, 0.05 + i * 0.02), z, mo, Vector2.RIGHT, (i + j) % 2 == 1)


## Lửa bắn ra theo hướng chém.
func _toe(q: Node3D, z: float, h: Vector3) -> void:
	var m := _man(h)
	_no("kn_dn_no", 0, 8, 28.0, _than(q) + h * 0.15, z, m.normalized() if m.length() > 0.01 else Vector2.RIGHT)



## Số liệu ghi sẵn từng nhịp (từ ô i0 của bảng MOC) lúc giây g.
func _bang_so(m: Array, i0: int, g: float) -> float:
	var f := clampf(g / NHIP, 0.0, m.size() - i0 - 1.001)
	return lerpf(m[i0 + int(f)], m[i0 + int(f) + 1], f - int(f))


## Lưỡi đao quay từ góc a0 tới a1 (chỉ tăng) có lướt qua góc g không.
func _qua(a0: float, a1: float, g: float) -> bool:
	return fposmod(g - a0, TAU) <= a1 - a0


## Góc con quái đứng so với anh, đo như trên ảnh động duyệt.
func _goc_quai(q: Node3D, p: Vector3) -> float:
	return atan2(q.position.z - p.z, (q.position.x - p.x) * (ben if mat == "trai" else 1.0))


## Hướng lưỡi đao đang chạy khi ở góc g.
func _tiep(g: float) -> Vector3:
	return Vector3(-sin(g) * (ben if mat == "trai" else 1.0), 0, cos(g))


## Hết chiêu: con nào còn đang loạng choạng thì cũng khuỵu.
func _thu_het() -> void:
	if _mot_lan("thu"):
		for e: Dictionary in bay:
			if not e.xong:
				_guc(e, t + 0.04 * e.so)



func _exit_tree() -> void:
	if is_instance_valid(tran):
		_nhin(Vector3.ZERO)
	for e: Dictionary in bay:
		if not e.xong and is_instance_valid(e.q):
			e.q.tha_ra()
