extends Node3D
## Chiêu K Thủy trượng "Thủy Lao": ngục nước xoáy (PixelLab, thuy_truong_k_cau.png) tụ lại quanh một con quái, nhấc nó lên lơ lửng,
## mỗi nhịp trúng nhẹ, hết giờ thì bóp lại, đập xuống đất và nước nổ tung.
## Khung: 0-7 tụ lại, 8-13 xoay (lặp), 14-16 bóp lại.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const GIU := 1.15
const ROI := 0.11            # bóp lại + rơi xuống đất
const CO := 0.8              # cầu vừa trùm con quái

var tran: Node3D
var nguoi: CharacterBody3D
var q: Node3D
var sat := 10.0
var t := 0.0
var nhip := 0.0
var hinh: Sprite3D
var den: OmniLight3D
var cao_dau := 0.0


func _ready() -> void:
	hinh = DUNG_HINH.tao("thuy_truong_k_cau", 6, 3, false)
	hinh.material_override.set_shader_parameter("phat", 1.15)
	hinh.offset = Vector2(148 * 0.5 - 77.0, 75.0 - 148 * 0.5)
	hinh.scale *= CO
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	add_child(hinh)
	den = OmniLight3D.new()
	den.light_color = Color(0.45, 0.8, 1.0)
	den.light_energy = 1.8
	den.omni_range = 2.6
	add_child(den)
	_theo()
	if is_instance_valid(q):
		q.nhot_nuoc(GIU, 1.5)


func _theo() -> void:
	if is_instance_valid(q):
		position = q.position + Vector3(0, q.cao + 0.95, 0.15)


func _physics_process(delta: float) -> void:
	t += delta
	if t < GIU:
		var f := int(t * 24.0)
		hinh.frame = f if f < 8 else 8 + int((t - 8.0 / 24.0) * 15.0) % 6
		_theo()
		cao_dau = position.y
	else:
		# bóp lại rồi rơi đập xuống đất
		var u := clampf((t - GIU) / ROI, 0.0, 1.0)
		hinh.frame = 14 + mini(int(u * 3.0), 2)
		if is_instance_valid(q):
			q.treo = 0.0
		position.y = lerpf(cao_dau, MatCao.cao_tai(position.x, position.z) + 0.7, u * u)
	nhip -= delta
	if nhip <= 0.0 and t > 0.3 and t < GIU and is_instance_valid(q) and q.con_song():
		nhip = 0.3
		if q.trung_don(sat * 0.12, Vector3.ZERO):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem * 0.3)
	if t < GIU and (not is_instance_valid(q) or not q.con_song()):
		t = GIU
	if t >= GIU + ROI:
		_no()


func _no() -> void:
	set_physics_process(false)
	tran.rung(0.3)
	tran.no_nuoc(Vector3(position.x, 0, position.z), 0.8)
	if is_instance_valid(q) and q.con_song():
		q.treo = 0.0
		if q.trung_don(sat * randf_range(0.95, 1.1), Vector3.ZERO, true):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
	queue_free()
