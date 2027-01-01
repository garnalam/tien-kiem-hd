extends RefCounted
## Đồ nghề gió và lá của phái Cung (đòn thường lẫn chiêu mới): tụ gió lúc giương cung, vòng gió bung lúc buông tên, mây hoa nở chỗ tên trúng.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TL := preload("res://chien_dau/ten_luon.gd")
const DAI := preload("res://chien_dau/dai_gio.gd")
const NGOC := Color(0.8, 1.0, 0.86)
const XANH := Color(0.42, 0.92, 0.55)
const TAM := ["kn_cu_la", "kn_cu_tla", "kn_cu_tlon", "kn_cn_vong", "kn_cn_gio", "kn_cn_no", "kn_cn_tnho", "kn_cn_tcuoi", "kn_cu_ten", "kn_cu_hat"]
## Mũi tên của từng người: [tấm hình, cột, hàng, cỡ] cho mũi thường và mũi lớn.
const MUI := {
	"moc_cung_nu": {"nho": ["kn_cu_tla", 4, 2, 1.25], "to": ["kn_cu_tlon", 4, 2, 1.0]},
	"moc_cung": {"nho": ["kn_cn_tnho", 4, 2, 0.95], "to": ["kn_cn_tcuoi", 4, 2, 0.85]},
}


static func mui(bo: String, to: bool) -> Array:
	return MUI.get(bo, MUI["moc_cung_nu"])["to" if to else "nho"]


static func hinh(tran: Node3D, ten: String, cot: int, hang: int, p: Vector3, co: float, phat := 1.1) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, cot, hang, false)
	s.material_override.set_shader_parameter("phat", phat)
	s.scale *= co
	s.position = p
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	return s


## Chạy hình từ khung a tới khung b trong `giay` giây rồi bỏ.
static func chay(s: Sprite3D, a: int, b: int, giay: float) -> Tween:
	s.frame = a
	var tw := s.create_tween()
	tw.tween_property(s, "frame", b, giay)
	tw.tween_callback(s.queue_free)
	return tw


## Một chiếc lá bay từ p đi `di` mét, vừa bay vừa lật.
static func la(tran: Node3D, p: Vector3, di: Vector3, giay: float, co := 1.0, vao := false) -> void:
	var s := hinh(tran, "kn_cu_la", 8, 1, p, co, 1.0)
	s.material_override.set_shader_parameter("nhuom", Color(0.05, 0.32, 0.1))
	s.rotation.z = randf() * TAU
	var a := randi() % 8
	var tw := s.create_tween()
	tw.tween_property(s, "position", p + di, giay).set_ease(Tween.EASE_IN if vao else Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	tw.parallel().tween_property(s, "rotation:z", s.rotation.z + randf_range(-4.0, 4.0), giay)
	tw.parallel().tween_method(func(x: float) -> void: s.frame = (a + int(x)) % 8, 0.0, giay * 20.0, giay)
	tw.parallel().tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, giay * 0.35).set_delay(giay * 0.65)
	tw.tween_callback(s.queue_free)


## Vòng gió quay (nhìn nghiêng thành bầu dục dẹt vắt ngang đường tên) nở ra từ cỡ a tới cỡ b.
static func vong(tran: Node3D, p: Vector3, h: Vector3, a: float, b: float, giay: float, dep := 0.36, tu := 5, toi := 16) -> void:
	var s := hinh(tran, "kn_cn_vong", 6, 3, p, 1.0, 1.15)
	var g := TL.huong_theo(h, 1.0)
	var dat := func(x: float) -> void: s.basis = Basis(g.x * dep * x, g.y * x, g.z)
	dat.call(a)
	s.create_tween().tween_method(dat, a, b, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	chay(s, tu, toi, giay)


## Giương cung: vòng gió khép lại ở đầu mũi tên, lá bị hút về tay.
static func tu_gio(tran: Node3D, p: Vector3, h: Vector3, giay: float, co := 1.0) -> void:
	vong(tran, p + h * 0.5, h, 0.8 * co, 0.2 * co, giay, 0.4, 5, 11)
	for i in int(7 * co):
		var g := randf() * TAU
		var q := p + Vector3(cos(g) * 1.7, sin(g) * 1.2 + 0.1, randf_range(0.0, 0.3)) * co
		la(tran, q, (p + h * 0.4 - q) * 0.92, giay * randf_range(0.7, 1.0), 0.8, true)


## Buông tên: vòng gió bung ngang đường tên, lưỡi gió lá trúc quất theo (mũi mạnh), lá văng tới trước.
static func pha_ten(tran: Node3D, p: Vector3, h: Vector3, co := 1.0, manh := false) -> void:
	vong(tran, p + h * 0.55, h, 0.16 * co, 0.46 * co, 0.24)
	if manh:
		vong(tran, p + h * 1.3, h, 0.12 * co, 0.7 * co, 0.34)
		var s := hinh(tran, "kn_cn_gio", 5, 3, p + h * 0.2 + Vector3(0, 0, 0.1), 0.62 * co, 1.0)
		s.flip_h = h.x > 0.0
		chay(s, 7, 14, 0.3)
	for i in (9 if manh else 4):
		la(tran, p + h * 0.4, h * randf_range(1.0, 3.2) * co + Vector3(randf_range(-0.4, 0.4), randf_range(-0.5, 0.9), randf_range(-0.3, 0.3)), randf_range(0.3, 0.55), randf_range(0.6, 0.95))


## Tên trúng: đoá mây gió nở bung, lá văng ra quanh. h: hướng tên bay tới (lá văng theo nhiều hơn).
static func no_la(tran: Node3D, p: Vector3, co := 1.0, h := Vector3.ZERO) -> void:
	var s := hinh(tran, "kn_cn_no", 7, 3, p, 0.27 * co, 1.1)
	s.rotation.z = randf() * TAU
	chay(s, 2, 17, 0.3)
	for i in int(3 + 3 * co):
		var g := randf() * TAU
		la(tran, p, Vector3(cos(g) * 1.1, sin(g) * 0.8 + 0.3, 0.1) * co + h * randf_range(0.3, 1.4), randf_range(0.3, 0.5), randf_range(0.55, 0.9))


## Cột gió lá quay quanh chỗ p: mấy lưỡi gió lá trúc chồng nhau, dưới rộng trên hẹp, trôi đi `di` mét.
static func loc(tran: Node3D, p: Vector3, di: Vector3, giay: float, co := 1.0, truoc := 0.35) -> void:
	for i in 5:
		var s := hinh(tran, "kn_cn_gio", 5, 3, p + Vector3(0, 0.3 + 0.55 * i * co, truoc), 1.0, 1.0)
		var g: float = (0.72 + 0.13 * i) * co      # lốc xoè dần lên trên
		s.scale *= Vector3(g, g * 0.85, 1.0)
		var pha := i * 3
		var tw := s.create_tween()
		tw.tween_method(func(x: float) -> void: s.frame = (int(x) + pha) % 10, 0.0, giay * 30.0, giay)
		tw.parallel().tween_property(s, "position", s.position + di, giay).set_ease(Tween.EASE_IN_OUT).set_trans(Tween.TRANS_SINE)
		tw.tween_property(s, "frame", 14, 0.16).from(10)
		tw.tween_callback(s.queue_free)
