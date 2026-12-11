shader_type spatial;
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	ALBEDO = texture(anh, UV).rgb * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
