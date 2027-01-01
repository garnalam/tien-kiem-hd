extends Node3D
## Lớp khiên dùng chung của nhân vật (nhan_vat.gd them_khien): mấy mảnh khiên bay vòng quanh người, khiên mỏng dần thì mảnh nhạt dần.
## Hình tạm (mượn khiên của đàn nam) trong lúc chờ vẽ riêng.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const SO_MANH := 4

var nguoi: CharacterBody3D
var manh: Array[Sprite3D] = []
var t := 0.0


func _ready() -> void:
	for i in SO_MANH:
		var s := DUNG_HINH.tao("kn_dan_khien", 24, 1, false)
		s.material_override.set_shader_parameter("phat", 1.05)
		s.scale *= 0.72
		add_child(s)
		manh.append(s)


func _process(delta: float) -> void:
	t += delta
	if nguoi.khien <= 0.0:
		queue_free()
		return
	var mong := clampf(1.0 - nguoi.khien / nguoi.khien_toi, 0.0, 1.0) * 0.55
	if nguoi.khien_giay < 0.6:
		mong = maxf(mong, 1.0 - nguoi.khien_giay / 0.6)
	for i in SO_MANH:
		var g := t * 2.2 + TAU * i / SO_MANH
		manh[i].position = Vector3(cos(g) * 0.95, 1.05 + 0.08 * sin(t * 3.0 + i), sin(g) * 0.55)
		manh[i].frame = int(fposmod(g / TAU, 1.0) * 24.0) % 24
		manh[i].material_override.set_shader_parameter("tan", mong)
