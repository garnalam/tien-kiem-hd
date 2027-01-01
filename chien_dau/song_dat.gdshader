shader_type spatial;
// Vòng đất dồn ra quanh chỗ rìu bổ xuống (phái Rìu, chieu_moi_riu.gd _song_dat): mép trước sáng vàng, theo sau là đất đá vỡ thành cục, rồi khe nứt mờ dần. Vẽ đúng cỡ điểm ảnh, nằm theo mặt đất.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float lan = 0.0;       // vòng đã lan tới đâu (m)
uniform float het = 4.0;       // lan xa nhất (m)
uniform float tan = 0.0;       // 0 còn nguyên, 1 tan hết
const vec2 PX = vec2(0.0366667, 0.0672);
varying vec3 the_gioi;
varying flat vec3 tam;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

// Mảnh đất gần nhất: x = cách khe bao xa, y = số riêng của mảnh.
vec2 manh(vec2 p) {
	vec2 i = floor(p);
	float a = 9.0;
	float b = 9.0;
	float r = 0.0;
	for (int x = -1; x <= 1; x++) {
		for (int y = -1; y <= 1; y++) {
			vec2 o = i + vec2(float(x), float(y));
			vec2 q = o + 0.15 + 0.7 * vec2(so(o), so(o + 37.0));
			float d = length(q - p);
			if (d < a) {
				b = a;
				a = d;
				r = so(o + 11.0);
			} else if (d < b) {
				b = d;
			}
		}
	}
	return vec2(b - a, r);
}

void vertex() {
	tam = MODEL_MATRIX[3].xyz;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, tam.y);
	the_gioi = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 p = (floor(the_gioi.xz / PX) + 0.5) * PX;
	vec2 m = manh(p * 2.3);
	float d = length(p - tam.xz) + 0.35 * (m.y - 0.5);
	float sau = lan - d;            // mép vòng đã qua chỗ này bao xa
	float day = 0.55 + 0.16 * het;  // vành đất vỡ rộng chừng này
	if (sau < 0.0 || sau > day * 1.9 || m.y < tan) {
		discard;
	}
	vec3 mau = mix(vec3(0.36, 0.23, 0.13), vec3(0.70, 0.49, 0.26), floor(m.y * 3.0) / 2.0);
	float a = 0.92;
	if (sau < 0.13) {
		mau = vec3(1.0, 0.86, 0.48);
	} else if (m.x < 0.09) {
		mau = sau < day * 0.6 ? vec3(1.0, 0.70, 0.24) : vec3(0.16, 0.09, 0.06);
	} else if (sau > day * (0.55 + 0.45 * m.y)) {
		discard;
	}
	if (sau > day) {
		a = 0.6;
	}
	ALBEDO = pow(mau, vec3(1.9)) * 1.15;
	ALPHA = a;
	vec3 v3 = noi_len_san(VERTEX, tam.y, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
