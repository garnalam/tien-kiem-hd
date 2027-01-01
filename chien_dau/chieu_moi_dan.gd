extends "res://chien_dau/chieu_moi_giao_chung.gd"
## Phái Đàn (Thổ), nam nữ chung (người dùng duyệt từng chiêu 31/12/2026; phác thảo ở gen_ai/phac_thao_hieu_ung/dan_1). Tiếng đàn thành nốt nhạc bằng đá: ve_dan_da.gd. Đứng xa mà gảy, không lao tới.
## 1 Ngũ Âm Ấn (đơn): bốn nốt đá nện quanh con quái, khóa Sol lớn dập vào giữa rồi cả năm cùng vỡ · 2 Vuốt Dây (bầy): vuốt đi rồi vuốt lại, hai lượt nốt đá bắn xoè như quạt
## 3 Khuông Nhạc Đá (buff): năm dòng kẻ bằng đá vòng quanh chân, nốt đứng sẵn trên đó, đánh thì nốt bật đi rồi mọc lại, bị đánh thì ném trả
## 4 Chuông Đá (bầy, xa): chuông đá úp cả bầy, nốt nhạc gõ ba tiếng rồi chuông vỡ
## 5 Địa Thủ Gảy Đàn (mạnh nhất): cây đàn đá trồi lên đỡ bầy quái, bàn tay đá khổng lồ gảy năm dây rồi giáng cả lòng bàn tay xuống.

const TAM := []
const VD := preload("res://chien_dau/ve_dan_da.gd")
const T_KHUONG := 10.0      # Khuông Nhạc Đá giữ bao lâu
const SO_PHIEN := 6      # mấy nốt đứng sẵn trên khuông
const CAO_CH := 3.3      # chuông: cao, bán kính miệng
const R_CH := 1.85
const L_ := 7.6      # cây đàn đá: dài, nửa rộng, dày, chia mấy cột
const W_ := 1.25
const H_ := 0.75
const COT_D := 18
const NHIP_5 := [0.78, 0.95, 1.12, 1.27, 1.4]      # tay gảy năm dây
const GIANG_5 := 2.0      # tay giáng xuống

var ve: Node3D
var con: Node3D      # con đang nhắm
var cho_con := Vector3.ZERO
var rieng: Array = []      # khối đá của riêng chiêu này: chiêu bỏ giữa chừng thì dọn


func _init() -> void:
	mau_vai = Color(0.86, 0.64, 0.36)
	nghi = [0.6, 0.5, 0.4, 0.6, 0.95]
	dai_tong = [2.8, 2.8, T_KHUONG + 1.6, 3.2, 3.9]


func _ready() -> void:
	ve = VD.dat(nguoi)
	super()


func _exit_tree() -> void:
	super()
	_an_bay(true)
	for n: Variant in rieng:
		if is_instance_valid(n):
			n.queue_free()


func _process(_d: float) -> void:
	if _trong_chieu():
		nguoi.vet.visible = false


func _bong_luot(_delta: float, _n := 0.045, _g := 0.3, _s := false) -> void:
	pass


func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = true
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


## Chỗ chân con đang nhắm.
func _chan() -> Vector3:
	return MatCao.san(con.position if _sang(con) else cho_con)


## Đầu cây đàn đang cầm.
func _dau_dan() -> Vector3:
	return nguoi.position + huong * 0.95 + Vector3(0, 1.3, 0.1)


func _than(q: Node3D) -> Vector3:
	return q.position + Vector3(0, float(q.so.cao) * 0.45 + float(q.cao), 0.1)


func _nham() -> void:
	con = _con_don(9.5)
	cho_con = MatCao.san(con.position if con else nguoi.position + huong * 5.0)


func _sang(q: Variant) -> bool:
	return is_instance_valid(q) and q.con_song()


func _giua() -> Vector3:
	return _than(con) if _sang(con) else cho_con + Vector3(0, 0.9, 0)


func _san_(p: Vector3) -> Vector3:
	return Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)


func _chan_n() -> Vector3:
	return MatCao.san(nguoi.position)


## Giữa bầy: trung bình các con quanh mục tiêu.
func _tam_bay() -> Vector3:
	var c: Vector3 = con.position if _sang(con) else cho_con
	var tong := Vector3.ZERO
	var n := 0
	for q: Node3D in _quai():
		if _cach(q, c) < 4.2:
			tong += q.position
			n += 1
	return MatCao.san(tong / n if n else c)


func _them_da(m_: ArrayMesh) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = m_
	m.material_override = ve.chat_not
	m.top_level = true
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	ve.add_child(m)
	return m


func _khien(phan: float, giay := 6.0) -> void:
	if is_instance_valid(nguoi) and nguoi.bo_hinh == bo_dau:
		nguoi.them_khien(nguoi.mau_toi_da * phan, giay)


func _an_bay(hien: bool) -> void:
	for q: Variant in bay5:
		if is_instance_valid(q):
			q.visible = hien


func _lam(delta: float) -> void:
	match so:
		2:
			if da.has("buff") and _con_buff():
				var h: Vector3 = nguoi.nhin()
				goc_n = lerp_angle(goc_n, atan2(h.z, h.x), minf(delta * 10.0, 1.0))
				_ve_vong(delta)
		3:
			_nhip_chuong()
		4:
			_nhip_dan()


# ---------------------------------------------------------------- 1. Ngũ Âm Ấn

