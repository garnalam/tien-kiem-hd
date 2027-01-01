extends "res://chien_dau/ve_cung.gd"
## Hiệu ứng mộc độc cung, chung cho Cung nam và Cung nữ (người dùng duyệt 31/12/2026, phác thảo ở gen_ai/phac_thao_hieu_ung/cung_doc_1/): tên gỗ tẩm nhựa độc,
## trúng thì nhựa ăn mòn, tên cắm rồi nổ, đàn tên chờ sau lưng, tên rơi như mưa. Không hạt bồ công anh, không thú, không lá.
## Hình cây cung và mũi tên vẫn theo cái đang cầm (bảng CUNG của ve_cung.gd); chỉ bảng màu DOC là chung cho cả hai.

const PHU := preload("res://chien_dau/nhua_phu.gdshader")
const VUNG := preload("res://chien_dau/nhua_vung.gdshader")
## 0..5 vàng chanh sáng tới lục sẫm, 6 mực tím than, 7 viền chanh, 8 viền tím sẫm, 9 10 11 12 tím từ sẫm tới nhạt, 13 trắng, 14 15 gỗ.
const DOC := ["f8ffd2", "dff77c", "b2e236", "6fb52a", "387a2c", "1b4527", "160f20", "bdf04a", "21122e", "2f1c44", "55377a", "8a62ab", "c3a0d6", "fffdf4", "4a3324", "a27a4e"]
const LAU := 3.0            # độc ngấm mấy giây
const ROI := 15.0
const NHIEU_HO := 12        # nhiều nhất bấy nhiêu hố cùng lúc

var qua := {}               # mũi tên -> chỗ rải nhựa lần cuối
var giot_: Array = []       # giọt nhựa: [lúc, chỗ, vận tốc, bán kính điểm ảnh, dây kéo theo mấy giây]
var rot_: Array = []        # giọt vừa chạm đất, sắp thành đốm: [chỗ, bán kính giọt]
var dom_: Array = []        # đốm nhựa trên đất: {m, vl, luc, giay}
var toe_: Array = []        # nhựa bắn toé: [lúc, chỗ, hướng màn hình, mạnh, giây, hạt giống]
var gom_: Array = []        # giọt gom về đầu tên: [lúc, chỗ, giây, cỡ, hạt giống]
var phu_ := {}              # nhựa phủ trên người quái: quái -> {n, luc, cuoi, tren, duoi, an, vl, nhip}
var ho_: Array = []         # hố ăn mòn: {m, vl, luc, r, nhanh?}
var hoi_: Array = []        # hơi độc: [lúc, chỗ, cao, hạt giống, giây, bán kính]
var cot_: Array = []        # cột nhựa phụt lên: [lúc, chỗ, vận tốc lên, nghiêng, đã xoè chưa]
var vo_: Array = []         # vụn thân tên: [lúc, chỗ, vận tốc, góc, xoay, dài, giây]
var chum_: Array = []       # chiêu 2, chùm tên cắm chờ nổ: {q, p, h, luc, no, lech}
var cam4: Array = []        # chiêu 4, tên cắm trên đất chờ nổ
var ra := 0.0
# đàn tên lơ lửng sau lưng (chiêu 3, chiêu 5)
var dan_: Array = []        # từng chỗ: mũi ở chỗ ấy bắn đi lúc nào
var dan_tu := -9.0
var dan_het := -9.0
var dan_lui := 0.0          # cả đàn kéo lùi lấy đà (m)
var dan_sang := 0.0


## Bút vẽ của người đang chơi, chưa có thì tạo; đổi sang người khác thì ít lâu sau tự bỏ.
static func lay(n: CharacterBody3D) -> Node3D:
	var c: Variant = n.get_meta("ve_cung_doc") if n.has_meta("ve_cung_doc") else null
	if is_instance_valid(c) and c.bo == n.bo_hinh:
		return c
	if is_instance_valid(c):
		c.queue_free()
	var v: Node3D = load("res://chien_dau/ve_cung_doc.gd").new()
	v.nguoi = n
	v.bo = n.bo_hinh
	n.tran.add_child(v)
	n.set_meta("ve_cung_doc", v)
	return v


func _ready() -> void:
	super()
	mau_ = PackedVector3Array()
	for h: String in DOC:
		var c := Color(h).srgb_to_linear()
		mau_.append(Vector3(c.r, c.g, c.b))
	for m: MultiMeshInstance3D in [tia_, net_, gay_]:
		_to_mau(m.material_override)


func _exit_tree() -> void:
	for q: Variant in phu_:
		if is_instance_valid(q) and q.vl.next_pass == phu_[q].vl:
			q.vl.next_pass = null


# ---------------------------------------------------------------- nét nhựa

## Hướng h chiếu lên mặt phẳng màn hình.
func _man(h: Vector3) -> Vector3:
	var m := PHAI_ * h.x + TREN * h.dot(TREN)
	return m.normalized() if m.length() > 0.05 else PHAI_


