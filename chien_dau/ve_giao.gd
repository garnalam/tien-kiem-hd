extends "res://chien_dau/ve_cung.gd"
## Hiệu ứng phái Giáo, chung cho nam và nữ (người dùng duyệt 31/12/2026, phác thảo ở gen_ai/phac_thao_hieu_ung/giao_1): cây giáo đúng như cây đang cầm, thép trắng hai mặt sáng tối,
## viền mực, bụi, đất rạn, tia sét. Không rồng, không lính, không cát vàng. Bút nét, tia, vòng sóng dùng lại của ve_cung.gd, ve_gay.gd, ve_tieu.gd với bảng màu riêng.
## Đổi vũ khí sau này thì thêm dòng ở bảng GIAO: tam = tấm hình cây giáo (ve_thuong.py trong thư mục phác thảo vẽ), tua = ba màu tua sẫm tới sáng.
## Bảng màu: 0..5 trắng tới xanh thép sẫm, 6 mực xanh đen, 7 viền xanh thép, 8 mép đá, 9 10 11 tua, 12 13 đá vỡ, 14 15 tia sét.
const GIAO := {
	"kim_giao": {"tam": preload("res://chien_dau/gi_vk_nam.png"), "tua": ["7a0f1e", "cc2430", "f25a50"]},
	"kim_giao_nu": {"tam": preload("res://chien_dau/gi_vk_nu.png"), "tua": ["6d78a8", "c6d0ea", "ffffff"]}}
## Sáu cỡ giáo trong tấm hình: khung cắt và đầu mũi.
const O_GIAO := [Vector4(1, 1, 96, 45), Vector4(1, 48, 136, 65), Vector4(1, 115, 132, 107), Vector4(1, 224, 66, 45), Vector4(1, 271, 38, 9), Vector4(1, 282, 22, 8)]
const NEO_GIAO := [Vector2(94, 22), Vector2(134, 32), Vector2(130, 53), Vector2(64, 22), Vector2(17, 4), Vector2(9, 4)]
const THEP := ["ffffff", "e9eefb", "bcc8e4", "8393bf", "4c5a8c", "28325c", "0f142b", "6f86c4", "34332f", "", "", "", "b9b6a4", "77756a", "3f86ff", "9fd0ff"]
enum { THAT, VUA_, TO, NGAN, KHUC, MAU }
const DAI_ := [92, 132, 128, 62, 34, 18]

var dam_: Array = []         # nhát đâm: {luc, goc, h, o, xa, giay, giu, tan, gan, net}
var lo_: Array = []          # lỗ thủng trên quái: [quái, lệch, góc, lúc, nổ lúc nào]
var hoa_: Array = []         # chùm lưỡi thép bung: [lúc, chỗ, hướng màn hình, cỡ, số, giây, hạt giống, xoè]
var manh_: Array = []        # mảnh thép rơi: [lúc, chỗ, vận tốc, góc, xoay, dài, sống, sàn]
var ranh_: Array = []        # rãnh đất: [lúc, đầu, hướng, dài, giây, hạt giống, rộng]
var vung_v: Array = []        # nhát quét vòng: {luc, tam, g0, g1, r, giay, tan, w, gan}
var toa_: Array = []         # lưỡi thép toả sát đất: [lúc, tâm, bán kính, số, giây, hạt giống]
var vanh_: Array = []        # vành lưỡi liềm bung ra: {luc, tam, g0, g1, r0, r1, giay, w, gan, tron}
var khoi_: Array = []        # cuộn bụi: [lúc, chỗ, vận tốc, bán kính, giây]
var cong_: Array = []        # rãnh cong liền: [lúc, tâm, bán kính, g0, g1, giây, rộng, hạt giống, chạy hết trong]
var chem_: Array = []        # vết chém ngang người: [quái, lúc, mở lúc nào, góc]
var treo_: Array = []        # đường chém treo giữa không: [lúc, tâm, bán kính, g0, g1, hết]
var choc_: Array = []        # vệt chọc của đòn thường: [lúc, đầu, hướng, dài, dày, giây]
var dau_chan: Array = []     # chỗ người đứng mấy nhịp vừa qua: [lúc, chỗ]
var gai_: Array = []         # nhát đâm đan chéo: [lúc, giữa, hướng, dài, dày, giữ, nét mực]
var than_ := {}              # Thần Tốc đang bật: {luc, het}
var set_ds: Array = []         # tia sét: [lúc, đầu, cuối, dày, giây, hạt giống, có nhánh]
var nut_ := {}               # quái đang nứt: quái -> {vl, luc, het, tam}


static func dat(n: CharacterBody3D) -> Node3D:
	var c: Variant = n.get_meta("ve_giao") if n.has_meta("ve_giao") else null
	if is_instance_valid(c) and c.bo == n.bo_hinh:
		return c
	var v: Node3D = load("res://chien_dau/ve_giao.gd").new()
	v.nguoi = n
	v.bo = n.bo_hinh
	n.tran.add_child(v)
	n.set_meta("ve_giao", v)
	return v


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	vk = {"mau": THEP}
	var ds := THEP.duplicate()
	for i in 3:
		ds[9 + i] = GIAO[bo].tua[i]
	for h: String in ds:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	toi_da_net = 3200
	tia_ = _dam(TOI_DA_TIA, preload("res://chien_dau/tia_mai.gdshader"))
	net_ = _dam(toi_da_net, preload("res://chien_dau/net_tieu.gdshader"))
	gay_ = _dam(200, preload("res://chien_dau/giao_net.gdshader"))
	for i in TOI_DA_TIA:
		tia_.multimesh.set_instance_transform(i, Transform3D(Basis(Vector3.ZERO, Vector3.ZERO, Vector3.ZERO), Vector3.ZERO))
	net_.multimesh.visible_instance_count = 0
	gay_.multimesh.visible_instance_count = 0
	for m: MultiMeshInstance3D in [tia_, net_, gay_]:
		_to_mau(m.material_override)
	gay_.material_override.set_shader_parameter("o_cat", PackedVector4Array(O_GIAO))
	gay_.material_override.set_shader_parameter("neo_cat", PackedVector2Array(NEO_GIAO))
	gay_.material_override.set_shader_parameter("tam", GIAO[bo].tam)


func la(_p: Vector3, _v: Vector3) -> void: pass


