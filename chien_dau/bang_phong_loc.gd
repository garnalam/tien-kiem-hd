extends Node3D
## Chiêu K Thủy quạt "Băng Phong Toàn": một cơn lốc nước băng (PixelLab) lướt tới trước, hơi lượn theo quái gần nhất,
## hút quái xung quanh vào tâm, cắt nhẹ liên tục và làm chúng chậm lại; hết giờ thì nổ tung thành mảnh băng.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const SONG := 2.4        # giây lốc tồn tại
const TOC := 4.2         # m/s
const HUT := 3.6         # bán kính hút
const CAT := 1.6         # bán kính bị cắt, bị cuốn
const VONG := 0.85       # quái bị cuốn bay vòng ở bán kính này

var tran: Node3D
var nguoi: CharacterBody3D
var huong := Vector3.LEFT
var sat := 10.0
var t := 0.0
var nhip := 0.0
var hinh: Sprite3D
var den: OmniLight3D
var co0: Vector3


func _ready() -> void:
	hinh = DUNG_HINH.tao("thuy_quat_k_loc", 4, 4, false)
	hinh.material_override.set_shader_parameter("phat", 1.2)
	hinh.offset = Vector2(78 * 0.5 - 39.0, 107.0 - 120 * 0.5)
	hinh.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	co0 = hinh.scale * 1.35
	hinh.scale = co0 * Vector3(0.3, 0.1, 1.0)
	add_child(hinh)
	hinh.create_tween().tween_property(hinh, "scale", co0, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	den = OmniLight3D.new()
	den.light_color = Color(0.5, 0.85, 1.0)
	den.light_energy = 2.2
	den.omni_range = 4.0
	den.position = Vector3(0, 1.4, 0.3)
	add_child(den)


func _physics_process(delta: float) -> void:
	t += delta
	hinh.frame = int(t * 16.0) % 16
	# lượn nhẹ về phía quái gần nhất phía trước
	var gan: Node3D = null
	var kc := 6.0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if q.con_song() and v.length() < kc and v.normalized().dot(huong) > 0.2:
			gan = q
			kc = v.length()
	if gan:
		var v := gan.position - position
		v.y = 0.0
		huong = huong.lerp(v.normalized(), 1.0 - exp(-2.5 * delta)).normalized()
	position += huong * TOC * delta
	# hút quái về vòng xoáy; quái lọt vào lốc thì bị cuốn bay vòng quanh, đi theo lốc
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if not q.con_song():
			continue
		var v := position - q.position
		v.y = 0.0
		var d := v.length()
		if d > HUT or d < 0.01:
			continue
		var n := v / d
		q.position += n * clampf(d - VONG, -2.0 * delta, (HUT - d + 1.0) * 1.6 * delta)
		if d < CAT:
			q.position += Vector3(-n.z, 0, n.x) * 3.2 * delta + huong * TOC * delta
			q.nhot_nuoc(0.3, 0.75)
	nhip -= delta
	if nhip <= 0.0 and t > 0.15:
		nhip = 0.22
		var trung := 0
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if q.con_song() and v.length() < CAT:
				q.lam_cham(1.2)
				if q.trung_don(sat * 0.09 * randf_range(0.9, 1.1), Vector3.ZERO):
					trung += 1
		if trung > 0:
			nguoi.them_kiem_khi(nguoi.kiem_khi_chem * 0.25 * mini(trung, 3))
			tran.rung(0.06)
	if t >= SONG:
		_no()


func _no() -> void:
	set_physics_process(false)
	tran.rung(0.4)
	tran.no(position + Vector3(0, 1.0, 0.2), 1.2, Color(0.5, 0.9, 1.3))
	tran.hinh_dong("thuy_quat_k_vo", 4, 3, 10, 93, 121, Vector2(49, 44), position + Vector3(0, 1.1, 0.2), 14.0, false, 1.5, 1.2)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if q.con_song() and v.length() < 2.6:
			q.treo = 0.0
			q.lam_cham(2.5)
			if q.trung_don(sat * randf_range(0.95, 1.1), (v.normalized() if v.length() > 0.1 else huong) * 9.0, true):
				nguoi.them_kiem_khi(nguoi.kiem_khi_chem)
				q.hat_tung(6.0)
	var tw := create_tween()
	tw.tween_property(hinh, "scale", co0 * Vector3(1.6, 0.05, 1.0), 0.16)
	tw.parallel().tween_property(den, "light_energy", 0.0, 0.3)
	tw.tween_callback(queue_free)
