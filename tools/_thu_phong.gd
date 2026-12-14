extends SceneTree
## Thử phông chữ (14/12): vẽ cùng một câu tiếng Việt bằng từng phông, trên nền nút đỏ và giấy da như UI thật.
## Phông đọc thẳng từ thư mục tạm (đối số sau --), không nạp vào dự án. Ra gen_ai/ui/phong_chu/thu_godot.png
var n := 0
var ve: Control

class Ve extends Control:
	var ds: Array = []
	func _draw() -> void:
		draw_rect(Rect2(Vector2.ZERO, size), Color(0.16, 0.1, 0.12))
		var y := 8.0
		for d in ds:
			var f: Font = d[1]
			draw_rect(Rect2(0, y, 1280, 112), Color(0.24, 0.16, 0.2))
			draw_string(ThemeDB.fallback_font, Vector2(8, y + 22), d[0], HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color(1, 0.85, 0.4))
			draw_rect(Rect2(8, y + 32, 330, 46), Color(0.62, 0.12, 0.12))
			var c1: int = d[2]
			draw_string_outline(f, Vector2(20, y + 64), "Kiếm Khách · Thủy", HORIZONTAL_ALIGNMENT_LEFT, -1, c1, 4, Color(0.12, 0.04, 0.03))
			draw_string(f, Vector2(20, y + 64), "Kiếm Khách · Thủy", HORIZONTAL_ALIGNMENT_LEFT, -1, c1, Color(0.98, 0.93, 0.82))
			draw_rect(Rect2(350, y + 4, 920, 104), Color(0.93, 0.86, 0.72))
			var c2: int = d[3]
			draw_string(f, Vector2(362, y + 4 + c1), "Chọn Nhân Vật — Vũ khí: Trường Thương", HORIZONTAL_ALIGNMENT_LEFT, -1, c1, Color(0.32, 0.14, 0.08))
			draw_multiline_string(f, Vector2(362, y + 14 + c1 + c2), "Thương pháp dũng mãnh, công thủ cân bằng, xung phong phá trận, trấn giữ tiền tuyến. Đỉnh Ngự Kiếm, Ải Bắc Hỏa.", HORIZONTAL_ALIGNMENT_LEFT, 900, c2, -1, Color(0.32, 0.14, 0.08))
			y += 118.0

func _initialize() -> void:
	var dir: String = OS.get_cmdline_user_args()[0]
	ve = Ve.new()
	ve.size = Vector2(1280, 720)
	root.add_child(ve)
	var ds := [["Ark Pixel 12", "ark-pixel-font-12px-proportional-ttf-v2026.11.10/ark-pixel-12px-proportional-latin.ttf", 24, 12, {}],
		["Fusion Pixel 12", "fusion-pixel-font-12px-proportional-ttf-v2026.11.10/fusion-pixel-12px-proportional-latin.ttf", 24, 12, {}],
		["Tiny5", "Tiny5.ttf", 24, 16, {}],
		["VT323", "VT323-Regular.ttf", 28, 20, {}],
		["Handjet", "Handjet.ttf", 28, 20, {"wght": 600}],
		["Phông cũ (mặc định Godot)", "", 24, 15, {}]]
	for d in ds:
		var f: Font
		if d[1] == "":
			f = ThemeDB.fallback_font
		else:
			var ff := FontFile.new()
			ff.load_dynamic_font(dir + "/" + d[1])
			ff.antialiasing = TextServer.FONT_ANTIALIASING_NONE
			ff.hinting = TextServer.HINTING_NONE
			ff.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_DISABLED
			f = ff
			if not d[4].is_empty():
				var v := FontVariation.new()
				v.base_font = ff
				v.variation_opentype = {TextServerManager.get_primary_interface().name_to_tag("wght"): 600}
				f = v
		ve.ds.append([d[0], f, d[2], d[3]])
	ve.queue_redraw()

func _process(_d: float) -> bool:
	n += 1
	if n == 4:
		root.get_texture().get_image().save_png("res://gen_ai/ui/phong_chu/thu_godot.png")
	return n > 4
