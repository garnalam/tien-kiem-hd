extends Control
## Bảng câu hỏi có giờ (kich_hoi_nhanh.gd), và tờ giấy truy nã (kich_tim_mat.gd): dòng đầu to, các dòng sau đánh số nếu `so_thu`.

var dong: Array = []
var con := 0.0
var so_thu := true
var y0 := 150.0
var x0 := -1.0           # sát lề trái chỗ này; âm = giữa màn hình


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	mouse_filter = MOUSE_FILTER_IGNORE
	texture_filter = TEXTURE_FILTER_NEAREST


func dat(d: Array, c: float) -> void:
	if d != dong or not is_equal_approx(c, con):
		dong = d
		con = c
		queue_redraw()


func _draw() -> void:
	if dong.is_empty():
		return
	var f := get_theme_default_font()
	var w := 0.0
	for i in dong.size():
		w = maxf(w, f.get_string_size(str(dong[i]), HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x + 40.0)
	var r := Rect2(Vector2((size.x - w - 40.0) * 0.5 if x0 < 0.0 else x0, y0), Vector2(w + 40.0, 34.0 * dong.size() + 34.0))
	draw_rect(r.grow(4), Color(0.72, 0.53, 0.28))
	draw_rect(r, Color(0.13, 0.09, 0.08, 0.94))
	for i in dong.size():
		var t := str(dong[i]) if i == 0 or not so_thu else "%d.  %s" % [i, dong[i]]
		draw_string(f, r.position + Vector2(20, 32 + i * 34), t, HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color(1.0, 0.86, 0.5) if i == 0 else Color(0.96, 0.92, 0.84))
	if con > 0.0:
		draw_rect(Rect2(r.position + Vector2(20, r.size.y - 14), Vector2((r.size.x - 40) * con, 6)), Color(1.0, 0.55, 0.25) if con < 0.35 else Color(0.95, 0.8, 0.4))
