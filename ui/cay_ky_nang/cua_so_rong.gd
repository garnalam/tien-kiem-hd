## Cửa sổ cây kỹ năng: ghép rộng ra từ đúng các mảnh của khung túi đồ (ui/tui_do/cua_so.png),
## không vẽ thêm nét nào. Ô gỗ bên phải nới ngang, mái giữ nguyên và dời vào giữa, thân nới dọc
## ở những hàng giống hệt nhau. Lòng ô gỗ được khoét trong suốt để lộ tranh nền đêm.
extends RefCounted

const NGANG := 208        # nới ngang (chẵn để mái vào đúng giữa)
const DOC := 118          # nới dọc
const GO_TRONG := Rect2i(224, 62, 143, 156)    # lòng ô gỗ trong hình gốc


static func tao() -> Image:
	var g: Image = load("res://ui/tui_do/cua_so.png").get_image()
	if g.is_compressed():
		g.decompress()
	g.convert(Image.FORMAT_RGBA8)
	var w := g.get_width() + NGANG
	var h := g.get_height() + DOC
	var o := Image.create(w, h, false, Image.FORMAT_RGBA8)
	var nua := NGANG / 2
	# mái (hàng 0-32): cánh trái | nối cánh | mái giữa dời nửa phần nới | nối cánh | cánh phải
	_chep(o, g, 0, 67, 0, 33, 0, 0)
	_lap_cot(o, g, 67, 0, 33, 67, 0, nua)
	_chep(o, g, 67, 331, 0, 33, 67 + nua, 0)
	_lap_cot(o, g, 331, 0, 33, 331 + nua, 0, nua)
	_chep(o, g, 331, 423, 0, 33, 331 + NGANG, 0)
	# dải trên (hàng 33-53): góc trái + biển trái | nền đỏ | biển phải dời theo ô gỗ | nền đỏ | góc phải có nút X
	_chep(o, g, 0, 190, 33, 54, 0, 33)
	_lap_cot(o, g, 190, 33, 54, 190, 33, 229 + nua - 190)
	_chep(o, g, 229, 358, 33, 54, 229 + nua, 33)
	_lap_cot(o, g, 225, 33, 54, 358 + nua, 33, NGANG - nua)
	_chep(o, g, 358, 423, 33, 54, 358 + NGANG, 33)
	# thân (hàng 54-225), mỗi cột nới dọc ở hàng giống hệt nhau của nó
	_than(o, g, 0, 47, 0, 170, false)          # cột trái (tua đỏ ở trên, không bị kéo)
	_than(o, g, 47, 206, 47, 122, true)        # ô giấy: lặp dải 122-141
	_than(o, g, 206, 216, 206, 140, false)     # vách giữa
	_than(o, g, 216, 287, 216, 140, false)     # ô gỗ, nửa trái
	for i in NGANG:
		_than(o, g, 287, 288, 287 + i, 140, false)
	_than(o, g, 287, 375, 287 + NGANG, 140, false)
	_than(o, g, 375, 423, 375 + NGANG, 140, false)
	# đáy (hàng 226-237)
	_chep(o, g, 0, 287, 226, 238, 0, 226 + DOC)
	_lap_cot(o, g, 287, 226, 238, 287, 226 + DOC, NGANG)
	_chep(o, g, 287, 423, 226, 238, 287 + NGANG, 226 + DOC)
	# khoét lòng ô gỗ: điểm ảnh mang màu gỗ thành trong suốt (giữ nguyên ke đồng ở góc)
	var mau_go := {}
	for y in range(80, 200):
		for x in range(240, 350):
			mau_go[g.get_pixel(x, y).to_html()] = true
	var r := Rect2i(GO_TRONG.position.x, GO_TRONG.position.y, GO_TRONG.size.x + NGANG, GO_TRONG.size.y + DOC)
	for y in range(r.position.y, r.end.y):
		for x in range(r.position.x, r.end.x):
			if mau_go.has(o.get_pixel(x, y).to_html()):
				o.set_pixel(x, y, Color(0, 0, 0, 0))
	return o


## Lòng ô gỗ trên cửa sổ đã ghép (toạ độ hình, chưa nhân 2).
static func long_go() -> Rect2:
	return Rect2(GO_TRONG.position.x, GO_TRONG.position.y, GO_TRONG.size.x + NGANG, GO_TRONG.size.y + DOC)


static func _chep(o: Image, g: Image, x0: int, x1: int, y0: int, y1: int, dx: int, dy: int) -> void:
	o.blit_rect(g, Rect2i(x0, y0, x1 - x0, y1 - y0), Vector2i(dx, dy))


static func _lap_cot(o: Image, g: Image, x: int, y0: int, y1: int, dx: int, dy: int, so: int) -> void:
	for i in so:
		o.blit_rect(g, Rect2i(x, y0, 1, y1 - y0), Vector2i(dx + i, dy))


## Thân hàng 54-225 của cột [x0,x1) đặt ở dx: hàng trên giữ, hàng `noi` lặp (hoặc lặp dải 20 hàng nếu `dai`), hàng dưới dời xuống.
static func _than(o: Image, g: Image, x0: int, x1: int, dx: int, noi: int, dai: bool) -> void:
	var w := x1 - x0
	var ket := noi + (20 if dai else 1)
	o.blit_rect(g, Rect2i(x0, 54, w, ket - 54), Vector2i(dx, 54))
	var buoc := 20 if dai else 1
	var y := ket
	while y < ket + DOC:
		var cao := mini(buoc, ket + DOC - y)
		o.blit_rect(g, Rect2i(x0, noi, w, cao), Vector2i(dx, y))
		y += cao
	o.blit_rect(g, Rect2i(x0, ket, w, 226 - ket), Vector2i(dx, ket + DOC))
