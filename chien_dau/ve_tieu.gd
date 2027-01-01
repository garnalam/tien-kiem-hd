extends Node3D
## Hiệu ứng phái Tiêu: mực đen viền cam và tia mài (người dùng duyệt 31/12/2026, phác thảo ở gen_ai/phac_thao_hieu_ung/tieu_1/phac_canh_6.gd.txt).
## Sống theo hoi_tieu.gd. Phi tiêu nào đang bay thì mỗi nhịp gọi theo() để có đuôi mực, bóng đen và tia rắc dọc đường; còn lại gọi một lần: trung(), xoay(), cam(), bat(), no(), cung(), toe(), tia().
## Tia bay và nét mực đều là MultiMesh do card đồ hoạ vẽ (tia_mai.gdshader, net_tieu.gdshader), mỗi khung máy chỉ ghi vài chục tới vài trăm đoạn.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const NM := preload("res://chien_dau/net_muc.gd")
const MAY := Vector3(0, 0.5456, 0.838)      # hướng về máy quay
const TOI_DA_TIA := 900
const TOI_DA_NET := 700
const MUC := 6.0
const CAM := 7.0
const NAU := 8.0

var nguoi: CharacterBody3D
var bo := "tieu4"
var t := 0.0
var duong := {}               # phi tiêu đang bay: số -> {ds: [[lúc, chỗ]], day, dai, co, bong: [Sprite3D], luc}
var nhat_cua: Array = []      # [lúc, chỗ, hướng]
var chop: Array = []          # chớp sao: [lúc, chỗ, bán kính, số cánh, giây, góc]
var song: Array = []          # hình tự chạy: {m, vl, luc, giay, ham}
var tia_: MultiMeshInstance3D
var net_: MultiMeshInstance3D
var tro := 0
var so_net := 0
var toi_da_net := TOI_DA_NET      # ve_gay.gd (dùng lại bút này) cần nhiều hơn
var luon: Array[Sprite3D] = []      # đang bật chiêu 3: hai bóng tiêu lượn quanh người
var luon_tu := -1.0
var luon_nhip := 0.0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tia_ = _dam(TOI_DA_TIA, preload("res://chien_dau/tia_mai.gdshader"))
	net_ = _dam(toi_da_net, preload("res://chien_dau/net_tieu.gdshader"))
	net_.multimesh.visible_instance_count = 0
	for i in TOI_DA_TIA:
		tia_.multimesh.set_instance_transform(i, Transform3D(Basis(Vector3.ZERO, Vector3.ZERO, Vector3.ZERO), Vector3.ZERO))


func _dam(so: int, sh: Shader) -> MultiMeshInstance3D:
	var m := MultiMeshInstance3D.new()
	m.multimesh = MultiMesh.new()
	m.multimesh.transform_format = MultiMesh.TRANSFORM_3D
	m.multimesh.mesh = QuadMesh.new()
	m.multimesh.instance_count = so
	var vl := ShaderMaterial.new()
	vl.shader = sh
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.custom_aabb = AABB(Vector3(-2000, -100, -2000), Vector3(4000, 300, 4000))
	add_child(m)
	return m


# ---------------------------------------------------------------- bắn tia

## Một tia lửa (muc: giọt mực, co là số điểm ảnh) bắn từ p với vận tốc v, tắt sau `doi` giây. tre: bấy lâu nữa mới bắn.
func tia(p: Vector3, v: Vector3, doi: float, co := 0.5, muc := false, tre := 0.0) -> void:
	tia_.multimesh.set_instance_transform(tro, Transform3D(Basis(v, Vector3(t + tre, doi, MatCao.cao_tai(p.x, p.z)), Vector3(co, 1.0 if muc else 0.0, 14.0 if muc else 15.0)), p))
	tro = (tro + 1) % TOI_DA_TIA


## Chùm tia toé ra mọi phía quanh p.
func toe(p: Vector3, so: int, cham: float, nhanh: float, tre := 0.0, xa := 0.6) -> void:
	for i in so:
		var h := randf() * TAU
		var c := randf_range(-0.1, 1.0)
		var b := sqrt(1.0 - minf(c * c, 1.0))
		var v := Vector3(cos(h) * b, c * 0.95, sin(h) * b * 0.8)
		tia(p + v * xa + MAY * 0.2, v * lerpf(cham, nhanh, pow(randf(), 0.7)), randf_range(0.4, 0.95), randf(), false, tre)


## Giọt mực văng quanh p.
func van_muc(p: Vector3, so: int, cham: float, nhanh: float, nho: float, to: float) -> void:
	for i in so:
		var h := randf() * TAU
		tia(p + MAY * 0.3, Vector3(cos(h), absf(sin(h)) + 0.18, 0.55 * sin(h * 5.0)) * randf_range(cham, nhanh), randf_range(0.45, 0.9), randf_range(nho, to), true)


