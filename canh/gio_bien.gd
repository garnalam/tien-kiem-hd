extends Node3D
## Gió biển nhìn thấy được: từng đợt gió kéo vệt trắng mảnh uốn lượn từ khơi vào bến, có vệt cuộn một vòng rồi tan.

@export var chat: ShaderMaterial
@export var nhan_vat: NodePath = ^"../NhanVat"
## Gió thổi về đâu (véc-tơ dài 1); mặc định từ khơi vào bến. x âm = thổi sang tây.
@export var huong := Vector3(0.77, 0.0, 0.64)
## Bật thì vệt gió lên cao theo nhân vật (map nhiều tầng).
@export var theo_cao := false
const SO := 7
var vet: Array = []
var rng := RandomNumberGenerator.new()
var nv: Node3D
var cho := 0.6
var con := 0


func _ready() -> void:
	rng.seed = 12
	nv = get_node_or_null(nhan_vat)
	var l := _luoi()
	for i in SO:
		var m := MeshInstance3D.new()
		m.mesh = l
		m.material_override = chat
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		m.visible = false
		m.rotation.y = atan2(-huong.z, huong.x)
		m.custom_aabb = AABB(Vector3(-2, -3, -3), Vector3(18, 7, 6))
		add_child(m)
		vet.append({"m": m, "tuoi": 9.0, "dai": 2.0})


## Dải mảnh 64 đốt; hình uốn lượn và vòng cuộn do shader tính.
func _luoi() -> ArrayMesh:
	var s := SurfaceTool.new()
	s.begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for i in 65:
		for k in 2:
			s.set_uv(Vector2(i / 64.0, k))
			s.add_vertex(Vector3(i / 64.0 * 13.0, 0, 0))
	return s.commit()


func _process(delta: float) -> void:
	cho -= delta
	if cho <= 0.0:
		if con <= 0:
			con = rng.randi_range(3, 5)                                 # một đợt gió vài vệt liền nhau, rồi lặng
		con -= 1
		cho = rng.randf_range(0.15, 0.5) if con > 0 else rng.randf_range(1.8, 3.6)
		_thoi()
	for v in vet:
		if v.tuoi < 1.0:
			v.tuoi += delta / v.dai
			(v.m as MeshInstance3D).set_instance_shader_parameter("tuoi", v.tuoi)
			if v.tuoi >= 1.0:
				v.m.visible = false


func _thoi() -> void:
	for v in vet:
		if v.tuoi >= 1.0:
			var p := nv.global_position if nv else Vector3.ZERO
			var m: MeshInstance3D = v.m
			var z := p.z + rng.randf_range(-19.0, 3.0)
			m.position = Vector3(p.x + rng.randf_range(-19.0, 5.0) * signf(huong.x), rng.randf_range(0.8, 3.6) if z < -8.0 else rng.randf_range(2.2, 4.4), z) + Vector3(0, p.y if theo_cao else 0.0, 0)
			v.tuoi = 0.0
			v.dai = rng.randf_range(1.5, 2.3)
			m.set_instance_shader_parameter("tuoi", 0.0)
			m.set_instance_shader_parameter("cuon", 1.0 if rng.randf() < 0.7 else 0.0)
			m.set_instance_shader_parameter("hat", rng.randf() * 10.0)
			m.visible = true
			return
