extends Node3D
## Mòng biển đuôi đen. Chim bay luôn chúi đầu theo đúng hướng đang đi, nghiêng mình khi lượn vòng, vỗ chừng 2,5 nhịp mỗi giây
## để lấy độ cao rồi xoè cánh lướt xuống. Chim đậu ngoái đầu rỉa lông; người tới gần thì vụt bay, vắng người lại đáp xuống.

const Bien := preload("res://canh/mat_bien.gd")
@export var luoi: Mesh
@export var chat: ShaderMaterial
@export var anh_dau: Texture2D
@export var khung_dau := 8
## Vùng lượn của từng con: Vector4(x, độ cao, z, bán kính).
@export var vung: Array[Vector4] = []
## Chỗ đậu: Vector3(x, y mặt đậu, z). Mỗi chỗ một con.
@export var cho_dau: PackedVector3Array = []
@export var nhan_vat: NodePath = ^"../NhanVat"
var chim: Array = []
var rng := RandomNumberGenerator.new()
var nv: Node3D
var t := 0.0


func _ready() -> void:
	rng.seed = 77
	nv = get_node_or_null(nhan_vat)
	for v in vung:
		var g := rng.randf() * TAU
		_them(Vector3(v.x + cos(g) * v.w, v.y, v.z + sin(g) * v.w * 0.6), v, Vector3.INF)
	for d in cho_dau:
		_them(d, Vector4(d.x, 6.4, d.z - 3.0, 9.0), d)


func _them(p: Vector3, v: Vector4, d: Vector3) -> void:
	var m := MeshInstance3D.new()
	m.mesh = luoi
	m.material_override = chat
	m.extra_cull_margin = 1.0
	add_child(m)
	var c := {"m": m, "s": null, "p": p, "v": v, "dau": d, "dang": d != Vector3.INF, "goc": rng.randf() * TAU, "quay": 0.0, "vy": 0.0, "toc": 6.0,
		"pha": rng.randf() * TAU, "vo": 0.0, "muon_vo": false, "dem": rng.randf_range(0.5, 2.5), "dich": Vector2(v.x, v.z), "doi": 0.0, "bay_lau": 0.0, "ve": false,
		"nhip": rng.randf_range(2.35, 2.75), "khung": rng.randf() * 20.0}
	if d != Vector3.INF:
		var s := Sprite3D.new()
		s.texture = anh_dau
		s.hframes = khung_dau
		s.pixel_size = 0.026
		s.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.shaded = true
		s.offset = Vector2(0, anh_dau.get_height() * 0.5)
		s.flip_h = rng.randf() < 0.5
		s.position = d
		add_child(s)
		c.s = s
		m.visible = false
	chim.append(c)


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	t += delta
	for c in chim:
		if c.dang:
			_dung(c, delta)
		else:
			_bay(c, delta)


func _dung(c: Dictionary, delta: float) -> void:
	# đứng yên phần lớn thời gian, thỉnh thoảng ngoái đầu rỉa lông
	c.khung += delta
	var k := fmod(c.khung, 7.5)
	(c.s as Sprite3D).frame = int(k / 0.22) % khung_dau if k < khung_dau * 0.22 else 0
	if nv and nv.global_position.distance_to(c.dau) < 3.4 + absf(c.dau.y - nv.global_position.y) * 0.5:
		var xa: Vector3 = c.dau - nv.global_position
		c.dang = false
		c.ve = false
		c.bay_lau = 0.0
		c.p = c.dau + Vector3(0, 0.35, 0)
		c.goc = atan2(xa.z - 1.5, xa.x)
		c.vy = 2.6
		c.toc = 3.2
		c.vo = 1.0
		c.muon_vo = true
		c.dem = 2.0
		c.s.visible = false
		c.m.visible = true


