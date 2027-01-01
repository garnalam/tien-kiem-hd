extends Node3D
## Phái Rìu, lối chơi DỰNG ĐÁ (Thạch Sơn Phái: "Tường còn thì nhà còn". Nghiêm Thạch chẻ đá, Kiều Mãn giậm cho đất trồi lên): chiêu nào cũng để lại cột đá đứng quanh mình.
## Cột còn đứng gần thì đỡ bớt sát thương cho người. Đòn J, K bổ trúng cột thì cột nứt rồi vỡ: đá văng trúng quái quanh đó, người được thêm một lớp khiên.
## Để yên thì cột đứng T_COT giây rồi lún xuống đất. Sống theo người (nhan_vat.gd tạo khi bộ chiêu có "dung_da"); chieu_moi_riu_ban3.gd gọi dung(), vo_het(), vo().
## Hình: cot_da.png (tools/ve_cot_da.py): 3 dáng x 5 nấc: nhú, lên nửa, đứng, nứt, sắp vỡ.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TV := preload("res://nhan_vat/tu_vi.gd")
const T_COT := 12.0
const TOI_DA := 8
const GAN := 5.0             # cột trong vòng này thì che được cho người
const DO_MOI := 0.05         # mỗi cột đỡ bớt bấy nhiêu phần sát thương
const DO_NHIEU := 0.3
const NO_R := 2.1            # cột vỡ văng xa
const NO_NHAN := 0.95        # gấp mấy sức đánh; con đã trúng một cột vừa vỡ thì cột sau chỉ còn một nửa
const KHIEN := 0.035         # một cột vỡ: khiên bằng bấy nhiêu phần máu tối đa
const TAM_CHEM := 3.0

var nguoi: CharacterBody3D
var tran: Node3D:
	get: return nguoi.tran if is_instance_valid(nguoi) else null
var cot: Array[Dictionary] = []      # {p, sinh, het, nut, s, xuong}
var t := 0.0
var lan := 0
var vua_no := {}             # quái -> lúc trúng đá văng gần nhất


func _ready() -> void:
	top_level = true
	global_transform = Transform3D.IDENTITY
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF


func _sat() -> float:
	return float(TV.chi_so()[nguoi.loai_dam(0)]) * nguoi.he_sat


func _phang(v: Vector3) -> Vector3:
	return Vector3(v.x, 0, v.z)


# ---------------------------------------------------------------- dựng

## Một cột đá trồi lên ở p sau `tre` giây. Chỗ đã có cột thì cột cũ lành lại, khỏi mọc chồng.
func dung(p: Vector3, tre := 0.0) -> void:
	for c in cot:
		if c.xuong < 0.0 and _phang(c.p - p).length() < 0.8:
			c.het = t + tre + T_COT
			c.nut = 0
			return
	if so_cot() >= TOI_DA:      # nhiều quá thì cột già nhất lún xuống
		for c in cot:
			if c.xuong < 0.0:
				c.xuong = t
				break
	lan += 1
	var s := DUNG_HINH.tao("cot_da", 3, 5, false)
	s.material_override.set_shader_parameter("phat", 0.95)
	s.frame = lan % 3
	s.offset.y = 64.0 - 36.0
	s.flip_h = lan % 2 == 0
	s.scale *= [1.0, 0.92, 1.06, 0.96][lan % 4]
	s.position = MatCao.san(p) + Vector3(0, 0.0, 0.02)
	s.visible = false
	add_child(s)
	DUNG_HINH.nen(s, s.position.y)
	cot.append({"p": s.position, "sinh": t + tre, "het": t + tre + T_COT, "nut": 0, "s": s, "xuong": -1.0, "bui": false, "lac": 0.0})


func so_cot() -> int:
	return cot.filter(func(c: Dictionary) -> bool: return c.xuong < 0.0).size()


## Mấy cột đang đứng trong vòng r quanh p.
func gan(p: Vector3, r: float) -> Array:
	return cot.filter(func(c: Dictionary) -> bool: return c.xuong < 0.0 and t >= c.sinh and _phang(c.p - p).length() <= r)


func do_don(luong: float) -> float:
	var n := gan(nguoi.position, GAN).size()
	if n == 0:
		return luong
	for c: Dictionary in gan(nguoi.position, GAN):
		c.lac = 0.25
	return luong * (1.0 - minf(DO_MOI * n, DO_NHIEU))


# ---------------------------------------------------------------- vỡ