func _ngang(d: Vector3) -> Vector3:
	return TREN * d.x - PHAI_ * d.dot(TREN)


func _xoay(d: Vector3, g: float) -> Vector3:
	return d * cos(g) + _ngang(d) * sin(g)


func _huong_man(g: float) -> Vector3:
	return PHAI_ * cos(g) + TREN * sin(g)


func _dia(c: Vector3, r: float, m: float, gan: float, tan := 0.0) -> void:
	if r > 0.4:
		_doan(c, c, r * 2.0, r * 2.0, m, m, gan, minf(tan, 0.98))


## Chất lỏng: các dòng nhựa liền nhau. ds: [[đầu a, đầu b, bán kính a, bán kính b], ...]; viền sẫm nằm dưới mọi dòng, rồi thân, rồi vệt sáng mảnh chạy dọc mép trên.
func _long(ds: Array, gan := 0.2, tan := 0.0) -> void:
	for x: Array in ds:
		_doan(x[0], x[1], x[2] * 2.0 + 2.6, x[3] * 2.0 + 2.6, 5, 5, gan, tan)
	for x: Array in ds:
		_doan(x[0], x[1], x[2] * 2.0, x[3] * 2.0, 3, 3, gan + 0.06, tan)
	for x: Array in ds:
		if maxf(x[2], x[3]) > 1.7:
			_doan(x[0] + TREN * x[2] * 0.34 * OO, x[1] + TREN * x[3] * 0.34 * OO, x[2] * 1.05, x[3] * 1.05, 2, 2, gan + 0.1, tan)
	for x: Array in ds:
		if x[3] > 2.6:
			var c: Vector3 = x[1] + (TREN * 0.45 - PHAI_ * 0.3) * x[3] * OO
			_doan(c, c + PHAI_ * x[3] * 0.4 * OO, 1.6, 1.0, 0, 0, gan + 0.14, tan)


## Sợi nhựa trơn liền một dải (không chia đốt). ds: [[đầu, đuôi, bán kính đầu, bán kính đuôi], ...]
func _soi(ds: Array, gan: float) -> void:
	for lop: Array in [[2.0, 2.6, 5, 0.0, 0.0], [2.0, 0.0, 3, 0.05, 0.0], [1.0, 0.0, 2, 0.09, 0.3], [0.32, 0.4, 0, 0.12, 0.5]]:
		for x: Array in ds:
			_doan(x[0] + TREN * x[2] * lop[4] * OO, x[1] + TREN * x[3] * lop[4] * OO, x[2] * lop[0] + lop[1], x[3] * lop[0] + lop[1], lop[2], lop[2], gan + lop[3])


# ---------------------------------------------------------------- gọi từ chiêu

## Mũi tên `so` đang ở p, bay theo h. bong = 0: tên bay dày đặc, chỉ kéo một vệt nhựa, không rải giọt.
func bay(so: int, p: Vector3, h: Vector3, o := VUA, _day := 5.0, _dai := 0.16, bong := 2, _may_tia := 0.35) -> void:
	mui_[so] = {"p": p, "h": h, "o": o, "luc": t, "bong": 0}
	var lon := o == LON
	if bong == 0 and not lon:
		_soi([[p - h * 2.6, p - h * 0.7, 0.4, 1.7]], 0.05)
		return
	if absf(h.y) > 0.4:      # vút lên trời, rơi từ trời xuống: rải giọt thì rớt lộp bộp mãi
		_long([[p - h * 2.4, p - h * 1.1, 0.5, 2.2]], 0.05)
		return
	if not qua.has(so):
		qua[so] = p + h * (1.7 if lon else 0.9)      # rải từ đầu cung trở đi, không đè lên người
	while (p - qua[so]).dot(h) > 0.42:
		qua[so] += h * 0.42
		var c: Vector3 = qua[so] - h * (1.6 if lon else 0.8)
		giot_.append([t, c + Vector3(0, randf_range(-0.04, 0.04), 0), h * randf_range(1.0, 3.0) + Vector3(0, randf_range(0.0, 1.3), 0), randf_range(1.0, 2.0) * (1.5 if lon else 1.0), 0.07])


## Nhựa gom về đầu mũi tên trong `giay` giây.
func tu(p: Vector3, h: Vector3, giay: float, co := 1.0) -> void:
	gom_.append([t, p + h * 0.9, giay, co, randf() * TAU])


## Buông tên: chớp ở đầu cung, giọt nhựa văng tới.
func buong(p: Vector3, h: Vector3, manh := 1.0) -> void:
	sao(p + h * 0.7 + MAY * 0.4, 0.42 * manh, 4, 0.08)
	for i in int(7 * manh):
		tia(p + h * 0.6, h * randf_range(4.0, 11.0) * manh + Vector3(randf_range(-1.2, 1.2), randf_range(-0.8, 2.2), randf_range(-1.0, 1.0)), randf_range(0.2, 0.45), randf())
	for i in int(4 * manh):
		giot_.append([t, p + h * 0.7, h * randf_range(2.0, 6.0) + Vector3(0, randf_range(0.5, 3.0), randf_range(-0.6, 0.6)), randf_range(1.5, 2.6), 0.07])


