extends MultiMeshInstance3D
## Dấu chân nhân vật in trên tuyết: hai hàng trái phải theo hướng đi, tuyết lấp dần rồi mất. Trong `duong` (đường đá đã nện) thì in mờ hơn.

@export var nhan_vat: NodePath = ^"../NhanVat"
@export var mau := Color(0.46, 0.50, 0.76)
const SO := 90
const DOI := 16.0          # giây thì tuyết lấp hết
const BUOC := 0.62
var nv: Node3D
var cu := Vector3.INF
var ke := 0
var ben := 1.0
var t := 0.0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	var q := PlaneMesh.new()
	q.size = Vector2(0.30, 0.46)
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.mesh = q
	m.instance_count = SO
	for i in SO:
		m.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ZERO), Vector3(0, -5, 0)))
		m.set_instance_custom_data(i, Color(-99.0, 0, 0, 0))
	multimesh = m
	var v := ShaderMaterial.new()
	v.shader = preload("res://canh/khong_khi/dau_chan.gdshader")
	v.set_shader_parameter("mau", mau)
	v.set_shader_parameter("doi", DOI)
	material_override = v
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	custom_aabb = AABB(Vector3(-80, -2, -80), Vector3(160, 10, 160))


func _process(delta: float) -> void:
	t += delta
	(material_override as ShaderMaterial).set_shader_parameter("gio_nay", t)
	if nv == null:
		return
	var p := nv.position
	var dat := MatCao.cao_tai(p.x, p.z)
	if cu == Vector3.INF or p.distance_to(cu) > 4.0:
		cu = p
		return
	if p.y > dat + 0.25:                    # đang nhảy, bay thì không in
		cu = p
		return
	var d := p - cu
	d.y = 0.0
	if d.length() < BUOC:
		return
	d = d.normalized()
	var ngang := Vector3(-d.z, 0, d.x) * 0.13 * ben
	var cho := p + ngang
	cho.y = MatCao.cao_tai(cho.x, cho.z) + 0.035
	multimesh.set_instance_transform(ke, Transform3D(Basis(Vector3.UP, atan2(-d.x, -d.z)), cho))
	multimesh.set_instance_custom_data(ke, Color(t, ben, 0, 0))
	ke = (ke + 1) % SO
	ben = -ben
	cu = p