func _chieu_1() -> void:
	_nham()
	var gio_ := [0.0, 0.1, 0.2, 0.3, 0.42]
	var cho_ := [Vector2(-1.7, 0.95), Vector2(1.65, 0.95), Vector2(-1.85, -0.6), Vector2(1.8, -0.65), Vector2(0.0, 0.8)]
	var nhan := [0.4, 0.4, 0.45, 0.45, 1.1]
	var ds: Array = []
	var no := 0.72
	if _sang(con):
		_choang(con, 2.0)
	for i in 5:
		var cuoi := i == 4
		var bay := 0.17 if not cuoi else 0.16
		var l: Vector2 = cho_[i]
		var ben := -signf(l.x)
		_hen(gio_[i], func() -> void:
			var a := _dau_dan()
			ve.gay_tieng(a, huong, 1.5 if cuoi else 1.0)
			ds.append(ve.not_da(i, 100 if cuoi else 48, a, func(e: float, x: Dictionary) -> bool:
				var d: Vector3 = _giua() + ve.PHAI_ * l.x + ve.TREN * l.y + ve.MAY * (0.7 if cuoi else 0.45)
				var u := clampf(e / bay, 0.0, 1.0)
				if u < 1.0:
					if cuoi:      # khóa Sol dập từ trên xuống
						x.p = d + ve.TREN * 2.3 * (1.0 - u * u)
						x.kich = lerpf(0.5, 0.74, minf(u * 2.0, 1.0))
						x.xoay = Vector3(0.5 * (1.0 - u), 0.25, 0.25 * (1.0 - u))
					else:
						x.p = a.lerp(d, u * u * 0.55 + u * 0.45) + Vector3(0, sin(PI * u) * 0.9, 0)
						x.kich = lerpf(0.45, 0.92, u)
						x.xoay = Vector3(0.0, 0.5 * ben, (1.0 - u) * 1.4 * ben)
					x.sang = 0.0
				else:
					var s := e - bay
					var ep := clampf((t - tc - 0.58) / 0.14, 0.0, 1.0)
					var rung_ := exp(-s * 16.0) * sin(s * 70.0)
					x.p = d if cuoi else (_giua() + ve.MAY * 0.45).lerp(d, 1.0 - 0.2 * ep * ep)
					x.xoay = Vector3(0.0, (0.25 if cuoi else 0.5 * ben) + rung_ * 0.25, [0.22, -0.2, -0.16, 0.2, 0.0][i] + rung_ * 0.2)
					x.nong = 0.45 if s < 0.035 else 0.0
					x.sang = maxf(exp(-s * 9.0) * 0.8, ep * 2.0)
				return t < tc + no)))
		_hen(gio_[i] + bay, func() -> void:
			tran.rung(0.8 if cuoi else 0.28 + 0.05 * i)
			var p: Vector3 = _giua() + ve.PHAI_ * l.x * 0.6 + ve.TREN * l.y * 0.7
			ve.sao(p + ve.MAY * 0.9, 1.1 if cuoi else 0.65, 8, 0.08)
			ve.bui_vong(_chan() + Vector3(l.x * 0.7, 0, -l.y * 0.7), 0.25, 5, 2.2, 0.8)
			for k in 2:
				ve.hon(p, Vector3(l.x * 2.0 + randf_range(-1.5, 1.5), randf_range(3, 5.5), randf_range(0, 2)), randf_range(3.0, 6.0), 0.5)
			if cuoi:
				ve.tia_nut(_chan(), 7, 0.3, 1.9, 0.18, 2.0)
			if _sang(con):
				_danh(con, nhan[i], 0.0, true)
				_dung_hinh(0.08 if cuoi else 0.03))
	_hen(no, func() -> void:
		tran.rung(1.2)
		var c := _giua()
		for x: Dictionary in ds:
			ve.vo_not(x, 1.25 if x.so == 4 else 1.05, 3, c)
		ve.nen_dat(_chan(), 1.45)
		if _sang(con):
			chong.erase(con)
			_danh(con, 2.4, 4.0, true, 8.0)
			_choang(con, 1.2)
			_dung_hinh(0.12))


# ---------------------------------------------------------------- 2. Vuốt Dây

func _chieu_2() -> void:
	for luot in 2:
		for i in 5:
			var g := (i - 2) * 0.27 * (1.0 if luot == 0 else -1.0)
			_hen(0.36 * luot + 0.045 * i, _ban_not.bind(huong.rotated(Vector3.UP, -g), luot, i))
		_hen(0.36 * luot, func() -> void:
			tran.rung(0.3 + 0.25 * luot)
			ve.gay_tieng(_dau_dan(), huong, 1.4 + 0.5 * luot)
			ve.bui_vong(_chan_n() + huong * 0.7, 0.3, 7, 3.0, 0.9))


func _ban_not(h: Vector3, luot: int, i: int) -> void:
	var a := _dau_dan() + (h - huong) * 1.6
	var xa_ := 7.0 + 0.8 * luot
	var hinh_: int = [0, 1, 2][i % 3] if luot == 0 else [1, 3, 0][i % 3]
	var co := 48 if luot == 0 else 72
	var ben := -1.0 if h.x < 0.0 else 1.0
	ve.not_da(hinh_, co, a, func(e: float, x: Dictionary) -> bool:
		var di := e * 17.0
		var u := di / xa_
		x.p = a + h * di + Vector3(0, 0.25 * sin(PI * minf(u, 1.0)) - maxf(u - 0.75, 0.0) * 3.2, 0)
		x.kich = lerpf(0.4, 1.0 + 0.08 * luot, minf(e / 0.1, 1.0))
		x.xoay = Vector3(0.0, 0.4 * ben, -ben * 0.3 * cos(e * 22.0))
		var trung_ := false
		var r := maxf(0.6 + 0.25 * luot, (1.6 + di) * 0.15)      # bay càng xa các nốt càng thưa, quét rộng ra cho kín quạt
		for q: Node3D in _quai():
			if _cach(q, x.p) < r or x.dau and _cach(q, nguoi.position + h * 0.8) < 1.15:      # nốt đầu tiên quét luôn con đứng sát người
				trung_ = true
				break
		if trung_:
			var tam_: Vector3 = _phang(nguoi.position + h * 0.8 if x.dau else x.p)
			for q: Node3D in _quai():      # nốt vỡ văng trúng cả con đứng sát bên; mỗi lượt vuốt một con chịu nhiều nhất hai nốt
				var lan: int = da.get(["vuot", luot, q], 0)
				if _cach(q, tam_) < 2.0 and lan < 2:
					da[["vuot", luot, q]] = lan + 1
					_danh(q, 0.9 if luot == 0 else 1.7, 2.0 + 5.0 * luot, true, 4.5 * luot)
					if luot:
						_choang(q, 0.5)
		x.dau = false
		if trung_ or u >= 1.0:
			x.sang = 1.0
			tran.rung(0.22 + 0.4 * luot)
			ve.vo_not(x, 0.8 + 0.2 * luot, 1, Vector3.INF, 3, 0.35)
			if trung_:
				ve.sao(x.p + ve.MAY * 0.6, 0.7 + 0.35 * luot, 8, 0.08)
				if luot:      # lượt về: nện thật, nứt đất, khựng hình
					ve.nen_dat(MatCao.san(x.p), 0.95, 0.6)
					ve.ranh(ve._san(x.p, 0.05), h, 1.5, 2.2, 8.0)
					_dung_hinh(0.045)
				else:
					ve.bui_vong(MatCao.san(x.p), 0.25, 5, 2.4, 0.8)
			else:
				ve.nen_dat(MatCao.san(x.p), 0.45 + 0.15 * luot, 0.5)
			return false
		return true, {"kich": 0.4, "dau": true})


# ---------------------------------------------------------------- 3. Khuông Nhạc Đá

var phien: Array = []      # nốt đứng trên khuông: [nốt đá, góc, lúc mọc]
var vong_: Array = []
var sang_vong := 0.0
var goc_n := 0.0


func _cho_n() -> Vector3:
	return nguoi.get_global_transform_interpolated().origin


