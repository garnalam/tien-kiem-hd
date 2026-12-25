extends "res://canh/lua_chay.gd"
## Hiệu ứng phố rèn, dùng lại bộ hạt của lửa cháy.
## kieu: "khoi" = khói ống khói bốc cao, "hoi" = hơi nước thùng tôi kiếm, "tia" = tia lửa bắn từng nhịp búa ở đe.

@export var kieu := "khoi"
## Giây giữa hai nhát búa (chỉ dùng cho "tia").
@export var nhip := 1.1
## Người thợ (nguoi_cho.gd) đang đập: tia lửa bắn đúng khung búa chạm đe thay vì theo nhip.
@export var theo: NodePath
const KHUNG_CHAM := 5
var khung_cu := 0

var tia: GPUParticles3D
var cho := 0.0


## Khói và hơi: đốm tròn mờ dần ra mép (không để ô vuông).
func _tron(p: GPUParticles3D) -> void:
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.45, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.6), Color(1, 1, 1, 0)])
	var t2 := GradientTexture2D.new()
	t2.gradient = g
	t2.fill = GradientTexture2D.FILL_RADIAL
	t2.fill_from = Vector2(0.5, 0.5)
	t2.fill_to = Vector2(1.0, 0.5)
	t2.width = 16
	t2.height = 16
	var vl: StandardMaterial3D = (p.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = t2
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST


func _ready() -> void:
	match kieu:
		"khoi":
			_tron(_hat(34, 6.0, Vector2(0.9, 1.4), 0.3, 1.5,
				_mau([Color(0.4, 0.4, 0.47, 0.0), Color(0.46, 0.46, 0.54, 0.8), Color(0.62, 0.62, 0.7, 0.45), Color(0.8, 0.8, 0.88, 0.0)]), false, 0.12))
		"hoi":
			_tron(_hat(12, 2.4, Vector2(0.4, 0.8), 0.35, 0.45,
				_mau([Color(1, 1, 1, 0.0), Color(0.95, 0.97, 1, 0.38), Color(1, 1, 1, 0.0)]), false, 0.2))
		"tia":
			tia = _hat(16, 0.55, Vector2(2.2, 4.2), 0.05, 0.075,
				_mau([Color(1, 0.97, 0.7, 1), Color(1, 0.65, 0.2, 1), Color(1, 0.3, 0.05, 0.0)]), true, -9.0)
			tia.one_shot = true
			tia.explosiveness = 0.95
			tia.preprocess = 0.0
			(tia.process_material as ParticleProcessMaterial).spread = 65.0
			den = OmniLight3D.new()
			den.name = "DenTia"
			den.light_color = Color(1, 0.7, 0.35)
			den.light_energy = 0.0
			den.omni_range = 3.0
			den.position = Vector3(0, 0.4, 0.4)
			add_child(den)


func _process(delta: float) -> void:
	if tia == null:
		return
	cho -= delta
	den.light_energy = maxf(0.0, den.light_energy - delta * 5.0)
	if not theo.is_empty():
		var tho := get_node(theo)
		var k := int(tho.khung)
		cho = 0.0 if tho.dang == "rieng" and not tho.dang_noi and k == KHUNG_CHAM and khung_cu != k else 1.0
		khung_cu = k
	if cho <= 0.0:
		cho = nhip * randf_range(0.8, 1.3)
		tia.restart()
		den.light_energy = 1.6