func _man(h: Vector3) -> Vector3:
	var m := PHAI_ * h.x + TREN * h.dot(TREN)
	return m.normalized() if m.length() > 0.05 else PHAI_


func _vuong(d: Vector3) -> Vector3:
	return TREN * d.dot(PHAI_) - PHAI_ * d.dot(TREN)


func _xoay(d: Vector3, g: float) -> Vector3:
	return d * cos(g) + _vuong(d) * sin(g)


## Lưỡi thép hai mặt như mũi giáo: nửa trên trắng, nửa dưới xanh thép, viền mực.
func _luoi(a: Vector3, b: Vector3, w: float, gan: float, vien := true) -> void:
	if w < 0.6:
		return
	if vien:
		_doan(a, b, w + 2.4, w + 2.4, 6, 6, gan, 1.0)
	if w < 3.2:
		_doan(a, b, w, w, 1, 0, gan + 0.04, 1.0)
		return
	_doan(a, b, w, w, 3, 2, gan + 0.04, 1.0)
	var n := _vuong((b - a).normalized())
	if n.dot(TREN) < 0.0:
		n = -n
	var l := n * w * 0.2 * OO
	_doan(a + l, b + l * 0.3, w * 0.55, w * 0.55, 0, 0, gan + 0.08, 1.0)


## Gió của mũi giáo: vệt sáng viền xanh sẫm, không phải nét mực đen.
func _net_muc(a: Vector3, b: Vector3, r0: float, r1: float, phinh := 0.0, lui := 0.0) -> void:
	_doan(a, b, r0 + 1.6, r1 + 1.6, 4, 4, -lui, phinh)
	_doan(a, b, r0, r1, 1, 2, 0.08 - lui, phinh)


# ---------------------------------------------------------------- gọi từ chiêu

## Một nhát đâm: mũi giáo đi từ goc tới goc + h * xa trong `giay`, giữ `giu`, rút về. net: vệt đâm dày mấy điểm ảnh.
func dam(goc_: Vector3, h: Vector3, xa: float, o := THAT, giay := 0.05, giu := 0.04, net := 7.0, gan := 0.2, tan := 0.0) -> void:
	dam_.append({"luc": t, "goc": goc_, "h": h.normalized(), "xa": xa, "o": o, "giay": giay, "giu": giu, "net": net, "gan": gan, "tan": tan, "da": false, "ra": 0.13 if o == TO else 0.07})


func lo(q: Node3D, lech_: Vector3, g: float, no_sau: float) -> void:
	lo_.append([q, lech_, g, t, t + no_sau])


func bung(p: Vector3, h: Vector3, co := 1.0, so := 11, xoe := 0.95, giay := 0.34) -> void:
	hoa_.append([t, p, _man(h), co, so, giay, randf() * 99.0, xoe])
	sao(p + MAY * 0.5, 0.75 * co, 8, 0.1)
	toe(p, int(16 * co), 4.0, 11.0, 0.0, 0.2)
	manh(p, h, int(7 * co), co)


func manh(p: Vector3, h: Vector3, so: int, co := 1.0) -> void:
	for i in so:
		var v := h * randf_range(0.5, 6.0) + Vector3(randf_range(-3.0, 3.0), randf_range(2.5, 7.5), randf_range(-1.8, 1.8))
		manh_.append([t, p + Vector3(randf_range(-0.2, 0.2), randf_range(-0.3, 0.3), 0), v, randf() * TAU, randf_range(-22.0, 22.0), randf_range(5.0, 12.0) * co, randf_range(1.3, 2.1), MatCao.cao_tai(p.x, p.z)])


func ranh(a: Vector3, h: Vector3, dai: float, giay := 2.4, rong := 9.0) -> void:
	ranh_.append([t, a, h, dai, giay, randf() * 50.0, rong])


## Người quái nứt ra, `no` giây sau thì mạch nứt loé sáng rồi nguội.
func nut(q: Node3D, no_sau: float, tam := 0.45) -> void:
	if not is_instance_valid(q):
		return
	if not nut_.has(q):
		var v := ShaderMaterial.new()
		v.shader = preload("res://chien_dau/nut_thep.gdshader")
		v.set_shader_parameter("mau_rieng", mau_)
		v.set_shader_parameter("gieo", randf() * 20.0)
		v.set_shader_parameter("tam", clampf(1.0 / q.so.cao, 0.25, tam))
		nut_[q] = {"vl": v, "luc": t, "no": t + no_sau}
	else:
		nut_[q].no = t + no_sau


# ---------------------------------------------------------------- mỗi khung

func _ve_luon(delta: float) -> void:
	super(delta)
	if is_queued_for_deletion():
		return
	for x: Dictionary in dam_:
		_ve_dam(x)
	dam_ = dam_.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay + x.giu + 0.16)
	_ve_lo()
	_ve_hoa()
	_ve_manh()
	_ve_ranh()
	_ve_nut()
	_ve_vung()
	_ve_toa()
	_ve_vanh()
	_ve_khoi()
	_ve_cong()
	_ve_chem()
	_ve_treo()
	_ve_than()
	_ve_choc()
	_ve_kim()
	_ve_vot()
	_ve_set()


## Cây giáo o, mũi ở p, chỉ hiện `cat` điểm ảnh tính từ mũi.
func _hinh_cat(p: Vector3, h: Vector3, o: int, tan: float, gan: float, cat: float) -> void:
	if so_gay >= 200:
		return
	gay_.multimesh.set_instance_transform(so_gay, Transform3D(Basis(h, Vector3(0.0, tan, gan), Vector3(o, 0, maxf(cat, 1.0))), p))
	so_gay += 1


## Một mét theo hướng h dài bấy nhiêu mét trên màn hình.
func _dai_man(h: Vector3) -> float:
	return Vector2(h.x, h.dot(TREN)).length()


## Nhát quét vòng quanh `tam_` từ góc g0 tới g1 (mặt phẳng nằm ngang), bán kính r.
func vung(tam_: Vector3, g0: float, g1: float, r: float, giay: float, w := 20.0, gan := 0.0) -> void:
	vung_v.append({"luc": t, "tam": tam_, "g0": g0, "g1": g1, "r": r, "giay": giay, "w": w, "gan": gan})


func _tron(c: Vector3, g: float, r: float) -> Vector3:
	return c + Vector3(cos(g), 0, sin(g)) * r


