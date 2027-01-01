shader_type spatial;
// Vòng sóng nước loang trên đất: một nét sắc đi trước, một nét mảnh theo sau (cú nổ của Lốc Vân Đảo).
// k chạy 0 -> 1 rồi hết. Bốn màu từ viền đậm tới lõi trắng, ô điểm ảnh cùng cỡ với nhân vật.
render_mode unshaded, cull_disabled, depth_draw_never;
#include "res://chien_dau/san.gdshaderinc"
uniform float r = 2.0;
uniform float k = 0.0;
uniform vec3 c0 : source_color = vec3(0.039, 0.227, 0.447);
uniform vec3 c1 : source_color = vec3(0.110, 0.525, 0.800);
uniform vec3 c2 : source_color = vec3(0.400, 0.824, 0.973);
uniform vec3 c3 : source_color = vec3(0.957, 1.0, 1.0);
instance uniform float dat = 0.0;
const float PX = 0.0366667;
float so(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float nh(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(so(i), so(i + vec2(1, 0)), f.x), mix(so(i + vec2(0, 1)), so(i + vec2(1, 1)), f.x), f.y);
}
varying vec2 cho;

void vertex() {
	cho = VERTEX.xz;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, MODEL_MATRIX[3].y - 0.05);
}

void fragment() {
	vec2 px = vec2(PX, 0.0672);
	vec2 p = (floor(cho / px) + 0.5) * px;
	float d = length(p);
	float a = r * (1.0 - pow(1.0 - k, 2.6));
	float w = 0.05 + 0.34 * (1.0 - k) * (1.0 - k);
	float e = a - d;
	float dut = nh(vec2(atan(p.y, p.x) * 7.0, 3.0));      // chỗ đứt nét khi sóng tàn
	vec4 m = vec4(0.0);
	if (e > -0.07 && e < w && dut > (k - 0.55) * 2.2) {
		m = e < 0.0 ? vec4(c0, 0.8) : e < w * 0.4 ? vec4(c3, 1.0) : e < w * 0.75 ? vec4(c2, 0.95) : vec4(c1, 0.8);
	}
	float e2 = a * 0.78 - d;
	if (e2 > 0.0 && e2 < 0.06 && dut > k * 1.3 - 0.2) {
		m = vec4(c2, 0.9);
	}
	if (m.a == 0.0 && e > 0.0) {
		m = vec4(c1, 0.22 * (1.0 - k) * smoothstep(0.3, 1.0, d / max(a, 0.1)));
	}
	m.a *= 1.0 - smoothstep(0.7, 1.0, k);
	if (m.a < 0.02) {
		discard;
	}
	ALBEDO = m.rgb;
	ALPHA = m.a;
	vec3 v = noi_len_san(VERTEX, dat, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
