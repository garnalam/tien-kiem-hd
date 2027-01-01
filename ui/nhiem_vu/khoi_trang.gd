extends CanvasLayer
## Khói trắng phủ kín màn hình, chỉ thấy vài bước quanh mình (Mộc 6, 7). viec_nv.gd đặt khi bước hay nhiệm vụ có `khoi` = bản đồ này.

const HINH := "shader_type canvas_item;
uniform vec2 tam = vec2(0.5);
uniform float r = 0.2;
uniform float dam = 1.0;
uniform float ti = 1.78;
uniform sampler2D nhieu : repeat_enable, filter_linear;
void fragment() {
	vec2 u = (UV - tam) * vec2(ti, 1.0);
	float n = texture(nhieu, UV * vec2(ti, 1.0) * 0.8 + vec2(TIME * 0.012, TIME * 0.006)).r;
	float m = texture(nhieu, UV * vec2(ti, 1.0) * 1.7 - vec2(TIME * 0.02, 0.0)).r;
	float a = smoothstep(r * 0.75, r * 1.7, length(u) + (n - 0.5) * 0.12);
	a = floor(a * 10.0 + 0.5) / 10.0;
	COLOR = vec4(mix(vec3(0.80, 0.84, 0.84), vec3(0.96, 0.97, 0.95), m), a * dam * (0.93 + 0.07 * n));
}"

var may: Node3D
var o: ColorRect
var dam := 0.0
var tat := false


func _ready() -> void:
	layer = 0
	o = ColorRect.new()
	o.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	o.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var s := Shader.new()
	s.code = HINH
	var v := ShaderMaterial.new()
	v.shader = s
	var t := NoiseTexture2D.new()
	t.seamless = true
	var f := FastNoiseLite.new()
	f.frequency = 0.012
	t.noise = f
	v.set_shader_parameter("nhieu", t)
	v.set_shader_parameter("dam", 0.0)
	o.material = v
	add_child(o)


func _process(delta: float) -> void:
	dam = move_toward(dam, 0.0 if tat else 1.0, delta * 0.7)
	if tat and dam <= 0.0:
		queue_free()
		return
	var cam := get_viewport().get_camera_3d()
	var co := get_viewport().get_visible_rect().size
	if cam and is_instance_valid(may) and co.y > 0.0:
		o.material.set_shader_parameter("tam", cam.unproject_position(may.nguoi.global_position + Vector3(0, 1.0, 0)) / co)
		o.material.set_shader_parameter("ti", co.x / co.y)
		var ho: Vector2 = cam.unproject_position(may.nguoi.global_position + Vector3(4.6, 1.0, 0)) / co - cam.unproject_position(may.nguoi.global_position + Vector3(0, 1.0, 0)) / co
		o.material.set_shader_parameter("r", ho.x * co.x / co.y)
	o.material.set_shader_parameter("dam", dam)
