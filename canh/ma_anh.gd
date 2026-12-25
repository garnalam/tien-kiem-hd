extends "res://canh/nguoi_cho.gd"
## Ma Ảnh ở Phố Ma: bóng của người uống máu quỷ lâu năm đã mất trí, vẫn đi lại con đường cũ của mình.
## Không đánh ai, không nói chuyện được, không tránh ai. Người lại gần thì bóng nhạt đi.

const BONG := preload("res://canh/ma_anh.gdshader")
@export var dam := 0.62
var bong: ShaderMaterial


func _ready() -> void:
	super()
	remove_from_group("nguoi_cho")          # không bắt chuyện, không ai phải né
	for c in get_children():
		if c != hinh:
			c.queue_free()                  # không có bóng dưới chân
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	bong = ShaderMaterial.new()
	bong.shader = BONG
	bong.set_shader_parameter("anh", anh)
	bong.set_shader_parameter("o_luoi", Vector2(hinh.hframes, so_hang))
	bong.set_shader_parameter("lech", randf() * 6.0)
	hinh.material_override = bong


func _tranh() -> Vector3:
	return Vector3.ZERO


func _process(delta: float) -> void:
	super(delta)
	var nv := get_tree().current_scene.get_node_or_null("NhanVat") as Node3D
	var gan := 1.0
	if nv:
		gan = smoothstep(0.6, 4.0, nv.global_position.distance_to(global_position))
	bong.set_shader_parameter("dam", dam * lerpf(0.35, 1.0, gan))