## Nhựa bắn toé chỗ trúng, `manh` từ 0,3 tới 2.
func toe_nhua(q: Node3D, h: Vector3, manh: float) -> void:
	toe_.append([t, q.position + Vector3(0, 0.95 + q.cao, 0.3), _man(h), manh, 0.18 + 0.1 * manh, randf() * 99.0])


## Con quái dính nhựa. n = 1..4: phủ dần theo số mũi trúng; 5: mũi chốt, phủ kín, dưới chân thành hố; 6: phủ kín mà không mở hố.
## Phủ kín rồi thì nhựa ăn mòn trong LAU giây, bốc hơi độc. toe: cỡ vết bắn toé, 0 là không có, âm là tính theo n.
func trung_doc(q: Node3D, h: Vector3, n: int, toe := -1.0) -> void:
	var p := q.position + Vector3(0, 0.95 + q.cao, 0.3)
	var m := mini(n, 4)
	nhat_cua.append([t, p, h * (1.4 if n == 5 else 0.7)])
	if toe != 0.0:
		var to := toe if toe > 0.0 else 2.3 if n == 5 else 0.75 + 0.1 * m
		toe_.append([t, p, _man(h), to, 0.42 if n == 5 else 0.24, randf() * 99.0])
	if n == 5:
		sao(p + MAY * 0.4, 0.8, 8, 0.1)
		for i in 11:
			giot_.append([t, p, h.rotated(Vector3.UP, randf_range(-0.52, 0.52)) * randf_range(4.0, 10.5) + Vector3(0, randf_range(1.5, 6.5), 0), randf_range(1.8, 4.0), 0.13])
		for i in 10:
			giot_.append([t, p, Vector3(randf_range(-5, 5), randf_range(2.0, 7.0), randf_range(-1.5, 1.5)), randf_range(1.6, 3.2), 0.08])
		ho(q.position, 1.5)
	else:
		for i in 4:
			giot_.append([t, p, h * randf_range(1.0, 4.5) + Vector3(randf_range(-1, 1), randf_range(1.0, 4.0), randf_range(-0.8, 0.8)), randf_range(1.6, 3.0), 0.09])
	if not phu_.has(q):
		var vl := ShaderMaterial.new()
		vl.shader = PHU
		vl.set_shader_parameter("mau_rieng", mau_)
		phu_[q] = {"n": m, "luc": t, "cuoi": -1.0, "tren": 0.5, "duoi": 0.5, "an": 0.0, "vl": vl, "nhip": 0.0}
	phu_[q].n = m
	phu_[q].luc = t
	if n >= 5:
		phu_[q].cuoi = t


## Hố ăn mòn trên đất, bán kính r mét. nhanh > 0: toác ra hết cỡ trong bấy nhiêu giây, không thì loang từ từ.
func ho(p: Vector3, r: float, nhanh := 0.0) -> void:
	var d := _tam_vung(MatCao.san(p), r)
	d.vl.set_shader_parameter("hut", 1.0)
	d.vl.set_shader_parameter("soi", 0.3)
	d["nhanh"] = nhanh
	ho_.append(d)
	if ho_.size() > NHIEU_HO:      # đông quái quá thì hố cũ nhất cạn sớm
		ho_[0].luc = minf(ho_[0].luc, t - LAU)


func _tam_vung(p: Vector3, r: float) -> Dictionary:
	var m := MeshInstance3D.new()
	var l := PlaneMesh.new()
	l.size = Vector2(r * 3.6, r * 3.6)
	m.mesh = l
	var vl := ShaderMaterial.new()
	vl.shader = VUNG
	vl.set_shader_parameter("mau_rieng", mau_)
	vl.set_shader_parameter("goc", Vector2(p.x, p.z))
	vl.set_shader_parameter("r0", r / OO)
	vl.set_shader_parameter("gieo", randf() * 20.0)
	vl.set_shader_parameter("soi", 0.0)
	m.material_override = vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	nguoi.tran.add_child(m)
	m.position = p + Vector3(0, 0.03, 0)
	m.set_instance_shader_parameter("dat", MatCao.cao_tai(p.x, p.z))
	return {"m": m, "vl": vl, "luc": t, "r": r}


