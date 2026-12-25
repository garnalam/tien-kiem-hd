extends Node3D
## Vài con chim bay ngang trời qua chỗ người chơi, bay thẳng, đầu luôn hướng theo đường bay; bay hết tầm nhìn thì nghỉ một lúc rồi có đàn khác.
## Ảnh cùng khuôn với chim_se.gd: ô 56 x 48, chim quay mặt sang trái, khung 4 trở đi vỗ cánh.

const RONG := 56
@export var anh: Texture2D
@export var so := 3
@export var ti := 0.5
@export var cao := 9.2          # cao hơn mọi nóc nhà trong trại (8,5)
## Nghỉ bao lâu giữa hai lượt bay (giây).
@export var nghi := Vector2(9.0, 20.0)
const TAM := 27.0
var con: Array = []
var rng := RandomNumberGenerator.new()
var cho := 3.0
var x := 0.0
var goc := Vector3.ZERO
var huong := 1.0
var bay := false
var t := 0.0


func _ready() -> void:
	rng.randomize()
	var loang := GradientTexture2D.new()
	var gr := Gradient.new()
	gr.colors = PackedColorArray([Color(0.10, 0.06, 0.12, 0.30), Color(0.10, 0.06, 0.12, 0.0)])
	loang.gradient = gr
	loang.fill = GradientTexture2D.FILL_RADIAL
	loang.fill_from = Vector2(0.5, 0.5)
	loang.fill_to = Vector2(1.0, 0.5)
	loang.width = 24
	loang.height = 24
	for i in so:
		var s := Sprite3D.new()
		s.texture = anh
		s.hframes = anh.get_width() / RONG
		s.pixel_size = 0.0416667 * ti
		s.scale = Vector3(1.0, 1.19, 1.0)
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.shaded = true
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.visible = false
		add_child(s)
		var b := Sprite3D.new()
		b.texture = loang
		b.axis = Vector3.AXIS_Y
		b.pixel_size = 0.0416667 * ti * 1.6
		b.scale = Vector3(1.3, 1.0, 0.6)
		b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		b.visible = false
		add_child(b)
		con.append({"s": s, "b": b, "lech": Vector3.ZERO, "nhip": rng.randf_range(3.4, 4.2), "pha": rng.randf()})


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	t += delta
	if not bay:
		cho -= delta
		if cho > 0.0:
			return
		var nv: Node3D = get_tree().current_scene.get_node_or_null("NhanVat")
		goc = nv.global_position if nv else Vector3.ZERO
		goc.y = cao
		goc.z += rng.randf_range(7.0, 12.0)          # máy quay nhìn chúc xuống: bay phía nam người chơi thì mới lọt vào khung hình
		huong = 1.0 if rng.randf() < 0.5 else -1.0
		x = -TAM
		bay = true
		for i in con.size():
			con[i].lech = Vector3(-i * rng.randf_range(2.2, 3.4), rng.randf_range(-0.6, 0.8), (i % 2 * 2 - 1) * rng.randf_range(0.6, 1.8) if i > 0 else 0.0)
			con[i].s.flip_h = huong > 0.0
			con[i].s.visible = true
			con[i].b.visible = true
	x += delta * 6.4
	for i in con.size():
		var c: Dictionary = con[i]
		var p := Vector3(goc.x + huong * (x + c.lech.x), goc.y + c.lech.y + 0.18 * sin(t * 1.3 + i * 2.0), goc.z + c.lech.z)
		c.s.position = p
		c.s.frame = 4 + int(fmod((t * c.nhip + c.pha) * 4.0, 4.0))
		c.b.position = Vector3(p.x, 0.03, p.z)
	if x > TAM + so * 3.4:
		bay = false
		cho = rng.randf_range(nghi.x, nghi.y)
		for c in con:
			c.s.visible = false
			c.b.visible = false
