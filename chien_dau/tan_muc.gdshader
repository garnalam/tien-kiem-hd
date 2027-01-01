shader_type spatial;
// Hạt than hồng (chien_dau/net_muc.gd tan): toé ra một lần, hoặc bay lên quanh người.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float r = 2.0;
uniform float u = 0.0;       // giây từ lúc hiện
uniform float song = 1.0;
uniform float bay_len = 0.0; // 1 = bay lên quanh người
uniform int may = 16;
uniform float co = 0.1;
uniform vec3 c0 : source_color = vec3(0.165, 0.039, 0.078);
uniform vec3 c2 : source_color = vec3(1.0, 0.69, 0.227);
uniform vec3 c3 : source_color = vec3(1.0);
instance uniform float dat = 0.0;
varying vec2 cho;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	cho = VERTEX.xy;
}

void fragment() {
	vec2 p = (floor(cho / 0.0366667) + 0.5) * 0.0366667;
	float k = clamp(u / song, 0.0, 1.0);
	vec4 m = vec4(0.0);
	for (int i = 0; i < may; i++) {
		float a = so(vec2(float(i), 1.0));
		float b = so(vec2(float(i), 2.0));
		float c = so(vec2(float(i), 3.0));
		float to = co * (0.7 + 0.6 * c);
		vec2 q;
		float g;
		if (bay_len < 0.5) {
			float t = min(k * (0.85 + 0.4 * b), 1.0);
			float v = 1.0 - pow(1.0 - t, 2.4);
			q = vec2(cos(a * TAU), sin(a * TAU) * 0.75) * r * (0.35 + 0.65 * b) * v;
			q.y += r * (0.35 * v - 0.55 * t * t);
			g = a * TAU + t * 3.0 * (b - 0.5);
			to *= 1.0 - t * t;
		} else {
			float t = fract(u * (0.45 + 0.35 * b) + a);
			q = vec2(sin(t * 5.0 + b * TAU) * r * (0.35 + 0.3 * c), mix(-r * 0.9, r * 0.95, t));
			g = t * 7.0 + b * 6.0;
			to *= sin(PI * t);
		}
		vec2 z = p - q;
		z = vec2(z.x * cos(g) + z.y * sin(g), -z.x * sin(g) + z.y * cos(g));
		float v = abs(z.x) / max(to, 0.01) + abs(z.y) / max(to * 0.42, 0.01);
		if (v < 1.5 && m.a < 0.9) {
			m = vec4(c0, 0.75);
		}
		if (v < 1.0) {
			m = vec4(v < 0.55 ? c3 : c2, 1.0);
		}
	}
	m.a *= bay_len < 0.5 ? 1.0 : 1.0 - smoothstep(0.75, 1.0, k);
	if (m.a < 0.02) {
		discard;
	}
	ALBEDO = m.rgb;
	ALPHA = m.a;
	vec3 v3 = noi_len_san(VERTEX, dat, 0.07, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q4 = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q4.z / q4.w;
}