func no_nhua(p: Vector3, h: Vector3, manh: float) -> void:
	toe_.append([t, p, TREN if manh < 2.0 else _man(h), manh, 0.36, randf() * 99.0])
	sao(p + MAY * 0.4, 0.42 * manh, 8, 0.1)
	for i in int(5 * manh):
		var g := TAU * i / int(5 * manh) + randf() * 0.3
		giot_.append([t, p, PHAI_ * cos(g) * randf_range(3.0, 5.5) + Vector3(0, sin(g) * 3.4 + 2.6, 0), randf_range(1.8, 3.2), 0.11])
	for i in int(3 * manh):
		hoi_.append([t + 0.05 + randf() * 0.25, p + PHAI_ * randf_range(-0.5, 0.5) * manh, randf_range(0.9, 1.8), randf() * TAU, randf_range(0.8, 1.2), randf_range(6.0, 9.0)])


## Cú nổ lớn: toé đều ba phía, không dồn một bên.
func no_to(p: Vector3, k: float) -> void:
	toe_.append([t, p, TREN, 1.8 * k, 0.4, randf() * 99.0])
	for x: float in [-1.0, 1.0]:
		toe_.append([t, p, (PHAI_ * x + TREN * 0.25).normalized(), 1.35 * k, 0.36, randf() * 99.0])
	sao(p + MAY * 0.4, 1.0 * k, 8, 0.12)
	for i in 16:
		var g := TAU * i / 16.0 + randf() * 0.3
		giot_.append([t, p, PHAI_ * cos(g) * randf_range(3.0, 6.5) * k + Vector3(0, sin(g) * 3.5 + 3.4, 0), randf_range(1.8, 3.2), 0.11])
	for i in 7:
		hoi_.append([t + 0.05 + randf() * 0.25, p + PHAI_ * randf_range(-1.2, 1.2) * k, randf_range(0.9, 1.8), randf() * TAU, randf_range(0.9, 1.3), randf_range(7.0, 10.0)])


## Cột nhựa phụt lên từ c, `tre` giây nữa mới phụt.
func cot(c: Vector3, v: float, nghieng := 0.0, tre := 0.0) -> void:
	cot_.append([t + tre, c, v, nghieng, false])


## Vụn thân tên văng ra.
func vun_go(p: Vector3, so: int) -> void:
	for i in so:
		var g := TAU * i / so + randf() * 0.6
		vo_.append([t, p + _huong_man(g) * 0.12, PHAI_ * cos(g) * randf_range(2.5, 6.5) + Vector3(0, sin(g) * 2.5 + randf_range(2.5, 5.5), 0), randf() * TAU, randf_range(-18, 18), randf_range(7.0, 13.0), randf_range(0.45, 0.75)])


## Chiêu 2: ba mũi tên cắm trên con quái (q = null: một mũi cắm xuống đất ở p), nhựa dâng dọc thân, `no` giây nữa thì nổ.
func chum_ten(q: Node3D, p: Vector3, h: Vector3, no: float) -> void:
	chum_.append({"q": q, "p": p, "dat": q == null, "h": h, "luc": t, "no": t + no, "lech": Vector2(randf_range(-0.35, 0.35), randf_range(-0.1, 0.5))})


## Chiêu 4: một mũi từ trời cắm xuống, đứng đó tới lúc nổ. trong: cắm đất trống, lúc nổ thành cột nhựa; cắm trúng quái thì nổ cùng con quái.
func cam_dat(p: Vector3, h: Vector3, toi_no: float, trong: bool) -> void:
	cam_lai(p, h, VUA, toi_no)
	if trong:
		cam4.append(p)
	toe_.append([t, p + Vector3(0, 0.1, 0.05), TREN, 0.62, 0.2, randf() * 99.0])


## Chiêu 4: mọi mũi trên đất hoá cột nhựa, từ ngoài dồn vào giữa.
func no_cam(c: Vector3) -> void:
	for p: Vector3 in cam4:
		var xa := Vector2(p.x - c.x, p.z - c.z).length()
		cot(p, randf_range(9.5, 13.0) - 1.2 * xa, clampf((p.x - c.x) * 0.08, -0.25, 0.25), 0.07 * maxf(3.0 - xa, 0.0))
		vun_go(p + Vector3(0, 0.6, 0.1), 2)
	cam4.clear()


# ---------------------------------------------------------------- mỗi khung

func _ve_luon(delta: float) -> void:
	super(delta)
	if not is_instance_valid(nguoi) or is_queued_for_deletion():
		return
	ra += delta
	var nhat := ra > 0.11
	if nhat:
		ra = 0.0
	_ve_gom()
	_ve_giot()
	_ve_dom()
	_ve_toe()
	_ve_ho(nhat)
	_ve_phu(delta, nhat)
	_ve_cot()
	_ve_hoi()
	_ve_chum()
	_ve_vo()
	_ve_dan()