func _chieu_3() -> void:
	_bat_buff("Khuông Nhạc Đá", T_KHUONG)
	_khien(0.25, T_KHUONG)
	goc_n = atan2(huong.z, huong.x)
	for q: Node3D in _quai():
		if _cach(q, nguoi.position) < 8.0:
			q.khieu_khich(5.0)
	tran.rung(0.45)
	ve.gay_tieng(_dau_dan(), huong, 1.2)
	ve.tia_nut(_chan_n(), 7, 0.4, 2.2, 0.12, 1.2)
	_vung(_chan_n(), 2.5, 0.8, 6.0, true, 2.0)
	for i in 5:
		var m := MeshInstance3D.new()
		m.mesh = _vong_da(1.15 + 0.31 * i, i)
		m.material_override = ve.chat_not
		m.top_level = true
		m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		m.visible = false
		ve.add_child(m)
		rieng.append(m)
		vong_.append(m)
	_hen(0.24, func() -> void: ve.bui_vong(_chan_n(), 1.3, 10, 2.2, 0.8))
	for i in SO_PHIEN:
		var g := TAU * i / SO_PHIEN + 0.35
		var ra := Vector3(cos(g), 0, sin(g)) * (1.46 + 0.31 * (i * 2 % 3))
		var o := [null, g, 0.22 + 0.05 * i]
		phien.append(o)
		o[0] = ve.not_da([0, 1, 2][i % 3], 48, _cho_n(), func(e: float, x: Dictionary) -> bool:
			if not is_instance_valid(nguoi):
				return false
			var u: float = clampf((e - o[2]) / 0.16, 0.0, 1.0)      # o[2]: lúc (tính từ khi ra nốt) bắt đầu mọc
			x.kich = maxf(0.72 * ve._bat(u, 1.8), 0.01)
			x.p = _cho_n() + ra + Vector3(0, 0.82 * x.kich + 0.12, 0)
			x.xoay = Vector3(0, 0.25, 0.07 * sin(t * 5.0 + i * 1.7))      # lắc theo nhịp
			x.sang = maxf(1.5 * exp(-maxf(e - o[2] - 0.1, 0.0) * 5.0) if u > 0.0 else 0.0, sang_vong * 0.8)
			return da.has("buff"))


## Một dòng kẻ: vòng đá đẽo từng khúc, nằm trong mặt XY của khối.
func _vong_da(r: float, hat_: int) -> ArrayMesh:
	var g := RandomNumberGenerator.new()
	g.seed = 77 + hat_
	var f := SurfaceTool.new()
	f.begin(Mesh.PRIMITIVE_TRIANGLES)
	var n := int(r * 13.0)
	for i in n:
		var a := TAU * i / n
		var b := TAU * (i + 0.93) / n
		var w := g.randf_range(0.042, 0.058)
		var c := g.randf_range(0.09, 0.15)
		var sm := g.randf_range(0.85, 1.12)
		var u0 := Vector2(cos(a), sin(a))
		var u1 := Vector2(cos(b), sin(b))
		var mat := func(ds: Array, nn: Vector3, s: float) -> void:      # ds: [hướng, dấu bán kính, cao] x4
			for k: int in [0, 1, 2, 0, 2, 3]:
				var d: Array = ds[k]
				var ngoai: Vector2 = d[0] * d[1] * 0.5
				f.set_normal(nn)
				f.set_color(Color(s, ngoai.x + 0.5, ngoai.y + 0.5, 1.0))
				f.set_uv(Vector2(180.0 + fmod(i * 7.0 + d[2] * 27.0, 60.0), 225.0 + d[1] * 2.0) / Vector2(512, 280))
				f.add_vertex(Vector3(d[0].x * (r + w * d[1]), d[0].y * (r + w * d[1]), d[2]))
		var giua := ((u0 + u1) * 0.5).normalized()
		mat.call([[u0, -1.0, c], [u1, -1.0, c], [u1, 1.0, c], [u0, 1.0, c]], Vector3(0, 0, 1), sm)
		mat.call([[u0, 1.0, 0.0], [u1, 1.0, 0.0], [u1, 1.0, c], [u0, 1.0, c]], Vector3(giua.x, giua.y, 0), sm * 0.8)
		mat.call([[u0, -1.0, 0.0], [u1, -1.0, 0.0], [u1, -1.0, c], [u0, -1.0, c]], Vector3(-giua.x, -giua.y, 0), sm * 0.8)
	var m := f.commit()
	return m


func _ve_vong(delta: float) -> void:
	sang_vong = move_toward(sang_vong, 0.0, delta * 3.0)
	for i in vong_.size():
		var u := clampf((t - tc - 0.04 * i) / 0.16, 0.0, 1.0)
		vong_[i].visible = u > 0.0
		var nhun := 0.05 * sin(t * 4.0 - i * 0.9)      # năm dòng dập dềnh như dây rung
		vong_[i].global_transform = Transform3D(Basis(Vector3.RIGHT, -PI * 0.5), _cho_n() + Vector3(0, lerpf(-0.3, 0.12, ve._bat(u, 1.5)) + nhun, 0))
		vong_[i].set_instance_shader_parameter("sang", maxf(sang_vong, 1.2 * exp(-maxf(t - tc - 0.04 * i, 0.0) * 4.0)))


## Nốt gần hướng v nhất bật khỏi khuông; trả về chỗ nó đứng.
func _bat_not(v: Vector3) -> Array:
	var chon: Array = []
	var gan := 99.0
	for o: Array in phien:
		var lech := absf(angle_difference(o[1], atan2(v.z, v.x)))
		if t - o[0].luc > o[2] + 0.16 and lech < gan:
			gan = lech
			chon = o
	if chon.is_empty():
		return [_cho_n() + Vector3(0, 0.8, 0), 0]
	chon[2] = t - chon[0].luc + 0.45
	sang_vong = 1.0
	ve.sao(chon[0].p + ve.MAY * 0.3, 0.42, 6, 0.08)
	return [chon[0].p, chon[0].so]


## Nốt đá bay từ `tu` nện vào con q.
func _nem(q: Node3D, tu: Vector3, hinh_: int, co: int, nhan: float, hat := 0.0) -> void:
	if not _sang(q):
		return
	var cuoi := _than(q)
	var ben := -1.0 if cuoi.x < tu.x else 1.0
	ve.not_da(hinh_, co, tu, func(e: float, x: Dictionary) -> bool:
		if _sang(q):
			cuoi = _than(q)
		var u := e / 0.2
		x.p = tu.lerp(cuoi, minf(u, 1.0)) + Vector3(0, sin(PI * minf(u, 1.0)) * 1.1, 0)
		x.kich = lerpf(0.45, 0.95, minf(u * 1.6, 1.0))
		x.xoay = Vector3(0, 0.35 * ben, -0.5 * ben * (1.0 - u))
		if u < 1.0:
			return true
		x.sang = 1.0
		tran.rung(0.22 + 0.2 * hat / 4.0)
		ve.sao(x.p + ve.MAY * 0.6, 0.75, 8, 0.08)
		ve.vo_not(x, 0.75, 1, Vector3.INF, 3, 0.35)
		ve.bui_vong(MatCao.san(x.p), 0.25, 4, 2.0, 0.8)
		if _sang(q):
			_trung(q, nhan, _phang(q.position - nguoi.position).normalized() * 3.0, true, hat)
		return false)


func trung_j(q: Node3D) -> void:
	if da.get("j", 0.0) > t:
		return
	da["j"] = t + 0.18
	var n := _bat_not(_phang(q.position - nguoi.position))
	_nem(q, n[0], n[1], 48, 0.55)


## Đứng trong khuông thì chịu đòn nhẹ đi (nhan_vat.gd gọi).
func do_nuoc(luong: float) -> float:
	return luong * 0.65


func bi_danh(ai: Node3D, _luong: float) -> void:
	if ai == null or not ai.con_song() or da.get("tra", 0.0) > t:
		return
	da["tra"] = t + 0.4
	_nem(ai, _bat_not(_phang(ai.position - nguoi.position).normalized())[0], 3, 72, 1.0, 4.0)


