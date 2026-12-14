shader_type canvas_item;
// Cắt hình tròn (ảnh mặt, bản đồ nhỏ), mép mềm 1 điểm ảnh.
uniform float mem = 0.02;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float r = length(UV - vec2(0.5)) * 2.0;
	c.a *= 1.0 - smoothstep(1.0 - mem, 1.0, r);
	COLOR = c;
}
