extends "res://chien_dau/ve_giao.gd"
## Hiệu ứng năm chiêu Rìu, nam nữ chung (phác thảo ở gen_ai/phac_thao_hieu_ung/riu_1): đất đá bị rìu chẻ ra.
## Tảng đá và cây rìu khổng lồ là khối thật, ăn nắng, đổ bóng; tảng đá dựng theo cách tools/hoa_dien.py (Vach.cot) dựng đá các map, phủ vân đá Thạch Sơn Phái.
## Khe nứt, bụi, vệt gió vẽ bằng nét điểm ảnh như các phái khác.

## 0..5 đá sáng tới sẫm, 6 mực, 7 9 10 11 đất nâu, 8 lòng khe, 12 13 bụi.
const DA := ["bdb5a4", "9b9486", "7b766c", "5f5b56", "45433f", "302e2b", "141210", "6b4a33", "0b0706", "432d20", "8c6543", "c09a68", "c2b194", "8f7e69", "e6edf2", "9fb0bd"]
const BONG := {"tho_riu": preload("res://chien_dau/riu_bong_nam.png"), "tho_riu_nu": preload("res://chien_dau/riu_bong_nu.png")}
const SANG := Vector3(-0.42, 0.78, 0.46)
const TOI_DA_TG := 5000
const O_VAN := 1.0 / 24.0        # một điểm vân đá rộng bằng này mét, như đá trong map
## Các cỡ tảng đá: bán kính, cao, số bậc thân, đỉnh nghiêng.
const LOAI_ := {"goc": [0.58, 1.15, 2, 0.1], "ngon": [0.5, 0.95, 2, 0.3], "canh": [0.34, 0.62, 1, 0.22], "tang": [0.27, 0.42, 1, 0.12], "hon": [0.14, 0.2, 1, 0.1]}
const O_ANH := Vector2(512.0, 280.0)      # cỡ tấm vân đá
const CO_RIU := 1.3        # cây rìu khổng lồ của chiêu 5 to gấp mấy lần cỡ gốc (cán 5 m)

static var kho_: Dictionary = {}        # hình đá dựng một lần rồi dùng lại
static var hinh_riu: Dictionary = {}
static var chat_: ShaderMaterial
static var chat_riu: ShaderMaterial

var tg_: MultiMeshInstance3D        # tam giác tô điểm ảnh: lòng khe, đầu rìu nhìn dọc
var so_tg := 0
var riu_: Array = []        # bóng rìu núi đang bổ (chiêu 1)
var loe_: Array = []        # vạch sáng của nhát chẻ: [lúc, đầu, cuối]
var dot_: Array = []        # các đợt sóng đá
var roi_da: Array = []        # đá đang văng: rơi, nảy một lần, nằm lại rồi lún xuống
var tru_: Array = []        # cột đang đứng: trồi, đứng, rồi lún hoặc vỡ
var tia_dat: Array = []        # khe nứt toả tia
var vuc_: Array = []        # khe dài: mở từ đầu này chạy sang đầu kia, tới giờ thì khép
var giap: Array = []        # phiến đá ôm người
var noi_da: Array = []      # hòn đá nhỏ đang bay tới chỗ cây rìu
var riu3: Array = []        # rìu khổng lồ (chiêu 5)


static func dat(n: CharacterBody3D) -> Node3D:
	var c: Variant = n.get_meta("ve_riu") if n.has_meta("ve_riu") else null
	if is_instance_valid(c) and c.bo == n.bo_hinh:
		return c
	var v: Node3D = load("res://chien_dau/ve_riu.gd").new()
	v.nguoi = n
	v.bo = n.bo_hinh
	n.tran.add_child(v)
	n.set_meta("ve_riu", v)
	return v


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	vk = {"mau": DA}
	for h: String in DA:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	toi_da_net = 3200
	tia_ = _dam(TOI_DA_TIA, preload("res://chien_dau/tia_mai.gdshader"))
	net_ = _dam(toi_da_net, preload("res://chien_dau/net_tieu.gdshader"))
	gay_ = _dam(40, preload("res://chien_dau/riu_bong.gdshader"))
	tg_ = _dam(TOI_DA_TG, preload("res://chien_dau/riu_dat.gdshader"))
	for i in TOI_DA_TIA:
		tia_.multimesh.set_instance_transform(i, Transform3D(Basis(Vector3.ZERO, Vector3.ZERO, Vector3.ZERO), Vector3.ZERO))
	for m: MultiMeshInstance3D in [tia_, net_, gay_, tg_]:
		_to_mau(m.material_override)
		if m != tia_:
			m.multimesh.visible_instance_count = 0
	gay_.material_override.set_shader_parameter("tam", BONG[bo])
	if chat_ == null:
		chat_ = ShaderMaterial.new()
		chat_.shader = preload("res://chien_dau/riu_da.gdshader")
		chat_.set_shader_parameter("anh", preload("res://chien_dau/riu_van_da.png"))
		chat_riu = ShaderMaterial.new()
		chat_riu.shader = preload("res://chien_dau/riu_lon.gdshader")
		chat_riu.set_shader_parameter("anh", preload("res://chien_dau/riu_van_lon.png"))
		chat_riu.next_pass = ShaderMaterial.new()
		chat_riu.next_pass.shader = preload("res://chien_dau/riu_vien.gdshader")
	for i in 6:
		for loai: String in LOAI_:
			_hinh_da(loai, i)
	_dung_riu(CO_RIU)      # dựng sẵn cho lúc ra chiêu 5 khỏi khựng


func _process(delta: float) -> void:
	so_tg = 0
	super(delta)
	tg_.multimesh.visible_instance_count = so_tg
	if is_instance_valid(nguoi):
		DUNG_HINH.nen(tg_, MatCao.san(nguoi.position).y)


func _ve_luon(delta: float) -> void:
	super(delta)
	if is_queued_for_deletion() or not is_instance_valid(nguoi):
		return
	_ve_riu_nui()
	for x: Array in loe_:
		var k: float = (t - x[0]) / 0.1
		for lop in 2:
			_doan(x[1].lerp(x[2], maxf(k * 1.4 - 0.4, 0.0)), x[2], (11.0 - 5.0 * lop) * (1.0 - k), 2.0, [11, 0][lop], [11, 0][lop], 0.5 + 0.1 * lop, 1.0)
	loe_ = loe_.filter(func(x: Array) -> bool: return t - x[0] < 0.1)
	_ve_dot()
	_ve_tru()
	_ve_tia_dat()
	_ve_vuc()
	_ve_roi(delta)
	_ve_giap()
	_ve_noi()
	_ve_riu3()


# ---------------------------------------------------------------- bút khối

func _ba(p: Vector3, a: Vector3, b: Vector3, c: Vector3, mau: int, gan: float, tan: float, dom: int, day: int, vien := 0) -> void:
	if so_tg >= TOI_DA_TG:
		return
	tg_.multimesh.set_instance_transform(so_tg, Transform3D(Basis(b - a, c - a, Vector3(mau + 16 * dom + 256 * day, vien + clampf(tan, 0.0, 0.97), gan - (a - p).dot(MAY))), a))
	so_tg += 1


