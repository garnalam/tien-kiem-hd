extends Node3D
## Chiếc quạt ném đi rồi tự bay vòng về tay: chạy theo cùng đồng hồ chung với canh/nguoi_cho.gd (chu_ky và nhip phải giống người ném).
## Nút đặt ở bàn tay người ném; quạt bay về phía tây, vòng một quả trám dẹt, xoay tít quanh trục, kéo theo vệt gió mảnh.

@export var luoi: Mesh
@export var chat: Material
@export var chu_ky := 5.0
@export var nhip := 3.0
## Khung hình (tính theo nhịp) lúc rời tay và lúc về tới tay.
@export var tha := 2.0
@export var bat := 7.0
## Bay xa bao nhiêu, vòng rộng bao nhiêu, bổng lên bao nhiêu.
@export var xa := 6.4
@export var rong := 2.0
@export var bong := 0.7

const NGUOI := preload("res://canh/nguoi_cho.gd")
const DOT := 16
var nguoi: Node3D          # người ném
var da_tim := false
var quat: MeshInstance3D
var vet: MeshInstance3D
var im := ImmediateMesh.new()


func _ready() -> void:
	quat = MeshInstance3D.new()
	quat.mesh = luoi
	quat.material_override = chat
	add_child(quat)
	vet = MeshInstance3D.new()
	vet.mesh = im
	vet.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	vet.custom_aabb = AABB(Vector3(-xa - 1.0, -1.0, -rong - 1.0), Vector3(xa + 2.0, bong + 3.0, rong * 2.0 + 2.0))
	var v := StandardMaterial3D.new()
	v.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	v.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	v.vertex_color_use_as_albedo = true
	v.cull_mode = BaseMaterial3D.CULL_DISABLED
	vet.material_override = v
	add_child(vet)


## Chỗ của quạt khi đã bay được u phần đường (0 rời tay, 1 về tay): đi bên này, về bên kia.
func cho(u: float) -> Vector3:
	var w := u - 0.05 * sin(TAU * u)
	return Vector3(-xa * sin(PI * w), bong * sin(PI * w), rong * sin(TAU * w))


func _process(_delta: float) -> void:
	var g := fmod(Time.get_ticks_msec() / 1000.0, chu_ky) * nhip
	var u := (g - tha) / (bat - tha)
	im.clear_surfaces()
	if not da_tim:
		da_tim = true
		nguoi = NGUOI.gan_cho(get_parent(), position)
	quat.visible = u > 0.0 and u < 1.0 and not NGUOI.dang_nghi(nguoi)
	if not quat.visible:
		return
	quat.position = cho(u)
	# quạt nằm nghiêng như chiếc đĩa, vừa bay vừa xoay
	quat.basis = Basis(Vector3.RIGHT, deg_to_rad(-62.0 + 14.0 * sin(TAU * u))) * Basis(Vector3.BACK, u * TAU * 6.0)
	im.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for i in DOT:
		var k := float(i) / (DOT - 1)
		var p := cho(maxf(0.0, u - 0.17 * k))
		var a := (1.0 - k) * 0.55
		im.surface_set_color(Color(0.90, 0.97, 1.0, a))
		im.surface_add_vertex(p + Vector3(0, 0.10 * (1.0 - k) + 0.01, 0))
		im.surface_set_color(Color(0.62, 0.84, 1.0, a))
		im.surface_add_vertex(p - Vector3(0, 0.10 * (1.0 - k) + 0.01, 0))
	im.surface_end()
