extends "res://chien_dau/ve_tieu.gd"
## Hiệu ứng phái Gậy: cành sống quét, bổ, vươn; bóng gậy đổ mực; dây leo, lá và cánh hoa (người dùng duyệt 31/12/2026, phác thảo ở gen_ai/phac_thao_hieu_ung/gay_4/).
## Con của gay_song.gd (gay.ve). Bút nét mực, tia, cung, vòng sóng dùng lại của phái Tiêu (ve_tieu.gd) với bảng màu riêng.
## Hiệu ứng phải đi ra từ cây vũ khí đang cầm: mọi hình gậy và màu mực khai ở MỘT chỗ là bảng VU_KHI, sau này đổi vũ khí thì chỉ thêm dòng ở đó.

const GS := preload("res://chien_dau/gay_song.gd")
## tron: gậy trơn để đổ bóng (goc = điểm ảnh đuôi gậy, dai = tới đầu gậy, than = khúc thân nối được); canh: cành sống, dài hết cỡ của Vươn Cành.
## mau: 0..3 sáng tới màu gỗ (tia, đầu nét), 4 5 sẫm, 6 mực, 7 viền, 8 viền lá, 9 10 11 dây leo, 12 13 cánh hoa, 14 15 lá.
const VU_KHI := {
	"moc_gay_nam": {      # gậy gỗ từ cành Mộc Thụ
		"tron": preload("res://chien_dau/gs_nam_tron.png"), "goc": Vector2(3, 24), "dai": 81.0, "than": Vector2(2, 40),
		"canh": preload("res://chien_dau/gs_nam_canh.png"), "goc_canh": Vector2(3, 36), "dai_canh": 233.0,
		"mau": ["fff6e0", "f2d488", "dba85e", "a8744a", "6a4a36", "3e2b20", "1e1511", "9cc45a", "26402a", "1f3a22", "3f7434", "86b454", "e79aa8", "fbd3d3", "5b9a4c", "b2d878"],
		"bong": Color(0.2, 0.15, 0.1)},
	"moc_gay": {          # gậy trúc đốt ngọc, hoa trắng cài tóc
		"tron": preload("res://chien_dau/gs_nu_tron.png"), "goc": Vector2(3, 14), "dai": 83.0, "than": Vector2(4, 40),
		"canh": preload("res://chien_dau/gs_nu_canh.png"), "goc_canh": Vector2(3, 32), "dai_canh": 234.0,
		"mau": ["fffbe8", "f2e6a0", "e2c878", "c9b45c", "3f6650", "234238", "101f1c", "9fdcb4", "26402a", "1f3a22", "3f7434", "86b454", "e6dce6", "fffdf4", "5b9a4c", "b2d878"],
		"bong": Color(0.1, 0.22, 0.18)},
}
const TOI_DA_GAY := 96
const BUT := preload("res://chien_dau/but_gay.gdshader")

var vk: Dictionary
var mau_: PackedVector3Array
var gay_: MultiMeshInstance3D      # cành sống và bóng gậy (gay_net.gdshader)
var so_gay := 0
var quet_: Array = []              # đường gậy đang quét
var vet_van: Array = []            # tia mực văng: [lúc, chỗ, mấy tia, bán kính, góc giữa, giây, xoè, hạt giống]
var la_: Array = []                # lá, cánh hoa đang bay: [lúc, chỗ, vận tốc, hạt giống]
var day_ := {}                     # quái đang bị dây leo quấn: mã số -> {q, luc, het}
var mang_: Array = []              # chồi mực: [lúc, chỗ, nghiêng, cao]
var bo_: Dictionary = {}           # Bổ Thân Cây đang giáng
var vuon_: Node3D                  # chiêu Vươn Cành đang vươn
var luon_luc := -1.0               # Ra Lá bật lúc nào


func _ready() -> void:
	vk = VU_KHI[bo]
	for h: String in vk.mau:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	toi_da_net = 2200
	super()
	gay_ = _dam(TOI_DA_GAY, preload("res://chien_dau/gay_net.gdshader"))
	gay_.multimesh.visible_instance_count = 0
	for m: MultiMeshInstance3D in [tia_, net_, gay_]:
		_to_mau(m.material_override)
	for k: String in ["tron", "goc", "dai", "than", "canh", "goc_canh", "dai_canh"]:
		gay_.material_override.set_shader_parameter(k, vk[k])


