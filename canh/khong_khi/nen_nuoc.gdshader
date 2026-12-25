shader_type spatial;
// Mặt đất có hồ: như nen.gdshader, thêm nước động ở chỗ ảnh nền có alpha < 1 (alpha nhỏ dần về phía lòng hồ).
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz.xz;
}

void fragment() {
	vec4 c = texture(anh, UV);
	vec3 m = c.rgb;
	if (c.a < 0.97) {
		float nong = clamp((c.a - 0.4) / 0.54, 0.0, 1.0);          // 1 = sát bờ, 0 = giữa hồ
		vec2 p = floor(xz * 12.0) / 12.0;
		// ảnh bóng dưới nước lay ngang theo từng hàng điểm ảnh
		float lech = sin(p.y * 5.6 + TIME * 1.5 + sin(p.x * 0.9 + TIME * 0.6) * 1.3);
		vec4 d = texture(anh, UV + vec2(round(lech * 1.6) / float(textureSize(anh, 0).x), 0.0));
		if (d.a < 0.97) m = d.rgb;
		// vân sáng đan nhau, rõ ở chỗ nông
		float a = _nhieu(p * vec2(1.1, 1.9) + vec2(TIME * 0.20, TIME * 0.07));
		float b = _nhieu(p * vec2(1.4, 2.4) - vec2(TIME * 0.15, -TIME * 0.06) + 9.0);
		float van = smoothstep(0.055, 0.0, abs(a - b));
		m += vec3(0.07, 0.15, 0.13) * van * (0.35 + 0.65 * nong);
		// vệt nắng ngắn nằm ngang, lấp lánh
		float g = _nhieu(vec2(p.x * 1.5 + TIME * 0.35, p.y * 7.0)) * _nhieu(vec2(p.x * 0.35 - TIME * 0.05, p.y * 0.4 + 4.0));
		m += vec3(0.50, 0.50, 0.28) * step(0.56, g);
		// sóng nhỏ vỗ bờ
		float bo = fract(nong * 3.0 - TIME * 0.22 + a * 0.5);
		m += vec3(0.10, 0.17, 0.15) * step(0.90, bo) * smoothstep(0.55, 0.95, nong);
	}
	ALBEDO = m * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
