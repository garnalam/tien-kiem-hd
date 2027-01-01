extends Control
## Chữ to giữa màn hình lúc đếm vào trận: 3, 2, 1, Bắt đầu! Mỗi chữ bật ra rồi thu về, chữ cuối tan dần.

var chu := ""
var tuoi := 0.0


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST


func hien(c: String) -> void:
	if c != chu:
		chu = c
		tuoi = 0.0


func _process(delta: float) -> void:
	if chu == "":
		return
	tuoi += delta
	if tuoi > 1.05:
		chu = ""
	queue_redraw()


func _draw() -> void:
	if chu == "":
		return
	var f := get_theme_default_font()
	var to := (4.0 if chu.length() == 1 else 3.0) * (1.0 + 0.5 * pow(maxf(1.0 - tuoi / 0.18, 0.0), 2.0))
	var a := clampf((1.05 - tuoi) / 0.35, 0.0, 1.0)
	var r := f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, 24)
	draw_set_transform(Vector2(size.x * 0.5, 216), 0, Vector2.ONE * to)
	var p := Vector2(-r.x * 0.5, 8)
	draw_string_outline(f, p, chu, HORIZONTAL_ALIGNMENT_LEFT, -1, 24, 7, Color(0.24, 0.06, 0.04, a))
	draw_string(f, p, chu, HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color(1.0, 0.86, 0.42, a))
