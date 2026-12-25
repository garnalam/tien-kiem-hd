extends "res://canh/lua_chay.gd"
## Lửa tím của Hắc Vực, đốt bằng hồn quỷ: ngọn lửa ngả về phía người lại gần, tàn sáng bốc chậm rồi tan.

@export var nhan_vat: NodePath = ^"../NhanVat"
## Người vào trong tầm này thì lửa bắt đầu ngả theo.
@export var tam_nga := 6.5
var nv: Node3D
var ngon: Array[GPUParticles3D] = []
var nga := Vector3.ZERO


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	# thân lửa tím sẫm (phủ màu, không cộng sáng), lõi sáng nhỏ bên trong, tàn bay lên
	ngon.append(_hat(22, 0.95, Vector2(1.0, 1.7), 0.17, 0.34,
		_mau([Color(0.40, 0.14, 0.85, 0.0), Color(0.36, 0.10, 0.80, 0.80), Color(0.22, 0.05, 0.56, 0.62), Color(0.10, 0.02, 0.28, 0.0)]), false, 0.5))
	ngon.append(_hat(12, 0.62, Vector2(0.8, 1.4), 0.10, 0.22,
		_mau([Color(0.55, 0.32, 0.9, 0.0), Color(0.55, 0.30, 0.85, 0.75), Color(0.34, 0.10, 0.70, 0.5), Color(0.14, 0.03, 0.34, 0.0)]), true, 0.6))
	ngon.append(_hat(12, 2.4, Vector2(0.8, 1.6), 0.24, 0.07,
		_mau([Color(0.8, 0.6, 1.0, 1.0), Color(0.55, 0.25, 0.95, 0.9), Color(0.3, 0.1, 0.65, 0.0)]), true, 0.15))
	for k in 2:      # lưỡi lửa nhọn dần lên trên
		var c := Curve.new()
		c.add_point(Vector2(0, 0.75))
		c.add_point(Vector2(0.25, 1.0))
		c.add_point(Vector2(1, 0.22))
		var ct := CurveTexture.new()
		ct.curve = c
		(ngon[k].process_material as ParticleProcessMaterial).scale_curve = ct
	den = OmniLight3D.new()
	den.name = "DenTim"
	den.light_color = Color(0.66, 0.38, 1.0)
	den.light_energy = nang_den
	den.omni_range = tam_den
	den.position = Vector3(0, 0.7, 0.5)
	add_child(den)


func _process(delta: float) -> void:
	super(delta)
	var dich := Vector3.ZERO
	if nv:
		var v := nv.global_position - global_position
		v.y = 0.0
		var xa := v.length()
		if xa < tam_nga and xa > 0.3:
			dich = v / xa * (2.8 * (1.0 - xa / tam_nga) + 0.7)
	nga = nga.lerp(dich, 1.0 - exp(-2.5 * delta))
	for i in ngon.size():
		var m: ParticleProcessMaterial = ngon[i].process_material
		m.gravity = Vector3(0.1 + nga.x, 0.15 if i == 2 else 0.55, nga.z)