func _to_mau(vl: ShaderMaterial) -> void:
	vl.set_shader_parameter("dung_rieng", true)
	vl.set_shader_parameter("mau_rieng", mau_)


func _chay_hinh(m: MeshInstance3D, sh: Shader, cho: Vector3, giay: float, ham: Callable) -> ShaderMaterial:
	var vl := super(m, sh, cho, giay, ham)
	_to_mau(vl)
	return vl


## Vòng sóng loang trên đất, màu theo vũ khí.
func vong(cho: Vector3, r: float, giay := 0.38) -> void:
	var m := MeshInstance3D.new()
	var l := PlaneMesh.new()
	l.size = Vector2.ONE * r * 2.15
	m.mesh = l
	var vl := _chay_hinh(m, preload("res://chien_dau/vong_lan.gdshader"), cho + Vector3(0, 0.05, 0), giay, func(k: float, v: ShaderMaterial) -> void: v.set_shader_parameter("k", k))
	vl.set_shader_parameter("r", r)
	for i in 4:
		vl.set_shader_parameter("c%d" % i, Color(vk.mau[[5, 3, 2, 0][i]]))


# ---------------------------------------------------------------- đồ nghề

static func _huong(g: float) -> Vector3:
	return Vector3(cos(g), 0, sin(g))


## Một lá (đôi khi là cánh hoa) bay từ p.
func la(p: Vector3, v: Vector3) -> void:
	if la_.size() < 70:
		la_.append([t, p, v, randf()])


## Tia mực mảnh văng quanh góc `giua`, rời khỏi tâm và so le: đừng để chụm gốc, nhìn ra hình chiếc lá xoè.
func van(p: Vector3, so: int, r: float, giay := 0.3, giua := PI * 0.5, xoe := 1.35) -> void:
	vet_van.append([t, p, so, r, giua, giay, xoe, randf() * 9.0])


## Dây leo quấn con quái từ chân lên trong `giay` giây.
func troi(q: Node3D, giay: float) -> void:
	if not is_instance_valid(q):
		return
	var id := q.get_instance_id()
	if day_.has(id) and t < day_[id].het:
		day_[id].het = maxf(day_[id].het, t + giay)
	else:
		day_[id] = {"q": q, "luc": t, "het": t + giay}


## Cú đập trúng con quái: chớp cứa, mực văng, lá rụng. tu: đòn từ đâu tới; may: mấy tia mực (0: thôi), r: tia văng xa mấy mét.
func trung_gay(q: Node3D, tu: Vector3, may := 0, r := 1.0, giay := 0.28, xoe := 0.9) -> void:
	if not is_instance_valid(q):
		return
	var g: Vector3 = q.position + Vector3(0, 0.75 + q.cao, 0)
	var ra := Vector3(q.position.x - tu.x, 0, q.position.z - tu.z)
	ra = ra.normalized() if ra.length() > 0.1 else Vector3.RIGHT
	trung(g)
	if may > 0:
		van(g + MAY * 0.7, may, r, giay, atan2(-ra.z * 0.6 + 0.4, ra.x), xoe)
	van_muc(g, 7, 3.0, 7.0, 2.0, 4.2)
	for i in 3:
		la(g, ra * randf_range(1.0, 2.6) + Vector3(-ra.z, 0, ra.x) * 1.5 + Vector3(0, randf_range(1.5, 3.0), 0))


# ---------------------------------------------------------------- từng chiêu

