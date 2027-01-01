extends "res://chien_dau/buff_giao.gd"
## Lôi Thương (chiêu 5 phái Giáo để lại): tia sét bò dọc cây thương đang cầm, đòn J, K và đòn đâm ra sát thương chuẩn (giáp, kháng không đỡ được), riêng J mạnh gấp HE (don_giao.gd).
## Cây thương ở đâu trong từng khung người: giao_cho.gd.
const CHO := preload("res://chien_dau/giao_cho.gd").CHO
const GIAY := 10.0
const HE := 1.3
const MAU := Color(0.62, 0.82, 1.0)
var lop: Array = []      # [hình người, vật liệu của nó, lớp tia sét]
var nhip := 0.0


static func cua(n: Node) -> Node3D:
	return dang_bat(n, "loi_thuong")


static func bat(n: CharacterBody3D) -> Node3D:
	var k := cua(n)
	if k == null:
		k = load("res://chien_dau/loi_thuong.gd").new()
		k.mau_dem = MAU
		k.cao_dem = 4.15      # trên dòng đếm của Thần Tốc
		k._gan(n, "loi_thuong")
	k.con = GIAY
	return k


func _ready() -> void:
	super()
	for s: SpriteBase3D in [nguoi.hinh, nguoi.hinh_danh]:
		var p := ShaderMaterial.new()
		p.shader = preload("res://chien_dau/giao_loi.gdshader")
		s.material_override.next_pass = p
		lop.append([s, s.material_override, p])


func _het() -> void:
	for x: Array in lop:
		x[1].next_pass = null


## Cây giáo trong khung hình s đang hiện: [góc trên trái của ô, cỡ ô, cỡ tấm, [đuôi x, y, mũi x, y]]; khung không thấy giáo thì [].
static func _cho(s: SpriteBase3D) -> Array:
	var ten := ""
	var o := Rect2()
	var tam: Texture2D
	if s is AnimatedSprite3D:
		var a := (s as AnimatedSprite3D).sprite_frames.get_frame_texture(s.animation, s.frame) as AtlasTexture
		if a == null:
			return []
		tam = a.atlas
		o = a.region
	else:
		tam = s.texture
		if tam == null:
			return []
		var c := tam.get_size() / Vector2(s.hframes, s.vframes)
		o = Rect2(Vector2(s.frame % s.hframes, s.frame / s.hframes) * c, c)
	ten = tam.resource_path.get_file().get_basename()
	var ds: Array = CHO.get(ten, [])
	var i := roundi(o.position.y / o.size.y) * roundi(tam.get_width() / o.size.x) + roundi(o.position.x / o.size.x)
	return [o.position, o.size, tam.get_size(), ds[i]] if i < ds.size() and not ds[i].is_empty() else []


## Điểm trên cây giáo (0 = đuôi, 1 = mũi) nằm ở đâu trong cảnh.
static func diem(n: Node3D, u: float) -> Vector3:
	var s: SpriteBase3D = n.hinh_danh if n.hinh_danh.visible else n.hinh
	var c := _cho(s)
	if c.is_empty():
		return n.position + n.nhin() * (u * 1.6 - 0.2) + Vector3(0, 1.1, 0.3)
	var v: Array = c[3]
	var p := Vector2(v[0], v[1]).lerp(Vector2(v[2], v[3]), u) - (c[1] as Vector2) * 0.5
	return s.global_transform * Vector3(p.x * (-1.0 if s.flip_h else 1.0) * s.pixel_size, -p.y * s.pixel_size, 0.0) + Vector3(0, 0, 0.25)


static func mui(n: Node3D) -> Vector3:
	return diem(n, 1.0)


func _process(delta: float) -> void:
	super(delta)
	if tan_roi or not is_instance_valid(nguoi):
		return
	for x: Array in lop:
		var p: ShaderMaterial = x[2]
		var c := _cho(x[0]) if x[0].visible else []
		p.set_shader_parameter("ro", 0.0 if c.is_empty() else clampf(t / 0.1, 0.0, 1.0) * clampf(con / 0.4, 0.0, 1.0))
		if not c.is_empty():
			p.set_shader_parameter("goc", c[0])
			p.set_shader_parameter("tam_co", c[2])
			p.set_shader_parameter("duoi", Vector2(c[3][0], c[3][1]))
			p.set_shader_parameter("mui", Vector2(c[3][2], c[3][3]))


func _nhip(delta: float) -> void:
	nhip -= delta
	if nhip > 0.0:
		return
	nhip = randf_range(0.09, 0.26)
	var a := diem(nguoi, randf_range(0.55, 1.0))      # tia lẻ bật ra khỏi cây thương, có tia đánh xuống đất
	var g := randf() * TAU
	var b: Vector3 = a + ve.PHAI_ * cos(g) * randf_range(0.4, 0.9) + ve.TREN * sin(g) * randf_range(0.3, 0.7)
	b.y = maxf(b.y, nguoi.position.y + 0.05)
	ve.loi(a, b, 2.6, 0.11, 0.0, false)
	ve.tia(a, Vector3(randf_range(-3, 3), randf_range(1, 5), 0.5), 0.25, randf())
