shader_type spatial;
// Mặt cát sa mạc: như nen.gdshader, thêm vệt cát mỏng gió đẩy sát đất và hơi nóng rung ở phía xa.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
/// Vệt cát chạy về đâu: 1 = sang đông, -1 = sang tây.
uniform float chieu = 1.0;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	float xa = smoothstep(50.0, 74.0, -VERTEX.z);
	vec2 uv = UV;
	uv.x += sin(xz.y * 3.3 + TIME * 4.6) * sin(xz.y * 1.25 - TIME * 2.9) * 0.00075 * xa;
	vec2 p = floor(xz * 16.0) / 16.0;
	float n = _nhieu(vec2(p.x * 0.42 - TIME * 1.9 * chieu, p.y * 2.7));
	float m = _nhieu(vec2(p.x * 0.07 - TIME * 0.34 * chieu, p.y * 0.17 + 4.0));
	if (texture(anh, UV).a < 0.5) discard;      // khe nứt khoét thủng nền
	vec3 c = texture(anh, uv).rgb;
	c = min(c * (1.0 + 0.20 * smoothstep(0.62, 0.82, n) * smoothstep(0.50, 0.74, m)), vec3(1.0));
	ALBEDO = c * mix(1.0, may(floor(xz * 24.0) / 24.0, TIME), 0.55);   // trời sa mạc ít mây, bóng mây nhạt
	ROUGHNESS = 1.0;
}