func _ve_vung() -> void:
	for x: Dictionary in vung_v:
		var e: float = t - x.luc
		var u: float = clampf(e / x.giay, 0.0, 1.0)
		u = 1.0 - (1.0 - u) * (1.0 - u) if u < 1.0 else 1.0
		var k: float = clampf((e - x.giay) / 0.24, 0.0, 1.0)
		var dau: float = lerpf(x.g0, x.g1, u + 0.06 * k)
		var duoi: float = lerpf(x.g0, x.g1, maxf(u - 0.72, 0.0) + (0.34 + 0.6 * u) * k * 0.8)
		# mỗi lớp lùi hẳn ra sau lớp kế để viền của đốt này không đè lên ruột đốt kia
		for lop in 6:
			var cu := Vector3.INF
			for i in 61:
				var s := i / 60.0
				var g := lerpf(duoi, dau, s)
				var day: float = x.w * pow(s, 1.3) * (1.0 - k * k) * clampf((1.0 - s) / 0.14, 0.12, 1.0)
				var r: float = x.r * (0.86 + 0.14 * s) * (1.0 + 0.05 * k) - day * OO * 0.5
				var w := day
				match lop:
					2:
						r += day * OO * 0.24
						w = day * 0.42
					3, 4:      # hai sợi gió chạy phía trong
						r = x.r * (0.7 + 0.13 * s - 0.14 * (lop - 3))
						w = 2.6 * sin(PI * s) * (1.0 - k) if s > 0.25 + 0.2 * (lop - 3) else 0.0
					5:      # tua giáo
						r = x.r * (0.76 + 0.08 * s) + sin(s * 16.0 - e * 30.0) * 0.06
						w = 5.0 * clampf((s - 0.5) * 3.0, 0.0, 1.0) * (1.0 - k)
				var c := _tron(x.tam, g, r)
				if cu != Vector3.INF and w > 0.7:
					match lop:
						0: _doan(cu, c, w + 2.6, w + 2.6, 6, 6, x.gan - 0.7)
						1: _doan(cu, c, w, w, 3 if s < 0.55 else 2, 3 if s < 0.55 else 2, x.gan)
						2: _doan(cu, c, w, w, 0, 0, x.gan + 0.6)
						3, 4: _doan(cu, c, w, w, 1, 1, x.gan)
						5:
							_doan(cu, c, w + 2.0, w + 2.0, 9, 9, x.gan - 0.7)
							_doan(cu, c, w, w, 10, 11, x.gan)
				cu = c
		if k < 0.35 and not x.has("trong"):      # cây giáo thật ở đầu nhát quét
			var ra := Vector3(cos(dau), 0, sin(dau))
			_hinh_cat(_tron(x.tam, dau, x.r * 1.04), ra, THAT, k * 1.5, x.gan + 0.2, (x.r - 0.7) * _dai_man(ra) / OO)
	vung_v = vung_v.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay + 0.24)


## Lưỡi thép bắn toả ra quanh vòng tròn, sát đất.
func toa(c: Vector3, r: float, so := 14, giay := 0.32) -> void:
	toa_.append([t, c, r, so, giay, randf() * 9.0])


func _ve_toa() -> void:
	for x: Array in toa_:
		var k: float = (t - x[0]) / x[4]
		var ra := 1.0 - pow(1.0 - k, 3.0)
		for i in int(x[3]):
			var h1 := fposmod(sin(x[5] + i * 12.9898) * 43758.5453, 1.0)
			var g: float = TAU * (i + h1 * 0.7) / x[3]
			var a: float = x[2] * (0.75 + 0.45 * ra * ra)
			var b: float = x[2] * (0.95 + (0.35 + 0.35 * h1) * ra)
			_luoi(_tron(x[1], g, a), _tron(x[1], g, b), lerpf(5.0, 9.0, h1) * (1.0 - k), 0.1)
	toa_ = toa_.filter(func(x: Array) -> bool: return t - x[0] < x[4])


func _ve_dam(x: Dictionary) -> void:
	var e: float = t - x.luc
	var u: float = 1.0 - pow(1.0 - clampf(e / x.giay, 0.0, 1.0), 2.0)
	var ve_: float = clampf((e - x.giay - x.giu) / x.ra, 0.0, 1.0)
	var h: Vector3 = x.h
	var mui: Vector3 = x.goc + h * x.xa * (u - 0.35 * ve_ * ve_)
	var tan: float = maxf(x.tan, ve_)
	if tan < 0.97:
		_hinh_cat(mui, h, x.o, tan, x.gan, DAI_[x.o] * maxf(_dai_man(h), 0.4) if x.get("rut", false) else 0.0)
	var k: float = clampf((e - x.giay * 0.5) / (x.giu + 0.12), 0.0, 1.0)
	var w: float = x.net * (1.0 - k * k)
	if w > 0.8:      # vệt đâm: thon dài, vượt quá mũi giáo một quãng
		var a: Vector3 = x.goc + h * x.xa * (0.05 + 0.6 * k)
		var b: Vector3 = x.goc + h * x.xa * (u + 0.22 * minf(u, 1.0))
		_luoi(a, b, w, x.gan - 0.35)
	if x.o == TO and u > 0.4 and k < 0.9:      # tua kéo theo sau cổ giáo
		var c: Vector3 = mui - h * (2.5 if x.o == TO else 1.0)
		var n := _vuong(_man(h))
		var cu := c
		for j in range(1, 6):
			var s: float = j / 5.0
			var p: Vector3 = c - h * s * 1.25 * (1.0 - 0.5 * k) + n * (sin(s * 5.0 - e * 30.0 + x.luc * 40.0) * 0.1 * s - 0.1 * s)
			var w0: float = (5.0 if x.o != TO else 11.0) * (1.0 - s * 0.85) * (1.0 - k)
			_doan(cu, p, w0 + 2.0, w0 + 1.4, 9, 9, x.gan - 0.12)
			_doan(cu, p, w0, w0 * 0.8, 11 if j < 3 else 10, 10, x.gan - 0.08)
			cu = p