## Khối lồi. mat: [[các đỉnh], chất]; chất 0 đá, 1 đất, 2 mặt mới vỡ. Chỉ vẽ mặt quay về máy quay.
func _khoi3(p: Vector3, mat: Array, gan := 0.0, tan := 0.0) -> void:
	var giua := Vector3.ZERO
	var so := 0
	for m: Array in mat:
		for v: Vector3 in m[0]:
			giua += v
			so += 1
	giua /= so
	var ve_: Array = []
	for m: Array in mat:
		var ds: Array = m[0]
		var n: Vector3 = (ds[1] - ds[0]).cross(ds[2] - ds[0])
		if n.length_squared() < 0.0000001:
			continue
		n = n.normalized()
		if n.dot(ds[0] - giua) < 0.0:
			n = -n
		if n.dot(MAY) > 0.03:
			ve_.append([ds, m[1], n.dot(SANG)])
	for m: Array in ve_:
		for i in range(1, m[0].size() - 1):
			_ba(p, m[0][0], m[0][i], m[0][i + 1], 6, gan - 0.05, tan, 6, 0, 1)
	for m: Array in ve_:
		var s: float = m[2]
		var k := 0 if s > 0.72 else 1 if s > 0.4 else 2 if s > 0.05 else 3
		var mau: int = [[2, 2, 3, 4], [10, 7, 9, 9], [1, 1, 2, 3]][m[1]][k]
		var dom: int = [[1, 3, 4, 5], [11, 9, 7, 5], [0, 2, 3, 4]][m[1]][k]
		for i in range(1, m[0].size() - 1):
			_ba(p, m[0][0], m[0][i], m[0][i + 1], mau, gan, tan, dom, 2)


func _san(p: Vector3, cao := 0.03) -> Vector3:
	return Vector3(p.x, MatCao.cao_tai(p.x, p.z) + cao, p.z)


## Lòng khe trên đất: giữa đen, vách bên xa lộ lớp đá rồi lớp đất. ds: tim khe; w: nửa bề rộng từng chỗ.
func _long(ds: Array, w: Array, ng: Vector3, tan := 0.0, vanh_ := true) -> void:
	var xa := ng if ng.z < 0.0 else -ng      # mép phía xa máy quay
	var ngang := absf(ng.z)
	var fx := lerpf(0.3, 0.62, ngang)
	var fg := lerpf(0.3, 0.0, ngang)
	for i in ds.size() - 1:
		if maxf(w[i], w[i + 1]) < 0.012:
			continue
		var a0: Vector3 = _san(ds[i] + xa * w[i])
		var a1: Vector3 = _san(ds[i + 1] + xa * w[i + 1])
		var b0: Vector3 = _san(ds[i] - xa * w[i])
		var b1: Vector3 = _san(ds[i + 1] - xa * w[i + 1])
		var o: Vector3 = (a0 + b1) * 0.5
		_o4(o, a0, a1, b1, b0, 8, 0.02, tan, 8, 0)
		for lop in 3:
			var f0: float = [0.0, 0.26, 0.6][lop]
			var f1: float = [0.3, 0.64, 1.0][lop]
			for bb in (2 if fg > 0.02 else 1):
				var f := fx if bb == 0 else fg
				var p0 := a0 if bb == 0 else b0
				var p1 := a1 if bb == 0 else b1
				var q0 := b0 if bb == 0 else a0
				var q1 := b1 if bb == 0 else a1
				_o4(o, p0.lerp(q0, f0 * f), p1.lerp(q1, f0 * f), p1.lerp(q1, f1 * f), p0.lerp(q0, f1 * f), [3, 7, 9][lop], 0.04 + 0.01 * lop, tan, [4, 10, 8][lop], [2, 2, 4][lop])
		if vanh_:
			_doan(a0, a1, 2.0, 2.0, 6, 6, 0.09, tan)
			_doan(b0, b1, 1.0, 1.0, 1, 1, 0.09, tan)


func _o4(o: Vector3, a: Vector3, b: Vector3, c: Vector3, d: Vector3, mau: int, gan: float, tan: float, dom: int, day: int) -> void:
	_ba(o, a, b, c, mau, gan, tan, dom, day)
	_ba(o, a, c, d, mau, gan, tan, dom, day)


func _bat(u: float, qua := 1.9) -> float:      # bật ra quá đà rồi về 1
	u = clampf(u, 0.0, 1.0) - 1.0
	return 1.0 + (qua + 1.0) * u * u * u + qua * u * u


func _tim(a: Vector3, h: Vector3, dai: float, so: int, gieo: float, lech_: float) -> Array:
	var ng := Vector3(-h.z, 0, h.x)
	var ds: Array = []
	for i in so + 1:
		ds.append(a + h * dai * i / so + ng * (lech_ * (_ngau(gieo, i) - 0.5) * (0.0 if i == 0 else 1.0)))
	return ds


## Vạch sáng chớp dọc đường chẻ.
func loe(a: Vector3, b: Vector3) -> void:
	loe_.append([t, _san(a, 0.1), _san(b, 0.1)])


func bui_vong(c: Vector3, r: float, so: int, luc: float, co := 1.0) -> void:
	for i in so:
		var a := TAU * (i + randf()) / so
		var ra := Vector3(cos(a), 0, sin(a))
		khoi(c + ra * r + Vector3(0, 0.14, 0), ra * luc * randf_range(0.6, 1.2), randf_range(0.24, 0.42) * co, randf_range(0.45, 0.8))


# ---------------------------------------------------------------- chiêu 1: bóng rìu núi bổ theo tay

## Vòng bổ trong mặt phẳng (h, trời), tay cầm ở c, từ góc g0 tới g1 (0 = chĩa ngang tới trước).
func bo_riu(c: Vector3, h: Vector3, g0: float, g1: float, giay: float, giu: float) -> void:
	riu_.append({"luc": t, "c": c, "h": h, "g0": g0, "g1": g1, "giay": giay, "giu": giu, "ra": false, "gieo": randf() * 30.0})


func _canh_riu(x: Dictionary, g: float) -> Vector3:
	return (x.h * cos(g) + Vector3.UP * sin(g) + PHAI_ * (1.0 - absf(x.h.x)) * 0.35 * sin(g)).normalized()


## Đánh ngang màn hình: hình cây rìu quay theo góc bổ.
func _bong_ngang(x: Dictionary, g: float, tan: float, gan: float) -> void:
	if so_gay >= 40:
		return
	var h := _canh_riu(x, g)
	gan += 2.6 * maxf(x.h.z, 0.0)      # bổ về phía máy quay thì lưỡi rìu nằm gần máy quay hơn
	var mong := lerpf(0.6, 1.0, absf(x.h.x))      # đánh dọc màn hình: nhìn thấy sống lưỡi nên mỏng lại
	gay_.multimesh.set_instance_transform(so_gay, Transform3D(Basis(h, Vector3(mong if x.h.x > -0.05 else -mong, tan, gan), Vector3(maxf(_dai_man(h), 0.3), 0, 1)), x.c))
	so_gay += 1