## Gậy quét quanh `tam` bán kính r: đầu gậy kéo nét mực, bóng gậy theo sau.
## h: hướng người nhìn, goc: bắt đầu lệch bao nhiêu, chieu: 1 / -1 (đúng như h.rotated(UP, goc + chieu * ...)), tong: quét mấy radian.
## day: bụng nét, dai: đuôi nét dài mấy radian, bong: mấy bóng gậy, cao: gậy cách đất; kieu: 0 chỉ bóng, 1 cành sống, 2 cả cây lớn.
func quet(tam: Vector3, h: Vector3, goc: float, chieu: float, tong: float, r: float, giay: float, day: float, dai: float, bong: int, cao: float, kieu: int, la_bay := 14.0) -> void:
	var d0 := atan2(h.z, h.x) - goc
	var ch := -chieu
	var x := {"p": tam, "d0": d0, "ch": ch, "tong": tong, "r": r, "giay": giay, "bong": bong, "cao": cao, "kieu": kieu, "luc": t, "la": la_bay}
	if kieu == 2:
		x["cay"] = GS.hinh_cay(GS.HINH[bo][3])
		add_child(x.cay)
	quet_.append(x)
	if kieu > 0:
		van_muc(tam + Vector3(0, 0.3, 0), 8, 3.0, 6.0, 2.0, 4.0)
	var m := MeshInstance3D.new()
	var l := PlaneMesh.new()
	l.size = Vector2.ONE * (r * 2.0 + 1.0)
	l.subdivide_width = 16
	l.subdivide_depth = 16
	m.mesh = l
	var ca := giay + 0.33
	var vl := _chay_hinh(m, BUT, tam + Vector3(0, cao - 0.14, 0), ca, func(k: float, v: ShaderMaterial) -> void:
		var u := minf(k * ca / giay, 1.0)
		v.set_shader_parameter("u", u)
		v.set_shader_parameter("dau", d0 + ch * tong * u)
		v.set_shader_parameter("k", clampf((k * ca - giay) / 0.33, 0.0, 1.0)))
	for e: Array in [["r", r], ["chieu", ch], ["day", day], ["dai", dai], ["tong", tong]]:
		vl.set_shader_parameter(e[0], e[1])


func _ve_quet(x: Dictionary, delta: float) -> void:
	var e: float = t - x.luc
	if e < x.giay:
		var h := _huong(x.d0 + x.ch * x.tong * e / x.giay)
		var tt: Vector3 = Vector3(-h.z, 0, h.x) * x.ch
		if randf() < 36.0 * delta:
			tia(x.p + h * x.r + Vector3(0, x.cao - 0.15, 0), tt * randf_range(2.0, 6.0) + Vector3(0, randf_range(0.5, 2.5), 0), randf_range(0.25, 0.5), randf())
		if randf() < x.la * delta:
			la(x.p + h * x.r * randf_range(0.7, 0.97) + Vector3(0, x.cao, 0), tt * randf_range(2.0, 4.0) + h * 0.8 + Vector3(0, randf_range(1.2, 2.6), 0))
	if x.has("cay"):
		var hc := _huong(x.d0 + x.ch * x.tong * minf(e / x.giay, 1.0))
		x.cay.global_transform = GS.khong_gian(hc, x.p + Vector3(0, x.cao + 0.1, 0.05), x.r / (GS.DAI[bo][3] * GS.PX * 0.95))
		x.cay.material_override.set_shader_parameter("tan", clampf((e - x.giay) / 0.2, 0.0, 1.0))
		x.cay.visible = e < x.giay + 0.2
		DUNG_HINH.nen(x.cay, x.p.y)
	var buoc: float = 0.036 if x.kieu == 1 else 0.032
	for i in range(x.bong, -1, -1):
		var ei: float = e - i * buoc
		if ei < 0.0 or i == 0 and (ei > x.giay or x.kieu != 1):
			continue
		var h := _huong(x.d0 + x.ch * x.tong * minf(ei / x.giay, 1.0))
		var a: Vector3 = x.p + Vector3(0, x.cao, 0) + h * 0.35
		var b: Vector3 = x.p + Vector3(0, x.cao - 0.12, 0) + h * (x.r - 0.12)
		if i == 0:
			_canh(a, b)
		else:
			_bong_gay(a, b, clampf(0.05 * i + maxf(ei - x.giay, 0.0) * 5.0, 0.0, 0.98))


## Bổ Thân Cây: `con` giây nữa thì đầu gậy chạm chỗ `dich` (Callable trả về vị trí trên đất). c: nút chiêu, để biết người đang bay cao bao nhiêu.
func bo_xuong(c: Node3D, con: float, dich: Callable) -> void:
	bo_ = {"c": c, "luc": t + con, "dich": dich, "cao": 0.0}


