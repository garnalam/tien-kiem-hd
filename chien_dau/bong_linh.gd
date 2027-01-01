extends Node3D
## Bóng lính Thiên Cương (chiêu mới phái Giáo): mượn hình đệ tử Thiên Cương, phủ ánh vàng. Chỉ là hình: chiêu nào thả ra thì chiêu đó tính đòn.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const CO := 0.66
const VANG := Color(1.0, 0.82, 0.4)
const KHUNG_DAM := [12, 13, 14, 15, 16, 17, 18, 19]
const GIO_DAM := 0.055             # mỗi khung đâm; mũi giáo tới nơi ở khung thứ tư
const CHAM := 0.17

var tran: Node3D
var s: Sprite3D
var t := 0.0
var dam_t := -1.0                  # đang đâm được bao lâu, -1: không đâm
var lao := 0.0                     # lúc đâm nhoài tới mấy mét
var huong := Vector3.RIGHT
var chay := false
var xung := false                  # chĩa giáo xông lên
var trinh := false                 # đứng chĩa giáo sẵn
var bien_t := -1.0
var song := INF                    # tự tan sau bấy nhiêu giây
var tre := 0.0                     # hiện ra trễ


static func tha(tran_: Node3D, p: Vector3, h: Vector3, song_ := INF, tre_ := 0.0) -> Node3D:
	var l: Node3D = load("res://chien_dau/bong_linh.gd").new()
	l.tran = tran_
	l.song = song_
	l.tre = tre_
	l.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	l.position = MatCao.san(p)
	tran_.add_child(l)
	l.nhin(h)
	return l


func _ready() -> void:
	s = DUNG_HINH.tao("nv_thien_cuong", 21, 1, true)
	s.scale *= CO
	s.material_override.set_shader_parameter("phat", 0.35)
	s.material_override.set_shader_parameter("bong", 0.26)
	s.material_override.set_shader_parameter("bong_mau", VANG)
	s.material_override.set_shader_parameter("tan", 1.0)
	s.visible = tre <= 0.0
	add_child(s)
	DUNG_HINH.nen(s, position.y)


## Hình chỉ có hai mặt trái, phải: đánh lên, xuống thì giữ mặt đang quay.
func nhin(h: Vector3) -> void:
	if h.length() > 0.1:
		huong = Vector3(h.x, 0, h.z).normalized()
	if absf(huong.x) > 0.15:
		s.flip_h = huong.x < 0.0
		s.material_override.set_shader_parameter("lat", -1.0 if s.flip_h else 1.0)


func dam(h := Vector3.ZERO, lao_ := 0.5) -> void:
	nhin(h)
	dam_t = 0.0
	lao = lao_


func dang_dam() -> bool:
	return dam_t >= 0.0


func bien() -> void:
	if bien_t < 0.0:
		bien_t = 0.0


func _process(delta: float) -> void:
	if tre > 0.0:
		tre -= delta
		return
	s.visible = true
	t += delta
	if t > song:
		bien()
	var tan := 1.0 - clampf(t / 0.16, 0.0, 1.0)
	if bien_t >= 0.0:
		bien_t += delta
		tan = clampf(bien_t / 0.28, 0.0, 1.0)
		if bien_t > 0.3:
			queue_free()
			return
	s.material_override.set_shader_parameter("tan", tan)
	# lúc mới hiện thì sáng loé rồi dịu xuống
	s.material_override.set_shader_parameter("bong", lerpf(1.0, 0.26, clampf(t / 0.35, 0.0, 1.0)))
	var toi := 0.0
	var nhun := 0.0
	if dam_t >= 0.0:
		dam_t += delta
		var k := int(dam_t / GIO_DAM)
		s.frame = KHUNG_DAM[mini(k, KHUNG_DAM.size() - 1)]
		toi = lao * (-0.35 * smoothstep(0.0, 0.1, dam_t) + 1.35 * smoothstep(0.1, CHAM, dam_t)) * (1.0 - smoothstep(0.3, 0.45, dam_t))
		if dam_t > 0.45:
			dam_t = -1.0
	elif xung:
		s.frame = 15 + int(t * 12.0 + get_index()) % 3
		nhun = 0.16 * absf(sin(t * 13.0 + get_index() * 0.9))
	elif chay:
		s.frame = 4 + int(t * 15.0 + get_index()) % 8
	elif trinh:
		s.frame = 14
	else:
		s.frame = int(t * 5.0 + get_index()) % 4
	s.position = Vector3(0, 1.794 * CO + 0.02 + nhun, 0) + huong * toi