func _ve_gom() -> void:
	for x: Array in gom_:
		var k: float = (t - x[0]) / x[2]
		var ds: Array = []
		for i in 7:
			var ki := clampf(k * 1.3 - 0.05 * i, 0.0, 1.0)
			var u := _huong_man(x[4] + TAU * i / 7.0)
			if ki < 1.0:
				ds.append([x[1] + u * 1.1 * x[3] * (1.0 - pow(maxf(ki - 0.22, 0.0), 2.0)), x[1] + u * 1.1 * x[3] * (1.0 - ki * ki), 0.6, 1.2 + 1.2 * ki])
		ds.append([x[1], x[1] - PHAI_ * 0.05, 4.0 * x[3] * k, 3.0 * x[3] * k])
		_long(ds, 0.3)
	gom_ = gom_.filter(func(x: Array) -> bool: return t - x[0] < x[2])


func _cho_giot(x: Array, e: float) -> Vector3:
	return x[1] + x[2] * e + Vector3(0, -0.5 * ROI * e * e, 0)


## Giọt: thân kéo thành dây theo đường bay; chạm đất thì thành đốm.
func _ve_giot() -> void:
	var con: Array = []
	var ds: Array = []
	for x: Array in giot_:
		var e: float = t - x[0]
		var c: Vector3 = _cho_giot(x, e)
		var san: float = MatCao.cao_tai(c.x, c.z)
		if c.y < san + 0.05 and e > 0.03:
			if x[3] > 2.1:
				rot_.append([Vector3(c.x, san + 0.03, c.z), x[3]])
			if x[3] > 3.0:
				for i in 3:
					con.append([t, Vector3(c.x, san + 0.1, c.z), Vector3(randf_range(-1.8, 1.8), randf_range(1.2, 2.6), 0), 1.4, 0.03])
			continue
		con.append(x)
		var a: Vector3 = _cho_giot(x, maxf(e - x[4], 0.0))
		var m_: Vector3 = _cho_giot(x, maxf(e - x[4] * 0.45, 0.0))
		ds.append([a, m_, 0.5, x[3] * 0.42])
		ds.append([m_, c, x[3] * 0.42, x[3]])
	giot_ = con
	_long(ds, 0.12)


## Đốm nhỏ cũng là vũng nhựa thật, chỉ bé hơn; rớt trúng hố thì hoà vào luôn.
func _ve_dom() -> void:
	for x: Array in rot_:
		var bo_ := dom_.size() > 15 or ho_.any(func(h: Dictionary) -> bool: return Vector2(x[0].x - h.m.position.x, x[0].z - h.m.position.z).length() < h.r)
		if not bo_:
			var d := _tam_vung(x[0], 0.187 + 0.0167 * x[1] + randf() * 0.10)
			d["giay"] = randf_range(1.0, 1.7)
			dom_.append(d)
	rot_.clear()
	for d: Dictionary in dom_:
		var k: float = (t - d.luc) / d.giay
		d.vl.set_shader_parameter("mo", 1.0 - pow(1.0 - minf(k * 6.0, 1.0), 3.0))
		d.vl.set_shader_parameter("gio", t)
		d.vl.set_shader_parameter("can", smoothstep(0.6, 1.0, k))
		if k >= 1.0:
			d.m.queue_free()
	dom_ = dom_.filter(func(d: Dictionary) -> bool: return t - d.luc < d.giay)


func _ve_toe() -> void:
	for x: Array in toe_:
		var k: float = (t - x[0]) / x[4]
		var mo := 1.0 - pow(1.0 - minf(k * 1.7, 1.0), 3.0)
		var co := 1.0 - clampf((k - 0.45) / 0.55, 0.0, 1.0)
		var ts: Array = [[x[1] - x[2] * 0.12 * x[3], x[1] + x[2] * 0.2 * x[3], 6.0 * x[3] * co, 4.0 * x[3] * co]]
		for i in 13:
			var a: float = fposmod(sin(x[5] + i * 12.9) * 437.5, 1.0)
			var b: float = fposmod(sin(x[5] + i * 78.2) * 137.5, 1.0)
			var g := lerpf(-2.7, 2.7, (i + a * 0.8) / 13.0)
			var dai: float = x[3] * (0.28 + 0.45 * b * b + 0.85 * pow(maxf(cos(g), 0.0), 2.0)) * mo
			var d := _xoay(x[2], g)
			var goc: Vector3 = x[1] + d * dai * 0.75 * (1.0 - co)
			var giua: Vector3 = x[1] + d * dai * 0.62 - TREN * 0.05 * k
			var ngon: Vector3 = x[1] + d * dai - TREN * 0.16 * k * x[3]
			ts.append([goc, giua, 4.2 * x[3] * co, 1.2 * co + 0.3])
			ts.append([giua, ngon, 1.2 * co + 0.3, (1.1 + 1.5 * b * minf(x[3], 1.6)) * co])
		_long(ts, 0.35)
	toe_ = toe_.filter(func(x: Array) -> bool: return t - x[0] < x[4])