func _ve_bo() -> void:
	if bo_.is_empty():
		return
	var e: float = t - bo_.luc
	if e > 0.24:
		bo_ = {}
		return
	if e < -0.12:
		return
	if not is_instance_valid(bo_.c):
		if e < 0.0:      # chiêu bị ngắt trước khi chạm
			bo_ = {}
			return
	elif e < 0.02 or not bo_.has("toi"):
		bo_.cao = maxf(bo_.c.cao, 0.0)
		bo_["toi"] = bo_.dich.call()
	if not bo_.has("toi"):
		return
	var tay: Vector3 = nguoi.get_global_transform_interpolated().origin + Vector3(0, 0.9 + bo_.cao, 0)
	var d: Vector3 = bo_.toi + Vector3(0, 0.25, 0) - tay
	var h := Vector3(d.x, 0, d.z)
	h = h.normalized() if h.length() > 0.05 else Vector3.RIGHT
	var dai := maxf(d.length(), 2.2)
	var cuoi := asin(clampf(d.y / dai, -1.0, 1.0))
	var ngon := func(x: float) -> Vector3:      # đầu gậy ở giây x (0 = chạm)
		var g := lerpf(2.25, cuoi, pow(clampf((x + 0.12) / 0.12, 0.0, 1.0), 1.6))
		return tay + (h * cos(g) + Vector3.UP * sin(g)) * dai
	var tan := clampf(e / 0.2, 0.0, 1.0)
	for i in 14:      # nét mực theo đầu gậy
		var x0 := minf(e, 0.0) - 0.009 * i if e > 0.009 * i else e - 0.009 * i
		if x0 < -0.115:
			break
		var w := (15.0 - i * 0.9) * (1.0 - tan * 0.9)
		if w < 1.0:
			continue
		var a: Vector3 = ngon.call(x0)
		var b: Vector3 = ngon.call(x0 - 0.009)
		_doan(a, b, w + 2.0, w + 1.0, 7, 7, -0.2)
		_doan(a, b, w, w - 0.9, 6, 6, -0.04)
		if i < 8:
			_doan(a.lerp(tay, 0.05), b.lerp(tay, 0.05), 3.0, 2.0, 3, 3, 0.0, minf(tan, 0.98))
	for i in range(5, -1, -1):
		var x0 := minf(e, 0.0) - 0.02 * i
		if x0 < -0.12:
			continue
		var b: Vector3 = ngon.call(x0)
		var a := tay.lerp(b, 0.12)
		if i > 0:
			_bong_gay(a, b, clampf(0.08 * i + tan, 0.0, 0.98))
		elif e < 0.16:
			_canh(a, b)


## Gậy vừa nện xuống p.
func nen(p: Vector3, r: float) -> void:
	van(p + Vector3(0, 0.35, 0) + MAY * 0.8, 7, 1.9, 0.36)
	sao(p + Vector3(0, 0.6, 0) + MAY * 1.1, 1.0, 8, 0.15)
	var g0 := randf() * TAU
	cung(p + Vector3(0, 0.07, 0), 5, true, 0.36, r, func(k: float) -> Array: return [lerpf(0.8, r, sqrt(k)), g0 - k * 1.4, 0.95, 9.0 * (1.0 - k * 0.85)])
	vong(p, r, 0.42)
	toe(p + Vector3(0, 0.4, 0.1), 34, 3.5, 9.0, 0.02, 0.5)
	van_muc(p + Vector3(0, 0.5, 0), 16, 4.0, 8.5, 2.5, 4.8)
	for i in 6:
		la(p + Vector3(0, 0.6, 0), Vector3(randf_range(-3, 3), randf_range(2, 4), randf_range(-1, 1.5)))


## Ra Lá: dây leo cuộn quanh người lúc bật, rồi ba chiếc lá kéo đuôi mực lượn quanh tới khi tat_la().
func ra_la(p: Vector3) -> void:
	luon_luc = t
	cung(p + Vector3(0, 0.75, 0), 3, true, 0.42, 2.5, func(k: float) -> Array: return [lerpf(0.8, 2.5, sqrt(k)), k * 5.0, 1.6, 9.0 * (1.0 - k * 0.85)])
	vong(p, 3.4, 0.45)
	for i in 9:
		var g := TAU * i / 9.0
		la(p + Vector3(cos(g) * 0.5, 0.5, sin(g) * 0.4), Vector3(cos(g) * 3.0, randf_range(2.0, 4.0), sin(g) * 2.0))
	toe(p + Vector3(0, 0.7, 0), 26, 2.0, 5.5, 0.05, 0.5)


func tat_la() -> void:
	luon_luc = -1.0