func _het_buff() -> void:
	if so != 2 or not is_instance_valid(ve):
		return
	for m: Node3D in vong_:
		if is_instance_valid(m):
			m.queue_free()
	var c := MatCao.san(nguoi.position) if is_instance_valid(nguoi) else Vector3.ZERO
	# gục, đổi nhân vật, bấm lại chiêu 3: khuông rời ra lặng lẽ
	if not is_inside_tree() or not is_instance_valid(nguoi) or nguoi.mau <= 0.0 or nguoi.bo_hinh != bo_dau or t < tc + T_KHUONG - 0.1:
		vong_.clear()
		return
	tran.rung(0.8)
	ve.nen_dat(c, 1.3, 0.8)
	for i in vong_.size():      # từng dòng đứt ra thành khúc đá
		for k in 5:
			var g := TAU * (k + 0.2 * i) / 5.0
			var ra := Vector3(cos(g), 0.1, sin(g))
			ve.hon(c + ra * (1.15 + 0.31 * i), ra * randf_range(2.0, 4.0) + Vector3(0, randf_range(2.0, 4.5), 0), randf_range(4.0, 7.0), 0.6)
	vong_.clear()
	for o_: Array in phien:
		ve.vo_not(o_[0], 0.9, 0, c, 2, 0.6)
	for q in _vung(c, 3.0, 1.8, 6.0, true, 4.5):
		_choang(q, 0.6)


# ---------------------------------------------------------------- 4. Chuông Đá

var tam4 := Vector3.ZERO
var bay4: Array = []      # các con bị úp trong chuông
var chuong_: Dictionary = {}


func _chieu_4() -> void:
	_nham()
	tam4 = _tam_bay()
	var goc_c := _san_(tam4)
	var m := _them_da(_manh_chuong(0, 18, 0, 12, Vector3.ZERO))
	var chat: ShaderMaterial = ve.chat_not.duplicate()      # chuông đẽo nhẵn: khe chỉ rõ lúc ngân
	chat.set_shader_parameter("khe_toi", 0.86)
	m.material_override = chat
	rieng.append(m)
	chuong_ = {"m": m, "goc": goc_c, "go": -9.0, "ben": 1.0}
	_nhip_chuong()
	ve.gay_tieng(_dau_dan(), huong, 1.3)
	for q: Node3D in _quai():
		if _cach(q, tam4) < 3.4 and bay4.size() < 8:
			bay4.append(q)
	_hen(0.24, func() -> void:
		tran.rung(1.1)
		_dung_hinh(0.07)
		ve.nen_dat(tam4, 1.6, 0.7)
		_vung(tam4, 3.0, 0.7, 0.0, true))
	for i in 3:
		var go := 0.46 + 0.22 * i
		var ben := -1.0 if i % 2 == 0 else 1.0
		if absf(huong.x) > 0.5:
			ben *= signf(huong.x)
		_hen(go - 0.16, func() -> void:      # nốt đá bay tới gõ vào hông chuông
			var a := _dau_dan()
			var d := goc_c + Vector3(ben * R_CH * 0.98, 1.35, 0.55)
			var v := a if signf(a.x - goc_c.x) == ben and absf(a.x - goc_c.x) > 1.5 else d + Vector3(ben * 3.0, 1.6, 0.4)
			ve.gay_tieng(a, huong, 1.0)
			ve.not_da(i % 2 + 1, 72, v, func(e: float, x: Dictionary) -> bool:
				var u := e / 0.16
				x.p = v.lerp(d, minf(u * u, 1.0))
				x.kich = lerpf(0.5, 1.0, minf(u, 1.0))
				x.xoay = Vector3(0, 0, -ben * 0.9 * (1.0 - u))
				if u < 1.0:
					return true
				chuong_.go = t
				chuong_.ben = ben
				x.sang = 1.0
				tran.rung(0.7 + 0.2 * i)
				_dung_hinh(0.05)
				ve.sao(d + ve.MAY * 0.5, 1.1, 8, 0.1)
				ve.vo_not(x, 0.8, 2, goc_c + Vector3(0, 1.3, 0), 3, 0.5)
				for k in 2:      # tiếng ngân lan theo mặt đất
					ve.vanh(ve._san(tam4, 0.08), 0.0, TAU, R_CH + 0.2, R_CH + 1.4 + 0.8 * k + 0.4 * i, 0.3 + 0.1 * k, 12.0 - 4.0 * k, 0.0, 0.0)
				_vung(tam4, 3.0, 0.65, 0.0, true)
				return false))
	_hen(1.2, func() -> void:      # chuông vỡ
		chuong_.m.queue_free()
		da["tha"] = true
		tran.rung(1.7)
		_dung_hinh(0.12)
		ve.nen_dat(tam4, 2.1, 0.8)
		for k in 6:
			for hh: Array in [[0, 6], [6, 12]]:
				if k % 2 and hh[0] == 6:
					continue
				var g := TAU * (k + 0.5) / 6.0 + 0.17
				var o := Vector3(cos(g - 0.17), 0, sin(g - 0.17)) * R_CH * 0.95 + Vector3(0, CAO_CH * (hh[0] + 3) / 12.0, 0)
				var ra := Vector3(cos(g), 0, sin(g))
				ve._vang(_them_da(_manh_chuong(k * 3, k * 3 + 3, hh[0], hh[1], o)), Transform3D(Basis(Vector3.UP, 0.0), goc_c + o), ra * randf_range(3.5, 5.5) + Vector3(0, randf_range(3.0, 6.5), 0), 0.32, 0.9, 1.0, 5.0)
		for k in 10:
			var a := randf() * TAU
			ve.hon(tam4 + Vector3(cos(a), 1.2, sin(a)), Vector3(cos(a) * 4.0, randf_range(4.0, 8.0), sin(a) * 3.0), randf_range(5.0, 10.0), 0.8)
		for q: Variant in bay4:
			if _mang_duoc(q):
				q.tha_ra()
		for q in _vung(tam4, 3.4, 2.0, 6.0, true, 6.0):
			_choang(q, 1.0))


func _nhip_chuong() -> void:
	if chuong_.is_empty() or da.has("tha"):
		return
	var e := t - tc
	var u := clampf(e / 0.24, 0.0, 1.0)
	var s: float = t - chuong_.go
	var lac: float = 0.13 * chuong_.ben * exp(-s * 5.0) * sin(s * 26.0)
	var m: MeshInstance3D = chuong_.m
	m.global_transform = Transform3D(Basis(Vector3.BACK, lac) * Basis(Vector3.UP, 0.17), chuong_.goc + Vector3(0, 6.0 * (1.0 - u * u), 0))
	m.set_instance_shader_parameter("sang", maxf(1.8 * exp(-s * 5.0), clampf((e - 0.85) * 4.0, 0.0, 1.6)))
	m.set_instance_shader_parameter("nong", 0.14 if s < 0.05 else 0.0)
	for i in bay4.size():      # bị úp trong chuông: dồn vào giữa, đứng nguyên
		if _mang_duoc(bay4[i]):
			var a := i * 2.4
			bay4[i].mang_di(bay4[i].position.lerp(tam4 + Vector3(cos(a), 0, sin(a) * 0.6) * 0.38 * sqrt(float(i)), 0.2), 0.0)