func _bay(c: Dictionary, delta: float) -> void:
	var p: Vector3 = c.p
	var v: Vector4 = c.v
	c.bay_lau += delta
	# điểm muốn tới: đổi vài giây một lần quanh vùng lượn
	c.doi -= delta
	if c.doi <= 0.0 or Vector2(p.x, p.z).distance_to(c.dich) < 2.0:
		c.doi = rng.randf_range(3.5, 7.0)
		var g := rng.randf() * TAU
		var r := v.w * rng.randf_range(0.45, 1.0)
		c.dich = Vector2(v.x + cos(g) * r, v.z + sin(g) * r * 0.7)
	if c.dau != Vector3.INF and c.bay_lau > 16.0 and (nv == null or nv.global_position.distance_to(c.dau) > 8.0):
		c.ve = true
	var cao_muon := v.y + sin(t * 0.23 + v.x) * 1.1
	var xa_dau := 99.0
	if c.ve:
		c.dich = Vector2(c.dau.x, c.dau.z)
		xa_dau = Vector2(p.x, p.z).distance_to(c.dich)
		cao_muon = c.dau.y + 0.2 + minf(xa_dau * 0.45, 5.0)
		if xa_dau < 0.55 and absf(p.y - c.dau.y) < 0.9:
			c.dang = true
			c.ve = false
			c.s.visible = true
			c.s.flip_h = cos(c.goc) < 0.0
			c.m.visible = false
			c.khung = 2.0
			return
	# bẻ lái mềm: tốc độ quay đổi từ từ, không quay ngoắt
	var lech := wrapf(atan2(c.dich.y - p.z, c.dich.x - p.x) - c.goc, -PI, PI)
	var quay_toi_da := 1.05 if xa_dau > 6.0 else 3.2
	c.quay = lerpf(c.quay, clampf(lech * 1.3, -quay_toi_da, quay_toi_da), 1.0 - exp(-2.6 * delta))
	c.goc = wrapf(c.goc + c.quay * delta, -PI, PI)
	# vỗ cánh khi thiếu độ cao, đủ rồi thì lướt
	c.dem -= delta
	if c.dem <= 0.0:
		c.muon_vo = p.y < cao_muon + (0.25 if c.muon_vo else -0.35)
		c.dem = rng.randf_range(1.2, 2.4) if c.muon_vo else rng.randf_range(1.4, 3.6)
	var dap: bool = xa_dau < 3.0
	if dap or p.y < cao_muon - 1.6:
		c.muon_vo = true
	c.vo = move_toward(c.vo, 1.0 if c.muon_vo else 0.0, delta * 3.2)
	c.pha += delta * TAU * c.nhip * lerpf(0.55, 1.35 if dap else 1.0, c.vo)
	var vy := clampf((cao_muon - p.y) * 0.9, -1.6, 2.2) if c.muon_vo else -0.42 + 0.22 * sin(t * 0.8 + c.nhip * 9.0)
	c.vy = lerpf(c.vy, vy, 1.0 - exp(-2.2 * delta))
	var toc_muon := 5.6 if c.muon_vo else 6.6
	if c.ve:
		toc_muon = clampf(xa_dau * 1.1, 1.0, 5.6)
	c.toc = lerpf(c.toc, toc_muon, 1.0 - exp(-1.6 * delta))
	var di := Vector3(cos(c.goc) * c.toc, c.vy, sin(c.goc) * c.toc)
	p += di * delta
	c.p = p
	# đầu theo đúng hướng bay, nghiêng cánh vào phía trong vòng lượn, thân nhún ngược nhịp cánh
	var truoc := Vector3(di.x, di.y * 0.55 + (c.toc * 0.5 if dap else 0.0), di.z).normalized()
	var b := Basis.looking_at(truoc, Vector3.UP)
	b = b * Basis(Vector3(0, 0, 1), clampf(-c.quay * 0.62, -0.75, 0.75))
	var m: MeshInstance3D = c.m
	m.transform = Transform3D(b, p + Vector3(0, -sin(c.pha) * 0.075 * c.vo, 0))
	m.set_instance_shader_parameter("pha", c.pha)
	m.set_instance_shader_parameter("vo", c.vo)