func _ve_ra_la() -> void:
	if luon_luc < 0.0:
		return
	var e := t - luon_luc
	var g0 := nguoi.get_global_transform_interpolated().origin
	if e < 0.95:
		for i in 2:
			_day(g0, 1.05, 0.62, 1.9, 1.25, clampf(e / 0.4, 0.0, 1.0), clampf((e - 0.55) / 0.4, 0.0, 0.97), e, PI * i)
	if e < 0.35:
		return
	var m := clampf((e - 0.35) / 0.3, 0.0, 1.0)
	for i in 3:
		var a := t * 3.4 + TAU * i / 3.0
		var c := func(x: float) -> Vector3: return g0 + Vector3(cos(x) * 1.15, 0.85 + 0.16 * sin(x * 2.0 + i), sin(x) * 0.85)
		for j in 7:
			_net_muc(c.call(a - 0.12 - 0.15 * j), c.call(a - 0.27 - 0.15 * j), (4.0 - j * 0.5) * m, (3.5 - j * 0.5) * m)
		_ve_la(c.call(a), PI * 0.5 - cos(a) * 0.9 + (PI if sin(a) > 0.0 else 0.0), 0.25 * m)


## Vươn Cành: vẽ cành theo moc_ của nút chiêu tới khi moc_.xong.
func vuon(c: Node3D) -> void:
	vuon_ = c
	sao(c.moc_.tay + MAY * 0.4, 0.5)


## Cành đã lôi con quái về tới p.
func vuon_ve(p: Vector3) -> void:
	vong(p, 1.7, 0.34)
	van(p + Vector3(0, 0.25, 0) + MAY * 0.7, 6, 1.35, 0.3)
	toe(p + Vector3(0, 0.3, 0.1), 20, 3.0, 7.0, 0.0, 0.4)


func _ve_vuon(delta: float) -> void:
	if not is_instance_valid(vuon_) or vuon_.moc_.xong:
		vuon_ = null
		return
	var a: Vector3 = vuon_.moc_.tay
	var b: Vector3 = vuon_.moc_.dau
	var v := b - a
	if v.length() < 0.2:
		return
	var tan := clampf((vuon_.t - vuon_.tc - 0.13) / 0.24, 0.0, 1.0)
	if tan < 1.0:
		_doan(a, b, 7.0 * (1.0 - tan), 23.0 * (1.0 - tan), 7, 7, -0.35)
		_doan(a, b, 5.0 * (1.0 - tan), 21.0 * (1.0 - tan), 6, 6, -0.2)
		for i in 5:
			_doan(a.lerp(b, 0.25 + 0.1 * i), b + Vector3(0, (i - 2) * 0.16, 0) - v * 0.06 * absf(i - 2), 1.0, 2.0, 7, 2, -0.1, minf(tan, 0.98))
		if randf() < 120.0 * delta:
			tia(b, -v.normalized() * randf_range(1.0, 5.0) + Vector3(0, randf_range(-1.0, 3.0), randf_range(-1, 1)), randf_range(0.2, 0.4), randf())
	elif randf() < 30.0 * delta:
		tia(MatCao.san(b) + Vector3(0, 0.1, 0), v.normalized() * 2.0 + Vector3(randf_range(-1, 1), randf_range(1, 2.5), 0), 0.35, 0.4)
	_canh(a, b)
	if randf() < (48.0 if tan < 1.0 else 18.0) * delta:
		la(a.lerp(b, randf_range(0.25, 1.0)) + Vector3(0, 0.15, 0), Vector3(randf_range(-0.6, 0.6), randf_range(0.6, 1.8), randf_range(-0.6, 0.8)))


## Vạn Mộc Hồi Xuân, nhịp dộng gậy: vòng mực loang, chồi mực đâm lên quanh p.
func dong(p: Vector3, r: float) -> void:
	var g0 := randf() * TAU
	cung(p + Vector3(0, 0.07, 0), 5, true, 0.42, r, func(k: float) -> Array: return [lerpf(1.0, r, sqrt(k)), g0 + k * 1.6, 1.0, 10.0 * (1.0 - k * 0.8)])
	vong(p, r, 0.42)
	sao(p + Vector3(0, 0.3, 0.3) + MAY * 0.5, 0.9, 8, 0.12)
	toe(p + Vector3(0, 0.3, 0), 30, 4.0, 9.0, 0.02, 0.8)
	for i in 9:
		var g := TAU * i / 9.0 + 0.3
		mang_.append([t + 0.02 * i, MatCao.san(p + Vector3(cos(g) * r * 0.82, 0, sin(g) * r * 0.7)), 1.0 if cos(g) > 0.0 else -1.0, randf_range(1.35, 1.75)])