func _ve_ho(nhat: bool) -> void:
	for x: Dictionary in ho_:
		var e: float = t - x.luc
		var mo := 0.5 * (1.0 - pow(1.0 - minf(e / 0.28, 1.0), 3.0)) + 0.5 * smoothstep(0.1, 1.6, e)
		if x.nhanh > 0.0:
			mo = 1.0 - pow(1.0 - clampf(e / x.nhanh, 0.0, 1.0), 3.0)
		x.vl.set_shader_parameter("mo", mo)
		x.vl.set_shader_parameter("gio", e)
		x.vl.set_shader_parameter("can", smoothstep(LAU - 0.1, LAU + 0.9, e))
		if e > LAU + 0.9:
			x.m.queue_free()
		elif nhat and e < LAU:
			hoi_.append([t, x.m.position + Vector3(randf_range(-0.8, 0.8) * x.r * mo, 0.05, randf_range(-0.6, 0.6) * x.r * mo), randf_range(0.7, 1.3), randf() * TAU, randf_range(0.8, 1.2), randf_range(4.0, 6.0)])
	ho_ = ho_.filter(func(x: Dictionary) -> bool: return t - x.luc <= LAU + 0.9)


## Chỗ nào đó trên người quái: x, y từ -1 tới 1.
func _tren_nguoi(q: Node3D, x: float, y: float) -> Vector3:
	return q.get_global_transform_interpolated().origin + Vector3(x * 0.42, (0.5 + 0.36 * y) * 1.75 + q.cao, 0.3)


## Lớp nhựa phủ đúng theo hình con quái: chảy dần xuống, tới lúc ăn mòn thì thủng lỗ chỗ, mỗi nhịp mất máu bốc một cụm hơi.
func _ve_phu(delta: float, nhat: bool) -> void:
	for q: Variant in phu_.keys():
		if not is_instance_valid(q):
			phu_.erase(q)
			continue
		var s: Dictionary = phu_[q]
		var kin: bool = s.cuoi >= 0.0
		var e: float = t - (s.cuoi if kin else s.luc)
		var tr: float = 0.6 + 0.05 * s.n
		var du: float = tr - 0.12 - 0.1 * s.n - 0.06 * e
		var an := 0.0
		if kin:
			tr = 1.25
			du = -0.3
			an = 0.36 + 0.05 * sin(e * 12.6) + 0.6 * smoothstep(LAU - 0.9, LAU, e)
		elif e > 1.2:
			tr = du - 0.2
		var k := 1.0 - exp(-delta * (9.0 if kin else 14.0))
		s.tren = lerpf(s.tren, tr, k)
		s.duoi = lerpf(s.duoi, du, k * (0.7 if kin else 1.0))
		s.an = lerpf(s.an, an, 1.0 - exp(-delta * 7.0))
		if not q.con_song() or e > (LAU + 0.25 if kin else 1.7):
			q.vl.next_pass = null
			phu_.erase(q)
			continue
		var vl: ShaderMaterial = s.vl
		q.vl.next_pass = vl
		q.vl.set_shader_parameter("bong", 0.0)      # bỏ lớp ngả xanh nhợt có sẵn, đã có nhựa thật
		vl.set_shader_parameter("anh", q.hinh.texture)
		vl.set_shader_parameter("chan", q.get_global_transform_interpolated().origin.y + q.cao)
		vl.set_shader_parameter("cao", q.so.cao)
		vl.set_shader_parameter("o_h", OO / q.so.cao)
		vl.set_shader_parameter("tren", s.tren)
		vl.set_shader_parameter("duoi", s.duoi)
		vl.set_shader_parameter("an", s.an)
		vl.set_shader_parameter("gio", t)
		if kin:
			if q.ngam_nhip < s.nhip and e > 0.2 and e < LAU - 0.1:
				_boc_hoi(q)
			if nhat and e < LAU and e > 0.2 and randf() < 0.6:
				hoi_.append([t, _tren_nguoi(q, randf_range(-0.8, 0.8), randf_range(-0.2, 1.0)), randf_range(0.7, 1.2), randf() * TAU, randf_range(0.7, 1.0), randf_range(4.5, 6.0)])
		s.nhip = q.ngam_nhip


## Mỗi lần độc ngấm mất máu.
func _boc_hoi(q: Node3D) -> void:
	for i in 5:
		hoi_.append([t + 0.035 * i, _tren_nguoi(q, randf_range(-0.8, 0.8), randf_range(-0.4, 1.0)), randf_range(1.3, 2.0), randf() * TAU, randf_range(0.8, 1.1), randf_range(6.0, 8.5)])
	for i in 9:
		tia(_tren_nguoi(q, randf_range(-1, 1), randf_range(-0.8, 0.8)), Vector3(randf_range(-1.4, 1.4), randf_range(1.5, 4.5), 0), randf_range(0.3, 0.6), randf())


