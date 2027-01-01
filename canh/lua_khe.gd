extends MultiMeshInstance3D
## Lửa cháy kín đáy khe sâu ở Biển Lửa: nhiều ngọn đứng so le, mỗi ngọn tự phồng xẹp một nhịp. Chỉ để nhìn, khe đã có viền chặn.

## Từng ngọn: (x, y chân lửa, z, cỡ).
@export var cho: PackedVector4Array = []

const ANH := preload("res://canh/hoa/bien_lua/lua_khi.png")
const RONG := 116.0 / 24.0
const CAO := 108.0 / 24.0 / 0.839


func _ready() -> void:
	var vl := ShaderMaterial.new()
	vl.shader = preload("res://canh/khong_khi/lua_khi.gdshader")
	vl.set_shader_parameter("anh", ANH)
	var q := QuadMesh.new()
	q.size = Vector2(RONG, CAO)
	q.center_offset = Vector3(0, CAO / 2.0, 0)
	q.material = vl
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.mesh = q
	m.instance_count = cho.size()
	for i in cho.size():
		var c := cho[i]
		m.set_instance_transform(i, Transform3D(Basis().scaled(Vector3(c.w * (-1.0 if i % 2 else 1.0), c.w, 1.0)), Vector3(c.x, c.y, c.z)))
		m.set_instance_custom_data(i, Color(fposmod(i * 0.381966, 1.0), 0.9 + 0.1 * fposmod(i * 0.27, 1.0), 0, 0))
	multimesh = m
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	custom_aabb = AABB(Vector3(-40, -8, -64), Vector3(80, 20, 128))