# ---------------------------------------------------------------- nét mực

func _doan(a: Vector3, b: Vector3, r0: float, r1: float, m0: float, m1: float, gan: float, phinh := 0.0) -> void:
	if so_net >= toi_da_net:
		return
	net_.multimesh.set_instance_transform(so_net, Transform3D(Basis(b - a, Vector3(r0, r1, phinh), Vector3(m0, m1, gan)), a))
	so_net += 1


## Nét mực có viền cam.
func _net_muc(a: Vector3, b: Vector3, r0: float, r1: float, phinh := 0.0, lui := 0.0) -> void:
	_doan(a, b, r0 + 2.0, r1 + 2.0, CAM, CAM, -lui, phinh)
	_doan(a, b, r0, r1, MUC, MUC, 0.16 - lui, phinh)


## Phi tiêu `so` đang ở p. day: đuôi dày mấy điểm ảnh, dai: đuôi dài bấy nhiêu giây, co: cỡ bóng đen, may_tia: mỗi nhịp mấy tia.
func theo(so: int, p: Vector3, day := 5.0, dai := 0.14, co := 0.62, may_tia := 0.5, may_bong := 3) -> void:
	if not duong.has(so):
		duong[so] = {"ds": [], "day": day, "dai": dai, "co": co, "bong": [], "luc": t, "nhip": 0.0}
		for i in may_bong:
			duong[so].bong.append(_bong_tieu(co))
	var d: Dictionary = duong[so]
	d.luc = t
	if not d.ds.is_empty():
		var v: Vector3 = p - d.ds[-1][1]
		if v.length() > 3.0:      # nhảy chỗ, không nối đuôi
			d.ds.clear()
		elif v.length() > 0.05:
			d.nhip += may_tia
			while d.nhip >= 1.0:
				d.nhip -= 1.0
				tia(p, -v.normalized() * randf_range(0.5, 3.0) + Vector3(randf_range(-1.0, 1.0), randf_range(0.4, 3.0), randf_range(-1.0, 1.0)), randf_range(0.22, 0.48))
	d.ds.append([t, p])
	while d.ds.size() > 2 and t - d.ds[0][0] > maxf(dai, 0.16) + 0.05:
		d.ds.pop_front()


func _bong_tieu(co: float) -> Sprite3D:
	var s := DUNG_HINH.tao(bo + "_tran", 16, 1, false)
	s.material_override.set_shader_parameter("phat", 1.0)
	s.material_override.set_shader_parameter("nguoc", 2.0)
	s.scale *= co
	s.visible = false
	add_child(s)
	return s


func _cho_luc(ds: Array, luc: float) -> Vector3:
	for i in range(ds.size() - 1, -1, -1):
		if ds[i][0] <= luc:
			if i == ds.size() - 1:
				return ds[i][1]
			var u: float = (luc - ds[i][0]) / maxf(ds[i + 1][0] - ds[i][0], 0.001)
			return (ds[i][1] as Vector3).lerp(ds[i + 1][1], clampf(u, 0.0, 1.0))
	return ds[0][1]


func _ve_duong() -> void:
	for so: int in duong.keys():
		var d: Dictionary = duong[so]
		var ds: Array = d.ds
		var con: bool = t - d.luc < 0.05
		if not con and t - d.luc > d.dai:
			for s: Sprite3D in d.bong:
				s.queue_free()
			duong.erase(so)
			continue
		var dau: Vector3 = ds[-1][1]
		var lui: float = 0.3 + 0.45 * d.co      # đuôi nằm sau phi tiêu, không đè lên mặt nó
		for i in range(ds.size() - 1, 0, -1):
			var k0: float = clampf((t - ds[i][0]) / d.dai, 0.0, 1.0)
			if k0 >= 1.0:
				break
			var a: Vector3 = ds[i][1]
			var b: Vector3 = ds[i - 1][1]
			if a.distance_to(b) < 0.02:
				continue
			var k1: float = clampf((t - ds[i - 1][0]) / d.dai, 0.0, 1.0)
			_net_muc(a, b, maxf(d.day * (1.0 - k0), 1.0), maxf(d.day * (1.0 - k1), 1.0), 0.0, lui)
			if k1 < 0.6 and b.distance_to(dau) > 0.4:
				var r := 2.0 if d.day > 6.0 and k1 < 0.3 else 1.0
				_doan(a, b, r, r, k0 * 5.5, k1 * 5.5, 0.19 - lui)
		for j in d.bong.size():
			var s: Sprite3D = d.bong[j]
			var p := _cho_luc(ds, t - 0.045 * (j + 1))
			s.visible = con and p.distance_to(dau) > 0.35
			if s.visible:
				s.frame = posmod(int(t * 34.0) - 3 * j, 16)
				s.position = p - MAY * (lui + 0.05)
				s.material_override.set_shader_parameter("tan", 0.10 + 0.24 * j)
				DUNG_HINH.nen(s, MatCao.san(p).y)


