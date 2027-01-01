shader_type spatial;
// Mặt đất có bờ kè: như nen.gdshader, chỗ ảnh nền trong suốt thì khoét hẳn để lộ mặt nước thấp hơn ở dưới.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

// lấy 4 điểm trong mỗi điểm màn hình rồi trộn: vạch mảnh 1 px không chập chờn khi máy quay chạy, ảnh vẫn sắc
vec3 lay(vec2 uv, vec3 giua) {
	vec2 a = dFdx(uv);
	vec2 b = dFdy(uv);
	vec4 t = vec4(giua, 1.0) * 0.001;
	vec4 c = texture(anh, uv + a * 0.125 + b * 0.375); t += vec4(c.rgb, 1.0) * step(0.5, c.a);
	c = texture(anh, uv - a * 0.125 - b * 0.375); t += vec4(c.rgb, 1.0) * step(0.5, c.a);
	c = texture(anh, uv + a * 0.375 - b * 0.125); t += vec4(c.rgb, 1.0) * step(0.5, c.a);
	c = texture(anh, uv - a * 0.375 + b * 0.125); t += vec4(c.rgb, 1.0) * step(0.5, c.a);
	return t.rgb / t.a;
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.5) discard;
	ALBEDO = lay(UV, c.rgb) * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