func _ban_kinh(v: float) -> float:      # v: 0 miệng, 1 đỉnh
	return R_CH * (0.64 + 0.36 * pow(1.0 - v, 2.6)) * sqrt(maxf(1.0 - pow(maxf(v - 0.78, 0.0) / 0.224, 2.0), 0.02))


## Một miếng vỏ chuông: cột c0..c1 (trên 18), hàng h0..h1 (trên 12). tam: chỗ lấy làm gốc.
func _manh_chuong(c0: int, c1: int, h0: int, h1: int, tam: Vector3) -> ArrayMesh:
	var f := SurfaceTool.new()
	f.begin(Mesh.PRIMITIVE_TRIANGLES)
	var g := RandomNumberGenerator.new()
	var tu4 := func(a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3, s: float) -> void:
		for v: Vector3 in [a, b, c, a, c, d]:
			f.set_normal(n)
			f.set_color(Color(s, n.x * 0.5 + 0.5, n.y * 0.5 + 0.5, 1.0))
			f.set_uv(Vector2(190.0 + fmod(v.x * 27.0 + 270.0, 60.0), 225.0 + fmod(v.y * 27.0, 40.0)) / Vector2(512, 280))
			f.add_vertex(v - tam)
	for h in range(h0, h1):
		var y0 := CAO_CH * h / 12.0
		var y1 := CAO_CH * (h + 1) / 12.0
		var dai_ := h in [0, 4, 8]      # ba đai nổi
		for c in range(c0, c1):
			g.seed = h * 100 + c % 18
			var ga := TAU * c / 18.0
			var gb := TAU * (c + 1) / 18.0
			var r0 := _ban_kinh(h / 12.0) + (0.12 if dai_ else 0.0)
			var r1 := _ban_kinh((h + 1) / 12.0) + (0.12 if dai_ else 0.0)
			var a := Vector3(cos(ga) * r0, y0, sin(ga) * r0)
			var b := Vector3(cos(gb) * r0, y0, sin(gb) * r0)
			var cc := Vector3(cos(gb) * r1, y1, sin(gb) * r1)
			var d := Vector3(cos(ga) * r1, y1, sin(ga) * r1)
			var n := Vector3(cos((ga + gb) * 0.5), clampf((r0 - r1) * 3.0, 0.0, 1.0), sin((ga + gb) * 0.5)).normalized()
			var nn := (n + Vector3(g.randf_range(-0.16, 0.16), g.randf_range(-0.12, 0.12), 0)).normalized()
			tu4.call(a, b, cc, d, nn, g.randf_range(0.84, 1.08) * (1.2 if dai_ else 1.0))
			if dai_:      # mặt trên và dưới của đai
				var i1 := Vector3(cos(gb), 0, sin(gb)) * (r1 - 0.09) + Vector3(0, y1, 0)
				var i0 := Vector3(cos(ga), 0, sin(ga)) * (r1 - 0.09) + Vector3(0, y1, 0)
				tu4.call(d, cc, i1, i0, Vector3.UP, 1.15)
			if h in [5, 6, 7] and c % 2 == 0:      # núm nổi trên thân
				var o := (a + cc) * 0.5
				var bx := Vector3(-n.z, 0, n.x).normalized() * 0.1
				var by := Vector3(0, 0.1, 0)
				var ra := n * 0.17
				tu4.call(o - bx - by + ra, o + bx - by + ra, o + bx + by + ra, o - bx + by + ra, n, 1.2)
				tu4.call(o - bx + by + ra, o + bx + by + ra, o + bx + by, o - bx + by, Vector3.UP, 1.1)
				tu4.call(o + bx - by + ra, o + bx - by, o + bx + by, o + bx + by + ra, bx.normalized(), 0.85)
				tu4.call(o - bx - by, o - bx - by + ra, o - bx + by + ra, o - bx + by, -bx.normalized(), 0.85)
	if h1 == 12:      # quai chuông
		for x: Array in [[-0.42, 0.0, 0.17, 0.5], [0.42, 0.0, 0.17, 0.5], [0.0, 0.42, 0.55, 0.2]]:
			var o := Vector3(x[0], CAO_CH - 0.12 + x[1], 0)
			var w: float = x[2]
			var hh: float = x[3]
			tu4.call(o + Vector3(w, 0, 0.17), o + Vector3(-w, 0, 0.17), o + Vector3(-w, hh, 0.17), o + Vector3(w, hh, 0.17), Vector3(0, 0, 1), 1.0)
			tu4.call(o + Vector3(w, hh, 0.17), o + Vector3(-w, hh, 0.17), o + Vector3(-w, hh, -0.17), o + Vector3(w, hh, -0.17), Vector3.UP, 1.15)
			for b: float in [-1.0, 1.0]:
				tu4.call(o + Vector3(w * b, 0, -0.17 * b), o + Vector3(w * b, 0, 0.17 * b), o + Vector3(w * b, hh, 0.17 * b), o + Vector3(w * b, hh, -0.17 * b), Vector3(b, 0, 0), 0.85)
	return f.commit()


# ---------------------------------------------------------------- 5. Địa Thủ Gảy Đàn

var tam5 := Vector3.ZERO
var ben5 := 1.0      # tay chui lên ở bên nào
var bay5: Array = []      # các con đứng trên mặt đàn
var nay5: Array = []      # các lần nảy: [lúc, cao]
var dan5: Node3D
var than5: MeshInstance3D
var day5: Array = []      # [nút dây, vật liệu, lúc gảy]
var tay: Dictionary = {}