func _ve_lo() -> void:
	for x: Array in lo_:
		if not is_instance_valid(x[0]):
			continue
		var q: Node3D = x[0]
		var p: Vector3 = q.get_global_transform_interpolated().origin + x[1] + Vector3(0, q.cao, 0)
		var e: float = t - x[3]
		var con: float = x[4] - t
		var d := _xoay(PHAI_, x[2])
		var r := 0.2 * clampf(e / 0.04, 0.0, 1.0) * (1.0 + 0.9 * clampf(1.0 - con / 0.12, 0.0, 1.0))
		_luoi(p - d * r, p + d * r, 3.0, 0.35)
	lo_ = lo_.filter(func(x: Array) -> bool: return is_instance_valid(x[0]) and t < x[4])


func _ve_hoa() -> void:
	for x: Array in hoa_:
		var k: float = (t - x[0]) / x[5]
		var ra: float = 1.0 - pow(1.0 - clampf(k * 2.6, 0.0, 1.0), 3.0)
		var het := clampf((k - 0.3) / 0.7, 0.0, 1.0)
		for i in int(x[4]):
			var h1 := fposmod(sin(x[6] + i * 12.9898) * 43758.5453, 1.0)
			var h2 := fposmod(sin(x[6] + i * 78.233) * 12543.123, 1.0)
			var sau := i % 4 == 3
			var g: float = ((i + 0.5) / x[4] * 2.0 - 1.0) * x[7] + (h1 - 0.5) * 0.25 + (PI if sau else 0.0)
			var d := _xoay(x[2], g)
			var r: float = x[3] * (lerpf(1.5, 2.3, h2) if i % 2 == 0 else lerpf(0.7, 1.1, h2)) * (0.45 if sau else 1.0 - 0.35 * absf(g) / PI)
			_luoi(x[1] + d * r * (0.08 + 0.8 * het * het), x[1] + d * r * ra * (1.0 + 0.12 * het), x[3] * lerpf(4.0, 8.0, h1 * h1) * (1.0 - het), 0.45)
	hoa_ = hoa_.filter(func(x: Array) -> bool: return t - x[0] < x[5])


## Rơi theo đường ném, nảy một nhịp rồi nằm lại. Trả về [chỗ, góc, đã nằm].
func _roi(x: Array) -> Array:
	var e: float = t - x[0]
	var v: Vector3 = x[2]
	var y0: float = maxf(x[1].y - x[7] - 0.05, 0.01)
	var tc: float = (v.y + sqrt(v.y * v.y + 44.0 * y0)) / 22.0
	if e < tc:
		return [x[1] + v * e - Vector3(0, 11.0 * e * e, 0), x[3] + x[4] * e, false]
	var vy: float = (22.0 * tc - v.y) * 0.32
	var e2 := minf(e - tc, vy / 11.0)
	var p: Vector3 = x[1] + Vector3(v.x, 0, v.z) * (tc + e2 * 0.4)
	p.y = x[7] + 0.05 + maxf(vy * e2 - 11.0 * e2 * e2, 0.0)
	var nam: bool = e - tc >= vy / 11.0
	return [p, (roundf((x[3] + x[4] * tc) / PI) * PI + 0.35 * sin(x[3] * 7.0)) if nam else x[3] + x[4] * (tc + e2 * 0.6), nam]


func _ve_manh() -> void:
	for x: Array in manh_:
		var r := _roi(x)
		var e: float = t - x[0]
		var tan := clampf((e - x[6]) / 0.4, 0.0, 0.97)
		var d: Vector3 = _xoay(PHAI_, r[1]) * x[5] * OO * 0.5
		var loe: bool = sin(r[1] * 2.0) > 0.55 if not r[2] else fposmod(t * 0.9 + x[3], 1.0) < 0.08
		_doan(r[0] - d, r[0] + d, 5.0, 3.4, 6, 6, 0.1, 1.0 + tan if tan > 0.0 else 1.0)
		_doan(r[0] - d, r[0] + d, 3.0, 1.6, 0 if loe else 3, 0 if loe else 2, 0.14, 1.0 + tan if tan > 0.0 else 1.0)
	manh_ = manh_.filter(func(x: Array) -> bool: return t - x[0] < x[6] + 0.4)


## Rãnh đất: đường gãy khúc, lòng sẫm, hai mép còn sáng rồi nguội.
func _ve_ranh() -> void:
	for x: Array in ranh_:
		var e: float = t - x[0]
		var u: float = clampf(e / 0.12, 0.0, 1.0)
		var tan := clampf((e - x[4] * 0.6) / (x[4] * 0.4), 0.0, 0.97)
		var h: Vector3 = x[2]
		var ng := Vector3(-h.z, 0, h.x)
		var so := int(maxf(x[3] / 0.4, 2.0))
		var nguoi_: float = clampf(e / 0.9, 0.0, 1.0)
		for lop in 3:
			var cu: Vector3 = x[1]
			for i in range(1, so + 1):
				var s := float(i) / so
				if s > u:
					break
				var l := (fposmod(sin(x[5] + i * 41.3) * 4375.8, 1.0) - 0.5) * 0.24
				var c: Vector3 = x[1] + h * x[3] * s + ng * l
				c.y = MatCao.cao_tai(c.x, c.z) + 0.03
				var w: float = x[6] * sin(PI * clampf(1.0 - s * 0.93, 0.0, 1.0) * 0.55 + 0.1)
				if lop == 0:
					_doan(cu, c, w + 2.0, w + 2.0, 13, 13, 0.0, tan)
					if i % 3 == 1 and x[6] > 6.0:      # nhánh nứt
						var k := ng * (1.0 if i % 2 == 0 else -1.0)
						var c2 := c + (h * 0.35 + k * 0.45)
						_doan(c, c2, 3.0, 1.0, 6, 8, 0.02, tan)
				elif lop == 1:
					_doan(cu, c, w, w, 8, 8, 0.03, tan)
				elif nguoi_ < 1.0:
					var w2 := maxf(w * 0.5 * (1.0 - nguoi_), 1.0)
					_doan(cu, c, w2, w2, 0 if nguoi_ < 0.25 else 2 if nguoi_ < 0.5 else 3 if nguoi_ < 0.75 else 6, 0 if nguoi_ < 0.25 else 2 if nguoi_ < 0.5 else 3 if nguoi_ < 0.75 else 6, 0.06, tan)
				cu = c
	ranh_ = ranh_.filter(func(x: Array) -> bool: return t - x[0] < x[4])