func _bong_riu(x: Dictionary, g: float, tan: float, gan: float) -> void:
	if absf(x.h.x) > 0.6:
		_bong_ngang(x, g, tan, gan)
		return
	# đánh dọc màn hình: đầu rìu là khối thật, nhìn thấy sống lưỡi bổ thẳng xuống
	var r: Vector3 = x.h * cos(g) + Vector3.UP * sin(g)
	var tt: Vector3 = (Vector3.UP * cos(g) - x.h * sin(g))
	var s: Vector3 = r.cross(tt)
	var c: Vector3 = x.c + r * 3.1
	var p: Vector3 = MatCao.san(c) + Vector3(0, 0.5, 0)
	var nu: bool = bo == "tho_riu_nu"
	gan = 0.4 + gan
	if tan < 0.1:      # cán
		var a := s * 0.13
		var b := tt * 0.13
		_khoi3(p, [[[x.c - a, x.c + a, c + a, c - a].map(func(v: Vector3) -> Vector3: return v + b), 0], [[x.c - a - b, x.c - a + b, c - a + b, c - a - b], 0], [[x.c + a - b, x.c + a + b, c + a + b, c + a - b], 0], [[x.c - a, x.c + a, c + a, c - a].map(func(v: Vector3) -> Vector3: return v - b), 0]], gan - 0.1, tan)
	for d: float in [-1.0, 1.0]:
		var dai := 1.35 if d < 0.0 or not nu else 0.7
		var loe_r := 1.05 if d < 0.0 or not nu else 0.15
		var i0: Array = []
		for q: Array in [[-1, -1], [1, -1], [1, 1], [-1, 1]]:
			i0.append(c + tt * d * 0.12 + r * 0.4 * q[0] + s * 0.36 * q[1])
		var m0 := c + tt * d * dai * 0.86 - r * loe_r
		var m1 := c + tt * d * dai
		var m2 := c + tt * d * dai * 0.86 + r * loe_r
		_khoi3(p, [[[i0[0], i0[1], m2, m1, m0], 0], [[i0[3], i0[2], m2, m1, m0], 0], [[i0[1], i0[2], m2], 0], [[i0[0], i0[3], m0], 0], [i0, 0]], gan, tan)
		if tan < 0.1:
			for q: Array in [[m0, m1], [m1, m2]]:
				_doan(q[0], q[1], 4.0, 4.0, 0, 0, gan + 0.3 - ((q[0] + q[1]) * 0.5 - p).dot(MAY))


func _ve_riu_nui() -> void:
	for x: Dictionary in riu_:
		_ve_mot_riu(x)
	riu_ = riu_.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay + x.giu + 0.45)


func _ve_mot_riu(x: Dictionary) -> void:
	var e: float = t - x.luc
	var u := clampf(e / x.giay, 0.0, 1.0)
	var g: float = lerpf(x.g0, x.g1, u * u * (1.6 - 0.6 * u))
	var k := clampf((e - x.giay - x.giu) / 0.2, 0.0, 1.0)
	if k > 0.0 and not x.ra:      # rìu núi vỡ ngay sau nhát bổ, không đứng che
		x.ra = true
		for i in 9:
			hon(x.c + _canh_riu(x, g) * randf_range(1.0, 4.4) + TREN * randf_range(-0.3, 0.7), Vector3(randf_range(-1.6, 1.6), randf_range(0.5, 3.0), randf_range(-0.4, 0.8)), randf_range(4.0, 9.0), randf_range(0.4, 0.7))
	if u < 1.0:
		for j in range(1, 4):
			_bong_riu(x, minf(g + 0.2 * j, x.g0), 0.45 + 0.16 * j, 0.5 - 0.06 * j)
	if k < 1.0:
		_bong_riu(x, g, k, 0.62)
	var kt := clampf((e - x.giay) / 0.12, 0.0, 1.0)
	if kt >= 1.0 or absf(x.h.x) <= 0.6:
		return
	for soi in 4:      # gió của nhát bổ: mấy sợi mảnh, không phải một dải đặc
		var r_ := 4.75 - soi * 0.42
		var duoi := lerpf(minf(g + 1.5 - 0.25 * soi, x.g0), g, kt)
		var cu := Vector3.INF
		for i in 25:
			var s := i / 24.0
			var p: Vector3 = x.c + _canh_riu(x, lerpf(duoi, g, s)) * r_
			var w: float = [6.0, 3.0, 4.0, 2.0][soi] * s * (1.0 - kt * 0.6)
			if cu != Vector3.INF and w > 0.5:
				_doan(cu, p, w, w, [0, 1, 1, 2][soi], [0, 1, 1, 2][soi], 0.4)
			cu = p


# ---------------------------------------------------------------- dựng hình tảng đá

static func _hinh_da(loai: String, i: int) -> ArrayMesh:
	var k := loai + str(i)
	if not kho_.has(k):
		var g := RandomNumberGenerator.new()
		g.seed = hash(k)
		kho_[k] = _dung_da(g, LOAI_[loai][0], LOAI_[loai][1] * g.randf_range(0.88, 1.14), LOAI_[loai][2], LOAI_[loai][3])
	return kho_[k]