func _chieu_5() -> void:
	_nham()
	tam5 = _tam_bay()
	ben5 = -1.0 if huong.x < -0.3 else 1.0
	for q: Node3D in _quai():
		if _cach(q, tam5) < 4.6 and bay5.size() < 10:
			bay5.append(q)
	var o := _san_(tam5)
	_dung_dan()
	_dung_tay()
	_nhip_dan()
	_khien(0.12)
	tran.rung(1.0)
	ve.tia_nut(o, 9, 0.4, 3.4, 0.2, 2.4)
	for k in 5:
		ve.bui_vong(o + Vector3(-3.0 + 1.5 * k, 0, 0), 0.4, 5, 2.6, 1.0)
	_hen(0.18, func() -> void:
		tran.rung(1.4)
		_dung_hinh(0.05)
		nay5.append([t - tc, 1.4])
		_vung(o, 4.2, 0.5, 0.0, true))
	_hen(0.32, func() -> void:      # tay phá đất chui lên
		var p := o + Vector3(ben5 * 2.5, 0, -2.9)
		tran.rung(1.5)
		ve.nen_dat(p, 1.6, 0.9)
		for k in 10:
			ve.hon(_san_(p), Vector3(randf_range(-3, 3), randf_range(4, 8.5), randf_range(-1, 3)), randf_range(5.0, 10.0), 0.8))
	for i in 5:
		_hen(NHIP_5[i], func() -> void:
			tay.gay[i] = t
			day5[4 - i][2] = t
			nay5.append([t - tc, 1.25 + 0.12 * i])
			tran.rung(0.8 + 0.08 * i)
			_dung_hinh(0.035)
			var T: Transform3D = dan5.global_transform
			for k in 4:
				ve.sao(T * Vector3(L_ * (-0.33 + 0.22 * k), 0.76 - 0.38 * i, H_ + 0.35), 0.6, 7, 0.08)
			_vung(o, 4.2, 0.4, 0.0, true))
	for i in 14:      # đá vụn rơi lả tả từ cổ tay
		_hen(0.5 + 0.1 * i, func() -> void:
			if not tay.is_empty():
				ve.hon(tay.n.global_transform * Vector3(randf_range(-0.4, 0.4), -0.1, -0.15), Vector3(randf_range(-0.8, 0.8), 0.3, randf_range(-1.0, 0.0)), randf_range(3.0, 5.5), 0.4))
	_hen(1.52, func() -> void:
		tran.rung(0.5)
		ve.gay_tieng(_dau_dan(), huong, 1.6))
	_hen(GIANG_5, func() -> void:
		tran.rung(2.9)
		_dung_hinh(0.19)
		_an_bay(false)
		for d5: Array in day5:
			d5[2] = t
		da["nut"] = 2.0
		for k in 3:
			ve.nen_dat(o + Vector3(-2.4 + 2.4 * k, 0, 0.4), 2.1, 0.7)
		ve.sao(o + Vector3(0, 1.8, 1.2), 2.4, 12, 0.13)
		_vung(o, 4.6, 3.4, 0.0, true))
	_hen(GIANG_5 + 0.24, func() -> void:
		tran.rung(1.8)
		_tha()
		da["rung_tay"] = t
		_vo_dan(1.1)
		for q in _vung(o, 4.8, 1.2, 7.0, true, 6.5):
			_choang(q, 1.5))
	_hen(GIANG_5 + 0.5, func() -> void:      # bàn tay rã thành đá
		for m: MeshInstance3D in tay.khoi:
			var T := m.global_transform
			var ti := T.basis.x.length()
			var m2 := _them_da(m.mesh)
			ve._vang(m2, Transform3D(T.basis.orthonormalized(), T.origin), Vector3(randf_range(-1.5, 1.5), randf_range(0.5, 3.0), randf_range(-0.5, 1.5)), 0.25 * ti, randf_range(0.6, 1.0), ti, 3.0)
		tay.n.queue_free()
		tay = {})


## Mỗi nhịp: đưa cây đàn, bàn tay, bầy quái nảy trên mặt đàn.
func _nhip_dan() -> void:
	if not is_instance_valid(dan5) and tay.is_empty():
		return
	var e := t - tc
	if is_instance_valid(dan5):
		dan5.global_transform = Transform3D(Basis(Vector3.RIGHT, Vector3(0, 0, -1), Vector3.UP), _san_(tam5) + Vector3(0, _cao_dan(e) - 0.35 * clampf((e - GIANG_5) / 0.04, 0.0, 1.0), 0))
		var nong_ := 0.0
		for d5: Array in day5:
			var s: float = t - d5[2]
			var k := exp(-s * 4.5)
			nong_ = maxf(nong_, k)
			d5[0].position.z = H_ + 0.2 + 0.17 * exp(-s * 5.0) * sin(s * 75.0)
			d5[1].emission_energy_multiplier = 0.25 + 4.0 * k
		than5.set_instance_shader_parameter("sang", maxf(nong_ * 1.3, da.get("nut", 0.0)))
	var o := _san_(tam5)
	var top := 0.9 + H_
	if not tay.is_empty():
		var len_ := 1.0 if e > 0.3 else 0.0
		var troi := 1.0 - pow(1.0 - clampf((e - 0.3) / 0.16, 0.0, 1.0), 2.0)      # phá đất chui lên, ngón chĩa trời
		var up := smoothstep(0.46, 0.72, e)      # rồi vươn qua, úp xuống mặt dây
		var nang := smoothstep(1.5, 1.78, e)
		var sap := pow(clampf((e - 1.84) / (GIANG_5 - 1.84), 0.0, 1.0), 2.0)
		var nhip := 0.0
		for i in 5:
			nhip += smoothstep(NHIP_5[i] - 0.12, NHIP_5[i], e)
		var gay_ := Vector3(ben5 * (1.75 - 0.42 * nhip), top + 1.75, -1.0)
		var cao_ := Vector3(ben5 * 0.3, top + 5.0, -2.3)
		var dap := Vector3(ben5 * 0.12, top + 0.42 - 0.35, -1.75)
		var w := gay_.lerp(cao_, nang).lerp(dap, sap)
		var cho0 := Vector3(ben5 * 2.5, lerpf(-4.2, 1.5, troi), -2.9)
		w = cho0.lerp(w, up) + Vector3(0, 1.3 * sin(PI * up), 0)
		var co := lerpf(1.35, 1.95, nang)
		var gat := lerpf(lerpf(0.42, -0.55, nang), 0.02, sap)
		gat = lerpf(-1.35, gat, up)
		var b := Basis(Vector3.UP, -ben5 * lerpf(0.3, 0.05, nang)) * Basis(Vector3.RIGHT, gat)
		tay.n.global_transform = Transform3D(b.scaled_local(Vector3.ONE * co), o + w)
		for i in 5:
			var s: float = t - tay.gay[i]
			var truoc := clampf((e - NHIP_5[i] + 0.16) / 0.16, 0.0, 1.0)
			var cong := 0.42 + 0.28 * truoc if e < NHIP_5[i] else lerpf(-0.25, 0.42, clampf(s / 0.3, 0.0, 1.0))
			cong = lerpf(0.32 + 0.2 * sin(PI * troi), cong, up)
			cong = lerpf(cong, 0.12, nang)
			cong = lerpf(cong, 0.03, sap)
			var khop: Array = tay.ngon[[4, 0, 1, 2, 3][i]]
			if khop.size() == 3:
				for k in 3:
					khop[k].rotation = Vector3(cong * [0.8, 1.0, 0.7][k], (khop[0].position.x * 0.22) * nang if k == 0 else 0.0, 0)
			else:
				khop[0].rotation.x = 0.25 + cong * 0.5
		var sg := 0.35 + 0.2 * sin(e * 9.0)
		for i in 5:
			sg = maxf(sg, 1.4 * exp(-(t - tay.gay[i]) * 6.0))
		for m: MeshInstance3D in tay.khoi:
			m.set_instance_shader_parameter("sang", maxf(sg, 1.8 * nang) * len_)
	if da.has("tha5"):
		return
	var nay := 0.0
	for x: Array in nay5:
		var s: float = e - x[0]
		if s < 0.2:
			nay = maxf(nay, x[1] * sin(PI * s / 0.2))
	var san := maxf(_cao_dan(e) + H_, 0.0)
	for i in bay5.size():
		if _mang_duoc(bay5[i]):
			var gon := smoothstep(1.4, 1.75, e)      # dồn vào giữa trước cú giáng
			var cho_ := tam5 + Vector3((-2.4 + 4.8 * (i + 0.5) / bay5.size()) * lerpf(1.0, 0.6, gon), 0, lerpf(-0.6, 0.45, gon) + 0.3 * (1.0 if i % 2 else -1.0))
			bay5[i].mang_di(bay5[i].position.lerp(cho_, 0.16), san + nay * (0.8 + 0.12 * (i % 3)), 25.0 * sin(e * 13.0 + i) * minf(nay, 1.0))


