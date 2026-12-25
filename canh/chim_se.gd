extends Node3D
## Chim sẻ nhặt hạt rơi quanh sạp hạt giống: đứng ngó, mổ vài cái rồi ngẩng lên, nhảy từng bước ngắn.
## Có người lại gần thì bay lên chỗ đậu riêng của nó, đợi yên rồi mới xuống. Bàn chân luôn nằm đúng mặt đang đứng.
## Ảnh: ô 56 x 48, chim quay mặt sang trái, bàn chân dáng đứng ở giữa ô, hàng 45; khung 0-1 đứng, 2 mổ, 3 đứng ngó, 4 trở đi vỗ cánh.

const RONG := 56
## Đẩy ảnh lên để hàng 45 (bàn chân) trùng đúng gốc nút; ảnh bay có chân ở hàng 36.
const CHAN_DUNG := 22.0
const CHAN_BAY := 13.0
@export var anh: Texture2D
## Chỗ nhặt hạt (x, y, z) của từng con.
@export var cho: PackedVector3Array = []
## Chỗ đậu trên cao: con thứ i đậu chỗ thứ i, không con nào chen con nào.
@export var dau: PackedVector3Array = []
@export var ti := 0.5
@export var so := 0.62
## Số gieo ngẫu nhiên: hai đàn khác số thì không cử động giống nhau.
@export var hat := 23
## Lâu lâu tự bay lên chỗ đậu rồi lại xuống, không cần ai lại gần.
@export var tu_bay := false
var con: Array = []
var rng := RandomNumberGenerator.new()


func _ready() -> void:
	rng.seed = hat
	var loang := GradientTexture2D.new()
	var gr := Gradient.new()
	gr.colors = PackedColorArray([Color(0.16, 0.10, 0.06, 0.55), Color(0.16, 0.10, 0.06, 0.38), Color(0.16, 0.10, 0.06, 0.0)])
	gr.offsets = PackedFloat32Array([0.0, 0.55, 1.0])
	loang.gradient = gr
	loang.fill = GradientTexture2D.FILL_RADIAL
	loang.fill_from = Vector2(0.5, 0.5)
	loang.fill_to = Vector2(1.0, 0.5)
	loang.width = 24
	loang.height = 24
	for i in cho.size():
		var s := Sprite3D.new()
		s.texture = anh
		s.hframes = anh.get_width() / RONG
		s.pixel_size = 0.0416667 * ti
		s.scale = Vector3(1.0, 1.19, 1.0)
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.shaded = true
		s.offset = Vector2(0, CHAN_DUNG)
		s.position = cho[i]
		s.flip_h = rng.randf() < 0.5
		add_child(s)
		var b := Sprite3D.new()
		b.texture = loang
		b.axis = Vector3.AXIS_Y
		b.pixel_size = 0.0416667 * ti
		b.scale = Vector3(1.25, 1.0, 0.62)
		b.position = cho[i] + Vector3(0, 0.012, 0.02)
		b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(b)
		con.append({"nut": s, "bong": b, "nha": cho[i], "viec": "dung", "t": rng.randf_range(0.3, 2.0), "tu": cho[i], "toi": cho[i], "dai": 1.0, "tren": false, "ngo": 0.0, "hoang": -1.0})


func _bay(c: Dictionary, toi: Vector3, tren: bool) -> void:
	c.viec = "bay"
	c.tu = c.nut.position
	c.toi = toi
	c.tren = tren
	c.dai = maxf(0.6, (toi - c.tu).length() / 6.0)
	c.t = 0.0
	c.nut.flip_h = toi.x > c.tu.x


## Một con giật mình thì cả đàn bay theo, con trước con sau chừng nửa giây.
func _bao_dan(i: int) -> void:
	for j in con.size():
		var c: Dictionary = con[j]
		if j != i and not c.tren and c.viec != "bay" and c.hoang < 0.0:
			c.hoang = rng.randf_range(0.05, 0.5)


