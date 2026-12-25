extends "res://canh/lua_chay.gd"
## Tàn lửa bay lên từ một vùng rộng (lối vào Biển Lửa): hạt than hồng lững lờ + quầng sáng cam thở chậm theo nhịp lửa.

@export var hop := Vector3(3.5, 0.4, 5.0)
@export var so_hat := 40


func _ready() -> void:
	for lop: Array in [[so_hat, 3.6, Vector2(0.8, 1.7), 0.09], [int(so_hat * 0.4), 5.0, Vector2(0.4, 0.9), 0.15]]:
		var p := _hat(lop[0], lop[1], lop[2], 0.2, lop[3],
			_mau([Color(1, 0.8, 0.4, 0.0), Color(1, 0.72, 0.28, 0.95), Color(1, 0.4, 0.1, 0.8), Color(0.7, 0.15, 0.05, 0.0)]), true, 0.1)
		var m: ParticleProcessMaterial = p.process_material
		m.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
		m.emission_box_extents = hop
		m.spread = 34.0
		m.turbulence_enabled = true
		m.turbulence_noise_strength = 0.6
		m.turbulence_noise_scale = 2.2
	den = OmniLight3D.new()
	den.name = "DenLua"
	den.light_color = Color(1, 0.52, 0.2)
	den.omni_range = tam_den
	den.omni_attenuation = 0.8
	add_child(den)


func _process(delta: float) -> void:
	t += delta
	# lửa ở Biển Lửa cũng "thở": phồng lên rồi hạ xuống một nhịp
	den.light_energy = nang_den * (0.78 + 0.22 * sin(t * 1.3) + 0.04 * sin(t * 9.0))
