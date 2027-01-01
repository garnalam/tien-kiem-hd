extends MeshInstance3D
## Bong bóng nước lớn, luôn quay mặt về máy quay. Dùng cho màn nước Nín Thở (hoi_tho.gd) và chiêu Bong Bóng Giam (chieu_moi_truong.gd).

const VL := preload("res://chien_dau/bong_nuoc.gdshader")

var vl := ShaderMaterial.new()


static func tao(r: float, dac := 0.16, gan := 0.9) -> MeshInstance3D:
	var k: MeshInstance3D = load("res://chien_dau/bong_nuoc.gd").new()
	var tam := QuadMesh.new()
	tam.size = Vector2.ONE * (r * 2.2)
	k.mesh = tam
	k.vl.shader = VL
	k.vl.set_shader_parameter("r", r)
	k.vl.set_shader_parameter("dac", dac)
	k.vl.set_shader_parameter("gan", gan)
	k.material_override = k.vl
	k.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	k.basis = Basis(Vector3.RIGHT, Vector3(0, 0.838, -0.545), Vector3(0, 0.545, 0.838))
	return k


## Nhân cỡ (1 = bán kính lúc tạo), điểm ảnh vẫn đúng cỡ.
func co(r: float) -> void:
	vl.set_shader_parameter("r", r)


func hien(x: float) -> void:
	vl.set_shader_parameter("hien", x)