func _ve_nut() -> void:
	for q: Variant in nut_.keys():
		var s: Dictionary = nut_[q]
		if not is_instance_valid(q):
			nut_.erase(q)
			continue
		var e: float = t - s.no
		if not q.con_song() or e > 1.7:
			if q.vl.next_pass == s.vl:
				q.vl.next_pass = null
			nut_.erase(q)
			continue
		q.vl.next_pass = s.vl
		s.vl.set_shader_parameter("anh", q.hinh.texture)
		s.vl.set_shader_parameter("chan", q.get_global_transform_interpolated().origin.y + q.cao)
		s.vl.set_shader_parameter("cao", q.so.cao)
		s.vl.set_shader_parameter("mo", 0.42 * clampf((t - s.luc) / maxf(s.no - s.luc, 0.05), 0.0, 1.0) if e < 0.0 else 0.42 + 0.6 * clampf(e / 0.1, 0.0, 1.0))
		s.vl.set_shader_parameter("nguoi", 0.1 if e < 0.0 else clampf(e / 1.6, 0.0, 1.0))


func _exit_tree() -> void:
	for q: Variant in nut_:
		if is_instance_valid(q) and q.vl.next_pass == nut_[q].vl:
			q.vl.next_pass = null


# ---------------------------------------------------------------- dư âm nhát quét

## Dải thép cong hai mặt: r(s), w(s) với s 0..1 từ g0 tới g1. Viền lùi hẳn ra sau để các đốt liền nhau.
func _dai_thep(c: Vector3, g0: float, g1: float, r: Callable, w: Callable, gan: float, so := 48, toi := false) -> void:
	for lop in 3:
		var cu := Vector3.INF
		var wc := 0.0
		for i in so + 1:
			var s := float(i) / so
			var g := lerpf(g0, g1, s)
			var w1: float = w.call(s)
			var r1: float = r.call(s)
			if lop == 2:
				r1 += w1 * OO * 0.24
				w1 *= 0.42
			var p := _tron(c, g, r1)
			if cu != Vector3.INF and maxf(w1, wc) > 0.7:
				match lop:
					0: _doan(cu, p, wc + 2.6, w1 + 2.6, 6, 6, gan - 0.7)
					1: _doan(cu, p, wc, w1, 3 if toi else 2, 3 if toi else 2, gan)
					2: _doan(cu, p, wc, w1, 1 if toi else 0, 1 if toi else 0, gan + 0.5)
			cu = p
			wc = w1


func vanh(c: Vector3, g0: float, g1: float, r0: float, r1: float, giay: float, w: float, gan := 0.0, cuon := 0.75, xoay_ := 0.0) -> void:
	vanh_.append({"cuon": cuon, "xoay": xoay_, "luc": t, "tam": c, "g0": g0, "g1": g1, "r0": r0, "r1": r1, "giay": giay, "w": w, "gan": gan})


func _ve_vanh() -> void:
	for x: Dictionary in vanh_:
		var k: float = (t - x.luc) / x.giay
		var ra := 1.0 - pow(1.0 - k, 2.2)
		var rr: float = lerpf(x.r0, x.r1, ra)
		var ww: float = x.w * (1.0 - k * k)
		var quay: float = x.xoay * ra
		var bung_ := func(s: float) -> float: return ww * pow(sin(PI * clampf(s, 0.0, 1.0)), 0.8)
		var cong := func(s: float) -> float: return rr - x.cuon * pow(absf(s - 0.5) * 2.0, 2.0)
		_dai_thep(x.tam, x.g0 + quay, x.g1 + quay, cong, bung_, x.gan, 56)
		if x.cuon > 0.5:      # hai lớp gió mỏng đi sau
			for j in 2:
				var lui: float = 0.45 + 0.4 * j
				var cu := Vector3.INF
				for i in 25:
					var s := i / 24.0
					var p := _tron(x.tam, lerpf(x.g0, x.g1, 0.12 + 0.76 * s), rr - lui - 0.75 * pow(absf(s - 0.5) * 1.6, 2.0))
					var wj := 3.4 * sin(PI * s) * (1.0 - k)
					if cu != Vector3.INF and wj > 0.7:
						_doan(cu, p, wj, wj, 1, 1, x.gan)
					cu = p
	vanh_ = vanh_.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay)


func khoi(p: Vector3, v: Vector3, r := 0.3, giay := 0.55) -> void:
	khoi_.append([t, p, v, r, giay])


## Cuộn bụi: mỗi cuộn bốn múi chồng nhau, bẹt sát đất, trên sáng dưới sẫm, không viền; tan lấm tấm.
func _ve_khoi() -> void:
	for x: Array in khoi_:
		var e: float = t - x[0]
		var k: float = e / x[4]
		var p: Vector3 = x[1] + x[2] * (1.0 - exp(-e * 5.0)) / 5.0 + Vector3(0, 0.3 * e, 0)
		var r: float = x[3] * (0.35 + 0.9 * (1.0 - pow(1.0 - k, 3.0)))
		var tan := clampf((k - 0.3) / 0.7, 0.0, 0.97)
		var gieo: float = x[3] * 91.7 + x[1].x * 7.3
		for lop in 2:
			for i in 4:
				var h1 := _ngau(gieo, i)
				var ben: float = [-0.95, 0.9, -0.2, 0.35][i]
				var q: Vector3 = p + PHAI_ * r * ben + TREN * r * ([0.0, 0.05, 0.5, 0.3][i] + 0.2 * h1)
				var w: float = r * lerpf(1.0, 1.5, h1) / OO * (1.0 if i > 1 else 0.8)
				if lop == 1:
					q += TREN * r * 0.2 - PHAI_ * r * 0.08
					w *= 0.72
				if w > 1.5:
					_doan(q - PHAI_ * w * OO * 0.12, q + PHAI_ * w * OO * 0.12, w, w, 13 if lop == 0 else 12, 13 if lop == 0 else 12, 0.12 * lop, minf(tan * (1.0 + 0.3 * h1), 0.97))
	khoi_ = khoi_.filter(func(x: Array) -> bool: return t - x[0] < x[4])


## Rãnh cong liền một nét, chạy theo mũi giáo; mép vỡ, đá văng, nhánh nứt toả ra ngoài.
func ranh_cong(c: Vector3, r: float, g0: float, g1: float, giay := 2.6, rong := 9.0, chay := 0.14) -> void:
	cong_.append([t, MatCao.san(c), r, g0, g1, giay, rong, randf() * 90.0, chay])


