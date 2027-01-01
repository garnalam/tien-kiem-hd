extends MultiMeshInstance3D
## Dấu chân nhân vật (cưỡi ngựa thì dấu móng) in trên tuyết, trên cát: hai hàng trái phải theo hướng đi, tuyết lấp dần rồi mất.
## Map có đường lát xen cát, tuyết thì khong_khi.gd tự tạo nút này kèm `anh_dat`: chỉ in ở chỗ đất mềm.

@export var nhan_vat: NodePath = ^"../NhanVat"
@export var mau := Color(0.46, 0.50, 0.76)
const SO := 260
const DOI := 20.0          # giây thì tuyết lấp hết
const BUOC := 0.62
var nv: Node3D
var cu := Vector3.INF
var ke := 0
var ben := 1.0
var t := 0.0
var anh_dat: Image                      # ảnh mặt đất thu nhỏ; null = cả map đều in
var vung := Vector4.ZERO                # ảnh phủ từ x, z, rộng, sâu


## Chỗ này là cát (map cát) hay tuyết (map tuyết), không phải đá lát, gạch, đất nện?
func _mem(p: Vector3) -> bool:
	if anh_dat == null:
		return true
	var co := anh_dat.get_size()
	var u := Vector2((p.x - vung.x) / vung.z * co.x, (p.z - vung.y) / vung.w * co.y)
	var c := Color(0, 0, 0)
	for i in 9:
		c += anh_dat.get_pixel(clampi(int(u.x) + i % 3 - 1, 0, co.x - 1), clampi(int(u.y) + i / 3 - 1, 0, co.y - 1))
	c /= 9.0
	if mau.r > mau.b:
		return c.r > 0.4 and c.g > c.r * 0.75 and c.b < c.r * 0.56      # gạch lát cũng vàng nhưng nhạt màu hơn cát
	return minf(c.r, c.g) > 0.74 and c.b >= c.r - 0.02


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	var q := PlaneMesh.new()
	q.size = Vector2(0.36, 0.54)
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
	v.set_shader_parameter("doi", DOI)
	if mau.r > mau.b:                       # cát, tro: lòng dấu nâu ấm; tuyết thì xanh lạnh
		v.set_shader_parameter("toi", Vector3(0.44, 0.35, 0.30))
		v.set_shader_parameter("go", Vector3(1.32, 1.30, 1.24))
	v.render_priority = -1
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
	var cuoi: bool = nv.get("cuoi") == true
	if d.length() < (0.95 if cuoi else BUOC):
		return
	d = d.normalized()
	var ngang := Vector3(-d.z, 0, d.x) * (0.20 if cuoi else 0.13) * ben
	var cho := p + ngang
	if not _mem(cho):
		ben = -ben
		cu = p
		return
	cho.y = MatCao.cao_tai(cho.x, cho.z) + 0.035
	# nằm theo sườn dốc, không thì nửa dấu chân chìm dưới cát
	var doc := Vector3(MatCao.cao_tai(cho.x - 0.3, cho.z) - MatCao.cao_tai(cho.x + 0.3, cho.z), 0.6, MatCao.cao_tai(cho.x, cho.z - 0.3) - MatCao.cao_tai(cho.x, cho.z + 0.3)).normalized()
	if doc.y < 0.75:                        # mép bậc, mép bệ chứ không phải sườn
		doc = Vector3.UP
	var b := Basis(Quaternion(Vector3.UP, doc)) * Basis(Vector3.UP, atan2(-d.x, -d.z))
	multimesh.set_instance_transform(ke, Transform3D(b.scaled(Vector3.ONE * (1.2 if cuoi else 1.0)), cho + doc * 0.02))
	multimesh.set_instance_custom_data(ke, Color(t, ben, 1.0 if cuoi else 0.0, 0))
	ke = (ke + 1) % SO
	ben = -ben
	cu = p