## Vung xong cả vòng: sóng mực dạt ra ngoài.
func het_vung(p: Vector3, r: float) -> void:
	vong(p, r + 0.3, 0.45)
	var g0 := randf() * TAU
	cung(p + Vector3(0, 0.12, 0), 4, true, 0.3, r + 0.6, func(k: float) -> Array: return [r + 0.6 * k, g0 + k, 1.2, 8.0 * (1.0 - k * 0.85)])


# ---------------------------------------------------------------- mỗi khung

func _process(delta: float) -> void:
	so_gay = 0
	super(delta)
	gay_.multimesh.visible_instance_count = so_gay
	if is_instance_valid(nguoi):
		DUNG_HINH.nen(gay_, MatCao.san(nguoi.position).y)


func _ranh() -> bool:
	return super() and quet_.is_empty() and vet_van.is_empty() and la_.is_empty() and day_.is_empty() and mang_.is_empty() and bo_.is_empty() and luon_luc < 0.0


func _ve_luon(delta: float) -> void:
	if not is_instance_valid(nguoi):
		return
	_ve_bo()
	_ve_vuon(delta)
	_ve_ra_la()
	for x: Dictionary in quet_:
		_ve_quet(x, delta)
		if t - x.luc > x.giay + 0.3 and x.has("cay"):
			x.cay.queue_free()
	quet_ = quet_.filter(func(x: Dictionary) -> bool: return t - x.luc <= x.giay + 0.3)
	for x: Array in mang_:
		_ve_choi(x)
	mang_ = mang_.filter(func(x: Array) -> bool: return t - x[0] < 0.62)
	for id: int in day_.keys():
		var d: Dictionary = day_[id]
		if not is_instance_valid(d.q) or t > d.het + 0.25:
			day_.erase(id)
			continue
		if not d.q.con_song():
			d.het = minf(d.het, t)
		var e: float = t - d.luc
		_day(d.q.get_global_transform_interpolated().origin + Vector3(0, d.q.cao, 0), 0.6, 0.42, 1.05, 1.75, clampf(e / 0.26, 0.0, 1.0), clampf((t - d.het + 0.05) / 0.3, 0.0, 0.97), e)
	_ve_van()
	_ve_la_bay()


func _ve_van() -> void:
	for x: Array in vet_van:
		var mo := minf((t - x[0]) / 0.06 + 0.35, 1.0)
		var tt := clampf(((t - x[0]) / x[5] - 0.25) / 0.75, 0.0, 1.0)
		for i in x[2]:
			var g: float = x[4] + x[6] * (2.0 * (i + 0.5) / x[2] - 1.0) + 0.22 * sin(i * 2.4 + x[7])
			var v: Vector3 = Vector3(cos(g), sin(g), 0) * x[3] * (0.62 + 0.5 * absf(sin(i * 2.1 + x[7])))
			var a: Vector3 = x[1] + v * ((0.34 + 0.22 * absf(sin(i * 3.7 + x[7]))) * mo + 0.75 * tt)
			var w := (5.0 if i % 2 == 0 else 3.0) * (1.0 - tt * 0.6)
			_net_muc(a, a + v * (0.42 + 0.3 * absf(sin(i * 1.3 + x[7]))) * mo * (1.0 - 0.6 * tt), w * 0.5, w, 1.0)
	vet_van = vet_van.filter(func(x: Array) -> bool: return t - x[0] < x[5])


func _ve_la_bay() -> void:
	for x: Array in la_:
		var e: float = t - x[0]
		var c: Vector3 = x[1] + x[2] * (1.0 - exp(-e * 2.6)) / 2.6 + Vector3(sin(e * 6.0 + x[3] * 9.0) * 0.12, -0.55 * e * e, 0)
		c.y = maxf(c.y, MatCao.cao_tai(c.x, c.z) + 0.08)
		var tan := clampf((e - 0.75) / 0.35, 0.0, 0.97)
		if x[3] < 0.4:      # cánh hoa
			var g: float = x[3] * 30.0 + e * 4.0
			var v := Vector3(cos(g), sin(g) * 0.7, 0) * 0.065
			_doan(c - v, c + v, 3.0, 4.0, 12, 12, 0.32, tan)
			_doan(c - v * 0.2, c + v * 0.8, 1.0, 2.0, 13, 13, 0.34, tan)
		else:
			_ve_la(c, x[3] * TAU + e * 5.0 * (1.0 if x[3] > 0.5 else -1.0), 0.17 + 0.08 * x[3], tan)
	la_ = la_.filter(func(x: Array) -> bool: return t - x[0] < 1.1)