func _ve_cot() -> void:
	for x: Array in cot_:
		var e: float = t - x[0]
		if e < 0.0:
			continue
		var cao: float = x[2] * e - 13.0 * e * e
		if cao < 0.0:
			x[2] = 0.0
			continue
		var day: float = clampf(1.0 - (e - 0.3) / 0.3, 0.12, 1.0)
		var ds: Array = []
		var truoc: Vector3 = x[1]
		var to: float = 0.62 + 0.5 * fposmod(x[2] * 7.3, 1.0)      # cột to cột nhỏ
		var rt := 5.0 * day * to + 1.0
		for i in 6:
			var u := (i + 1) / 6.0
			var c: Vector3 = x[1] + PHAI_ * (x[3] * u * cao + 0.04 * sin(u * 9.0 - e * 22.0)) + TREN * cao * u      # dựng theo mặt màn hình để các khúc liền nhau
			var r := lerpf(4.4, 2.0, sin(u * PI * 0.55)) * day * to + (2.4 * to if i == 5 else 0.0) + 0.5
			ds.append([truoc, c, rt, r])
			truoc = c
			rt = r
		_long(ds, 0.22)
		if not x[4] and e > x[2] / 26.0 * 0.85:      # tới đỉnh: xoè ra thành mấy giọt
			x[4] = true
			for i in 5:
				giot_.append([t + randf() * 0.05, truoc, Vector3((i - 2.0) * 1.1 + randf_range(-0.6, 0.6), randf_range(0.4, 4.0), 0), randf_range(1.8, 2.7), 0.09])
	cot_ = cot_.filter(func(x: Array) -> bool: return x[2] > 0.0)


## Hơi độc: từng cụm nhỏ tròn bốc lên, nở ra rồi tan. hoi_: [lúc, chỗ, cao, hạt giống, giây, bán kính]
func _ve_hoi() -> void:
	hoi_ = hoi_.filter(func(x: Array) -> bool: return t - x[0] < x[4])
	for lop in 3:
		for x: Array in hoi_:
			var k: float = (t - x[0]) / x[4]
			if k < 0.0:
				continue
			var r: float = lerpf(1.5, x[5], 1.0 - pow(1.0 - k, 2.0))
			var c: Vector3 = x[1] + TREN * x[2] * (1.0 - pow(1.0 - k, 1.5)) + PHAI_ * sin(x[3] + k * 4.0) * 0.14 * k
			var tan := lerpf(0.3, 0.97, pow(k, 0.8))      # hơi thì phải nhìn xuyên qua được
			match lop:
				0: _doan(c - PHAI_ * r * 0.5 * OO, c + PHAI_ * r * 0.5 * OO, r * 1.7 + 2.0, r * 1.7 + 2.0, 4, 4, 0.2, tan)
				1: _doan(c - PHAI_ * r * 0.5 * OO, c + PHAI_ * r * 0.5 * OO, r * 1.5, r * 1.7, 3, 3, 0.24, tan)
				2: _dia(c + (TREN * 0.4 - PHAI_ * 0.3) * r * OO, r * 0.45, 2, 0.28, tan)


func _ve_vo() -> void:
	for x: Array in vo_:
		var e: float = t - x[0]
		var c: Vector3 = x[1] + x[2] * e + Vector3(0, -8.0 * e * e, 0)
		var san := MatCao.cao_tai(c.x, c.z) + 0.05
		var g: float = x[3] + x[4] * e
		if c.y < san:
			c.y = san
			g = x[3]
		var d := _huong_man(g) * float(x[5]) * 0.5 * OO
		var tan := clampf((e / x[6] - 0.7) / 0.3, 0.0, 0.97)
		_doan(c - d, c + d, 4.2, 3.4, 6, 6, 0.3, tan)
		_doan(c - d, c + d, 2.0, 1.4, 15, 15, 0.33, tan)
	vo_ = vo_.filter(func(x: Array) -> bool: return t - x[0] < x[6])


func _ve_chum() -> void:
	var con: Array = []
	for x: Dictionary in chum_:
		var c: Vector3 = x.p
		if not x.dat:
			if not is_instance_valid(x.q) or not x.q.con_song():
				continue
			c = _tren_nguoi(x.q, x.lech.x, x.lech.y) + MAY * 0.2
		var k: float = (t - x.luc) / (x.no - x.luc)
		if k >= 1.0:
			no_nhua(c, PHAI_, 1.0 if x.dat else 1.5)
			vun_go(c, 5 if x.dat else 9)
			if not x.dat:      # chỉ chùm trên người quái mới để lại hố, không thì các hố chồng lên nhau rối mắt
				ho(x.q.position, 0.7)
			nguoi.tran.rung(0.1)
			continue
		con.append(x)
		var e: float = t - x.luc
		var sap := smoothstep(0.7, 1.0, k)
		for i in (1 if x.dat else 3):
			var h: Vector3 = x.h
			var p := c
			if x.dat:
				h = (h * 0.75 + Vector3(0, -1.0, 0)).normalized()
			else:
				h = h.rotated(MAY, [-0.6, 0.05, 0.55][i])      # xoè theo mặt màn hình, không mũi nào chĩa thẳng vào mắt người xem
				p += TREN * [0.14, 0.0, -0.16][i] + PHAI_ * 0.05 * (i - 1.0)
			h = h.rotated(MAY, sin(e * 55.0) * 0.12 * exp(-e * 10.0) + sin(t * 80.0 + i) * 0.05 * sap)
			_ten_tam(p, h, NHO, 0.0, k, sap, 0.34 + 0.02 * i)
	chum_ = con