func _ngau(a: float, i: int) -> float:
	return fposmod(sin(a + i * 41.37) * 4375.85, 1.0)


func _ve_cong() -> void:
	for x: Array in cong_:
		var e: float = t - x[0]
		var u: float = clampf(e / x[8], 0.0, 1.0)
		var con: float = 1.0 - clampf((e - x[5] * 0.65) / (x[5] * 0.35), 0.0, 1.0)
		var nong: float = clampf(1.0 - e / 0.7, 0.0, 1.0)
		var so := 64
		for lop in 3:
			var cu := Vector3.INF
			for i in so + 1:
				var s := float(i) / so
				if s > u:
					break
				var g: float = lerpf(x[3], x[4], s)
				var w: float = x[6] * pow(sin(PI * clampf(s, 0.02, 0.98)), 0.6) * con * (0.9 + 0.2 * _ngau(x[7], i))
				var c := _tron(x[1], g, x[2] + (_ngau(x[7] + 3.0, i) - 0.5) * 0.09)
				c.y = MatCao.cao_tai(c.x, c.z) + 0.03
				if cu != Vector3.INF and w > 0.6:
					match lop:
						0: _doan(cu, c, w + 2.4, w + 2.4, 13, 13, 0.0)
						1: _doan(cu, c, w, w, 8, 8, 0.4)
						2:
							if nong > 0.05:
								var m := 0 if nong > 0.6 else 2 if nong > 0.3 else 3
								_doan(cu, c, maxf(w * 0.55 * nong, 1.0), maxf(w * 0.55 * nong, 1.0), m, m, 0.6)
				if lop == 1 and i % 5 == 2 and con > 0.05:      # nhánh nứt ra ngoài
					var ra := Vector3(cos(g), 0, sin(g))
					var tt := Vector3(-ra.z, 0, ra.x) * (_ngau(x[7], i + 7) - 0.5) * 1.4
					var l := (0.25 + 0.5 * _ngau(x[7], i + 11)) * con * clampf((u - s) * 8.0, 0.0, 1.0)
					var c2 := c + (ra + tt) * l * 0.5
					_doan(c, c2, 3.4 * con, 2.2 * con, 8, 8, 0.02)
					_doan(c2, c2 + (ra - tt * 0.6) * l * 0.5, 2.2 * con, 1.0, 8, 8, 0.02)
				if lop == 2 and i % 3 == 0 and con > 0.05:      # đá vụn dọc mép
					var ra2 := Vector3(cos(g), 0, sin(g))
					var q := c + ra2 * (0.12 + 0.3 * _ngau(x[7] + 9.0, i)) * (1.0 if i % 2 == 0 else -0.7) + Vector3(0, 0.03, 0)
					var d2 := (2.0 + 3.0 * _ngau(x[7] + 5.0, i)) * con
					_doan(q, q + Vector3(0.05, 0, 0), d2 + 1.8, d2 + 1.8, 8, 8, 0.05)
					_doan(q, q + Vector3(0.05, 0, 0), d2, d2, 12, 12, 0.08)
				cu = c
	cong_ = cong_.filter(func(x: Array) -> bool: return t - x[0] < x[5])


## Vết chém ngang người: một đường mảnh treo tới `mo` giây rồi xé toạc.
func chem(q: Node3D, mo: float, g := 0.1) -> void:
	chem_.append([q, t, t + mo, g])


func _ve_chem() -> void:
	for x: Array in chem_:
		if not is_instance_valid(x[0]):
			continue
		var q: Node3D = x[0]
		var p: Vector3 = q.get_global_transform_interpolated().origin + Vector3(0, minf(q.so.cao * 0.5, 1.3) + q.cao, 0.35)
		var d := _xoay(PHAI_, x[3])
		var nua: float = 0.55 + float(q.so.get("than", 0.4)) * 0.9
		if t < x[2]:
			var u := clampf((t - x[1]) / 0.06, 0.0, 1.0)
			var rung_ := sin(t * 90.0) * 0.6
			_luoi(p - d * nua, p - d * nua + d * nua * 2.0 * u, 3.1 + rung_, 0.4)
		else:
			var k: float = (t - x[2]) / 0.26
			var l := nua * (1.0 + 0.7 * (1.0 - pow(1.0 - k, 3.0)))
			_luoi(p - d * l, p + d * l, 13.0 * pow(1.0 - k, 1.4), 0.5)
	chem_ = chem_.filter(func(x: Array) -> bool: return is_instance_valid(x[0]) and t < x[2] + 0.26)


func treo(c: Vector3, r: float, g0: float, g1: float, giay: float) -> void:
	treo_.append([t, c, r, g0, g1, t + giay])


func _ve_treo() -> void:
	for x: Array in treo_:
		var e: float = t - x[0]
		var u := clampf(e / 0.13, 0.0, 1.0)
		var sap := clampf(1.0 - (x[5] - t) / 0.12, 0.0, 1.0)
		var cu := Vector3.INF
		for i in 73:
			var s := i / 72.0
			if s > u:
				break
			var c := _tron(x[1], lerpf(x[3], x[4], s), x[2])
			if cu != Vector3.INF:
				var loe := maxf(0.0, 1.0 - absf(s - fposmod(e * 2.6, 1.2)) * 9.0)
				var w := 1.6 + 3.5 * loe + 4.0 * sap
				_doan(cu, c, w + 2.2, w + 2.2, 5, 5, -0.5)
				_doan(cu, c, w, w, 0, 0, 0.1)
			cu = c
	treo_ = treo_.filter(func(x: Array) -> bool: return t < x[5])


## Vành thép bung ra: `so` lưỡi liềm nối đuôi nhau, vừa xoay vừa mở.
func vanh_xoay(c: Vector3, r0: float, r1: float, giay: float, w: float, so := 3, gan := 0.1) -> void:
	var g := randf() * TAU
	for i in so:
		var a := g + TAU * i / so
		vanh(c, a, a + TAU / so * 1.28, r0, r1 * (1.0 + 0.08 * (i % 2)), giay, w, gan, 0.4, 1.5)


# ---------------------------------------------------------------- chiêu 3: hình theo người suốt lúc đang bật

