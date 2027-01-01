extends SceneTree
## Vẽ bọt khí của phái Trượng (Một Hơi Thở): chien_dau/bt_bot.png, 8 ô 16×16. Ô 0-1: bọt lóng lánh, 2-4: bọt vỡ, 5: bọt đã mất (vành mờ), 6: bọt nhỏ, 7: chấm.
##   godot --headless --path . -s res://tools/ve_bot_khi.gd     (xong nhớ --import)

const VIEN := Color8(24, 74, 128)
const VANH := Color8(120, 214, 255)
const SANG := Color8(238, 252, 255)
const RUOT := Color8(58, 142, 208)
var im := Image.create(128, 16, false, Image.FORMAT_RGBA8)


func _init() -> void:
	for k in 2:
		_tron(k, 4.6, RUOT, VANH, VIEN)
		var l := Vector2i(16 * k + 7, 7)
		for p: Vector2i in ([Vector2i(-2, -2), Vector2i(-1, -3), Vector2i(-3, -1), Vector2i(2, 2)] if k == 0 else [Vector2i(-1, -3), Vector2i(0, -3), Vector2i(-2, -2), Vector2i(1, 3), Vector2i(3, 1)]):
			im.set_pixelv(l + p, SANG)
	for k in 3:      # vỡ: vành đứt đoạn, giọt văng ra
		for i in 8:
			var g := TAU * i / 8.0 + 0.2
			for r: float in ([4.0, 5.0] if k == 0 else [6.0] if k == 1 else [7.2]):
				if k < 2 or i % 2 == 0:
					_cham(2 + k, Vector2(cos(g), sin(g)) * r, SANG if (i + k) % 2 == 0 else VANH)
	for i in 24:
		if i % 3 != 2:
			_cham(5, Vector2(cos(TAU * i / 24.0), sin(TAU * i / 24.0)) * 3.6, Color8(52, 84, 118))
	_tron(6, 2.4, RUOT, VANH, VANH)
	im.set_pixel(16 * 6 + 6, 6, SANG)
	for p: Vector2i in [Vector2i(7, 7), Vector2i(8, 7), Vector2i(7, 8), Vector2i(8, 8)]:
		im.set_pixelv(Vector2i(112, 0) + p, SANG if p.x + p.y < 16 else VANH)
	im.save_png("res://chien_dau/bt_bot.png")
	quit()


func _cham(k: int, v: Vector2, m: Color) -> void:
	im.set_pixel(clampi(16 * k + 7 + roundi(v.x), 16 * k, 16 * k + 15), clampi(7 + roundi(v.y), 0, 15), m)


func _tron(k: int, r: float, ruot: Color, vanh: Color, vien: Color) -> void:
	for y in 15:
		for x in 15:
			var d := Vector2(x - 7, y - 7).length()
			if d <= r + 1.0:
				im.set_pixel(16 * k + x, y, vien if d > r else vanh if d > r - 1.2 else Color(ruot, 0.0) if d < r * 0.55 else ruot)
