shader_type spatial;
// Mặt nước nhỏ trong giếng, máng: như nen_nuoc.gdshader nhưng đặt trên tấm riêng; alpha = 0 thì bỏ, alpha nhỏ dần về phía lòng.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
/// Vòng gợn quanh chỗ gàu chạm nước: (x, z, tuổi giây); tuổi < 0 thì không có.
uniform vec3 gon = vec3(0.0, 0.0, -1.0);
/// Màu đốm nắng loé trên mặt nước (xứ lạnh thì đặt xanh nhạt).
uniform vec3 loe = vec3(0.50, 0.50, 0.36);
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz.xz;
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.1) discard;
	vec3 m = c.rgb;
	float nong = clamp((c.a - 0.42) / 0.52, 0.0, 1.0);
	vec2 p = floor(xz * 16.0) / 16.0;
	float a = _nhieu(p * vec2(1.7, 2.6) + vec2(TIME * 0.22, TIME * 0.09));
	float b = _nhieu(p * vec2(2.1, 3.1) - vec2(TIME * 0.17, -TIME * 0.08) + 9.0);
	m += vec3(0.10, 0.18, 0.16) * smoothstep(0.06, 0.0, abs(a - b)) * (0.5 + 0.5 * nong);
	float g = _nhieu(vec2(p.x * 3.0 + TIME * 0.4, p.y * 9.0)) * _nhieu(vec2(p.x * 0.8 - TIME * 0.07, p.y * 0.9 + 4.0));
	m += loe * step(0.54, g);
	if (gon.z >= 0.0) {
		float d = length(p - gon.xy);
		float w = sin((d - gon.z * 1.1) * 16.0) * exp(-gon.z * 1.5) * step(d, gon.z * 1.1 + 0.15);
		m += vec3(0.20, 0.26, 0.24) * step(0.45, w);
	}
	ALBEDO = m * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
