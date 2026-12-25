shader_type spatial;
// Vách và đáy hẻm: càng xuống sâu càng chìm vào sương, sương trôi chậm sang tây.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform vec3 mau_suong : source_color = vec3(0.80, 0.76, 0.70);
// sương bắt đầu từ y_tren, dày nhất ở y_duoi
uniform float y_tren = -4.0;
uniform float y_duoi = -14.0;
uniform float day = 0.80;
varying vec3 w;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec4 c = texture(anh, UV);
	float s = clamp((y_tren - w.y) / (y_tren - y_duoi), 0.0, 1.0);
	vec2 p = vec2(w.x + w.y * 0.5, w.z);
	float n = _nhieu(p * vec2(0.10, 0.17) + vec2(TIME * 0.075, 0.0)) * 0.65 + _nhieu(p * vec2(0.27, 0.40) + vec2(TIME * 0.13, 5.0)) * 0.35;
	s = clamp(s * day + (n - 0.5) * 1.1 * s, 0.0, 0.94);
	s = floor(s * 16.0 + 0.5) / 16.0;
	ALBEDO = c.rgb * may(w.xz, TIME) * (1.0 - s);
	EMISSION = mau_suong * s * 0.72;
	ROUGHNESS = 1.0;
}
