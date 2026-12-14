extends Node3D
## Hộ thân của Thủy Trượng ("Thủy Kính Hộ Thể"): một màn bong bóng nước bọc quanh người trong giay giây.
## Mỗi nhịp, con quái nào áp vào trong bán kính r bị nước hất văng ra ngoài, làm chậm và trúng nhẹ, để người
## đứng yên tiếp tục xả chiêu từ xa. Giảm sát thương phải nhận là phần buff của chiêu (du_lieu.gd "buff").
## Gắn làm con của nhân vật; hết giờ thì bong bóng vỡ tung.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const NHIP := 0.3

var tran: Node3D
var nguoi: CharacterBody3D
var giay := 5.0
var r := 2.8
var sat := 4.0
var t := 0.0
var nhip := 0.0
var hinh: Sprite3D
var den: OmniLight3D


func _ready() -> void:
	hinh = DUNG_HINH.tao("thuy_truong_k_bong", 4, 4, false)
	hinh.material_override.set_shader_parameter("phat", 1.1)
	hinh.offset = Vector2(77 * 0.5 - 38.0, 52.0 - 91 * 0.5)
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	hinh.position = Vector3(0, 1.0, 0.2)
	hinh.modulate.a = 0.6
	var co := hinh.scale * 1.9
	hinh.scale = co * 0.2
	add_child(hinh)
	hinh.create_tween().tween_property(hinh, "scale", co, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	den = OmniLight3D.new()
	den.light_color = Color(0.45, 0.8, 1.0)
	den.light_energy = 1.4
	den.omni_range = 3.2
	den.position = Vector3(0, 1.2, 0.6)
	add_child(den)


func _physics_process(delta: float) -> void:
	t += delta
	hinh.frame = int(t * 10.0) % 16
	# lúc sắp tan thì nhấp nháy
	if giay - t < 1.0:
		hinh.modulate.a = 0.35 + 0.25 * absf(sin(t * 14.0))
	nhip -= delta
	if nhip <= 0.0:
		nhip = NHIP
		_day_ra()
	if t >= giay or not is_instance_valid(nguoi):
		_vo()


func _day_ra() -> void:
	var goc: Vector3 = nguoi.position
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song():
			continue
		var v: Vector3 = q.position - goc
		v.y = 0.0
		if v.length() > r:
			continue
		var h: Vector3 = v.normalized() if v.length() > 0.1 else Vector3.RIGHT
		if q.trung_don(sat * randf_range(0.9, 1.1), h * 12.0):
			q.gay_hieu_ung("cham", 2.0, 0.5)
			tran.no(Vector3(q.position.x, 0.8, q.position.z + 0.2), 0.35, Color(0.45, 0.85, 1.3), 1.0)


func _vo() -> void:
	set_physics_process(false)
	if is_instance_valid(nguoi):
		tran.hinh_dong("thuy_truong_k_vo", 4, 3, 12, 91, 120, Vector2(50, 39), nguoi.position + Vector3(0, 1.0, 0.2), 16.0, false, 1.6, 1.15, 4)
	queue_free()