static func _dung_da(g: RandomNumberGenerator, r: float, h: float, bac: int, nghieng: float) -> ArrayMesh:
	var n := g.randi_range(5, 7)
	var e: Array = []
	var top: Array = []
	var ng := Vector2(g.randf_range(-nghieng, nghieng), g.randf_range(-nghieng, nghieng))
	for j in n:
		var a := (j + g.randf_range(-0.25, 0.25)) / n * TAU
		var q := Vector2(sin(a) * g.randf_range(0.92, 1.3), cos(a) * g.randf_range(0.72, 1.02)) * r
		e.append(q)
		top.append(h + q.dot(ng) + g.randf_range(-0.06, 0.06) * h)
	var bev := minf(0.12, h * 0.16)
	var vong_: Array = [[0.0, 1.0]]      # [phần chiều cao, bề rộng]; mỗi bậc đá thụt vào một chút như vách nhiều lớp
	for i in range(1, bac):
		var f := float(i) / bac + g.randf_range(-0.08, 0.08)
		vong_.append([f, 1.04])
		vong_.append([f + 0.05, 0.95])
	var p: Array = []
	for x: Array in vong_:
		p.append(range(n).map(func(j: int) -> Vector3: return Vector3(e[j].x * x[1], (top[j] - bev) * x[0], e[j].y * x[1])))
	p.append(range(n).map(func(j: int) -> Vector3: return Vector3(e[j].x * 0.95, top[j] - bev, e[j].y * 0.95)))
	p.append(range(n).map(func(j: int) -> Vector3: return Vector3(e[j].x * 0.8, top[j], e[j].y * 0.8)))
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var tam := Vector3(0, h * 0.5, 0)
	var cao_ := h / O_VAN * 0.84
	var u0 := g.randf_range(2.0, 100.0)
	var v0 := g.randf_range(2.0, maxf(3.0, 156.0 - cao_))
	for i in p.size() - 1:
		var u := u0
		var vat: bool = i == p.size() - 2
		var bang: bool = vat or i > 0 and i % 2 == 1 and bac > 1 and i < p.size() - 3
		for j in n:
			var j2 := (j + 1) % n
			var a: Vector3 = p[i][j]
			var b: Vector3 = p[i][j2]
			var c: Vector3 = p[i + 1][j2]
			var d: Vector3 = p[i + 1][j]
			var w := a.distance_to(b) / O_VAN
			var uv: Array
			if vat:      # mép vát quanh đỉnh: đá sáng
				uv = [Vector2(130 + j * 9, 172 + i * 7), Vector2(138 + j * 9, 172 + i * 7), Vector2(138 + j * 9, 176 + i * 7), Vector2(130 + j * 9, 176 + i * 7)]
			else:
				var va := v0 + cao_ * (1.0 - a.y / h)
				var vb := v0 + cao_ * (1.0 - d.y / h)
				uv = [Vector2(u, va), Vector2(u + w, va), Vector2(u + w, vb), Vector2(u, vb)]
			u += w
			var s0 := (1.0 if vat else 0.98) if bang else lerpf(0.52, 0.86, clampf(a.y / h * 1.2, 0.0, 1.0))
			var s1 := (1.0 if vat else 0.98) if bang else lerpf(0.52, 0.86, clampf(d.y / h * 1.2, 0.0, 1.0))
			_tam(st, [a, b, c], [uv[0], uv[1], uv[2]], [s0, s0, s1], tam)
			_tam(st, [a, c, d], [uv[0], uv[2], uv[3]], [s0, s1, s1], tam)
	var o := Vector2(60 + 120 * g.randi_range(0, 2), 220) + Vector2(g.randf_range(-30, 30), g.randf_range(-30, 30))
	var tr: Array = p[-1]
	for j in range(1, n - 1):
		var t3: Array = [tr[0], tr[j], tr[j + 1]]
		_tam(st, t3, t3.map(func(v: Vector3) -> Vector2: return o + Vector2(v.x, v.z) / O_VAN), [1.0, 1.0, 1.0], tam)
		var d3: Array = [p[0][0], p[0][j], p[0][j + 1]]
		_tam(st, d3, d3.map(func(v: Vector3) -> Vector2: return Vector2(384, 80) + Vector2(v.x, v.z) / O_VAN), [0.8, 0.8, 0.8], tam)
	return st.commit()


static func _tam(st: SurfaceTool, v: Array, uv: Array, s: Array, tam: Vector3) -> void:
	var no: Vector3 = (v[1] - v[0]).cross(v[2] - v[0])
	if no.length() < 1e-7:
		return
	no = no.normalized()
	var th := [0, 1, 2]
	if no.dot(v[0] - tam) < 0.0:
		no = -no
	else:
		th = [0, 2, 1]
	for i: int in th:
		st.set_normal(no)
		st.set_color(Color(s[i], s[i], s[i]))
		st.set_uv(uv[i] / O_ANH)
		st.add_vertex(v[i])


func _them(loai: String, i := -1) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = _hinh_da(loai, (randi() if i < 0 else i) % 6)
	m.material_override = chat_
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.top_level = true
	add_child(m)
	return m


# ---------------------------------------------------------------- đá văng

## Đá vụn của mọi đòn đều là đá thật thu nhỏ.
func hon(p: Vector3, v: Vector3, co: float, doi: float) -> void:
	if roi_da.size() > 70:
		return
	var r := clampf(co, 3.0, 14.0) * OO * 0.62
	var loai := "hon" if r < 0.2 else "tang"
	_vang(_them(loai), Transform3D(Basis.from_euler(Vector3(randf() * TAU, randf() * TAU, 0)), p), v, r, doi, r / LOAI_[loai][0])


func _vang(m: MeshInstance3D, x: Transform3D, v: Vector3, r: float, doi: float, ti := 1.0, quay := 7.0) -> void:
	m.global_transform = Transform3D(x.basis.scaled_local(Vector3.ONE * ti), x.origin)
	roi_da.append({"m": m, "b": x.basis.orthonormalized(), "p": x.origin, "v": v, "r": r, "ti": ti, "tr": Vector3(randf_range(-1, 1), randf_range(-0.4, 0.4), randf_range(-1, 1)).normalized(), "w": randf_range(0.6, 1.0) * quay, "het": t + doi, "nay": 0})


func _ve_roi(dt: float) -> void:
	for x: Dictionary in roi_da:
		if x.nay < 2:
			x.v.y -= 21.0 * dt
			x.p += x.v * dt
			x.b = x.b.rotated(x.tr, x.w * dt)
			var y0: float = MatCao.cao_tai(x.p.x, x.p.z) + x.r * 0.35
			if x.p.y < y0 and x.v.y < 0.0:
				x.p.y = y0
				x.nay += 1 if x.v.y < -3.5 else 2
				x.v = Vector3(x.v.x * 0.45, -x.v.y * 0.28, x.v.z * 0.45)
				x.w *= 0.5
				if x.r > 0.3:
					khoi(x.p, Vector3(x.v.x, 0.4, x.v.z), 0.22, 0.4)
		elif t > x.het:
			x.p.y -= (0.25 + (t - x.het) * 2.2) * dt
		x.m.global_transform = Transform3D(x.b.scaled_local(Vector3.ONE * x.ti), x.p)
		if t > x.het + 0.9:
			x.m.queue_free()
	roi_da = roi_da.filter(func(x: Dictionary) -> bool: return t <= x.het + 0.9)


# ---------------------------------------------------------------- chiêu 1: đất đá rẽ hai bên

func re_song(a: Vector3, h: Vector3, dai: float, cao: float) -> void:
	var gieo := randf() * 70.0
	var ng := Vector3(-h.z, 0, h.x)
	var x := {"luc": t, "a": a, "h": h, "dai": dai, "ds": _tim(a, h, dai, 8, randf() * 50.0, 0.32), "het": t + 2.3, "da": []}
	for i in 5:
		var s := (i + 0.5) / 5.0
		for b: float in [-1.0, 1.0]:
			var g := _ngau(gieo + b * 3.0, i)
			var ph: Vector3 = (ng * b + h * (0.2 + 0.3 * absf(h.x))).normalized()
			var gan_may := 0.62 if ph.z > 0.5 else 1.0      # bên gần máy quay thấp hơn cho khỏi che con quái
			var c: float = cao / 1.9 * (0.5 + 0.85 * sin(PI * clampf(0.12 + 0.75 * s, 0.0, 1.0)) * (0.5 + 0.8 * g)) * gan_may
			var goc := _san(x.ds[0].lerp(x.ds[-1], s) + h * (dai * 0.09 * (g - 0.5)))
			x.da.append({"tre": s * 0.6 * 0.2, "goc": goc, "ph": ph, "xa": 0.75 + 0.75 * g, "nga": 0.42 + 0.3 * g, "ti": c, "yaw": g * TAU, "duoi": _them("goc"), "tren": _them("ngon"), "lac": (g - 0.5) * 0.5, "vo": 0.5 + 0.35 * s + 0.12 * g, "ra": false, "hc": LOAI_.goc[1]})
			for j in 2:      # đá nhỏ xô ra trước chân tảng lớn
				var g2 := _ngau(gieo + b * 5.0 + j * 17.0, i)
				x.da.append({"tre": s * 0.6 * 0.2 + 0.05 + 0.03 * j, "goc": goc + h * (g2 - 0.5) * 0.9, "ph": ph.rotated(Vector3.UP, (g2 - 0.5) * 0.7), "xa": 1.25 + 0.95 * g2, "nga": 0.35 + 0.5 * g2, "ti": (0.75 + 0.5 * g2) * lerpf(gan_may, 1.0, 0.5), "yaw": g2 * TAU, "duoi": _them("canh"), "tren": null, "lac": g2 - 0.5, "vo": 9.0, "ra": false, "hc": LOAI_.canh[1]})
	for d: Dictionary in x.da:
		d.duoi.visible = false
		if d.tren:
			d.tren.visible = false
	dot_.append(x)


