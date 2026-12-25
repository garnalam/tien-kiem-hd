extends Node
## Đi vào phía sau cổ thụ (z nhỏ hơn z_mo) thì phần cây trên cao thưa dần, ra lại thì hiện dần.

@export var muc_tieu: Node3D
@export var vat_lieu: ShaderMaterial
## Đi quá vạch này về phía bắc thì bắt đầu mờ.
@export var z_mo := 2.2
## Trong khung này (x0, z0, rộng, sâu) thì không mờ, dù đã qua vạch (ví dụ đang đứng trên đài giữa hai cây).
@export var bo_qua := Rect2()
## Có khung này thì chỉ mờ khi đứng trong đó (mái nhà bước vào được); bỏ qua z_mo.
@export var chi_trong := Rect2()

var mo := 0.0


func _ready() -> void:
	mo = _dich() if muc_tieu else 0.0
	vat_lieu.set_shader_parameter("mo", mo)


func _process(delta: float) -> void:
	var dich := _dich()
	if is_equal_approx(mo, dich):
		return
	mo = move_toward(mo, dich, delta * 2.2)
	vat_lieu.set_shader_parameter("mo", mo)


func _dich() -> float:
	var p := muc_tieu.position
	if chi_trong.has_area():
		return 1.0 if chi_trong.has_point(Vector2(p.x, p.z)) else 0.0
	return 1.0 if p.z < z_mo and not bo_qua.has_point(Vector2(p.x, p.z)) else 0.0