func than(giay: float) -> void:
	than_ = {"luc": t, "het": t + giay}


func _ve_than() -> void:
	if than_.is_empty() or nguoi.bo_hinh != bo:
		return
	var e: float = t - than_.luc
	var ro: float = clampf(e / 0.25, 0.0, 1.0) * clampf((than_.het - t) / 0.35, 0.0, 1.0)
	var c: Vector3 = nguoi.get_global_transform_interpolated().origin
	c.y = MatCao.cao_tai(c.x, c.z)
	_ve_dai_tua(c, e, ro)


## Gai thép mảnh vút lên quanh chân.
func _kim_len(c: Vector3, e: float, ro: float, so: int) -> void:
	for i in so:
		var v := e * 1.7 + i * 0.618
		var ph := fposmod(v, 1.0)
		var g := i * 2.4 + floorf(v) * 1.7
		var r := 0.7 + 0.25 * _ngau(floorf(v) + i * 7.0, i)
		var p := c + Vector3(cos(g) * r, 0.05 + 1.5 * ph, sin(g) * r)
		_luoi(p, p + Vector3(0, 0.75 * (1.0 - 0.4 * ph), 0), 7.0 * ro * sin(PI * ph), 0.0)


## Vệt chọc: lưỡi sáng thon dài phóng từ mũi giáo ra rồi thu đuôi lại.
func choc(a: Vector3, h: Vector3, dai: float, w: float, giay := 0.14) -> void:
	choc_.append([t, a, h, dai, w, giay])


func _ve_choc() -> void:
	for x: Array in choc_:
		var k: float = (t - x[0]) / x[5]
		var dau := 1.0 - pow(1.0 - clampf(k / 0.35, 0.0, 1.0), 2.0)
		var duoi := pow(clampf((k - 0.15) / 0.85, 0.0, 1.0), 1.5) * 0.85
		var a: Vector3 = x[1] + x[2] * x[3] * duoi
		var b: Vector3 = x[1] + x[2] * x[3] * maxf(dau, duoi + 0.1)
		_luoi(a, b, x[4] * (1.0 - k * k), 0.9)
	choc_ = choc_.filter(func(x: Array) -> bool: return t - x[0] < x[5])


## Thần Tốc: hai dải tua giáo dài bay sau lưng theo vết chân, chạy nhanh thì căng thẳng ra; dưới chân hai lưỡi gió xoáy.
func _ve_dai_tua(c: Vector3, e: float, ro: float) -> void:
	dau_chan.push_front([t, c])
	while dau_chan.size() > 2 and t - dau_chan[-1][0] > 0.6:
		dau_chan.pop_back()
	var sau: Vector3 = -nguoi.nhin()
	var nhanh := clampf(c.distance_to(_vet_chan(0.12)) / 0.12 / 8.0, 0.0, 1.0)
	var ng := Vector3(-sau.z, 0, sau.x)
	var doc := absf(sau.z)      # nhìn thẳng mặt hay sau lưng: hai dải xoè sang hai bên
	for d in 2:
		var ben := 1.0 if d == 0 else -1.0
		for lop in 2:
			var cu := Vector3.INF
			var wc := 0.0
			for i in 23:
				var s := i / 22.0
				var song := sin(s * 6.5 - e * lerpf(9.0, 20.0, nhanh) + d * 1.9) * s * lerpf(0.2, 0.12, nhanh)
				var p := _vet_chan(s * 0.26) + sau * (0.2 + s * lerpf(1.15, 0.75, nhanh) * (1.0 - 0.45 * doc)) + ng * ben * (0.12 + 0.12 * s + doc * lerpf(0.75, 0.3, nhanh) * s)
				p.y = c.y + 1.3 + ben * 0.09 - s * lerpf(0.6, 0.12, nhanh) + song
				var w := lerpf(7.0, 1.0, s * s) * ro * clampf(s * 8.0 + 0.4, 0.0, 1.0)
				if cu != Vector3.INF:
					if lop == 0:
						_doan(cu, p, wc + 2.4, w + 2.4, 9, 9, -0.35)
					else:
						_doan(cu, p, wc, w, 11 if cos(s * 6.5 - e * 9.0 + d * 1.9) > 0.0 else 10, 10, -0.2)
				cu = p
				wc = w
	for i in 2:
		var g := -e * 7.0 + i * PI
		_dai_thep(c + Vector3(0, 0.14, 0), g, g + 2.2, func(_s: float) -> float: return 0.8, func(s: float) -> float: return 6.5 * ro * pow(1.0 - s, 1.2) * clampf(s / 0.12, 0.1, 1.0), 0.1, 20)
	if e < 0.55:
		_kim_len(c, e * 1.6, 1.0 - e / 0.55, 14)


## Người đứng ở đâu `lui` giây trước.
func _vet_chan(lui: float) -> Vector3:
	for i in range(1, dau_chan.size()):
		var x: Array = dau_chan[i]
		if t - x[0] >= lui:
			var y: Array = dau_chan[i - 1]
			return (y[1] as Vector3).lerp(x[1], clampf((lui - (t - y[0])) / maxf(y[0] - x[0], 0.0001), 0.0, 1.0))
	return dau_chan[-1][1]


# ---------------------------------------------------------------- chiêu 4 bản 2: Truy phong

## Loạt nhát đâm đan chéo: những đường thép dài, mảnh, hai đầu nhọn, phóng vụt qua chỗ trúng rồi thu mảnh lại; nét mực sẫm lót dưới cho bật.
func kim(p: Vector3, h: Vector3, g: float, dai: float, w: float, tre := 0.0, giu := 0.12, mucden := false) -> void:
	gai_.append([t + tre, p, _xoay(_man(h), g), dai, w, giu, mucden])


func _ve_kim() -> void:
	for x: Array in gai_:
		var e: float = t - x[0]
		if e < 0.0:
			continue
		var h: Vector3 = x[2]
		var ra := 1.0 - pow(1.0 - clampf(e / 0.06, 0.0, 1.0), 3.0)
		var tan := clampf((e - x[5]) / 0.16, 0.0, 1.0)
		var a: Vector3 = x[1] - h * x[3] * (0.5 - 0.42 * tan * tan)
		var b: Vector3 = x[1] - h * x[3] * 0.5 + h * x[3] * ra * (1.0 + 0.08 * tan)
		var w: float = x[4] * (1.0 - tan) * lerpf(1.35, 1.0, clampf(e / 0.1, 0.0, 1.0))
		if x[6]:
			_doan(a, b, w, w, 6, 5, -0.25, 1.0)
		else:
			_luoi(a, b, w, 0.3)
	gai_ = gai_.filter(func(x: Array) -> bool: return t - x[0] < x[5] + 0.16)


