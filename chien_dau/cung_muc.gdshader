shader_type spatial;
// Mấy lưỡi mực cong chia đều quanh một tâm, mép ngoài cháy cam (chien_dau/ve_tieu.gd cung()): nằm trên đất hoặc ngang thắt lưng (nam = 1), hay dựng đứng như lưỡi cưa (nam = 0).
render_mode unshaded, cull_disabled;

#include "res://chien_dau/net_tieu.gdshaderinc"

uniform float nam = 1.0;
uniform int so = 3;
uniform float r = 1.0;
uniform float g0 = 0.0;      // góc bắt đầu của lưỡi thứ nhất
uniform float quet = 1.5;    // mỗi lưỡi dài mấy radian, âm: quét ngược
uniform float day = 6.0;     // bụng lưỡi dày mấy điểm ảnh
uniform float gan = 0.0;     // đưa về phía máy quay mấy mét cho khỏi bị quái che
instance uniform float dat = 0.0;
varying vec2 cho;

void vertex() {
	cho = nam > 0.5 ? VERTEX.xz : VERTEX.xy;
	if (nam > 0.5) {
		VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, dat);
	}
}

void fragment() {
	vec2 px = nam > 0.5 ? vec2(O, 0.0672) : vec2(O, 0.04375);
	vec2 p = (floor(cho / px) + 0.5) * px;
	float e = (r - length(p)) / O;
	float buoc = nam > 0.5 ? 1.36 : 1.0;
	float m = -1.0;
	if (e > -2.0 && e < day * buoc + 2.0) {
		for (int i = 0; i < so; i++) {
			float a = (atan(p.y, p.x) - g0 - TAU * float(i) / float(so)) * sign(quet);
			float u = mod(a, TAU) / abs(quet);
			if (u > 1.0) {
				continue;
			}
			float T = max(day * pow(max(sin(PI * pow(u, 1.5)), 0.0), 0.7), 1.0) * buoc;
			if (e >= 0.0 && e < T) {
				m = e < 1.3 ? 3.2 * (1.0 - u) : 6.0;
			} else if (e > -1.2 && e < T + 1.2) {
				m = 7.0;
			}
		}
	}
	if (m < 0.0) {
		discard;
	}
	ALBEDO = bang_mau(m);
	vec3 v = noi_len_san(VERTEX * (1.0 - gan / max(length(VERTEX), 1.0)), dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
