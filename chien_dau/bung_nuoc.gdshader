shader_type spatial;
// Cú nổ nước đứng trước mặt máy quay. kieu 0: chớp sao bốn cánh · 1: giọt nước toé ra rồi rơi (Lốc Vân Đảo).
// k chạy 0 -> 1 rồi hết. Bốn màu từ viền đậm tới lõi trắng, ô điểm ảnh cùng cỡ với nhân vật.
render_mode unshaded, cull_disabled, depth_draw_never;
#include "res://chien_dau/san.gdshaderinc"
uniform float r = 2.0;
uniform float k = 0.0;
uniform int kieu = 0;
uniform vec3 c0 : source_color = vec3(0.039, 0.227, 0.447);
uniform vec3 c1 : source_color = vec3(0.110, 0.525, 0.800);
uniform vec3 c2 : source_color = vec3(0.400, 0.824, 0.973);
uniform vec3 c3 : source_color = vec3(0.957, 1.0, 1.0);
instance uniform float dat = 0.0;
const float PX = 0.0366667;
float so(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
const float VONG = 6.2831853;
const int SO_GIOT = 26;
varying vec2 cho;

vec2 xoay(vec2 p, float g) {
	return vec2(p.x * cos(g) + p.y * sin(g), -p.x * sin(g) + p.y * cos(g));
}

void vertex() {
	cho = VERTEX.xy;
}

void fragment() {
	vec2 p = (floor(cho / PX) + 0.5) * PX;
	vec4 m = vec4(0.0);
	if (kieu == 0) {
		float a = max(r * (k < 0.18 ? 0.55 + 2.5 * k : 1.0 - pow((k - 0.18) / 0.82, 0.7)), 0.01);
		vec2 q = abs(p);
		vec2 z = abs(xoay(p, 0.785));
		float v = min(pow(q.x / a, 0.5) + pow(q.y / a, 0.5), pow(z.x / a / 0.55, 0.55) + pow(z.y / a / 0.55, 0.55));
		if (v < 1.12) {
			m = v < 0.80 ? vec4(c3, 1.0) : v < 1.0 ? vec4(c2, 1.0) : vec4(c0, 0.9);
		}
	} else {
		for (int i = 0; i < SO_GIOT; i++) {
			float a = so(vec2(float(i), 1.0)) * VONG;
			float b = so(vec2(float(i), 2.0));
			float t = min(k * (0.85 + 0.4 * b), 1.0);
			float v = 1.0 - pow(1.0 - t, 2.4);
			vec2 q = vec2(cos(a), sin(a) * 0.75) * r * (0.35 + 0.65 * b) * v;
			q.y += r * (0.35 * v - 0.55 * t * t);
			float co = max(0.13 * (0.7 + 0.6 * so(vec2(float(i), 3.0))) * (1.0 - t * t), 0.01);
			vec2 z = abs(xoay(p - q, a + t * 3.0 * (b - 0.5)));
			float g = z.x / co + z.y / (co * 0.42);
			if (g < 1.0) {
				m = vec4(g < 0.55 ? c3 : c2, 1.0);
			} else if (g < 1.5 && m.a < 0.9) {
				m = vec4(c0, 0.75);
			}
		}
	}
	if (m.a < 0.02) {
		discard;
	}
	ALBEDO = m.rgb;
	ALPHA = m.a;
	vec3 v = noi_len_san(VERTEX, dat, 0.07, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
