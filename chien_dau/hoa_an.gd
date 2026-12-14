extends Node3D
## Hỏa ấn trên một con quái (class Đao Hỏa): mỗi tầng là một ngọn lửa nhỏ cháy quanh chân nó, tối đa TOI_DA tầng.
## Chiêu đao gắn thêm tầng (khóa "an" trong bước chuoi), chiêu khác kích nổ (khóa "no_an"): mỗi tầng thêm sát thương.
## Không được gắn thêm thì tắt sau GIO giây. Gắn làm con của quái nên đi theo nó.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const TOI_DA := 3
const GIO := 6.0
const PX := 0.04375

var so := 0
var con := GIO
var t := 0.0
var lua: Array[Sprite3D] = []


## Gắn thêm n tầng lên quái q (tạo ấn nếu chưa có). Trả về số tầng sau khi gắn.
static func gan(q: Node3D, n: int) -> int:
	var a: Node3D = q.get_node_or_null("HoaAn")
	if a == null:
		a = new()
		a.name = "HoaAn"
		q.add_child(a)
	a.so = mini(a.so + n, TOI_DA)
	a.con = GIO
	a._ve()
	return a.so


## Số tầng đang có trên q.
static func dem(q: Node3D) -> int:
	var a: Node3D = q.get_node_or_null("HoaAn")
	return a.so if a != null else 0


## Lấy hết ấn trên q ra (để kích nổ). Trả về số tầng đã lấy.
static func lay(q: Node3D) -> int:
	var a: Node3D = q.get_node_or_null("HoaAn")
	if a == null:
		return 0
	var n: int = a.so
	a.name = "HoaAnDaNo"
	a.queue_free()
	return n


func _ve() -> void:
	while lua.size() < so:
		var s := DUNG_HINH.tao("tieu4_dat", 16, 1, false)
		s.material_override.set_shader_parameter("phat", 1.15)
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s)
		lua.append(s)
	# các ngọn lửa xếp vòng quanh chân, nhiều tầng thì cháy to hơn
	for i in lua.size():
		var g := TAU * i / lua.size() + 0.5
		lua[i].position = Vector3(cos(g) * 0.45, 15 * PX * (0.6 + 0.12 * so), sin(g) * 0.3)
		lua[i].scale = Vector3(0.88, 1.05, 1.0) * (0.6 + 0.12 * so)


func _process(delta: float) -> void:
	t += delta
	con -= delta
	var q := get_parent()
	if con <= 0.0 or q == null or not q.con_song():
		queue_free()
		return
	for i in lua.size():
		lua[i].frame = int(t * 20.0 + i * 5) % 16
		lua[i].modulate.a = 1.0 if con > 1.0 else con
