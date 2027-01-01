extends Node3D
## Hình xoáy nước của phái Quạt (Mắt Xoáy): mặt xoáy trên đất + vách nước quay, nửa sau và nửa trước vẽ riêng nên quái, người nằm đúng ở giữa.
## Gọi quay(góc) mỗi nhịp; co(r) đổi bề rộng; hien(x) đậm nhạt; tan(giây) thì mờ rồi tự bỏ.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const DIA := preload("res://chien_dau/xoay_dia.gdshader")
const SAU := preload("res://chien_dau/xoay_vach_sau.gdshader")
const TRUOC := preload("res://chien_dau/xoay_vach_truoc.gdshader")

var r := 2.6            # chân vách
var xoe := 0.4          # miệng rộng hơn chân bấy nhiêu mét
var cao := 1.0
var pha := 0.0
var do_hien := 1.0
var dia: MeshInstance3D
var vach: Array[MeshInstance3D] = []


static func tao(r_: float, xoe_: float, cao_: float, day_ruot := 0.10, dai_soi := 4.0, co_dia := true) -> Node3D:
	var k: Node3D = load("res://chien_dau/xoay_nuoc.gd").new()
	k.r = r_
	k.xoe = xoe_
	k.cao = cao_
	k.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	if co_dia:
		var tam := PlaneMesh.new()
		tam.size = Vector2.ONE * 2.0
		tam.subdivide_width = 23      # uốn theo đất dốc
		tam.subdivide_depth = 23
		k.dia = k._lop(tam, DIA)
		k.dia.position.y = 0.05
	var ong := CylinderMesh.new()
	ong.top_radius = 1.0
	ong.bottom_radius = 1.0
	ong.height = 1.0
	ong.cap_top = false
	ong.cap_bottom = false
	ong.radial_segments = 48
	ong.rings = 10
	for v: Shader in [SAU, TRUOC]:
		var m: MeshInstance3D = k._lop(ong, v)
		m.material_override.set_shader_parameter("day_ruot", day_ruot)
		m.material_override.set_shader_parameter("dai_soi", dai_soi)
		k.vach.append(m)
	k._chinh()
	return k


func _lop(luoi: PrimitiveMesh, vl: Shader) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = luoi
	var c := ShaderMaterial.new()
	c.shader = vl
	m.material_override = c
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.custom_aabb = AABB(Vector3(-6, -1, -6), Vector3(12, 9, 12))
	add_child(m)
	return m


func _chinh() -> void:
	if dia:
		dia.mesh.size = Vector2.ONE * (r + xoe * 0.6) * 2.3
		dia.material_override.set_shader_parameter("r", r + xoe * 0.6)
		dia.material_override.set_shader_parameter("mat_r", r * 0.28)
	for m in vach:
		m.material_override.set_shader_parameter("r_duoi", r)
		m.material_override.set_shader_parameter("r_tren", r + xoe)
		m.material_override.set_shader_parameter("cao", cao)


func co(r_: float, cao_ := -1.0) -> void:
	r = r_
	if cao_ >= 0.0:
		cao = maxf(cao_, 0.05)
	_chinh()


func quay(goc: float) -> void:
	pha += goc
	for m in [dia] + vach:
		if m:
			m.material_override.set_shader_parameter("pha", pha)


func hien(x: float) -> void:
	do_hien = x
	for m in [dia] + vach:
		if m:
			m.material_override.set_shader_parameter("hien", x)


func nen(y: float) -> void:
	DUNG_HINH.nen(self, y)


func tan(giay: float) -> void:
	var tw := create_tween()
	tw.tween_method(hien, do_hien, 0.0, giay)
	tw.tween_callback(queue_free)
