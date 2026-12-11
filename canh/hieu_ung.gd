extends WorldEnvironment
## F1 làm mờ xa, F2 phát sáng, F3 đổ bóng góc, F4 ẩn/hiện bảng này, F5 hoa lá.

var chu := Label.new()
@onready var khong_khi: Node = get_node_or_null("../KhongKhi")


func _ready() -> void:
	var lop := CanvasLayer.new()
	add_child(lop)
	chu.position = Vector2(12, 8)
	chu.add_theme_constant_override("outline_size", 6)
	chu.add_theme_color_override("font_outline_color", Color.BLACK)
	lop.add_child(chu)


func _process(_delta: float) -> void:
	chu.text = "FPS %d\nF1 Làm mờ: %s\nF2 Phát sáng: %s\nF3 Bóng góc: %s\nF5 Hoa lá: %s\nF4 Ẩn bảng" % [
		Engine.get_frames_per_second(),
		_ten(camera_attributes.dof_blur_far_enabled),
		_ten(environment.glow_enabled),
		_ten(environment.ssao_enabled),
		_ten(khong_khi != null and khong_khi.bat)]


func _ten(bat: bool) -> String:
	return "BẬT" if bat else "tắt"


func _unhandled_key_input(event: InputEvent) -> void:
	if not event.pressed or event.echo:
		return
	match event.keycode:
		KEY_F1:
			camera_attributes.dof_blur_far_enabled = not camera_attributes.dof_blur_far_enabled
		KEY_F2:
			environment.glow_enabled = not environment.glow_enabled
		KEY_F3:
			environment.ssao_enabled = not environment.ssao_enabled
		KEY_F5:
			if khong_khi:
				khong_khi.doi()
		KEY_F4:
			chu.visible = not chu.visible
