extends "res://canh/lua_chay.gd"
## Bánh đá mài: quay khi người thợ đang ép đao lên, tia lửa bắn theo chiều quay; đang nói chuyện thì bánh chậm dần rồi đứng.
## Nút đặt ở tâm trục bánh đá; vành trên chạy từ trái sang phải.

@export var tho: Node3D
@export var banh: Node3D
@export var ban_kinh := 0.62
var toc := 0.0
var tia: GPUParticles3D


func _ready() -> void:
	tia = _hat(18, 0.42, Vector2(1.6, 3.2), 0.03, 0.05,
		_mau([Color(1, 0.97, 0.72, 1), Color(1, 0.68, 0.22, 1), Color(1, 0.3, 0.05, 0.0)]), true, -7.0)
	var m: ParticleProcessMaterial = tia.process_material
	m.direction = Vector3(1, 0.35, 0.25)
	m.spread = 20.0
	tia.position = Vector3(0.1, ban_kinh + 0.02, 0.05)


func _process(delta: float) -> void:
	var lam: bool = tho.dang == "rieng" and not tho.dang_noi
	toc = lerpf(toc, 6.5 if lam else 0.0, 1.0 - exp(-(3.0 if lam else 1.4) * delta))
	banh.rotation.z -= toc * delta
	tia.emitting = lam and toc > 4.0
