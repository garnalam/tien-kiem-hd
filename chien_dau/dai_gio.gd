extends MeshInstance3D
## Dải gió liền một mạch kéo sau mũi tên (Cung): chủ gọi them(chỗ) mỗi nhịp, tới nơi thì gọi buong() cho nó tan nốt.

const VL := preload("res://chien_dau/dai_gio.gdshader")
const MAY := Vector3(0, 0.545, 0.839)      # hướng nhìn về máy quay

var giay := 0.2                 # đuôi dài bao nhiêu giây bay
var rong := 0.6
var diem: Array = []            # [chỗ, lúc]
var t := 0.0
var buong_luc := -1.0
var luoi := ImmediateMesh.new()
var vl := ShaderMaterial.new()


static func moi(tran: Node3D, rong_: float, giay_: float, mau: Color) -> Node3D:
	var m: Node3D = load("res://chien_dau/dai_gio.gd").new()
	m.rong = rong_
	m.giay = giay_
	m.vl.shader = VL
	m.vl.set_shader_parameter("mau", mau)
	m.vl.set_shader_parameter("rong", rong_)
	m.mesh = m.luoi
	m.material_override = m.vl
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.custom_aabb = AABB(Vector3.ONE * -400.0, Vector3.ONE * 800.0)
	tran.add_child(m)
	return m


func them(p: Vector3) -> void:
	diem.append([p, t])


func buong() -> void:
	if buong_luc < 0.0:
		buong_luc = t


func _physics_process(delta: float) -> void:
	t += delta
	while not diem.is_empty() and t - diem[0][1] > giay:
		diem.pop_front()
	if buong_luc >= 0.0:
		var u := (t - buong_luc) / giay
		vl.set_shader_parameter("phai", clampf(u, 0.0, 1.0))
		if u >= 1.0:
			queue_free()
			return
	_ve()


func _ve() -> void:
	luoi.clear_surfaces()
	if diem.size() < 2:
		return
	var dai := 0.0
	var moc := [0.0]
	for i in range(1, diem.size()):
		dai += diem[i][0].distance_to(diem[i - 1][0])
		moc.append(dai)
	if dai < 0.05:
		return
	vl.set_shader_parameter("dai", dai)
	luoi.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for i in diem.size():
		var h: Vector3 = diem[mini(i + 1, diem.size() - 1)][0] - diem[maxi(i - 1, 0)][0]
		var n := h.cross(MAY)
		n = n.normalized() if n.length() > 0.001 else Vector3.UP
		for b: float in [0.0, 1.0]:
			luoi.surface_set_uv(Vector2(moc[i] / dai, b))
			luoi.surface_add_vertex(diem[i][0] + n * (b - 0.5) * rong)
	luoi.surface_end()
