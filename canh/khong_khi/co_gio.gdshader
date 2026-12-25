shader_type spatial;
// Mặt đất cao nguyên gió: như nen.gdshader, thêm sóng gió lùa trên cỏ chạy sang tây. Chỉ chỗ màu cỏ mới gợn, đá lát đứng yên.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
#include "res://canh/khong_khi/song_gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
// rom: cỏ xanh ngả sang vàng rơm (0 = giữ nguyên)
uniform float rom = 0.0;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	vec3 c = texture(anh, UV).rgb;
	vec2 o = floor(xz * 24.0) / 24.0;
	// cỏ vàng xanh: ít lam hơn hẳn đá lát
	float co = smoothstep(0.42, 0.30, c.b / max(c.r, 0.02));
	float la = smoothstep(0.02, 0.16, min(c.g - c.b, c.g * 1.12 - c.r));
	c = mix(c, dot(c, vec3(0.30, 0.59, 0.11)) * vec3(1.20, 1.06, 0.64), la * rom);
	float s = song_gio(floor(xz * 6.0) / 6.0, TIME);
	ALBEDO = c * may(o, TIME) * (1.0 + co * (floor(s * 4.0 + 0.5) / 4.0 * 0.26 - 0.05));
	ROUGHNESS = 1.0;
}
