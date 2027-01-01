extends Node3D
## Phái Cung giờ bắn thẳng (ten_thang.gd); tên vòng chỉ còn cho bản cất kho, còn huong_theo() và mấy hàm hình thì nơi khác vẫn dùng.
## Mũi tên bay vòng của phái Cung: lượn sang một bên, vòng ra sau lưng con quái rồi mới đâm ngược lại. Quái chạy đi đâu cũng theo tới.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAY := Vector3(0, 0.545, 0.839)      # hướng nhìn về máy quay
const NGOC := Color(0.8, 1.0, 0.86)

var tran: Node3D
var q: Node3D
var cuoi := Vector3.ZERO        # chỗ đâm tới; có q thì là ngực con quái
var tu := Vector3.ZERO
var huong := Vector3.RIGHT      # dùng khi quái đứng chồng lên chỗ bắn
var ben := 1.0
var vong := 1.6                 # lượn sang ngang mấy mét
var sau := 1.5                  # vòng ra sau lưng mấy mét
var cao := 0.5
var giay := 0.5
var co := 1.0
var trung: Callable             # trung.call(quai)
var het: Callable               # het.call(chỗ): tới nơi mà không có quái

var t := 0.0
var nhip := 0
var s: Sprite3D
var dai: Node3D


static func ban(tran_: Node3D, tu_: Vector3, q_: Node3D, cuoi_: Vector3, them: Dictionary) -> Node3D:
	var m: Node3D = load("res://chien_dau/ten_luon.gd").new()
	m.tran = tran_
	m.tu = tu_
	m.q = q_
	m.cuoi = cuoi_
	for ten: String in them:
		m.set(ten, them[ten])
	m.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	m.position = tu_
	tran_.add_child(m)
	return m


## Đặt hình (đầu hình bên phải) chỉ theo hướng h, mặt xoay về máy quay.
static func huong_theo(h: Vector3, co_: float) -> Basis:
	var x := h.normalized()
	var z := MAY - x * MAY.dot(x)
	z = z.normalized() if z.length() > 0.05 else Vector3.BACK
	return Basis(x * 0.92 * co_, z.cross(x) * 0.98 * co_, z)


## Mũi tên của người đang chơi (nam nữ mỗi người một kiểu, phep_gio.gd MUI); to: mũi lớn.
static func hinh_ten(co_khung := 0, bo := "", to := false) -> Sprite3D:
	var m: Array = load("res://chien_dau/phep_gio.gd").mui(bo, to)
	var h := DUNG_HINH.tao(m[0], m[1], m[2], false)
	h.set_meta("co", m[3])
	h.frame = co_khung
	h.material_override.set_shader_parameter("phat", 1.25)
	h.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	return h


func _ready() -> void:
	s = hinh_ten(0, tran.nguoi.bo_hinh, co > 1.5)
	add_child(s)
	dai = load("res://chien_dau/dai_gio.gd").moi(tran, 0.5 * co, 0.24, Color(0.42, 0.92, 0.55))
	dai.them(position)
	_dat(0.0)


func _dat(u: float) -> void:
	if is_instance_valid(q) and q.con_song():
		cuoi = q.position + Vector3(0, 0.9 + q.cao, 0)
	var w := (cuoi - tu) * Vector3(1, 0, 1)
	var h := w.normalized() if w.length() > 0.3 else huong
	var n := Vector3(-h.z, 0, h.x) * ben * vong
	var a := tu + h * w.length() * 0.35 + n
	var b := cuoi + h * sau + n * 0.9
	position = tu.bezier_interpolate(a, b, cuoi, u) + Vector3(0, sin(u * PI) * cao, 0)
	var di := tu.bezier_derivative(a, b, cuoi, u)
	if di.length() > 0.01:
		s.basis = huong_theo(di, co * 0.6 * float(s.get_meta("co")))


func _physics_process(delta: float) -> void:
	t += delta
	nhip += 1
	_dat(minf(t / giay, 1.0))
	s.frame = nhip / 3 % 8
	dai.them(position)
	if nhip % 6 == 0:
		hat_bay(tran, position, Vector3(randf_range(-0.4, 0.4), randf_range(0.3, 0.8), 0), 0.8)
	if t < giay:
		return
	if is_instance_valid(q) and q.con_song():
		if trung.is_valid():
			trung.call(q)
	elif het.is_valid():
		het.call(cuoi)
	queue_free()


func _exit_tree() -> void:
	if is_instance_valid(dai):
		dai.buong()


## Một hạt bồ công anh bay lơ lửng từ p đi `di` mét rồi tan.
static func hat_bay(tran_: Node3D, p: Vector3, di: Vector3, giay_: float, co_ := 1.0) -> Sprite3D:
	var h := DUNG_HINH.tao("kn_cu_hat", 8, 3, false)
	h.frame = randi() % 24
	h.material_override.set_shader_parameter("phat", 1.2)
	h.material_override.set_shader_parameter("bong", 0.25)
	h.material_override.set_shader_parameter("bong_mau", Color(0.95, 1.0, 0.95))
	h.scale *= co_
	h.position = p
	h.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran_.add_child(h)
	var tw := h.create_tween()
	tw.tween_property(h, "position", p + di, giay_).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_method(DUNG_HINH.chinh.bind(h.material_override, "tan"), 0.0, 1.0, giay_ * 0.4).set_delay(giay_ * 0.6)
	tw.tween_callback(h.queue_free)
	return h
