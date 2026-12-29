extends Node3D
## Mộc Tích bám vách vực leo lên từ trong sương: leo tới sát mép thì dừng, nghe ngóng, rồi tụt lại xuống. Chỉ để ngắm, không phải quái đánh được.

@export var anh: Texture2D
## Từng con: (x, z của mép vực chỗ đó, giây lệch nhau). Vách choãi dần ra phía nam khi xuống sâu.
@export var cho: PackedVector3Array = []
@export var y_day := -9.5
@export var y_dinh := -2.2
@export var toc := 1.15

var con: Array[Sprite3D] = []
var t := 0.0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	for c in cho:
		var s := Sprite3D.new()
		s.texture = anh
		s.hframes = 8
		s.pixel_size = 0.04375
		s.scale = Vector3(1.0, 1.19, 1.0)
		s.rotation_degrees.x = -7.0        # nằm dọc theo mặt vách
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.shaded = true
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISABLED
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(s)
		con.append(s)


func _process(delta: float) -> void:
	t += delta
	var quang := y_dinh - y_day
	var len_ := quang / toc
	for i in con.size():
		var vong := len_ * 2.0 + 4.5
		var g := fposmod(t + cho[i].z, vong)
		var y := y_dinh
		var k := 0
		if g < len_:                       # leo lên từng nhịp: với tay, kéo người
			var q := g * toc
			y = y_day + q + sin(q * TAU / 1.1) * 0.07
			k = int(q / 1.1 * 8.0) % 8
		elif g > len_ + 2.0 and g < len_ * 2.0 + 2.0:
			var q := (g - len_ - 2.0) * toc
			y = y_dinh - q
			k = 7 - int(q / 1.1 * 8.0) % 8
		elif g >= len_ * 2.0 + 2.0:
			y = y_day
		var s := con[i]
		s.frame = k
		s.visible = y > y_day + 0.05
		s.position = Vector3(cho[i].x, y, cho[i].y + 0.75 + 1.95 * (-y / 15.0) + 0.55)
		var ro := smoothstep(y_day, -4.0, y)
		s.modulate = Color(1, 1, 1, ro).lerp(Color(0.62, 0.8, 0.78, ro), 1.0 - ro)
