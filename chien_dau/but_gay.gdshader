shader_type spatial;
// Nét bút lông xơ đuôi đầu gậy kéo ra khi quét (ve_gay.gd quet): nằm ngang quanh người, màu theo vũ khí.
render_mode unshaded, cull_disabled;
#include "res://chien_dau/net_tieu.gdshaderinc"
uniform float r = 3.0;
uniform float dau = 0.0;     // góc đầu gậy
uniform float chieu = 1.0;
uniform float u = 0.0;       // đã quét bấy nhiêu phần vòng
uniform float tong = 6.2832; // cả đường quét dài mấy radian
uniform float dai = 4.2;     // đuôi dài mấy radian
uniform float day = 0.85;    // bụng nét (m)
uniform float k = 0.0;       // 0 còn nguyên, 1 tan hết
instance uniform float dat = 0.0;
varying vec2 cho;

float so(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float nh(vec2 p) {
	vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f);
	return mix(mix(so(i), so(i + vec2(1.0, 0.0)), f.x), mix(so(i + vec2(0.0, 1.0)), so(i + vec2(1.0, 1.0)), f.x), f.y);
}
void vertex() {
	cho = VERTEX.xz;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, dat);
}
// nét bút: trả về 0 ngoài nét, 1 mép, 2 thân, 3 đầu nét
float but(vec2 p) {
	float d = length(p);
	float a = mod((dau - atan(p.y, p.x)) * chieu, TAU);
	float dl = min(dai, u * tong + 0.02);
	float x = a / dl;
	if (x >= 1.0) { return 0.0; }
	float w = day * smoothstep(-0.005, 0.13, x) * pow(1.0 - x, 0.62) * (1.0 - k * 0.75);
	float e = r - d + 0.05 * sin(a * 3.0);
	if (e < 0.0 || e > w) { return 0.0; }
	float lan = floor(e / 0.075);
	float het = 0.42 + 0.6 * so(vec2(lan, 3.0)) - k * 0.9;
	if (e > 0.09 && x > het) { return 0.0; }
	if (e > w * 0.42 && nh(vec2(lan * 7.3, a * 4.0)) < 0.16 + x * 0.75) { return 0.0; }
	return e < 0.10 ? 1.0 : x < 0.07 ? 3.0 : 2.0;
}
void fragment() {
	vec2 px = vec2(0.0366667, 0.0672);
	vec2 p = (floor(cho / px) + 0.5) * px;
	vec3 c = vec3(0.0);
	float m = 0.0;
	float b = but(p);
	if (b > 0.0) {
		m = 1.0;
		float a = mod((dau - atan(p.y, p.x)) * chieu, TAU) / dai;
		c = b < 1.5 ? (a < 0.35 ? mau_rieng[1] : mau_rieng[7]) : b > 2.5 ? mau_rieng[0] : a < 0.16 ? mau_rieng[3] : mau_rieng[6];
	} else if (but(p + vec2(px.x, 0.0)) + but(p - vec2(px.x, 0.0)) + but(p + vec2(0.0, px.y)) + but(p - vec2(0.0, px.y)) > 0.0) {
		m = 1.0; c = mau_rieng[7];
		if (length(p) < r - 0.1) { c = mau_rieng[4]; }
	}
	if (m <= 0.0) { discard; }
	ALBEDO = c; ALPHA = m;
	vec3 v = noi_len_san(VERTEX, dat, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