## Bay vòng cung qua một điểm cao hơn cả hai đầu, nên không xuyên mép vách hay tay đèn.
func _cung(a: Vector3, b: Vector3, u: float) -> Vector3:
	var giua := a.lerp(b, 0.5)
	giua.y = maxf(a.y, b.y) + 1.5
	return a.lerp(giua, u).lerp(giua.lerp(b, u), u)


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	var nv: Node3D = get_tree().current_scene.get_node_or_null("NhanVat")
	var g := Time.get_ticks_msec() / 1000.0
	for i in con.size():
		var c: Dictionary = con[i]
		var s: Sprite3D = c.nut
		var b: Sprite3D = c.bong
		var gan := 99.0
		if nv:
			gan = Vector2(nv.global_position.x - c.nha.x, nv.global_position.z - c.nha.z).length()
		match c.viec:
			"bay":
				c.t += delta
				var u: float = clampf(c.t / c.dai, 0.0, 1.0)
				# bật lên nhanh, tới nơi thì hãm lại, xòe cánh rồi mới đặt chân
				s.position = _cung(c.tu, c.toi, 1.0 - pow(1.0 - u, 1.6))
				s.offset.y = CHAN_BAY
				s.frame = 4 if u > 0.93 else 4 + int(fmod(g * 17.0 + i * 1.7, float(s.hframes - 4)))
				b.visible = false
				if u >= 1.0:
					c.viec = "dung"
					c.t = rng.randf_range(4.0, 8.0) if c.tren else rng.randf_range(0.4, 1.4)
			"nhay":
				c.t += delta
				var u: float = clampf(c.t / 0.2, 0.0, 1.0)
				s.position = (c.tu as Vector3).lerp(c.toi, u) + Vector3(0, sin(u * PI) * 0.12, 0)
				s.offset.y = CHAN_DUNG
				s.frame = 1
				b.visible = true
				b.position = (c.tu as Vector3).lerp(c.toi, u) + Vector3(0, 0.012, 0.02)
				if u >= 1.0:
					s.position = c.toi
					c.viec = "mo" if rng.randf() < 0.6 and not c.tren else "dung"
					c.t = rng.randf_range(0.6, 1.6)
			_:
				c.t -= delta
				s.offset.y = CHAN_DUNG
				b.visible = true
				b.position = s.position + Vector3(0, 0.012, 0.02)
				if c.viec == "mo":
					# mổ hai ba cái liền rồi ngẩng lên ngó
					var nhip := fmod(g * 0.62 + i * 0.37, 1.0)
					s.frame = 2 if nhip < 0.5 and fmod(nhip * 6.0, 1.0) < 0.6 else (3 if nhip > 0.7 else 0)
				else:
					c.ngo -= delta
					if c.ngo <= 0.0:
						c.ngo = rng.randf_range(0.35, 1.5)
						s.frame = 3 if s.frame != 3 else 0
						if rng.randf() < 0.22:
							s.flip_h = not s.flip_h
				if c.hoang >= 0.0:
					c.hoang -= delta
				if not c.tren and dau.size() > 0 and (gan < 2.6 or (c.hoang < 0.0 and c.hoang > -1.0)):
					c.hoang = -1.0
					_bay(c, dau[i % dau.size()], true)
					_bao_dan(i)
				elif c.t <= 0.0:
					if c.tren:
						if gan > 4.0:
							_bay(c, c.nha, false)
						else:
							c.t = 1.5
					elif tu_bay and dau.size() > 0 and rng.randf() < 0.14:
						_bay(c, dau[i % dau.size()], true)
					elif rng.randf() < 0.55:
						c.viec = "nhay"
						c.t = 0.0
						c.tu = s.position
						c.toi = c.nha + Vector3(rng.randf_range(-so, so), 0, rng.randf_range(-so, so) * 0.6)
						if (c.toi - c.tu).length() > 0.45:
							c.toi = c.tu + (c.toi - c.tu).normalized() * 0.45
						s.flip_h = c.toi.x > c.tu.x
					else:
						c.viec = "mo"
						c.t = rng.randf_range(1.2, 3.2)
