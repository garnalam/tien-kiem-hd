extends MultiMeshInstance3D
## Quầng sáng quanh nhiều ngọn đèn, vẽ chung một lượt cho nhẹ máy (canh/khong_khi/quang_tron.gdshader).

## Mỗi đèn: (x, y, z, đường kính quầng).
@export var cho: PackedVector4Array = []


func _ready() -> void:
	var q := QuadMesh.new()
	q.size = Vector2.ONE
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.mesh = q
	m.instance_count = cho.size()
	for i in cho.size():
		var c := cho[i]
		m.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ONE * c.w), Vector3(c.x, c.y, c.z)))
		m.set_instance_custom_data(i, Color(fposmod(i * 0.37, 1.0), 0, 0, 0))
	multimesh = m
	var v := ShaderMaterial.new()
	v.shader = preload("res://canh/khong_khi/quang_tron.gdshader")
	if material_override == null:            # map đặt màu quầng riêng (đèn bạc) thì giữ nguyên
		material_override = v
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	custom_aabb = AABB(Vector3(-60, -4, -60), Vector3(120, 20, 120))
