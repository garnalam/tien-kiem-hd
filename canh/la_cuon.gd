extends Node3D
## Gió cuốn lá khô: thỉnh thoảng một vòng gió nhỏ nổi lên gần nhân vật, nhấc mươi chiếc lá xoáy tròn rồi thả xuống. Ảnh lá: 6 khung x 3 màu, ô 8 px.

@export var anh: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
const SO := 14
const DAI := 4.6
var nv: Node3D
var la: Array[Sprite3D] = []
var hat: Array[Vector3] = []
var t := -1.5
var goc := Vector3.ZERO
var huong := Vector3(1, 0, 0.2)


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	for i in SO:
		var s := Sprite3D.new()
		s.texture = anh
		s.hframes = 6
		s.vframes = 3
		s.pixel_size = 0.0416667
		s.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.visible = false
		add_child(s)
		la.append(s)
		hat.append(Vector3(randf(), randf(), randf()))


func _process(delta: float) -> void:
	if nv == null:
		return
	t += delta
	if t < 0.0:
		return
	if t > DAI:
		for s in la:
			s.visible = false
		t = randf_range(-4.0, -1.5)
		return
	if not la[0].visible:
		goc = Vector3(nv.position.x + randf_range(-9.0, 7.0), 0.0, nv.position.z + randf_range(-7.0, 3.0))
		huong = Vector3(1.0, 0, randf_range(-0.25, 0.35))
	var k := t / DAI
	var len_ := smoothstep(0.0, 0.3, k) * (1.0 - smoothstep(0.62, 1.0, k))   # nhấc lên rồi thả xuống
	for i in SO:
		var h := hat[i]
		var a := h.x * TAU + t * (2.6 + h.y * 1.4) * (0.35 + 0.65 * len_)
		var r := (0.5 + h.z * 1.1) * (0.8 + 0.5 * k)
		la[i].visible = true
		la[i].position = goc + huong * (t * 0.95) + Vector3(cos(a) * r, 0.08 + len_ * (0.4 + h.y * 2.2), sin(a) * r * 0.8)
		la[i].frame = (i % 3) * 6 + int(t * (6.0 + h.x * 5.0) * (0.2 + len_) + h.y * 6.0) % 6
