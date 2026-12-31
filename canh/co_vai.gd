extends MultiMeshInstance3D
## Vải buộc trên các cọc của một map, bay theo gió (canh/khong_khi/co_vai.gdshader). Vẽ chung một lượt cho cả map.

## Chỗ buộc (giữa mép vải áp vào cọc) và cỡ vải: Vector4(x, y, z, cỡ).
@export var cho: Array[Vector4] = []
@export var anh: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
## Gió thổi về đâu: 1 = sang đông, -1 = sang tây.
@export var chieu := -1.0
## Bề rộng mép vải so với bề dài 2.1 (cờ đuôi nheo hẹp, cờ trận rộng hơn).
@export var rong := 0.80
var nv: Node3D
var chat := ShaderMaterial.new()


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	nv = get_node_or_null(nhan_vat)
	chat.shader = preload("res://canh/khong_khi/co_vai.gdshader")
	chat.set_shader_parameter("anh", anh)
	chat.set_shader_parameter("chieu", chieu)
	chat.set_shader_parameter("rong", rong)
	material_override = chat
	var q := PlaneMesh.new()
	q.size = Vector2(1, 1)
	q.subdivide_width = 23
	q.subdivide_depth = 5
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.mesh = q
	m.instance_count = cho.size()
	var hop := AABB()
	for i in cho.size():
		var c := cho[i]
		var p := Vector3(c.x, c.y, c.z)
		m.set_instance_transform(i, Transform3D(Basis.IDENTITY, p))
		m.set_instance_custom_data(i, Color(fposmod(c.x * 0.37 + c.z * 0.61, 1.0), c.w, 0.92 + 0.14 * fposmod(c.x * 0.71, 1.0), 0.0))
		hop = hop.expand(p) if i else AABB(p, Vector3.ZERO)
	multimesh = m
	custom_aabb = hop.grow(3.2)


func _process(_d: float) -> void:
	if nv:
		chat.set_shader_parameter("nhan_vat", nv.global_position)