# ---------------------------------------------------------------- hiệu ứng gọi một lần

## Nhát cứa trên người quái.
func trung(p: Vector3) -> void:
	var g := randf_range(-0.9, 0.9)
	nhat_cua.append([t, p, Vector3(cos(g), sin(g), 0)])
	for i in 7:
		var h := g + randf_range(-0.5, 0.5)
		tia(p + MAY * 0.2, Vector3(cos(h), sin(h) + 0.3, randf_range(-0.4, 0.4)) * randf_range(3.0, 7.5), randf_range(0.25, 0.5), randf(), false, 0.02)


## Chớp sao nhỏ.
func sao(p: Vector3, r: float, canh := 4, giay := 0.08) -> void:
	chop.append([t, p, r, canh, giay, randf() * TAU])


## Phi tiêu xoáy tại chỗ như đá mài.
func xoay(p: Vector3, giay := 0.2, r := 0.46) -> void:
	var g := randf() * TAU
	cung(p + MAY * 0.1, 2, false, giay, r, func(k: float) -> Array: return [r, g - k * giay * 30.0, 1.7, 5.0])
	for i in int(giay * 60.0):
		var a := g - 0.32 * i
		var h := Vector3(cos(a), sin(a), 0)
		tia(p + h * r * 0.65, Vector3(h.y, -h.x, 0) * randf_range(3.0, 6.0), randf_range(0.2, 0.4), 0.5, false, i / 60.0)


func cam(p: Vector3) -> void:
	for i in 7:
		tia(p, Vector3(randf_range(-2.0, 2.0), randf_range(1.5, 4.0), randf_range(-1.0, 1.0)), randf_range(0.25, 0.45))


func bat(p: Vector3) -> void:
	sao(p + MAY * 0.3, 0.32, 4, 0.07)
	for i in 3:
		tia(p, Vector3(randf_range(-2.0, 2.0), randf_range(1.0, 3.0), 0.3), 0.3, 0.4)


## `so` lưỡi mực cong quanh p. nam: nằm ngang, không thì dựng đứng. ham(k: 0..1) trả về [bán kính, góc đầu, dài mấy radian, dày].
func cung(p: Vector3, so: int, nam: bool, giay: float, r_to: float, ham: Callable, gan := 0.0) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	if nam:
		var l := PlaneMesh.new()
		l.size = Vector2.ONE * (r_to * 2.0 + 0.4)
		l.subdivide_width = 16
		l.subdivide_depth = 16
		m.mesh = l
	else:
		var l := QuadMesh.new()
		l.size = Vector2.ONE * (r_to * 2.0 + 0.4)
		m.mesh = l
	var vl := _chay_hinh(m, preload("res://chien_dau/cung_muc.gdshader"), p, giay, func(k: float, v: ShaderMaterial) -> void:
		var x: Array = ham.call(k)
		v.set_shader_parameter("r", x[0])
		v.set_shader_parameter("g0", x[1])
		v.set_shader_parameter("quet", x[2])
		v.set_shader_parameter("day", x[3]))
	vl.set_shader_parameter("so", so)
	vl.set_shader_parameter("nam", 1.0 if nam else 0.0)
	vl.set_shader_parameter("gan", gan)
	return m


## Nổ thành một phi tiêu mực lớn rồi tan từng cánh. cham: chạy chậm mấy lần.
func no(p: Vector3, co := 1.0, cham := 1.0) -> void:
	var m := MeshInstance3D.new()
	var l := QuadMesh.new()
	l.size = Vector2.ONE * 5.1 * co
	m.mesh = l
	var vl := _chay_hinh(m, preload("res://chien_dau/no_tieu.gdshader"), p, 0.34 * cham, func(k: float, v: ShaderMaterial) -> void: v.set_shader_parameter("e", k * 0.34))
	vl.set_shader_parameter("co", co)
	vl.set_shader_parameter("nu", bo == "tieu4")


func _chay_hinh(m: MeshInstance3D, sh: Shader, p: Vector3, giay: float, ham: Callable) -> ShaderMaterial:
	var vl := ShaderMaterial.new()
	vl.shader = sh
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.position = p
	add_child(m)
	DUNG_HINH.nen(m, MatCao.san(p).y)
	ham.call(0.0, vl)
	song.append({"m": m, "vl": vl, "luc": t, "giay": giay, "ham": ham})
	return vl


## Vòng sóng loang trên đất.
func vong(p: Vector3, r: float, giay := 0.38) -> void:
	if is_instance_valid(nguoi) and is_instance_valid(nguoi.tran):
		NM.song_dat(nguoi.tran, p, r, giay)


# ---------------------------------------------------------------- mỗi khung