## Chân thân đàn cao bao nhiêu so với mặt sàn.
func _cao_dan(e: float) -> float:
	return lerpf(-1.4, 0.9, ve._bat(clampf((e - 0.14) / 0.2, 0.0, 1.0), 1.4))


func _tha() -> void:
	da["tha5"] = true
	_an_bay(true)
	for q: Variant in bay5:
		if _mang_duoc(q):
			q.tha_ra()


func _nua_rong(u: float) -> float:
	return W_ * (0.84 + 0.16 * smoothstep(0.0, 0.22, 1.0 - u)) - 0.13 * smoothstep(0.05, 0.0, absf(u - 0.33) - 0.04)


## Khúc thân đàn từ cột i0 tới i1. Trục X dọc đàn, Y ngang, Z là mặt đàn.
func _khoi_dan(i0: int, i1: int, tam: Vector3) -> ArrayMesh:
	var f := SurfaceTool.new()
	f.begin(Mesh.PRIMITIVE_TRIANGLES)
	var g := RandomNumberGenerator.new()
	var tu4 := func(a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3, s: float) -> void:
		var th := [a, c, b, a, d, c] if (b - a).cross(c - a).dot(n) > 0.0 else [a, b, c, a, c, d]      # mặt trước quay theo kim đồng hồ
		for v: Vector3 in th:
			f.set_normal(n)
			f.set_color(Color(s, signf(v.x) * 0.5 * float(absf(v.x) > L_ * 0.49) + 0.5, clampf(v.y / W_, -1.0, 1.0) * 0.5 + 0.5, 1.0))
			f.set_uv(Vector2(190.0 + fmod((v.x + 9.0) * 27.0, 60.0), 225.0 + fmod((v.y + v.z + 3.0) * 27.0, 40.0)) / Vector2(512, 280))
			f.add_vertex(v - tam)
	var hop := func(c: Vector3, r: Vector3, s: float) -> void:
		var x := Vector3(r.x, 0, 0)
		var yy := Vector3(0, r.y, 0)
		var z := Vector3(0, 0, r.z)
		tu4.call(c - x - yy + z, c + x - yy + z, c + x + yy + z, c - x + yy + z, Vector3(0, 0, 1), s)
		for b: float in [-1.0, 1.0]:
			tu4.call(c - x + yy * b - z, c + x + yy * b - z, c + x + yy * b + z, c - x + yy * b + z, Vector3(0, b, 0), s * 0.8)
			tu4.call(c + x * b - yy - z, c + x * b + yy - z, c + x * b + yy + z, c + x * b - yy + z, Vector3(b, 0, 0), s * 0.85)
	var mat := func(i: int, k: int) -> Vector3:      # điểm trên mặt cong
		var u := i / float(COT_D)
		var w := _nua_rong(u)
		var q := -1.0 + 2.0 * k / 6.0
		return Vector3(-L_ * 0.5 + L_ * u, w * q, H_ * (0.7 + 0.3 * (1.0 - q * q)))
	for i in range(i0, i1):
		for k in 6:
			g.seed = i * 10 + k
			var a: Vector3 = mat.call(i, k)
			var b: Vector3 = mat.call(i + 1, k)
			var c: Vector3 = mat.call(i + 1, k + 1)
			var d: Vector3 = mat.call(i, k + 1)
			var n := (b - a).cross(d - a).normalized()
			tu4.call(a, b, c, d, (n + Vector3(g.randf_range(-0.14, 0.14), g.randf_range(-0.14, 0.14), 0)).normalized(), g.randf_range(0.86, 1.08))
		for k: int in [0, 6]:
			var a: Vector3 = mat.call(i, k)
			var b: Vector3 = mat.call(i + 1, k)
			var bb := Vector3(0, 0.12 * (1.0 if k else -1.0), 0)      # chân thân đàn thu vào
			g.seed = i * 10 + k + 7
			tu4.call(a, b, Vector3(b.x, b.y, 0.0) - bb, Vector3(a.x, a.y, 0.0) - bb, Vector3(0, 1.0 if k else -1.0, 0), g.randf_range(0.7, 0.9))
		var p0: Vector3 = mat.call(i, 0)
		var p1: Vector3 = mat.call(i + 1, 0)
		tu4.call(Vector3(p0.x, p0.y, 0), Vector3(p1.x, p1.y, 0), Vector3(p1.x, -p1.y, 0), Vector3(p0.x, -p0.y, 0), Vector3(0, 0, -1), 0.6)
	for e: Array in [[i0, -1.0], [i1, 1.0]]:      # hai đầu
		for k in 6:
			var a: Vector3 = mat.call(e[0], k)
			var b: Vector3 = mat.call(e[0], k + 1)
			tu4.call(a, b, Vector3(b.x, b.y, 0), Vector3(a.x, a.y, 0), Vector3(e[1], 0, 0), 0.85)
	var x0 := -L_ * 0.5 + L_ * i0 / COT_D
	var x1 := -L_ * 0.5 + L_ * i1 / COT_D
	for x: Array in [[-0.43, 1.12], [0.44, 1.0]]:      # hai ngựa đàn chặn dây
		var cx: float = L_ * x[0]
		if cx >= x0 and cx < x1:
			hop.call(Vector3(cx, 0, H_ + 0.03), Vector3(0.15, W_ * 0.8, 0.2), 0.62)
	for k in 5:      # năm con nhạn xếp chéo đỡ dây
		var c := Vector3(-1.5 + 0.62 * k, -0.76 + 0.38 * k, H_ + 0.02)
		if c.x >= x0 and c.x < x1:
			hop.call(c, Vector3(0.12, 0.15, 0.17), 0.62)
	for k in 9:      # hàng chấm khảm dọc mép
		var c := Vector3(-L_ * 0.38 + L_ * 0.76 * k / 8.0, W_ * 0.86, H_ * 0.76)
		if c.x >= x0 and c.x < x1:
			hop.call(c, Vector3(0.07, 0.07, 0.06), 1.35)
	return f.commit()


func _dung_dan() -> void:
	dan5 = Node3D.new()
	dan5.top_level = true
	dan5.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	ve.add_child(dan5)
	rieng.append(dan5)
	than5 = MeshInstance3D.new()
	than5.mesh = _khoi_dan(0, COT_D, Vector3.ZERO)
	var chat: ShaderMaterial = ve.chat_not.duplicate()
	chat.set_shader_parameter("khe_toi", 0.8)
	than5.material_override = chat
	dan5.add_child(than5)
	for i in 5:
		var m := MeshInstance3D.new()
		var b := BoxMesh.new()
		b.size = Vector3(L_ * 0.87, 0.085, 0.085)
		m.mesh = b
		var v := StandardMaterial3D.new()
		v.albedo_color = Color(0.93, 0.74, 0.42)
		v.roughness = 1.0
		v.emission_enabled = true
		v.emission = Color(1.0, 0.62, 0.2)
		m.material_override = v
		m.position = Vector3(0.0, -0.76 + 0.38 * i, H_ + 0.2)
		dan5.add_child(m)
		day5.append([m, v, -9.0])


