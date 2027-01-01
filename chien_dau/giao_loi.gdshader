shader_type spatial;
// Lôi Thương: hai ba tia sét gãy khúc bò dọc cây giáo trong hình người (next_pass của hinh.gdshader). Cây giáo vẫn thấy rõ, chỉ có tia sét chạy trên nó. loi_thuong.gd đưa chỗ cây giáo vào.
render_mode unshaded, cull_disabled, depth_draw_never, blend_mix, shadows_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform vec2 tam_co = vec2(1.0);      // cỡ cả tấm hình
uniform vec2 goc;                     // góc trên trái của ô đang hiện
uniform vec2 duoi;                    // đuôi và mũi giáo trong ô
uniform vec2 mui;
uniform float ro = 0.0;
uniform float lui = 0.985;
instance uniform float dat = 0.0;
uniform float san = 0.06;

float h1(float a) {
	return fract(sin(a * 127.1) * 43758.5453);
}

// Cách tia sét thứ i bao xa; s: dọc cây giáo, n: ngang cây giáo (điểm ảnh).
float tia(float s, float n, float dai, float i) {
	float k = floor(TIME * 20.0 + i * 0.37) + i * 71.0;
	float giua = dai * (0.18 + 0.72 * h1(k + 0.3));
	float nua = dai * (0.16 + 0.24 * h1(k + 0.7));
	float x = (s - giua) / nua;
	if (abs(x) >= 1.0) {
		return 99.0;
	}
	float u = s / 6.0;
	float a = floor(u);
	float h0 = h1(a + k * 3.1) * 2.0 - 1.0;
	float hh = h1(a + 1.0 + k * 3.1) * 2.0 - 1.0;
	float cao = 7.0 * sqrt(1.0 - x * x);
	float doc = (hh - h0) * cao / 6.0;
	return abs(n - mix(h0, hh, fract(u)) * cao) / sqrt(1.0 + doc * doc);
}

void fragment() {
	vec2 p = floor(UV * tam_co) + 0.5 - goc;
	vec2 v = mui - duoi;
	float dai = max(length(v), 1.0);
	vec2 h = v / dai;
	float s = dot(p - duoi, h);
	float n = dot(p - duoi, vec2(-h.y, h.x));
	float d = min(tia(s, n, dai, 0.0), min(tia(s, n, dai, 1.0), tia(s, n, dai, 2.0)));
	float nhip = floor(TIME * 20.0);
	vec2 q = abs(p - mui);
	float sao = 2.0 + 5.0 * h1(nhip + 5.0);      // mũi giáo loé
	d = min(d, max(min(q.x, q.y) * 1.3, (q.x + q.y) - sao));
	if (d > 2.1 || ro <= 0.0) {
		discard;
	}
	vec3 m = d < 0.62 ? vec3(0.86, 0.95, 1.0) : d < 1.3 ? vec3(0.25, 0.53, 1.0) : vec3(0.12, 0.17, 0.5);
	ALBEDO = pow(m, vec3(2.2));
	ALPHA = (d < 1.3 ? 1.0 : 0.75) * ro;
	vec4 c = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX * lui, dat, san, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = c.z / c.w;
}
