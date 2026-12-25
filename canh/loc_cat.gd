extends Node3D
## Lốc cát: cột cát xoáy có thân (canh/khong_khi/loc_cat.gdshader), bụi cuộn quanh gốc và vụn cỏ bay theo (loc_bui), bóng đổ trên cát (loc_bong).
## Lang thang giữa bãi rồi tan, lát sau nổi lên ở chỗ khác. Chỉ để ngắm, không gây hại.

@export var nhan_vat: NodePath = ^"../NhanVat"
## Các chỗ lốc nổi lên: Vector4(x đầu, z đầu, x cuối, z cuối).
@export var duong: Array[Vector4] = []
@export var cao := 7.8
const DAI := 16.0
const VONG := 32
const TANG := 26
## Hướng bóng đổ, theo mặt trời của map (góc 46 độ, quay 38 độ).
const BONG := Vector2(-0.616, -0.788)
var nv: Node3D
var chat: Array[ShaderMaterial] = []
var bong: MeshInstance3D
var truoc := Vector3.ZERO
var nga := Vector2.ZERO
var gio := 0.0
var t := -2.0
var ke := 0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	nv = get_node_or_null(nhan_vat)
	_them(_ong(), "loc_cat", 1)
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	var q := QuadMesh.new()
	m.mesh = q
	m.instance_count = 150
	for i in m.instance_count:
		var cum := i < 34                                       # cụm bụi vẽ trước, hạt vụn vẽ sau
		m.set_instance_transform(i, Transform3D.IDENTITY)
		m.set_instance_custom_data(i, Color(randf(), randf(), randf_range(0.9, 1.5) if cum else (0.10 if randf() < 0.2 else 0.055), 1.0 if cum else 0.0))
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = m
	_gan(mi, "loc_bui", 2)
	var p := PlaneMesh.new()
	p.size = Vector2(3.4, cao * 0.95)
	p.center_offset = Vector3(0, 0, -cao * 0.95 / 2.0)
	bong = _them(p, "loc_bong", 0)
	bong.rotation.y = atan2(-BONG.x, -BONG.y)
	bong.position.y = 0.10
	visible = false
	_chon()


func _them(luoi: Mesh, ten: String, thu_tu: int) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = luoi
	_gan(mi, ten, thu_tu)
	return mi


func _gan(mi: GeometryInstance3D, ten: String, thu_tu: int) -> void:
	var c := ShaderMaterial.new()
	c.shader = load("res://canh/khong_khi/%s.gdshader" % ten)
	c.render_priority = thu_tu
	if ten != "loc_bong":
		c.set_shader_parameter("cao_cot", cao)
	mi.material_override = c
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.custom_aabb = AABB(Vector3(-5, -1, -9), Vector3(10, cao + 2.0, 14))
	chat.append(c)
	add_child(mi)


## Ba lớp ống lồng nhau từ trong ra ngoài, thêm hai lớp váy bụi ở gốc. Chỗ thật của đỉnh do shader tính.
func _ong() -> ArrayMesh:
	var v := PackedVector3Array()
	var uv := PackedVector2Array()
	var uv2 := PackedVector2Array()
	var ix := PackedInt32Array()
	for lop: Vector2 in [Vector2(0.75, 1), Vector2(1.0, 1), Vector2(0.42, 0), Vector2(0.72, 0), Vector2(1.0, 0)]:
		var tang := 6 if lop.y > 0.5 else TANG
		var dau := v.size()
		for j in tang + 1:
			for i in VONG + 1:
				v.append(Vector3(float(i) / VONG, float(j) / tang, 0))
				uv.append(Vector2(float(i) / VONG, float(j) / tang))
				uv2.append(lop)
		for j in tang:
			for i in VONG:
				var a := dau + j * (VONG + 1) + i
				ix.append_array([a, a + 1, a + VONG + 2, a, a + VONG + 2, a + VONG + 1])
	var o := []
	o.resize(Mesh.ARRAY_MAX)
	o[Mesh.ARRAY_VERTEX] = v
	o[Mesh.ARRAY_TEX_UV] = uv
	o[Mesh.ARRAY_TEX_UV2] = uv2
	o[Mesh.ARRAY_INDEX] = ix
	var l := ArrayMesh.new()
	l.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, o)
	return l


## Nổi lên ở chỗ gần người nhất trong mấy chỗ, để đi đâu cũng có dịp thấy.
func _chon() -> void:
	if nv == null or duong.is_empty():
		return
	var gan := INF
	var cu := ke
	for i in duong.size():
		var d := Vector2(duong[i].x, duong[i].y).distance_to(Vector2(nv.position.x, nv.position.z)) + (9.0 if i == cu else 0.0)
		if d < gan:
			gan = d
			ke = i


func _process(delta: float) -> void:
	t += delta
	if t < 0.0 or duong.is_empty():
		return
	if t > DAI:
		t = randf_range(-6.0, -3.0)
		visible = false
		_chon()
		return
	var k := t / DAI
	var v := duong[ke]
	var x := lerpf(v.x, v.z, k) + sin(t * 1.1) * 0.9
	var z := lerpf(v.y, v.w, k) + cos(t * 0.8) * 0.6
	position = Vector3(x, MatCao.cao_tai(x, z), z)
	if visible:
		nga = nga.lerp(Vector2(truoc.x - x, truoc.z - z) / maxf(delta, 0.001) * 0.42, minf(delta * 1.6, 1.0)).limit_length(1.5)   # ngọn đi sau gốc
	else:
		nga = Vector2.ZERO
	truoc = position
	visible = true
	gio += delta
	var lon := smoothstep(0.0, 0.16, k) * (1.0 - smoothstep(0.82, 1.0, k))
	for c in chat:
		c.set_shader_parameter("gio_loc", gio)
		c.set_shader_parameter("lon", lon)
		c.set_shader_parameter("nga_sau", nga)
