extends RefCounted
## Tạo hình pixel đứng trong cảnh, cùng cỡ pixel với nhân vật.

const SHADER := preload("res://chien_dau/hinh.gdshader")


static func tao(ten: String, cot: int, hang: int, co_khoi: bool) -> Sprite3D:
	var s := Sprite3D.new()
	s.texture = load("res://chien_dau/%s.png" % ten)
	s.hframes = cot
	s.vframes = hang
	s.pixel_size = 0.0416667
	s.scale = Vector3(0.88, 1.05, 1.0)
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var vl := ShaderMaterial.new()
	vl.shader = SHADER
	vl.set_shader_parameter("anh", s.texture)
	if co_khoi:
		vl.set_shader_parameter("khoi", load("res://chien_dau/%s_khoi.png" % ten))
	s.material_override = vl
	return s


## Báo cho hình (và mọi hình con) biết mặt sàn chỗ nó đứng cao bao nhiêu, để phần chìm dưới sàn vẫn vẽ đè lên sàn.
static func nen(x: Node, y: float) -> void:
	if x is GeometryInstance3D:
		x.set_instance_shader_parameter("dat", y)
	for c in x.get_children():
		nen(c, y)


## Dùng với Tween để chỉnh dần một thông số của vật liệu.
static func chinh(gia_tri: float, vl: ShaderMaterial, ten: String) -> void:
	vl.set_shader_parameter(ten, gia_tri)
