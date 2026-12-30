extends WorldEnvironment
## F1 làm mờ xa, F2 phát sáng, F3 đổ bóng góc, F4 ẩn/hiện bảng này, F5 hoa lá.
## Làm mờ xa lùi theo góc nhìn để nhân vật luôn nét; nhìn xa quá 1,4 lần thì bóng nắng cũng kéo xa theo cho khỏi mất bóng ở nửa trên màn hình.

var chu := Label.new()
var mo_xa := 0.0
var mo_gan := 0.0
var nang := []               # [đèn nắng, tầm bóng gốc]
@onready var khong_khi: Node = get_node_or_null("../KhongKhi")


func _ready() -> void:
	var lop := CanvasLayer.new()
	add_child(lop)
	chu.position = Vector2(12, 150)
	chu.visible = false        # HUD mới chiếm góc trên trái; F4 bật lại bảng này
	chu.add_theme_font_size_override("font_size", 12)
	chu.add_theme_constant_override("outline_size", 6)
	chu.add_theme_color_override("font_outline_color", Color.BLACK)
	lop.add_child(chu)
	if camera_attributes:
		mo_xa = camera_attributes.dof_blur_far_distance
		mo_gan = camera_attributes.dof_blur_near_distance
	for d in get_parent().find_children("*", "DirectionalLight3D", true, false):
		nang.append([d, d.directional_shadow_max_distance])


func _process(_delta: float) -> void:
	var mq := get_viewport().get_camera_3d()
	var goc := ""
	if mq and mq.has_method("ten_goc"):
		goc = "\nGóc nhìn: " + mq.ten_goc()
		if camera_attributes:
			camera_attributes.dof_blur_far_distance = mo_xa * float(mq.get("ti_le"))
			camera_attributes.dof_blur_near_distance = mo_gan * float(mq.get("ti_le"))
		for n in nang:
			n[0].directional_shadow_max_distance = n[1] * maxf(1.0, float(mq.get("ti_le")) / 1.4)
	chu.text = "FPS %d\nF1 Làm mờ: %s\nF2 Phát sáng: %s\nF3 Bóng góc: %s\nF5 Hoa lá: %s%s\nF4 Ẩn bảng" % [
		Engine.get_frames_per_second(),
		_ten(camera_attributes.dof_blur_far_enabled),
		_ten(environment.glow_enabled),
		_ten(environment.ssao_enabled),
		_ten(khong_khi != null and khong_khi.bat), goc]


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
