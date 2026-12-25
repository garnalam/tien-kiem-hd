extends Node3D
## Lạc đà chở hàng đi theo người dắt: giữ khoảng cách `cach` phía sau, người dừng thì dừng.
## Đoàn buôn chỉ đi một chiều từ tây sang đông; ra khỏi bản đồ thì một lúc sau có chuyến mới từ cổng tây.
## Ảnh: 8 khung bước đi xếp ngang, mặt quay sang trái (đi sang phải thì lật).

@export var nguoi: Node3D
@export var nhan_vat: NodePath = ^"../NhanVat"
@export var anh: Texture2D
@export var cach := 4.4
@export var ti := 0.62
@export var x_dau := -58.0
@export var x_cuoi := 56.0
## Nghỉ bấy nhiêu giây giữa hai chuyến.
@export var cho_chuyen := 9.0

const U := 1.0 / 24.0
const SO := 8
var hinh: Sprite3D
var nv: Node3D
var khung := 0.0
var cho := 0.0


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	hinh = Sprite3D.new()
	hinh.texture = anh
	hinh.hframes = SO
	hinh.pixel_size = U
	hinh.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hinh.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	hinh.shaded = true
	hinh.flip_h = true
	hinh.scale = Vector3(1.0, 1.0 / 0.839, 1.0) * ti
	hinh.position.y = anh.get_height() * U / 0.839 * 0.5 * ti
	add_child(hinh)
	if nguoi:
		position = nguoi.position + Vector3(-cach, 0.0, 0.0)


func _process(delta: float) -> void:
	if nguoi == null:
		return
	if cho > 0.0:                                   # đang nghỉ giữa hai chuyến, cả hai ở ngoài bản đồ
		cho -= delta
		nguoi.nghi = 0.5
		if cho <= 0.0:
			nguoi.position.x = x_dau
			position.x = x_dau - cach
			nguoi.vi = 1
			nguoi.nghi = 0.0
		return
	if nguoi.position.x > x_cuoi:
		cho = cho_chuyen
		return
	if nv:                                          # có người đứng chắn đường thì cả đoàn chờ
		for p: Vector3 in [nguoi.position, position]:
			var d := nv.position - p
			if d.x > 0.0 and d.x < 3.2 and absf(d.z) < 1.1:
				nguoi.nghi = maxf(nguoi.nghi, 0.4)
				return
	var thieu := (nguoi.position.x - cach) - position.x
	if thieu > 0.05:
		var b := minf(thieu, nguoi.toc * 1.15 * delta)
		position.x += b
		khung = fmod(khung + b * 5.2, SO)           # bước chân khớp quãng đường, không trượt
	else:
		khung = fmod(khung, SO)
	position.z = nguoi.position.z
	hinh.frame = int(khung)
