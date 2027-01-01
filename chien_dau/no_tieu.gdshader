shader_type spatial;
// Tiếng nổ của phái Tiêu (chien_dau/ve_tieu.gd no()): bung thành một phi tiêu mực lớn viền cam, rồi từng cánh tách ra bay đi. Nam sao bốn cánh thẳng, nữ chong chóng năm cánh cong.
render_mode unshaded, cull_disabled;

#include "res://chien_dau/net_tieu.gdshaderinc"

uniform float e = 0.0;       // giây từ lúc nổ
uniform float co = 1.0;
uniform bool nu = false;
instance uniform float dat = 0.0;
varying vec2 cho;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	cho = VERTEX.xy;
}

void fragment() {
	vec2 px = vec2(O, 0.04375);
	vec2 p = (floor(cho / px) + 0.5) * px;
	p.y /= 0.92;
	float d = length(p);
	float mo = min(e / 0.05 + 0.45, 1.0);
	float tach = clamp((e - 0.09) / 0.25, 0.0, 1.0);
	float R = 1.7 * mo * co;
	float x = (d - tach * 0.7 * co) / R;
	int n = nu ? 5 : 4;
	float m = -1.0;
	if (x > tach * 0.75 - 0.03 && x < 1.03) {
		float xx = clamp(x, 0.0, 1.0);
		float w = 13.0 * co * pow(1.0 - xx, 0.8) * min(xx * 3.0 + 0.35, 1.0) * (1.0 - tach * 0.85) * mo;
		for (int i = 0; i < n; i++) {
			float g = TAU * float(i) / float(n) + 0.5 - e * 2.2 + (nu ? 0.75 * xx * xx : 0.0);
			float a = mod(atan(p.y, p.x) - g + PI, TAU) - PI;
			if (abs(a) > PI / 2.0) {
				continue;
			}
			float z = sin(a) * d / O;
			bool trong = abs(z) <= w && x <= 1.0 && x >= tach * 0.75;
			if (trong && !(tach > 0.0 && x < 0.75 && so(vec2(floor(z), float(i))) < tach * 0.8)) {
				m = z > 0.0 && z < w * 0.35 ? 9.0 : 6.0;
			} else if (!trong && abs(z) <= w + 1.3 && w > 0.4 && m < 6.0) {
				m = 7.0;
			}
		}
	}
	if (m < 0.0) {
		discard;
	}
	ALBEDO = m > 8.5 ? pow(vec3(0.165, 0.086, 0.098), vec3(2.2)) : bang_mau(m);
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
