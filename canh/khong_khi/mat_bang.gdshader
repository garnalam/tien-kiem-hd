shader_type spatial;
// Mặt hồ đóng băng: ảnh băng vẽ sẵn, soi mờ bóng vách, đèn, cờ (nướng bởi tools/_nuong_phan_chieu.gd), ánh sáng loáng trượt theo máy quay.
// alpha của ảnh: 1 = băng trần (soi bóng), khoảng 0,8 = tuyết phủ (không soi), 0 = chỗ băng vỡ (khoét hẳn).
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform sampler2D phan_chieu : source_color, filter_linear, repeat_disable, hint_default_transparent;
uniform vec2 goc = vec2(-34.0, -24.0);
uniform vec2 co = vec2(68.0, 40.0);
uniform float soi = 0.42;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.1) discard;
	vec3 m = c.rgb;
	vec2 p = floor(xz * 24.0) / 24.0;
	if (c.a > 0.9) {
		vec2 lech = vec2(_nhieu(p * vec2(2.2, 5.0)) - 0.5, 0.0) * 0.16;
		vec4 b = texture(phan_chieu, (p + lech - goc) / co);
		m = mix(m, b.rgb * vec3(0.86, 0.94, 1.08), b.a * soi);
		// ánh loáng: dải sáng chéo trượt theo chỗ máy quay đứng
		vec2 q = p - CAMERA_POSITION_WORLD.xz * vec2(0.55, 0.35);
		float s = _nhieu(vec2(q.x * 0.16 + q.y * 0.22, q.y * 0.05)) * 0.7 + _nhieu(q * vec2(0.5, 1.6)) * 0.3;
		m += vec3(0.10, 0.15, 0.19) * smoothstep(0.56, 0.74, s);
	}
	// hạt băng lấp lánh
	float h = _bam(floor(xz * 12.0));
	m += vec3(0.42, 0.46, 0.50) * step(0.9972, h) * (0.5 + 0.5 * sin(TIME * 1.7 + h * 9000.0));
	ALBEDO = m * mix(1.0, may(p, TIME), 0.6);
	ROUGHNESS = 1.0;
}
