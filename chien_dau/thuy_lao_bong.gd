extends Node3D
## Chiêu K Thủy trượng "Thủy Lao": một bong bóng nước (PixelLab) bọc lấy một con quái, nhấc nó lên lơ lửng,
## mỗi nhịp trúng nhẹ, hết giờ thì bong bóng nổ tung, quái bị đập xuống đất.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const GIU := 1.3

var tran: Node3D
var nguoi: CharacterBody3D
var q: Node3D
var sat := 10.0
var t := 0.0
var nhip := 0.0
var hinh: Sprite3D
var den: OmniLight3D


func _ready() -> void:
	hinh = DUNG_HINH.tao("thuy_truong_k_bong", 4, 4, false)
	hinh.material_override.set_shader_parameter("phat", 1.2)
	hinh.offset = Vector2(77 * 0.5 - 38.0, 52.0 - 91 * 0.5)
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	var co := hinh.scale
	hinh.scale = co * 0.2
	add_child(hinh)
	hinh.create_tween().tween_property(hinh, "scale", co * 1.15, 0.28).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	den = OmniLight3D.new()
	den.light_color = Color(0.45, 0.8, 1.0)
	den.light_energy = 1.6
	den.omni_range = 2.4
	add_child(den)
	_theo()
	tran.no(position, 0.6, Color(0.45, 0.85, 1.3))
	if is_instance_valid(q):
		q.nhot_nuoc(GIU, 1.5)


func _theo() -> void:
	if is_instance_valid(q):
		position = q.position + Vector3(0, q.cao + 0.95, 0.15)


func _physics_process(delta: float) -> void:
	t += delta
	hinh.frame = int(t * 10.0) % 16
	_theo()
	nhip -= delta
	if nhip <= 0.0 and t > 0.3 and t < GIU and is_instance_valid(q) and q.con_song():
		nhip = 0.3
		if q.trung_don(sat * 0.12, Vector3.ZERO):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.3)
	if t >= GIU or not is_instance_valid(q) or not q.con_song():
		_no()


func _no() -> void:
	set_physics_process(false)
	tran.rung(0.3)
	tran.hinh_dong("thuy_truong_k_vo", 4, 3, 12, 91, 120, Vector2(50, 39), position, 16.0, false, 1.3, 1.15, 4)
	tran.no(position, 0.9, Color(0.45, 0.85, 1.3))
	if is_instance_valid(q) and q.con_song():
		q.treo = 0.0
		if q.trung_don(sat * randf_range(0.95, 1.1), Vector3.ZERO, true):
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
	queue_free()