# ---------------------------------------------------------------- chiêu 5


var vot_: Array = []        # nhát vớt dựng đứng: {luc, c, hx, g0, g1, r, giay, w, tre}


## Nhát vớt/bổ trong mặt phẳng đứng: hx là hướng ngang trên màn hình, góc 0 = hx, PI/2 = lên trời.
func vot(c: Vector3, h: Vector3, g0: float, g1: float, r: float, giay: float, w: float) -> void:
	var hx := PHAI_ * (signf(h.dot(PHAI_)) if absf(h.dot(PHAI_)) > 0.35 else 1.0)
	vot_.append({"luc": t, "c": c, "hx": hx, "g0": g0, "g1": g1, "r": r, "giay": giay, "w": w})


func _ve_vot() -> void:
	for x: Dictionary in vot_:
		var e: float = t - x.luc
		var u: float = 1.0 - pow(1.0 - clampf(e / x.giay, 0.0, 1.0), 2.0)
		var k: float = clampf((e - x.giay) / 0.2, 0.0, 1.0)
		var dau: float = lerpf(x.g0, x.g1, u + 0.05 * k)
		var duoi: float = lerpf(x.g0, x.g1, maxf(u - 0.85, 0.0) + 0.75 * u * k)
		for lop in 5:
			var cu := Vector3.INF
			for i in 57:
				var s := i / 56.0
				var g := lerpf(duoi, dau, s)
				var day: float = x.w * pow(s, 1.2) * (1.0 - k * k) * clampf((1.0 - s) / 0.1, 0.1, 1.0)
				var r: float = x.r * (0.84 + 0.16 * s) * (1.0 + 0.05 * k) - day * OO * 0.5
				var w := day
				if lop == 2:
					r += day * OO * 0.24
					w = day * 0.45
				elif lop > 2:
					r = x.r * (0.72 + 0.12 * s - 0.15 * (lop - 3))
					w = 3.4 * sin(PI * s) * (1.0 - k)
				var p: Vector3 = x.c + x.hx * cos(g) * r + TREN * sin(g) * r
				if cu != Vector3.INF and w > 0.7:
					match lop:
						0: _doan(cu, p, w + 3.0, w + 3.0, 6, 6, 1.0)
						1: _doan(cu, p, w, w, 3 if s < 0.5 else 2, 3 if s < 0.5 else 2, 1.2)
						2: _doan(cu, p, w, w, 0, 0, 1.4)
						_: _doan(cu, p, w, w, 1, 1, 1.0)
				cu = p
	vot_ = vot_.filter(func(x: Dictionary) -> bool: return t - x.luc < x.giay + 0.2)


# ---------------------------------------------------------------- tia sét của cây thương đang cường hoá (chiêu 5)

## Một tia sét gãy khúc từ a tới b, đổi dáng liên tục cho tới lúc tắt.
func loi(a: Vector3, b: Vector3, w := 4.0, giay := 0.16, tre := 0.0, nhanh := true) -> void:
	set_ds.append([t + tre, a, b, w, giay, randi() % 997, nhanh])


## Hai đầu nối bằng đường gãy; mỗi 1/24 giây gãy lại một kiểu.
func _duong_set(a: Vector3, b: Vector3, w: float, gieo: int) -> Array:
	var v := b - a
	var dai := v.length()
	var n := clampi(int(dai / 0.3), 3, 16)
	var ng := _vuong(_man(v))
	var ds := [a]
	for i in range(1, n):
		var lech := (_ngau(float(gieo), i) - 0.5) * 2.0
		ds.append(a + v * ((i + 0.5 * (_ngau(gieo + 3.7, i) - 0.5)) / n) + ng * lech * minf(0.09 + dai * 0.045, 0.34))
	ds.append(b)
	for lop in 3:      # viền xanh sẫm, thân xanh điện, lõi sáng
		for i in n:
			var k := 1.0 - 0.45 * absf(2.0 * (i + 0.5) / n - 1.0)
			var d := w * k
			match lop:
				0: _doan(ds[i], ds[i + 1], d + 2.2, d + 2.2, 5, 5, 0.9)
				1: _doan(ds[i], ds[i + 1], d, d, 14, 14, 1.0)
				2: _doan(ds[i], ds[i + 1], d * 0.42, d * 0.42, 15 if d < 3.0 else 1, 15 if d < 3.0 else 1, 1.1)
	return ds


func _ve_set() -> void:
	for x: Array in set_ds:
		var e: float = t - x[0]
		if e < 0.0:
			continue
		var gieo := int(x[5]) + int(e * 24.0) * 13
		var w: float = x[3] * (1.0 - 0.6 * e / x[4]) * (0.55 if int(e * 24.0) % 3 == 1 else 1.0)
		var ds := _duong_set(x[1], x[2], w, gieo)
		if x[6]:
			for i in 2:
				var p: Vector3 = ds[clampi(int(ds.size() * (0.35 + 0.3 * i)), 1, ds.size() - 1)]
				var h := _xoay(_man(x[2] - x[1]), (0.7 if i == 0 else -0.8) + _ngau(gieo + 9.1, i) * 0.4)
				_duong_set(p, p + h * minf((x[2] - x[1]).length() * 0.3, 0.9), w * 0.55, gieo + 31 + i)
	set_ds = set_ds.filter(func(x: Array) -> bool: return t - x[0] < x[4])


## Vòng tia sét ngắn bò quanh một con quái.
func loi_quanh(q: Node3D, so := 3, giay := 0.18) -> void:
	for i in so:
		var g := TAU * (i + randf() * 0.6) / so
		var c := q.position + Vector3(0, 0.95 + q.cao, 0.55)
		var a := c + PHAI_ * cos(g) * 0.5 + TREN * sin(g) * 0.6
		var h := g + randf_range(1.2, 2.2)
		loi(a, c + PHAI_ * cos(h) * 0.62 + TREN * sin(h) * 0.75, 2.6, giay, 0.03 * i, false)