## Nhát J, K vừa vung tới. Hai nhát đầu làm nứt, nhát bổ hay hất thì vỡ luôn.
func chem(n: Vector3, don: int) -> void:
	for c: Dictionary in gan(nguoi.position, TAM_CHEM):
		var v := _phang(c.p - nguoi.position)
		if v.length() > 0.9 and v.normalized().dot(n) < 0.35:
			continue
		c.nut += 1 if don < 2 else 3
		c.lac = 0.3
		if c.nut >= 3:
			vo(c)
		else:
			_manh(c.p + Vector3(0, 1.0, 0.2), 3, 0.7)


## Cột vỡ tung: đá văng trúng quái quanh đó, người dày thêm một lớp khiên. toi: đá bay dồn về chỗ này (chiêu 5), không thì văng tại chỗ.
func vo(c: Dictionary, nhan := NO_NHAN, r := NO_R) -> void:
	if not c in cot:
		return
	_bo(c)
	var p: Vector3 = c.p
	tran.rung(0.18)
	tran.bui(p)
	_manh(p + Vector3(0, 0.9, 0.2), 13, 1.7)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song() or _phang(q.position - p).length() - float(q.so.get("than", 0.4)) + 0.4 > r:
			continue
		var he := 0.5 if t - float(vua_no.get(q.get_instance_id(), -9.0)) < 0.6 else 1.0
		vua_no[q.get_instance_id()] = t
		var v := _phang(q.position - p)
		q.trung_don(_sat() * nhan * he * randf_range(0.92, 1.08), (v.normalized() if v.length() > 0.2 else Vector3.ZERO) * 3.0, true, "tho")
	nguoi.them_khien(nguoi.mau_toi_da * KHIEN, 6.0)


## Bỏ cột đi, không nổ (chiêu 5 tự lo phần nổ). Trả về chỗ cột.
func lay(c: Dictionary) -> Vector3:
	_bo(c)
	_manh(c.p + Vector3(0, 0.9, 0.2), 5, 1.0)
	return c.p


func _bo(c: Dictionary) -> void:
	cot.erase(c)
	if is_instance_valid(c.s):
		c.s.queue_free()


## Mảnh đá văng ra rồi rơi xuống đất.
func _manh(p: Vector3, n: int, xa: float) -> void:
	for i in n:
		var s := DUNG_HINH.tao("kn_dan_da", 6, 1, false)
		s.material_override.set_shader_parameter("phat", 0.95)
		s.frame = randi() % 6
		s.scale *= randf_range(0.3, 0.62)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.position = p + Vector3(randf_range(-0.3, 0.3), randf_range(-0.6, 0.6), 0)
		tran.add_child(s)
		var g := randf() * TAU
		var den := Vector3(cos(g), 0, sin(g) * 0.7) * xa * randf_range(0.6, 1.3)
		var tu := s.position
		var dat := MatCao.san(p + den).y + 0.12
		var xoay := randf_range(-9.0, 9.0)
		var len_ := randf_range(0.5, 1.3)
		var tw := s.create_tween()
		tw.tween_method(func(u: float) -> void:
			s.position = Vector3(tu.x + den.x * u, lerpf(tu.y, dat, u * u) + len_ * sin(PI * u), tu.z + den.z * u)
			s.rotation.z = xoay * u, 0.0, 1.0, randf_range(0.38, 0.55))
		tw.tween_interval(0.15)
		tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.2)
		tw.tween_callback(s.queue_free)


func tan_het() -> void:
	for c in cot.duplicate():
		_bo(c)


# ---------------------------------------------------------------- mỗi nhịp

func _physics_process(delta: float) -> void:
	t += delta
	if not is_instance_valid(tran) or nguoi.mau <= 0.0:
		tan_het()
		return
	for c in cot.duplicate():
		var s: Sprite3D = c.s
		if t < c.sinh:
			continue
		if not c.bui:
			c.bui = true
			s.visible = true
			tran.bui(c.p)
		if c.xuong < 0.0 and (t > c.het or _phang(c.p - nguoi.position).length() > 25.0):
			c.xuong = t
			tran.bui(c.p)
		var hang := 2 + mini(c.nut, 2)
		if c.xuong >= 0.0:      # lún xuống
			var u: float = (t - c.xuong) / 0.4
			if u >= 1.0:
				_bo(c)
				continue
			hang = 1 if u < 0.5 else 0
		elif t - c.sinh < 0.12:
			hang = 0 if t - c.sinh < 0.05 else 1
		s.frame = hang * 3 + s.frame % 3
		c.lac = maxf(c.lac - delta, 0.0)
		var nay := sin(clampf((t - c.sinh) / 0.22, 0.0, 1.0) * PI) * 0.12      # trồi quá đà rồi ngồi xuống
		s.position = c.p + Vector3(sin(t * 70.0) * 0.05 if c.lac > 0.0 else 0.0, nay, 0)