func _ve_dot() -> void:
	for x: Dictionary in dot_:
		_ve_mot_dot(x)
		if t >= x.het:
			for d: Dictionary in x.da:
				d.duoi.queue_free()
				if d.tren and not d.ra:
					d.tren.queue_free()
	dot_ = dot_.filter(func(x: Dictionary) -> bool: return t < x.het)


func _ve_mot_dot(x: Dictionary) -> void:
	var e: float = t - x.luc
	var ng := Vector3(-x.h.z, 0, x.h.x)
	var w: Array = []
	for i in 9:
		var s := i / 8.0
		w.append(0.34 * sin(PI * clampf(0.16 + 0.84 * s, 0.0, 1.0)) * _bat((e - s * 0.12) / 0.08) * (1.0 - smoothstep(1.5, 2.1, e)) if e > s * 0.12 else 0.0)
	_long(x.ds, w, ng, clampf((e - 1.7) / 0.4, 0.0, 1.0), false)
	for d: Dictionary in x.da:
		var ra: float = e - d.tre
		if ra <= 0.0:
			continue
		var u := 1.0 - pow(1.0 - clampf(ra / 0.36, 0.0, 1.0), 2.4)
		var len_ := _bat(ra / 0.14, 1.6)
		var lun := smoothstep(1.25, 2.1, ra)
		var truc: Vector3 = Vector3.UP.cross(d.ph).normalized()
		var nga: float = d.nga * (0.35 + 0.65 * u)
		var b := Basis(d.ph, d.lac) * Basis(truc, nga) * Basis(Vector3.UP, d.yaw)
		var cao_: float = (d.hc + (LOAI_.ngon[1] if d.tren else 0.0)) * d.ti
		var p: Vector3 = _san(d.goc + d.ph * d.xa * u, -0.08) + b.y * cao_ * (len_ - 1.0) - Vector3.UP * lun * cao_ * 1.2
		d.duoi.visible = true
		d.duoi.global_transform = Transform3D(b.scaled_local(Vector3.ONE * d.ti), p)
		if d.tren and not d.ra:
			var bt := b.rotated(truc, 0.1)
			var pt: Vector3 = p + b.y * d.hc * d.ti * 0.93 + d.ph * 0.05
			d.tren.visible = true
			d.tren.global_transform = Transform3D(bt.scaled_local(Vector3.ONE * d.ti), pt)
			if ra > d.vo:      # tảng trên trượt khỏi tảng dưới, đổ ra ngoài
				d.ra = true
				_vang(d.tren, Transform3D(bt, pt), d.ph * randf_range(1.6, 2.6) + Vector3(0, 1.2, 0), 0.42 * d.ti, 0.95 + randf() * 0.25, d.ti, 3.4)
				roi_da[-1].tr = truc
				for j in 2:
					hon(pt, d.ph * randf_range(0.5, 2.0) + Vector3(randf_range(-0.8, 0.8), randf_range(1.0, 2.6), 0), randf_range(4.0, 8.0), randf_range(0.9, 1.2))
		if not d.has("bui") and ra > 0.05:
			d.bui = true
			if d.tren:
				khoi(p + d.ph * 0.4 + Vector3(0, 0.12, 0), d.ph * 1.7, 0.27, 0.5)


# ---------------------------------------------------------------- cột đá, khe nứt toả tia

## Một cột đá ở p, ngả `nga` về phía ph. het: lúc bắt đầu lún (tính từ khi trồi). hai: có tảng chồng bên trên.
func moc(p: Vector3, ph: Vector3, nga: float, ti: float, tre: float, giay: float, hai := true, loai := "goc", len_ := 0.13) -> Dictionary:
	var d := {"p": p, "ph": ph, "nga": nga, "ti": ti, "luc": t + tre, "giay": giay, "len": len_, "yaw": randf() * TAU, "lac": randf_range(-0.12, 0.12), "duoi": _them(loai), "tren": _them("ngon") if hai else null, "hc": LOAI_[loai][1], "bui": false, "xo": Vector3.ZERO, "lun": 0.6}
	d.duoi.visible = false
	if hai:
		d.tren.visible = false
	tru_.append(d)
	return d


## Tảng trên của cột văng đi, tảng dưới bắt đầu lún.
func vo_cot(d: Dictionary, v: Vector3, doi := 0.9) -> void:
	if d.tren and is_instance_valid(d.tren):
		var x: Transform3D = d.tren.global_transform.orthonormalized()
		_vang(d.tren, x, v, 0.42 * d.ti, doi + randf() * 0.25, d.ti, 7.0)
		d.tren = null
	d.giay = minf(d.giay, t - d.luc)


func _ve_tru() -> void:
	for d: Dictionary in tru_:
		_ve_cot_da(d)
	tru_ = tru_.filter(func(d: Dictionary) -> bool: return not d.has("xong"))


func _ve_cot_da(d: Dictionary) -> void:
	var ra: float = t - d.luc
	if ra <= 0.0:
		return
	var lun := clampf((ra - d.giay) / d.lun, 0.0, 1.0)
	lun *= lun
	if lun >= 1.0:
		d.duoi.queue_free()
		if d.tren:
			d.tren.queue_free()
		d["xong"] = true
		return
	var truc: Vector3 = Vector3.UP.cross(d.ph).normalized()
	var b := Basis(d.ph, d.lac) * Basis(truc, d.nga) * Basis(Vector3.UP, d.yaw)
	var cao_: float = (d.hc + (LOAI_.ngon[1] if d.tren else 0.0)) * d.ti
	var p: Vector3 = _san(d.p + d.xo, -0.08) + b.y * cao_ * (_bat(ra / d.len, 1.6) - 1.0) - Vector3.UP * lun * cao_ * 1.15
	d.duoi.visible = true
	d.duoi.global_transform = Transform3D(b.scaled_local(Vector3.ONE * d.ti), p)
	if d.tren:
		d.tren.visible = true
		d.tren.global_transform = Transform3D(b.rotated(truc, 0.08).scaled_local(Vector3.ONE * d.ti), p + b.y * d.hc * d.ti * 0.93)
	if not d.bui and d.ti * d.hc > 0.5:
		d.bui = true
		khoi(_san(d.p) + d.ph * 0.35 + Vector3(0, 0.12, 0), d.ph * 1.5, 0.24, 0.45)


