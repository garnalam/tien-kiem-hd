extends RefCounted
## Đồ nghề nước của phái Trượng (Một Hơi Thở): bọt nổi, vòng nước bung, tia nước thẳng, chỗ nước nổ.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PG := preload("res://chien_dau/phep_gio.gd")
const TL := preload("res://chien_dau/ten_luon.gd")
const LAM := Color(0.4, 0.8, 1.0)
const TAM := ["bt_bot", "kn_cn_vong", "kn_trnu_vo", "thuy_truong_jj_cau", "thuy_truong_k_vo", "thuy_truong_jjj_no", "thuy_quat_nu_sen", "vet_dam", "song"]


## Bọt nhỏ nổi lên từ p, lắc lư rồi vỡ.
static func bot(tran: Node3D, p: Vector3, len_: float, giay: float, co := 0.8) -> void:
	var s := PG.hinh(tran, "bt_bot", 8, 1, p, co, 1.1)
	var nho := randf() < 0.6
	s.frame = 6 if nho else randi() % 2
	var pha := randf() * TAU
	var tw := s.create_tween()
	tw.tween_method(func(u: float) -> void: s.position = p + Vector3(0.12 * sin(u * 9.0 + pha), len_ * u, 0), 0.0, 1.0, giay)
	if not nho:
		tw.tween_property(s, "frame", 4, 0.12).from(2)
	tw.tween_callback(s.queue_free)


## Vòng nước vắt ngang hướng h, nở từ cỡ a tới b.
static func vong(tran: Node3D, p: Vector3, h: Vector3, a: float, b: float, giay: float, dep := 0.36) -> void:
	var s := PG.hinh(tran, "kn_cn_vong", 6, 3, p, 1.0, 1.2)
	s.material_override.set_shader_parameter("bong", 0.8)
	s.material_override.set_shader_parameter("bong_mau", Color(0.55, 0.88, 1.0))
	var g := TL.huong_theo(h, 1.0)
	var dat := func(x: float) -> void: s.basis = Basis(g.x * dep * x, g.y * x, g.z)
	dat.call(a)
	s.create_tween().tween_method(dat, a, b, giay).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	PG.chay(s, 5, 16, giay)


## Tụ phép: vòng nước khép lại ở đầu trượng, bọt bị hút về.
static func tu(tran: Node3D, p: Vector3, h: Vector3, giay: float, co := 1.0) -> void:
	vong(tran, p, h, 0.75 * co, 0.15 * co, giay)
	for i in int(6 * co):
		var g := randf() * TAU
		var q := p + Vector3(cos(g) * 1.3, sin(g), 0.1) * co
		var s := PG.hinh(tran, "bt_bot", 8, 1, q, 0.8, 1.1)
		s.frame = 6
		var tw := s.create_tween()
		tw.tween_property(s, "position", p, giay * randf_range(0.6, 1.0)).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
		tw.tween_callback(s.queue_free)


## Nước nổ toé ngay trên người quái.
static func no(tran: Node3D, p: Vector3, co := 1.0) -> void:
	var s := PG.hinh(tran, "kn_trnu_vo", 5, 5, p + Vector3(0, 0, 0.3), 0.6 * co, 1.15)
	PG.chay(s, 0, 9, 0.32)
	for i in int(4 * co):
		bot(tran, p + Vector3(randf_range(-0.4, 0.4), randf_range(-0.2, 0.3), 0.35), randf_range(0.6, 1.3), randf_range(0.4, 0.8))


## Tia nước mảnh, thẳng từ a tới b (đã tới nơi), tan trong `giay`.
static func tia(tran: Node3D, a: Vector3, b: Vector3, rong: float, giay: float) -> void:
	var v := b - a
	for lop: Array in [[rong, Color(0.25, 0.65, 1.0), 0.75], [rong * 0.4, Color(0.95, 1.0, 1.0), 1.0]]:
		var m: MeshInstance3D = tran.mat_phang("vet_dam", tran, v, Vector2(v.length() * 1.08, lop[0]), 0.5)
		m.material_override.set_shader_parameter("bong", 1.0)
		m.material_override.set_shader_parameter("bong_mau", lop[1])
		m.position = (a + b) * 0.5
		var tw := m.create_tween()
		tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, giay * lop[2])
		tw.tween_callback(m.queue_free)
