extends Node3D
## Ấn của các hệ Kim, Mộc, Thủy, Thổ trên một con quái (Hỏa dùng hoa_an.gd riêng): mỗi tầng là một vật nhỏ của hệ
## cắm quanh chân nó (Kim: thanh kiếm vàng, Mộc: gai lá, Thủy: giọt nước, Thổ: mũi đá), tối đa TOI_DA tầng.
## Chiêu gắn thêm tầng (khóa "an"), chiêu khác kích nổ (khóa "no_an"): mỗi tầng thêm sát thương, kích nổ thì
## gây hiệu ứng của hệ (chien_dau.gd _no_an_he). Không được gắn thêm thì tắt sau GIO giây. Gắn làm con của quái.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TOI_DA := 3
const GIO := 6.0
const ANH := {"kim": "kim_kiem_nho", "moc": "moc_nho", "thuy": "thuy_nho", "tho": "tho_nho"}

var he := "kim"
var so := 0
var con := GIO
var t := 0.0
var vat: Array[Sprite3D] = []


static func _ten(he_an: String) -> String:
	return "An_" + he_an


## Gắn thêm n tầng ấn hệ he_an lên quái q. Trả về số tầng sau khi gắn.
static func gan(q: Node3D, he_an: String, n: int) -> int:
	var a: Node3D = q.get_node_or_null(_ten(he_an))
	if a == null:
		a = new()
		a.he = he_an
		a.name = _ten(he_an)
		q.add_child(a)
	a.so = mini(a.so + n, TOI_DA)
	a.con = GIO
	a._ve()
	return a.so


static func dem(q: Node3D, he_an: String) -> int:
	var a: Node3D = q.get_node_or_null(_ten(he_an))
	return a.so if a != null else 0


## Lấy hết ấn ra (để kích nổ). Trả về số tầng đã lấy.
static func lay(q: Node3D, he_an: String) -> int:
	var a: Node3D = q.get_node_or_null(_ten(he_an))
	if a == null:
		return 0
	var n: int = a.so
	a.name = "AnDaNo"
	a.queue_free()
	return n


func _ve() -> void:
	while vat.size() < so:
		var s := DUNG_HINH.tao(ANH.get(he, "kim_kiem_nho"), 1, 1, false)
		s.material_override.set_shader_parameter("phat", 1.35)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s)
		vat.append(s)
		# vừa cắm xuống: rơi nhanh từ trên
		s.position.y = 1.6
		var tw := s.create_tween()
		tw.tween_property(s, "position:y", 0.42, 0.12).set_ease(Tween.EASE_IN)
	for i in vat.size():
		var g := TAU * i / vat.size() + 0.4
		vat[i].position.x = cos(g) * 0.5
		vat[i].position.z = sin(g) * 0.32
		vat[i].rotation.z = -cos(g) * 0.35
		vat[i].scale = Vector3(0.88, 1.05, 1.0) * (0.5 + 0.08 * so)


func _process(delta: float) -> void:
	t += delta
	con -= delta
	var q := get_parent()
	if con <= 0.0 or q == null or not q.con_song():
		queue_free()
		return
	for i in vat.size():
		vat[i].material_override.set_shader_parameter("phat", 1.15 + 0.35 * absf(sin(t * 5.0 + i * 1.7)))
		vat[i].modulate.a = 1.0 if con > 1.0 else con