## Khe nứt toả từ p ra, mỗi tia một khe thật có lòng tối; mở rồi khép.
func tia_nut(p: Vector3, so: int, r0: float, r1: float, rong: float, giay: float, g0 := 0.0) -> void:
	for i in so:
		var g := g0 + TAU * (i + randf_range(-0.2, 0.2)) / so
		var h := Vector3(cos(g), 0, sin(g))
		tia_dat.append({"luc": t, "h": h, "ds": _tim(p + h * r0, h, (r1 - r0) * randf_range(0.75, 1.0), 6, randf() * 50.0, 0.4), "rong": rong, "giay": giay})


func _ve_tia_dat() -> void:
	for x: Dictionary in tia_dat:
		var e: float = t - x.luc
		var w: Array = []
		for i in 7:
			var f := i / 6.0
			w.append(x.rong * sin(PI * clampf(0.1 + 0.9 * f, 0.0, 1.0)) * clampf((e - f * 0.12) / 0.07, 0.0, 1.0) * (1.0 - smoothstep(x.giay - 0.45, x.giay, e)))
		_long(x.ds, w, Vector3(-x.h.z, 0, x.h.x), clampf((e - x.giay + 0.3) / 0.3, 0.0, 1.0), false)
	tia_dat = tia_dat.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay)


# ---------------------------------------------------------------- chiêu 3: giáp đá ôm người

func _cho() -> Vector3:
	return nguoi.get_global_transform_interpolated().origin


func _phien_giap(cho: Vector3, g: float, nga: float, to: Vector3, tre: float) -> void:
	var b := Basis(Vector3.BACK, -g) * Basis(Vector3.RIGHT, nga)
	giap.append({"m": _them("goc", giap.size()), "cho": cho, "b": b.scaled_local(to), "luc": t + tre, "g": g, "an": false})
	giap[-1].m.visible = false


func mac_giap() -> void:
	bo_giap()
	for i in 5:      # quạt đá sau lưng, như mai
		var g := deg_to_rad(-84.0 + 42.0 * i)
		_phien_giap(Vector3(sin(g) * 0.5, 0.95 + cos(g) * 0.62, -0.32), g, -0.1, Vector3(0.78, 1.02 - 0.09 * absf(i - 2.0), 0.36), 0.05 * absf(i - 2.0) + 0.12)
	for b: float in [-1.0, 1.0]:      # hai miếng vai
		_phien_giap(Vector3(b * 0.42, 0.95, 0.24), b * 1.05, 0.0, Vector3(0.5, 0.46, 0.42), 0.3)
	for i in 5:      # vành đá quanh chân
		var x := -0.76 + 0.38 * i
		_phien_giap(Vector3(x, 0.02, 0.42 - absf(x) * 0.5), x * 0.75, 0.3, Vector3(0.44, 0.42 + 0.25 * absf(x), 0.32), 0.04 * i)


## Phiến gần phía v nhất bật ra đánh trả rồi mọc lại.
func bat_giap(v: Vector3) -> void:
	var chon: Dictionary = {}
	for x: Dictionary in giap:
		if t > x.luc + 0.3 and (chon.is_empty() or x.cho.dot(v) > chon.cho.dot(v)):
			chon = x
	if chon.is_empty():
		return
	_bung(chon, v * 9.0 + Vector3(0, 2.2, 0))
	chon.luc = t + 0.55


func _bung(x: Dictionary, v: Vector3) -> void:
	var m := _them("canh")
	_vang(m, Transform3D(x.b.orthonormalized(), x.m.global_position), v, 0.3, 0.8, 1.15, 9.0)


## Hết giờ: cả giáp nổ tung.
func no_giap() -> void:
	for x: Dictionary in giap:
		var v: Vector3 = Vector3(x.cho.x, 0, x.cho.z + 0.1).normalized()
		_bung(x, v * randf_range(4.0, 6.5) + Vector3(0, randf_range(2.0, 4.5), 0))
	bo_giap()


func bo_giap() -> void:
	for x: Dictionary in giap:
		x.m.queue_free()
	giap.clear()


func _ve_giap() -> void:
	var o := _cho()
	for x: Dictionary in giap:
		var u := clampf((t - x.luc) / 0.2, 0.0, 1.0)
		x.m.visible = u > 0.0
		if u <= 0.0:
			continue
		var k := _bat(u, 1.2)
		var tu: Vector3 = Vector3(x.cho.x * 2.2, -0.5, x.cho.z * 1.8)
		var p: Vector3 = tu.lerp(x.cho, k) + Vector3(0, 0.03 * sin(t * 3.0 + x.g * 2.0), 0)
		x.m.global_transform = Transform3D(x.b, o + p)


# ---------------------------------------------------------------- chiêu 4, 5: vực dài

## Khe dài theo tim ds, nửa bề rộng `rong`, chạy hết đường trong `chay` giây, khép lúc `khep` trong `dong` giây; khép lan từ đầu này sang đầu kia mất `quet` giây.
func vuc(ds: Array, h: Vector3, rong: float, chay: float, khep: float, dong: float, quet := 0.12) -> Dictionary:
	var x := {"luc": t, "ds": ds, "h": h, "rong": rong, "chay": chay, "khep": khep, "dong": dong, "quet": quet, "gieo": randf() * 60.0}
	vuc_.append(x)
	return x


func _ve_vuc() -> void:
	for x: Dictionary in vuc_:
		var e: float = t - x.luc
		var n: int = x.ds.size() - 1
		var w: Array = []
		for i in n + 1:
			var s := float(i) / n
			var k: float = sin(PI * clampf(0.1 + 0.88 * s, 0.0, 1.0))
			w.append(x.rong * pow(k, 0.6) * (0.78 + 0.44 * _ngau(x.gieo, i)) * _bat((e - s * x.chay) / 0.1, 1.2) * (1.0 - smoothstep(x.khep + s * x.quet, x.khep + s * x.quet + x.dong, e)) if e > s * x.chay else 0.0)
		var ng := Vector3(-x.h.z, 0, x.h.x)
		for i in range(1, n):      # lót đen chỗ nối hai đoạn cho khỏi hở vạch nền
			if w[i] > 0.05:
				var o: Vector3 = _san(x.ds[i])
				_o4(o, o + ng * w[i] * 0.66 - x.h * 0.12, o + ng * w[i] * 0.66 + x.h * 0.12, o - ng * w[i] * 0.66 + x.h * 0.12, o - ng * w[i] * 0.66 - x.h * 0.12, 8, 0.01, 0.0, 8, 0)
		_long(x.ds, w, Vector3(-x.h.z, 0, x.h.x), 0.0, x.rong > 0.3)
	vuc_ = vuc_.filter(func(x: Dictionary) -> bool: return t - x.luc < x.khep + x.quet + x.dong + 0.05)