## Một mũi tên tẩm nhựa. p: đầu mũi; day_ 0..1: nhựa dâng dọc thân tới đâu; sang: sắp nổ / sắp phóng thì cả thân sáng lên.
func _ten_tam(p: Vector3, h: Vector3, o: int, tan: float, day_: float, sang: float, gan: float) -> void:
	_hinh(p, h, o, false, tan, gan)
	if tan > 0.4:
		return
	var d := _man(h)
	var dai: float = [36.0, 52.0, 105.0][o] * OO
	var a: Vector3 = p - d * float([0.46, 0.62, 1.1][o])      # nhựa quấn sau đầu mũi, chừa mũi thép ra
	if day_ > 0.05:
		var b := a - d * dai * 0.62 * day_
		_doan(a, b, 6.4, 4.2, 5, 5, gan + 0.04)
		_doan(a, b, 4.0, 2.0, 3 if sang < 0.5 else 2, 3 if sang < 0.5 else 2, gan + 0.06)
		_doan(a + TREN * 0.7 * OO, b + TREN * 0.5 * OO, 1.7, 1.0, 1, 1, gan + 0.08)
	if sang > 0.0:
		_doan(p - d * 0.05, p - d * 0.30, 1.2, 5.0 * sang, 0, 0, gan + 0.10)      # mũi thép rực lên
		_doan(a, a - d * dai * 0.45 * sang, 2.4 * sang, 1.0, 1, 1, gan + 0.10)


# ---------------------------------------------------------------- đàn tên lơ lửng sau lưng (chiêu 3: 16 mũi, chiêu 5: 48 mũi)

func goi_dan(so: int, giay: float) -> void:
	dan_ = []
	for i in so:
		dan_.append(-9.0)
	dan_tu = t
	dan_het = t + giay
	dan_lui = 0.0
	dan_sang = 0.0


## Đàn tên tan ngay (hết phép, đổi người).
func tan_dan() -> void:
	dan_het = minf(dan_het, t + 0.3)


func _dan_lon() -> bool:
	return dan_.size() > 20


## [đầu mũi, hướng] của mũi thứ i: vòm cong sau lưng, mũi nào cũng chĩa về phía trước và hơi chụm lại.
func cho_dan(i: int) -> Array:
	var h: Vector3 = nguoi.nhin()
	var goc: Vector3 = nguoi.get_global_transform_interpolated().origin
	var lon := _dan_lon()
	var cot := 4 if lon else 2
	var hang := dan_.size() / cot
	var c := i % cot
	var u := (i / cot + (c % 2) * 0.5) / (hang - 0.5) * 2.0 - 1.0
	var nhun := 0.05 * sin(t * 3.2 + i * 1.9)
	if absf(h.x) > 0.5:
		var lui := (1.45 if lon else 1.5) + c * (0.95 if lon else 0.75) - u * u * (0.75 if lon else 0.45) + dan_lui
		var y := (2.4 + u * 2.15) if lon else (1.95 + u * 1.5)
		return [goc - h * lui + Vector3(0, y + nhun, -0.2 - 0.04 * c), (h + Vector3(0, -u * 0.20, 0)).normalized()]
	var d := _man(h)
	var n := _ngang(d)
	var a := u * 1.45
	var r := (1.65 if lon else 1.35) + c * (0.62 if lon else 0.5)
	var p := goc + Vector3(0, 1.3, 0) - d * (cos(a) * r * 0.85 + dan_lui) + n * (sin(a) * r * 1.15) + TREN * nhun
	return [p + MAY * (2.8 if h.z < 0.0 else -0.3), h]


## Lấy một mũi trong đàn bắn đi. Trả về chỗ xuất phát.
func lay_dan(i: int) -> Vector3:
	dan_[i] = t
	return cho_dan(i)[0]


func _ve_dan() -> void:
	if dan_.is_empty():
		return
	if t > dan_het or nguoi.bo_hinh != bo or nguoi.mau <= 0.0:
		dan_ = []
		return
	var tat := clampf(1.0 - (dan_het - t) / 0.35, 0.0, 1.0)
	for i in dan_.size():
		var moc: float = maxf(dan_tu + 0.012 * (i * 7 % dan_.size()), dan_[i] + 0.10)
		var tan := maxf(clampf(1.0 - (t - moc) / 0.14, 0.0, 1.0), tat)
		if tan < 1.0:
			var x := cho_dan(i)
			_ten_tam(x[0] - x[1] * 0.9 * tan * tan, x[1], NHO, tan, 0.28 + 0.5 * dan_sang, dan_sang, -0.35)
