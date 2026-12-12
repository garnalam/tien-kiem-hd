extends Node3D
## Đồ vật có hoạt ảnh (khói lửa trên bếp, gà...). Ảnh: các khung xếp ngang, mỗi hàng một hoạt cảnh,
## đáy ảnh là mặt đất. Đứng tại chỗ thì chạy hàng 0 mãi. Có lang_thang > 0 thì đi loanh quanh:
## đi (hàng 1) rồi dừng (hàng 0). Hình vẽ quay mặt sang trái; đi sang phải thì lật.
## goc: dựng nghiêng như tấm ảnh do tools/ban_do.py dai() làm (90 = thẳng đứng), để phủ khít lên nó.

@export var anh: Texture2D
@export var so_khung := 8
@export var fps := 8.0
@export var goc := 90.0
## Không chịu ánh sáng (lửa, khói sáng).
@export var sang := false
## Đi loanh quanh trong bán kính này quanh chỗ đặt (0 = đứng yên).
@export var lang_thang := 0.0
@export var toc := 0.7
## Thu nhỏ/phóng to (gà vẽ to quá so với người).
@export var ti := 1.0
## Lật ngang hình (hình vẽ quay trái mà muốn quay phải, hoặc ngược lại).
@export var lat := false
## Đổ bóng xuống đất như nhân vật (ngựa, đồ đứng).
@export var bong := false

const U := 1.0 / 24.0

var hinh: Sprite3D
var nha := Vector3.ZERO
var dich := Vector3.ZERO
var nghi := 0.0
var khung := 0.0


func _ready() -> void:
	var w := anh.get_width() / so_khung
	var so_hang := 2 if lang_thang > 0.0 else 1
	var h := anh.get_height() / so_hang
	var th := deg_to_rad(goc)
	var truc := Node3D.new()                       # dựng nghiêng ra sau như dai()
	truc.rotation.x = -(PI / 2.0 - th)
	add_child(truc)
	hinh = Sprite3D.new()
	hinh.texture = anh
	hinh.hframes = so_khung
	hinh.vframes = so_hang
	hinh.pixel_size = U
	hinh.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hinh.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	hinh.shaded = not sang
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if bong else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	hinh.flip_h = lat
	var k := 1.0 / (0.839 * sin(th) + 0.545 * cos(th))   # lên màn hình 1 px ảnh = 1 px nền
	hinh.scale = Vector3(1.0, k, 1.0) * ti
	hinh.position = Vector3(0.0, h * U * k * 0.5 * ti, 0.02)
	truc.add_child(hinh)
	nha = position
	dich = position
	khung = randf() * so_khung
	nghi = randf_range(0.5, 3.0)
	if w <= 0:
		set_process(false)


func _process(delta: float) -> void:
	var hang := 0
	if lang_thang > 0.0:
		if nghi > 0.0:
			nghi -= delta
			if nghi <= 0.0:
				var g := randf() * TAU
				dich = nha + Vector3(cos(g), 0.0, sin(g)) * randf() * lang_thang
		else:
			var den := dich - position
			den.y = 0.0
			if den.length() < 0.08:
				nghi = randf_range(1.5, 5.0)
			else:
				position += den.normalized() * minf(toc * delta, den.length())
				hinh.flip_h = (den.x > 0.0) != lat
				hang = 1
	khung = fmod(khung + delta * fps, float(so_khung))
	hinh.frame = hang * so_khung + int(khung)
