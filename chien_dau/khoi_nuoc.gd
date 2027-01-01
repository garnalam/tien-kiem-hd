extends MeshInstance3D
## Khối nước tròn chụp lên một vùng (phái Trượng chiêu 2, 5): dang(), rut(). Hình do khoi_nuoc.gdshader vẽ, không cần tấm ảnh.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const VL := preload("res://chien_dau/khoi_nuoc.gdshader")
const E := 0.545
const C := 0.838

var r := 3.0
var cao_nhat := 2.0
var vl := ShaderMaterial.new()


static func dat(tran: Node3D, p: Vector3, r_: float, cao_: float) -> MeshInstance3D:
	var k: MeshInstance3D = load("res://chien_dau/khoi_nuoc.gd").new()
	k.r = r_
	k.cao_nhat = cao_
	k.position = MatCao.san(p)
	tran.add_child(k)
	DUNG_HINH.nen(k, k.position.y)
	return k


func _ready() -> void:
	var tam := QuadMesh.new()
	var rong := Vector2(r * 2.0 + 0.6, r * 2.0 * E + cao_nhat * 1.3 * C + 0.6)
	tam.size = rong
	tam.center_offset = Vector3(0, rong.y * 0.5 - 0.3, 0)
	mesh = tam
	vl.shader = VL
	vl.set_shader_parameter("r", r)
	vl.set_shader_parameter("cao_nuoc", 0.0)
	material_override = vl
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	extra_cull_margin = 4.0
	basis = Basis(Vector3.RIGHT, Vector3(0, C, -E), Vector3(0, E, C))      # vuông góc với hướng nhìn
	position += Vector3(0, 0, r)                                         # gốc ở mép trước


func _ts(gt: float, ten: String) -> void:
	vl.set_shader_parameter(ten, gt)


## Nước dâng từ đất lên.
func dang(giay: float, vot := true) -> void:
	var tw := create_tween()
	tw.tween_method(_ts.bind("cao_nuoc"), 0.0, cao_nhat, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK if vot else Tween.TRANS_SINE)


## Trăng hiện trên mặt nước.
func soi_trang(giay: float) -> void:
	create_tween().tween_method(_ts.bind("trang"), 0.0, 1.0, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)


## Nước rút mạnh xuống đất rồi tan.
func rut(giay: float) -> void:
	var tw := create_tween()
	tw.tween_method(_ts.bind("cao_nuoc"), cao_nhat, 0.03, giay).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_CUBIC)
	tw.parallel().tween_method(_ts.bind("trang"), float(vl.get_shader_parameter("trang") if vl.get_shader_parameter("trang") != null else 0.0), 0.0, giay * 0.8)
	tw.parallel().tween_method(_ts.bind("xoay"), 0.0, 1.0, giay)
	tw.tween_method(_ts.bind("hien"), 1.0, 0.0, 0.45)
	tw.tween_callback(queue_free)
