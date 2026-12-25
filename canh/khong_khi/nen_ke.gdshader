shader_type spatial;
// Mặt đất có bờ kè: như nen.gdshader, chỗ ảnh nền trong suốt thì khoét hẳn để lộ mặt nước thấp hơn ở dưới.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.5) discard;
	ALBEDO = c.rgb * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
