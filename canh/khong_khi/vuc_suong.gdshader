shader_type spatial;
// Dây leo, rễ, ngọn cây dưới vực: như vach_hem (càng sâu càng chìm vào sương) nhưng có chỗ trong suốt và đung đưa theo gió.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform vec3 mau_suong : source_color = vec3(0.62, 0.78, 0.76);
uniform float y_tren = -2.0;
uniform float y_duoi = -13.0;
uniform float day = 0.86;
varying vec3 w;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	VERTEX.x += sin(TIME * 1.4 + w.x * 0.45) * 0.10 * COLOR.r + sin(TIME * 3.3 + w.x * 2.3 + w.y * 1.9) * 0.025 * COLOR.r;
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.5) discard;
	float s = clamp((y_tren - w.y) / (y_tren - y_duoi), 0.0, 1.0);
	vec2 p = vec2(w.x + w.y * 0.5, w.z);
	float n = _nhieu(p * vec2(0.10, 0.17) + vec2(TIME * 0.075, 0.0)) * 0.65 + _nhieu(p * vec2(0.27, 0.40) + vec2(TIME * 0.13, 5.0)) * 0.35;
	s = clamp(s * day + (n - 0.5) * 0.9 * s, 0.0, 0.95);
	s = floor(s * 16.0 + 0.5) / 16.0;
	ALBEDO = c.rgb * may(w.xz, TIME) * (1.0 - s);
	EMISSION = mau_suong * s * 0.72;
	ROUGHNESS = 1.0;
}
