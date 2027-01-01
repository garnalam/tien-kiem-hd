extends MeshInstance3D
## Vòng sáng dưới chân con quái đang nhắm (nhan_vat.gd muc_tieu()). chien_dau.gd tạo một cái cho mỗi trận.
## Vàng, liền nét: game tự nhắm. Đỏ, đứt đoạn, có bốn mũi nhọn: người chơi khoá bằng Tab.

const MAU_TU := Color(1.0, 0.78, 0.18)
const MAU_KHOA := Color(1.0, 0.33, 0.22)
const RONG := 1.5          # bề ngang vòng của quái cỡ thường (m); quái to thì nhân theo bóng dưới chân

var nguoi: CharacterBody3D
var cu: Node3D             # con đang có vòng
var hien := 0.0
var nay := 0.0             # vừa đổi mục tiêu: vòng thu từ to về vừa
var vl := ShaderMaterial.new()


func _ready() -> void:
	var tam := PlaneMesh.new()
	tam.size = Vector2.ONE
	mesh = tam
	vl.shader = preload("res://chien_dau/vong_ngam.gdshader")
	material_override = vl
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	visible = false


func _process(delta: float) -> void:
	var q: Node3D = nguoi.muc_tieu()
	var khoa: bool = q != null and q == nguoi.khoa
	if q and (q != cu or khoa != (vl.get_shader_parameter("khoa") == 1.0)):
		cu = q
		nay = 1.0
		vl.set_shader_parameter("khoa", 1.0 if khoa else 0.0)
		vl.set_shader_parameter("mau", MAU_KHOA if khoa else MAU_TU)
	hien = move_toward(hien, 1.0 if q else 0.0, 7.0 * delta)
	nay = move_toward(nay, 0.0, 6.0 * delta)
	visible = hien > 0.0 and is_instance_valid(cu)
	if not visible:
		return
	var rong: float = RONG * lerpf(1.0, cu.so.get("bong", 1.0), 0.6)
	scale = Vector3.ONE * rong * (1.0 + 0.6 * nay)
	global_position = cu.get_global_transform_interpolated().origin + Vector3(0, 0.05, 0)
	vl.set_shader_parameter("so_o", roundf(rong * 26.0))
	vl.set_shader_parameter("hien", hien)