## Đất toác một đường dài, hai mép bị bẩy nghiêng và xô dạt ra.
func toac(a: Vector3, h: Vector3, dai: float, rong: float, chay: float, giu: float, to := 1.0) -> void:
	var ng := Vector3(-h.z, 0, h.x)
	var n := maxi(int(dai * 1.5), 6)
	var ds := _tim(a, h, dai, n, randf() * 50.0, 0.7)
	vuc(ds, h, rong, chay, giu, 0.35)
	for i in range(1, n):
		var s := float(i) / n
		for b: float in [-1.0, 1.0]:
			var ra := (ng * b + h * randf_range(-0.35, 0.35)).normalized()
			var gan_ := lerpf(1.0, 0.62, smoothstep(0.2, 0.95, ra.z))
			var lon := (i + int(b > 0.0)) % 2 == 0
			moc(ds[i] + ng * b * (rong + (0.5 if lon else 0.25)), ra, randf_range(0.45, 0.75), randf_range(0.95, 1.4) * to * gan_ * (0.9 if lon else 0.85) * (0.6 + 0.4 * sin(PI * clampf(s + 0.1, 0.0, 1.0))), s * chay + 0.01, giu + randf() * 0.3, false, "goc" if lon else "canh", 0.09)
		khoi(ds[i] + Vector3(0, 0.2, 0), ng * randf_range(-1.6, 1.6) + Vector3(0, 1.2, 0), 0.34, 0.55)
		if i % 2 == 0:
			hon(ds[i] + Vector3(0, 0.3, 0), ng * randf_range(-3.0, 3.0) + Vector3(0, randf_range(3.5, 8.0), 0), randf_range(5.0, 11.0), randf_range(0.8, 1.2))


# ---------------------------------------------------------------- chiêu 5: cây rìu khổng lồ

## Trục x: dọc cán từ tay cầm ra; trục y: về phía lưỡi; trục z: bề dày. k: to gấp mấy lần cỡ gốc (cán 5 m).
static func _dung_riu(k: float) -> ArrayMesh:
	if hinh_riu.has(k):
		return hinh_riu[k]
	var g := RandomNumberGenerator.new()
	g.seed = 77
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	# cán tám cạnh, có đai đá
	var vong: Array = [[-0.75, 0.2], [-0.6, 0.36], [-0.3, 0.36], [-0.2, 0.24]]
	for i in 4:
		var x := 0.55 + i * 1.05
		vong.append_array([[x, 0.25], [x + 0.06, 0.34], [x + 0.3, 0.34], [x + 0.36, 0.25]])
	vong.append([4.75, 0.27])
	_ong(st, vong, 1.0, 1.0, 0.0, k, g, 0.62)
	# khối giữ lưỡi và mũi nhọn đầu cán
	_ong(st, [[4.5, 0.55], [4.68, 0.8], [6.0, 0.8], [6.18, 0.6], [6.24, 0.36], [6.95, 0.03]], 1.0, 0.72, PI / 8.0, k, g, 0.72)
	_ong(st, [[4.86, 0.86], [4.92, 0.94], [5.1, 0.94], [5.16, 0.86]], 1.0, 0.74, PI / 8.0, k, g, 0.95)
	_ong(st, [[5.56, 0.86], [5.62, 0.94], [5.8, 0.94], [5.86, 0.86]], 1.0, 0.74, PI / 8.0, k, g, 0.95)
	# hai bên lưỡi
	const N := 10
	for d: float in [-1.0, 1.0]:
		var p: Array = []
		for i in N + 1:
			var s := i / float(N) * 2.0 - 1.0
			var me := g.randf_range(0.0, 0.1) + (0.24 if g.randf() < 0.22 and absf(s) < 0.9 else 0.0)      # lưỡi mẻ vài chỗ
			var hang: Array = [[s * 0.66, 0.6, 0.44], [s * 0.86, 1.1, 0.4], [s * 1.32, 1.72 - 0.08 * s * s, 0.33], [s * 1.72, 2.12 - 0.2 * s * s, 0.29], [s * 1.82, 2.27 - 0.24 * s * s, 0.22], [s * 1.98, 2.45 - 0.31 * s * s, 0.26], [s * 2.38, 3.05 - 0.62 * s * s - me, 0.015]]
			for j in hang.size():
				var u: Array = hang[j]
				var r := 0.045 if j > 0 and j < 3 else 0.0
				hang[j] = [Vector2(5.36 + u[0] + g.randf_range(-r, r), d * (u[1] + g.randf_range(-r, r))), u[2] + g.randf_range(-r, r) * 0.9]
			p.append(hang)
		for i in N:
			for j in 6:
				for m: float in [-1.0, 1.0]:
					var o4: Array = [p[i][j], p[i + 1][j], p[i + 1][j + 1], p[i][j + 1]]
					var v: Array = o4.map(func(q: Array) -> Vector3: return Vector3(q[0].x, q[0].y, q[1] * m) * k)
					var uv: Array = o4.map(func(q: Array) -> Vector2: return _uv_riu(q[0] * k))
					var sg: float = [0.62, 0.74, 0.68, 0.2, 0.24, 1.9][j] * g.randf_range(0.93, 1.07)
					var tam := Vector3(v[0].x + v[2].x, v[0].y + v[2].y, 0) * 0.5
					_tam(st, [v[0], v[1], v[2]], [uv[0] * O_ANH, uv[1] * O_ANH, uv[2] * O_ANH], [sg, sg, sg], tam)
					_tam(st, [v[0], v[2], v[3]], [uv[0] * O_ANH, uv[2] * O_ANH, uv[3] * O_ANH], [sg, sg, sg], tam)
		for i: int in [0, N]:      # hông lưỡi
			for j in 6:
				var a: Array = p[i][j]
				var b: Array = p[i][j + 1]
				var v: Array = [Vector3(a[0].x, a[0].y, -a[1]) * k, Vector3(a[0].x, a[0].y, a[1]) * k, Vector3(b[0].x, b[0].y, b[1]) * k, Vector3(b[0].x, b[0].y, -b[1]) * k]
				var tam: Vector3 = Vector3(5.36, d * 1.5, 0) * k
				var uv := _uv_riu(a[0] * k) * O_ANH
				_tam(st, [v[0], v[1], v[2]], [uv, uv + Vector2(8, 0), uv + Vector2(8, 9)], [0.8, 0.8, 0.8], tam)
				_tam(st, [v[0], v[2], v[3]], [uv, uv + Vector2(8, 9), uv + Vector2(0, 9)], [0.8, 0.8, 0.8], tam)
	hinh_riu[k] = st.commit()
	return hinh_riu[k]


static func _uv_riu(p: Vector2) -> Vector2:
	return (Vector2(120, 120) + (p - Vector2(5.4, 0)) / O_VAN * 0.8) / 240.0


