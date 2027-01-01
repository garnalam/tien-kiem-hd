extends Node3D
## Vật bay của bộ chiêu mới (tên, giọt nước, kiếm khí, tảng đá). Có `dich` thì đuổi theo đúng con ấy và chỉ trúng nó;
## không thì bay thẳng: trúng con đầu tiên là dừng, `xuyen` thì đi qua cả hàng.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")

var tran: Node3D
var dich: Node3D
var huong := Vector3.RIGHT
var toc := 22.0
var tam_xa := 11.0
var ban_kinh := 0.8
var xuyen := false
var cung := 0.0                 # bay vồng lên cao bao nhiêu (m)
var anh := ""                   # hình nằm theo hướng bay, một khung (tran.mat_phang); hoặc:
var co := Vector2(2.0, 0.67)
var tam: Array = []             # hình nhiều khung đứng thẳng: [tên, cột, hàng, số khung, khung/giây, cỡ, có xoay theo hướng bay không]
var mau := Color.WHITE
var nhuom := 0.0                # 0..1: phủ màu `mau` lên hình
var buoc := 0.7                 # cứ bay bấy nhiêu mét thì gọi di_qua một lần
var trung: Callable             # trung.call(quai)
var di_qua: Callable            # di_qua.call(chỗ)
var het: Callable               # het.call(chỗ): bay hết tầm

var di := 0.0
var quang := 1.0
var da := {}
var hinh: GeometryInstance3D
var t := 0.0
var cao_dau := 1.0


func _ready() -> void:
	cao_dau = position.y
	if anh != "":
		hinh = tran.mat_phang(anh, self, huong, co, 0.5)
	else:
		hinh = DUNG_HINH.tao(tam[0], tam[1], tam[2], false)
		hinh.scale *= tam[5]
		hinh.material_override.set_shader_parameter("phat", 1.15)
		add_child(hinh)
	if nhuom > 0.0:
		hinh.material_override.set_shader_parameter("bong", nhuom)
		hinh.material_override.set_shader_parameter("bong_mau", mau)
	var den := OmniLight3D.new()
	den.light_color = mau
	den.light_energy = 2.0
	den.omni_range = 3.5
	add_child(den)
	quang = maxf(_con_xa(), 1.0) if _co_dich() else tam_xa
	_quay()


func _co_dich() -> bool:
	return is_instance_valid(dich) and dich.con_song()


func _con_xa() -> float:
	return Vector2(dich.position.x - position.x, dich.position.z - position.z).length()


func _quay() -> void:
	if anh != "":
		hinh.basis = Basis(Vector3.RIGHT, 0.5) * Basis(Vector3.UP, atan2(-huong.z, huong.x))
	elif tam[6]:
		hinh.rotation.z = atan2(-huong.z * 0.78, huong.x)


func _physics_process(delta: float) -> void:
	t += delta
	if not tam.is_empty():
		hinh.frame = int(t * tam[4]) % int(tam[3])
	var b := toc * delta
	if _co_dich() and not xuyen:
		var v := (dich.position - position) * Vector3(1, 0, 1)
		if v.length() > 0.05:
			huong = v.normalized()
		b = minf(b, v.length())
		_quay()
	position += huong * b
	if cung > 0.0:
		position.y = cao_dau + sin(PI * clampf(di / quang, 0.0, 1.0)) * cung
	if int((di + b) / buoc) != int(di / buoc) and di_qua.is_valid():
		di_qua.call(position)
	di += toc * delta
	if _co_dich() and not xuyen:
		if _con_xa() < 0.45:
			trung.call(dich)
			queue_free()
		elif t > 2.5:
			queue_free()
		return
	var gan: Array = get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool:
		return q.con_song() and not da.has(q) and Vector2(q.position.x - position.x, q.position.z - position.z).length() < ban_kinh + 0.3)
	for q: Node3D in gan:
		da[q] = true
		trung.call(q)
		if not xuyen:
			queue_free()
			return
	if di >= tam_xa:
		if het.is_valid():
			het.call(position)
		queue_free()