# ---------------------------------------------------------------- nét

func _gay(a: Vector3, b: Vector3, bong: float, tan: float, gan: float) -> void:
	if so_gay >= TOI_DA_GAY:
		return
	gay_.multimesh.set_instance_transform(so_gay, Transform3D(Basis(b - a, Vector3(bong, tan, gan), Vector3(0, 0, 1)), a))
	so_gay += 1


func _canh(a: Vector3, b: Vector3) -> void:
	_gay(a, b, 0.0, 0.0, 0.06)


func _bong_gay(a: Vector3, b: Vector3, tan: float) -> void:
	_gay(a, b, 1.0, tan, -0.06)


## Một chiếc lá nhọn hai màu.
func _ve_la(c: Vector3, g: float, dai: float, tan := 0.0, gan := 0.3) -> void:
	var v := Vector3(cos(g), sin(g), 0) * dai
	_doan(c - v, c + v, 7.0, 7.0, 8, 8, gan, 1.0 + tan)
	_doan(c - v * 0.9, c + v * 0.9, 5.0, 5.0, 14, 14, gan + 0.03, 1.0 + tan)
	_doan(c - v * 0.7, c + v * 0.6, 1.0, 1.0, 15, 15, gan + 0.05, tan)


## Dây leo cuộn từ g lên cao `cao`, bán kính r0 -> r1, `may` vòng. moc: đã mọc bao nhiêu phần, het: đã tan bao nhiêu, e: giây từ lúc mọc.
func _day(g: Vector3, r0: float, r1: float, cao: float, may: float, moc: float, het: float, e: float, g0 := 0.6) -> void:
	const N := 34
	var cu := Vector3.INF
	for i in int(N * moc) + 1:
		var x := float(i) / N
		var a := g0 + x * TAU * may
		var r := lerpf(r0, r1, x)
		var c := g + Vector3(cos(a) * r, 0.08 + cao * x, sin(a) * r * 0.95)
		if cu != Vector3.INF:
			var w := lerpf(4.0, 2.0, x)
			_doan(cu, c, w + 2.0, w + 2.0, 9, 9, 0.0, het)
			_doan(cu, c, w, w, 10, 10, 0.1, het)
			_doan(cu + Vector3(0, 0.035, 0), c + Vector3(0, 0.035, 0), 1.0, 1.0, 11, 11, 0.12, het)
		cu = c
		if i in [5, 12, 19, 27, 34] and sin(a) > -0.6:
			_ve_la(c + Vector3(cos(a) * 0.16, 0.1, 0), 0.7 if cos(a) > 0.0 else 2.4, 0.25 * clampf((e - 0.26 * x - 0.05) / 0.12, 0.0, 1.0), het, 0.2)


func _ve_choi(x: Array) -> void:
	var e: float = t - x[0]
	if e < 0.0:
		return
	var h: float = x[3] * (1.0 - pow(1.0 - minf(e / 0.14, 1.0), 3.0))
	var het := clampf((e - 0.36) / 0.26, 0.0, 0.97)
	var cu: Vector3 = x[1]
	for i in range(1, 9):
		var u := i / 8.0
		var c: Vector3 = x[1] + Vector3(x[2] * 0.5 * u * u * x[3] / 1.6, h * u, 0)
		var w0 := lerpf(9.0, 2.0, (i - 1) / 8.0)
		var w1 := lerpf(9.0, 2.0, u)
		_doan(cu, c, w0 + 2.0, w1 + 2.0, 7, 7, 0.0, het)
		_doan(cu, c, w0, w1, 6, 6, 0.12, het)
		_doan(cu + Vector3(0.03, 0, 0), c + Vector3(0.03, 0, 0), 1.0, 1.0, 3, 3, 0.15, het)
		if i in [4, 6, 8]:
			var d: float = x[2] * (-1.0 if i == 6 else 1.0)
			_ve_la(c + Vector3(0.17 * d, 0.06, 0), 0.6 if d > 0.0 else PI - 0.6, 0.27 * clampf((e - 0.1) / 0.1, 0.0, 1.0), het, 0.2)
		cu = c