static func _ong(st: SurfaceTool, vong: Array, cy: float, cz: float, g0: float, k: float, g: RandomNumberGenerator, sg0: float) -> void:
	var p: Array = []
	for x: Array in vong:
		p.append(range(8).map(func(i: int) -> Vector3: return Vector3(x[0], cos(TAU * i / 8.0 + g0) * x[1] * cy * g.randf_range(0.95, 1.05), sin(TAU * i / 8.0 + g0) * x[1] * cz * g.randf_range(0.95, 1.05)) * k))
	for i in p.size() - 1:
		for j in 8:
			var j2 := (j + 1) % 8
			var v: Array = [p[i][j], p[i][j2], p[i + 1][j2], p[i + 1][j]]
			var uv: Array = []
			for q: int in 4:
				uv.append(Vector2(v[q].x / O_VAN * 0.8 / 240.0, (j + (1 if q in [1, 2] else 0)) * 0.05 * k) * O_ANH)
			var tam := Vector3((v[0].x + v[2].x) * 0.5, 0, 0)
			var sg := sg0 * g.randf_range(0.92, 1.08) * (1.0 if vong[i][1] < 0.33 or vong[i][1] > 0.5 else 1.3)
			_tam(st, [v[0], v[1], v[2]], [uv[0], uv[1], uv[2]], [sg, sg, sg], tam)
			_tam(st, [v[0], v[2], v[3]], [uv[0], uv[2], uv[3]], [sg, sg, sg], tam)


## Cây rìu cầm ở c, xoay trong mặt phẳng (a, b): góc 0 chĩa theo a, góc dương ngả về b. Tụ thành hình trong `tu` giây.
func riu_lon(c: Vector3, a: Vector3, b: Vector3, g: float, k: float, tu: float) -> Dictionary:
	var x := {"c": c, "a": a, "b": b, "g": g, "g0": g, "g1": g, "k": k, "luc": t, "tu": tu, "bo": INF, "giay": 0.15, "vo": INF, "m": _cay(k), "bong": [], "run": 0.0, "xo0": 0.0, "xo1": 0.0, "xo": 0.0}
	riu3.append(x)
	return x


func _cay(k: float) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = _dung_riu(k)
	m.material_override = chat_riu
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.top_level = true
	add_child(m)
	return m


## Bổ xuống tới góc g1 trong `giay` giây, kéo theo ba bóng mờ và gió xé.
func bo_cay(x: Dictionary, g1: float, giay: float) -> void:
	x.g0 = x.g
	x.g1 = g1
	x.bo = t
	x.giay = giay
	for i in 3:
		var m := _cay(x.k)
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.set_instance_shader_parameter("tan", 0.5 + 0.14 * i)
		x.bong.append(m)


func _truc(x: Dictionary, g: float) -> Vector3:
	return x.a * cos(g) + x.b * sin(g)


func _dat_cay(m: MeshInstance3D, x: Dictionary, g: float) -> void:
	var r := _truc(x, g)
	var y: Vector3 = (x.b * cos(g) - x.a * sin(g)).rotated(r.normalized(), x.xo)      # xo: xoay cán cho thấy mặt lưỡi
	m.global_transform = Transform3D(Basis(r, y, r.cross(y)), x.c)


func _ve_riu3() -> void:
	for x: Dictionary in riu3:
		var u := clampf((t - x.bo) / x.giay, 0.0, 1.0) if t >= x.bo else 0.0
		x.g = lerpf(x.g0, x.g1, u * u * (1.6 - 0.6 * u))
		x.xo = lerpf(x.xo0, x.xo1, u)
		_dat_cay(x.m, x, x.g + x.run * 0.012 * sin(t * 70.0))
		x.m.set_instance_shader_parameter("hien", lerpf(-1.0, 8.6 * x.k, clampf((t - x.luc) / maxf(x.tu, 0.01), 0.0, 1.0)))
		for i in x.bong.size():
			var gb: float = x.g + signf(x.g0 - x.g1) * 0.17 * (i + 1)
			x.bong[i].visible = u < 1.0 and u > 0.05 and absf(gb - x.g1) < absf(x.g0 - x.g1)
			_dat_cay(x.bong[i], x, gb)
		var kt := clampf((t - x.bo - x.giay) / 0.16, 0.0, 1.0) if t >= x.bo else 1.0
		if kt < 1.0:      # gió xé theo lưỡi
			for soi in 6:
				var r_: float = (7.1 - soi * 0.5) * x.k
				var duoi := lerpf(x.g + signf(x.g0 - x.g1) * minf(1.5 - 0.18 * soi, absf(x.g0 - x.g)), x.g, kt)
				var cu := Vector3.INF
				for i in 29:
					var s := i / 28.0
					var p: Vector3 = x.c + _truc(x, lerpf(duoi, x.g, s)) * r_
					var w: float = [9.0, 4.0, 6.0, 3.0, 4.0, 2.0][soi] * s * (1.0 - kt * 0.7)
					if cu != Vector3.INF and w > 0.5:
						_doan(cu, p, w, w, [0, 1, 1, 2, 2, 2][soi], [0, 1, 1, 2, 2, 2][soi], 0.5)
					cu = p
		if t >= x.vo:      # vỡ vụn từ đầu rìu về
			if not x.has("da_vo"):
				x["da_vo"] = true
				for i in 22:
					var s := randf()
					var p: Vector3 = x.c + _truc(x, x.g) * x.k * (lerpf(0.0, 5.0, s) if i < 7 else 5.4 + randf_range(-1.7, 1.7))
					if i >= 7:
						p += (x.b * cos(x.g) - x.a * sin(x.g)) * x.k * randf_range(-2.4, 2.4)
					if p.y > MatCao.cao_tai(p.x, p.z):
						hon(p, Vector3(randf_range(-1.6, 1.6), randf_range(0.0, 2.6), randf_range(-0.6, 1.0)), randf_range(6.0, 14.0), randf_range(0.6, 1.0))
						khoi(p, Vector3(randf_range(-0.6, 0.6), 0.4, 0), 0.4, 0.6)
			x.m.set_instance_shader_parameter("tan", clampf((t - x.vo) / 0.3, 0.0, 1.0) * 1.05)
			if t > x.vo + 0.3:
				x.m.queue_free()
				for m: MeshInstance3D in x.bong:
					m.queue_free()
	riu3 = riu3.filter(func(x: Dictionary) -> bool: return t <= x.vo + 0.3)


## Hòn đá từ đất ở p bay tới chỗ den (tính từ chân người) trong `giay` giây; khong có den thì bốc lên rồi rơi lại.
func boc(p: Vector3, giay: float, den := Vector3.INF, ti := 1.0) -> void:
	noi_da.append({"m": _them("hon"), "p": p, "luc": t, "giay": giay, "den": den, "ti": ti, "g": randf() * TAU, "cao": randf_range(0.35, 0.8)})


func _ve_noi() -> void:
	for x: Dictionary in noi_da:
		var u: float = clampf((t - x.luc) / x.giay, 0.0, 1.0)
		var p: Vector3 = x.p + Vector3(0, x.cao * sin(PI * u) - 0.12, 0)
		if x.den != Vector3.INF:
			p = x.p.lerp(_cho() + x.den, u * u) + Vector3(0, sin(PI * u) * 0.4, 0)
		x.m.global_transform = Transform3D(Basis.from_euler(Vector3(x.g + t * 3.0, x.g, 0)).scaled_local(Vector3.ONE * x.ti), p)
		if u >= 1.0:
			x.m.queue_free()
	noi_da = noi_da.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay)