## Không còn gì đang vẽ.
func _ranh() -> bool:
	return duong.is_empty() and song.is_empty() and nhat_cua.is_empty() and chop.is_empty() and luon_tu < 0.0


func _process(delta: float) -> void:
	t += delta
	if t > 3600.0 and _ranh():      # số giờ nhỏ thì card tính mới chính xác
		t = 0.0
		for i in TOI_DA_TIA:
			tia_.multimesh.set_instance_transform(i, Transform3D(Basis(Vector3.ZERO, Vector3.ZERO, Vector3.ZERO), Vector3.ZERO))
	tia_.material_override.set_shader_parameter("gio", t)
	if is_instance_valid(nguoi):
		var y: float = MatCao.san(nguoi.position).y
		DUNG_HINH.nen(tia_, y)
		DUNG_HINH.nen(net_, y)
	so_net = 0
	_ve_duong()
	for x: Array in nhat_cua:
		var e: float = t - x[0]
		var mo := clampf(e / 0.045, 0.0, 1.0)
		var tt := clampf((e - 0.06) / 0.11, 0.0, 1.0)
		var c: Vector3 = x[1] + MAY * 0.3
		var v: Vector3 = x[2]
		var day := 6.0 * (1.0 - tt * 0.8)
		_net_muc(c + v * (1.35 * tt - 0.75), c + v * (1.5 * mo - 0.75), day, day, 1.0)
		_doan(c + v * (0.9 * tt - 0.5), c + v * (mo - 0.5), 1.0, 1.0, 1.0 + tt * 2.0, tt * 2.0, 0.19)
	nhat_cua = nhat_cua.filter(func(x: Array) -> bool: return t - x[0] < 0.17)
	for x: Array in chop:
		var e: float = (t - x[0]) / x[4]
		var r: float = x[2] * (1.0 - e * 0.65)
		for i in x[3]:
			var g: float = x[5] + TAU * i / x[3]
			var q: Vector3 = x[1] + Vector3(cos(g), sin(g), 0) * r * (1.0 if i % 2 == 0 else 0.62)
			var w := 5.0 if r > 0.5 else 3.0
			_doan(x[1], q, w + 2.0, 2.0, NAU, NAU, 0.0)
			_doan(x[1], q, w, 1.0, 0.0, 2.6, 0.1)
	chop = chop.filter(func(x: Array) -> bool: return t - x[0] < x[4])
	for x: Dictionary in song:
		var k: float = (t - x.luc) / x.giay
		if k >= 1.0 or not is_instance_valid(x.m):
			if is_instance_valid(x.m):
				x.m.queue_free()
			x.m = null
		else:
			x.ham.call(k, x.vl)
	song = song.filter(func(x: Dictionary) -> bool: return x.m != null)
	_ve_luon(delta)
	net_.multimesh.visible_instance_count = so_net


## Đang bật Tay Không Bắt Tiêu: hai bóng tiêu đen lượn quanh thắt lưng, thỉnh thoảng nhả tia.
func bat_luon(co: bool) -> void:
	if co and luon.is_empty():
		luon = [_bong_tieu(0.56), _bong_tieu(0.56)]
		luon_tu = t + 0.3
	elif not co and not luon.is_empty():
		for s in luon:
			s.queue_free()
		luon.clear()
		luon_tu = -1.0


func _ve_luon(delta: float) -> void:
	if luon.is_empty() or t < luon_tu or not is_instance_valid(nguoi):
		return
	var g0 := nguoi.get_global_transform_interpolated().origin
	luon_nhip += delta / 0.05
	for i in 2:
		var g := t * 4.2 + PI * i
		var s := luon[i]
		s.visible = true
		s.frame = posmod(int(t * 24.0) + i * 5, 16)
		s.position = g0 + Vector3(cos(g) * 1.15, 0.9 + 0.06 * sin(t * 5.0 + i), sin(g) * 0.8)
		s.material_override.set_shader_parameter("tan", clampf(1.0 - (t - luon_tu) * 4.0, 0.0, 1.0))
		DUNG_HINH.nen(s, g0.y)
		for j in 6:
			var a := g - 0.18 - 0.17 * j
			var b := a - 0.17
			_net_muc(g0 + Vector3(cos(a) * 1.15, 0.9, sin(a) * 0.8), g0 + Vector3(cos(b) * 1.15, 0.9, sin(b) * 0.8), 4.0 - j * 0.55, 3.45 - j * 0.55)
		if luon_nhip >= 2.0 or (i == 1 and luon_nhip >= 1.0):
			luon_nhip = 1.0 if i == 0 else 0.0
			tia(g0 + Vector3(cos(g) * 1.15, 0.9, sin(g) * 0.8), Vector3(sin(g) * 1.6, randf_range(0.5, 2.0), -cos(g)), 0.42, 0.4)
