extends MatCao
## Mặt đất cao thấp theo ảnh (bãi cát thoải xuống nước): điểm ảnh trắng = thấp hơn mặt đất 1 đơn vị, đen = 0. Ảnh phủ vùng `goc` .. `goc + rong`.

@export var anh: Texture2D
@export var goc := Vector2.ZERO
@export var rong := Vector2.ONE
## Điểm trắng ứng với cao bao nhiêu: -1 = lõm 1 đơn vị (bãi biển), số dương = nhô lên (cồn cát Hoàng Sa: 12).
@export var he := -1.0
var du := PackedByteArray()
var w := 0
var h := 0


func _ready() -> void:
	var im := anh.get_image()
	im.convert(Image.FORMAT_L8)
	w = im.get_width()
	h = im.get_height()
	du = im.get_data()


func lay(x: float, z: float) -> float:
	if w == 0:
		return 0.0
	var u := clampf((x - goc.x) / rong.x * w - 0.5, 0.0, w - 1.001)
	var v := clampf((z - goc.y) / rong.y * h - 0.5, 0.0, h - 1.001)
	var i := int(u)
	var j := int(v)
	var a := lerpf(du[j * w + i], du[j * w + i + 1], u - i)
	var b := lerpf(du[(j + 1) * w + i], du[(j + 1) * w + i + 1], u - i)
	return he * lerpf(a, b, v - j) / 255.0