## Cả cây đàn vỡ thành khúc.
func _vo_dan(luc: float) -> void:
	var T := dan5.global_transform
	for k in 9:
		var o := Vector3(-L_ * 0.5 + L_ * (k + 0.5) / 9.0, 0, H_ * 0.4)
		var m := _them_da(_khoi_dan(k * 2, k * 2 + 2, o))
		var v := Vector3(randf_range(-1.5, 1.5), randf_range(4.0, 8.0), randf_range(-2.5, 3.5)) + (T.basis.x * (k - 4.0) * 0.8)
		ve._vang(m, Transform3D(T.basis, T * o), v * luc, 0.42, randf_range(0.9, 1.4), 1.0, 4.5)
	for i in 5:
		for k in 5:
			var p: Vector3 = T * Vector3(L_ * (-0.4 + 0.2 * k), -0.76 + 0.38 * i, H_ + 0.2)
			ve.tia(p, Vector3(randf_range(-3, 3), randf_range(3, 8), randf_range(-2, 2)), randf_range(0.25, 0.5), randf())
	for k in 14:
		var p: Vector3 = T * Vector3(randf_range(-0.5, 0.5) * L_, randf_range(-1, 1), 0.4)
		ve.hon(p, Vector3(randf_range(-4, 4), randf_range(4.0, 9.0), randf_range(-3, 3)), randf_range(4.0, 10.0), 0.9)
	dan5.queue_free()


## Một khúc đá tám cạnh dọc trục +Z, đầu kia nhỏ còn `thon`.
func _khuc_da(rx: float, ry: float, dai: float, thon: float, gieo: int) -> MeshInstance3D:
	var g := RandomNumberGenerator.new()
	g.seed = gieo
	var f := SurfaceTool.new()
	f.begin(Mesh.PRIMITIVE_TRIANGLES)
	var vong: Array = []
	for v: Array in [[0.0, 0.8], [0.12, 1.0], [0.5, 0.97], [0.86, 1.0], [1.0, 0.76]]:
		var ds: Array = []
		var s: float = v[1] * lerpf(1.0, thon, v[0])
		for k in 8:
			var a := TAU * (k + 0.5) / 8.0
			var c := Vector2(cos(a), sin(a))
			c = c / maxf(absf(c.x), absf(c.y)) * 0.55 + c * 0.45      # vuông vức hơn tròn
			var j := g.randf_range(0.93, 1.06)
			ds.append(Vector3(c.x * rx * s * j, c.y * ry * s * j, dai * v[0]))
		vong.append(ds)
	var o := func(a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3) -> void:
		var s := g.randf_range(0.84, 1.1)
		for v: Vector3 in ([a, c, b, a, d, c] if (b - a).cross(c - a).dot(n) > 0.0 else [a, b, c, a, c, d]):
			f.set_normal(n)
			f.set_color(Color(s, n.x * 0.5 + 0.5, n.y * 0.5 + 0.5, 1.0))
			f.set_uv(Vector2(190.0 + fmod((v.x + v.z + 9.0) * 27.0, 60.0), 225.0 + fmod((v.y + 5.0) * 27.0, 40.0)) / Vector2(512, 280))
			f.add_vertex(v)
	for h in 4:
		for k in 8:
			var a: Vector3 = vong[h][k]
			var b: Vector3 = vong[h][(k + 1) % 8]
			var c: Vector3 = vong[h + 1][(k + 1) % 8]
			var d: Vector3 = vong[h + 1][k]
			var n := (c - a).cross(d - b).normalized()
			if n.dot((a + c) * 0.5 * Vector3(1, 1, 0)) < 0.0:
				n = -n
			o.call(a, b, c, d, n)
	for h: int in [0, 4]:
		for k: int in [0, 2, 4]:
			o.call(vong[h][0], vong[h][k + 1], vong[h][k + 2], vong[h][(k + 3) % 8], Vector3(0, 0, 1.0 if h else -1.0))
	var m := MeshInstance3D.new()
	m.mesh = f.commit()
	m.material_override = tay.chat
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tay.khoi.append(m)
	return m


func _nut3(cha: Node3D, p: Vector3) -> Node3D:
	var n := Node3D.new()
	n.position = p
	n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	cha.add_child(n)
	return n


## Bàn tay đá: gốc ở cổ tay, ngón chĩa về +Z, mu bàn tay ở +Y.
func _dung_tay() -> void:
	var chat: ShaderMaterial = ve.chat_not.duplicate()
	chat.set_shader_parameter("khe_toi", 0.7)
	chat.set_shader_parameter("doc_truc", 1.0)
	chat.set_shader_parameter("bu", 0.16)
	tay = {"chat": chat, "khoi": [], "ngon": [], "gay": [-9.0, -9.0, -9.0, -9.0, -9.0]}
	var goc_ := Node3D.new()
	goc_.top_level = true
	goc_.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	ve.add_child(goc_)
	rieng.append(goc_)
	tay["n"] = goc_
	goc_.add_child(_khuc_da(0.78, 0.34, 1.25, 1.12, 5))      # lòng bàn tay
	var mu := _khuc_da(0.5, 0.2, 0.8, 0.9, 8)      # gò đá trên mu bàn tay
	mu.position = Vector3(0, 0.26, 0.2)
	goc_.add_child(mu)
	for i in 4:
		var x := -0.6 + 0.4 * i
		var dai: float = [0.86, 1.0, 0.95, 0.76][i]
		var khop: Array = []
		var cha: Node3D = goc_
		var p := Vector3(x, 0.02, 1.16 + [0.0, 0.08, 0.05, -0.06][i])
		for k in 3:
			var n := _nut3(cha, p)
			var d: float = [0.62, 0.48, 0.42][k] * dai
			n.add_child(_khuc_da(0.185 - 0.018 * k, 0.19 - 0.02 * k, d, 0.9 if k < 2 else 0.72, 20 + i * 5 + k))
			khop.append(n)
			cha = n
			p = Vector3(0, 0, d * 0.94)
		tay.ngon.append(khop)
	var cai := _nut3(goc_, Vector3(-0.72, -0.05, 0.35))      # ngón cái
	cai.rotation = Vector3(0.25, -0.85, 0)
	cai.add_child(_khuc_da(0.24, 0.24, 0.72, 0.9, 61))
	var cai2 := _nut3(cai, Vector3(0, 0, 0.66))
	cai2.rotation = Vector3(0.2, 0.5, 0)
	cai2.add_child(_khuc_da(0.2, 0.2, 0.58, 0.75, 62))
	tay.ngon.append([cai, cai2])
	for k in 5:      # cổ tay gãy ngang: đá lởm chởm
		var a := TAU * k / 5.0 + 0.4
		var m := _khuc_da(0.24 + 0.05 * (k % 2), 0.2, 0.34 + 0.1 * (k % 3), 0.55, 81 + k)
		m.position = Vector3(cos(a) * 0.42, sin(a) * 0.13, 0.12)
		m.rotation = Vector3(0.25 * sin(a), PI + 0.3 * cos(a), 0)
		goc_.add_child(m)
