shader_type spatial;
// Bàn cờ vây của Thiên La Kỳ Trận: chỉ có đường kẻ sáng nằm trên đất, còn lại nhìn xuyên thấy nền.
// Kèm vòng nối 8 quân, dải xoáy âm dương và bóng quân Âm Dương. Vẽ theo lưới điểm ảnh của game.
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform vec2 o_px = vec2(23.2, 12.6);   // một ô cờ rộng, cao mấy điểm ảnh
uniform float nua = 6.4;                // nửa cạnh tấm, tính bằng ô
uniform float xa = 0.0;                 // đường kẻ đã loang ra bao nhiêu ô
uniform float mo = 1.0;                 // 0 = tắt cả bàn
uniform float loe = 0.0;                // chớp sáng quanh tâm
uniform float song = -9.0;              // vòng sáng chạy qua đường kẻ, bán kính (ô)
uniform float vong = 0.0;               // vòng nối 8 quân
uniform float xoay = 0.0;               // dải xoáy
uniform float xoay_mo = 0.0;
uniform float xoay_r = 5.4;
uniform float bong = 0.0;               // bán kính bóng quân Âm Dương (ô)

vec3 m(float r, float g, float b) { return pow(vec3(r, g, b) / 255.0, vec3(2.2)); }

void phu(inout vec4 c, vec3 mau, float a) {
	float t = a + c.a * (1.0 - a);
	c.rgb = t > 0.001 ? (mau * a + c.rgb * c.a * (1.0 - a)) / t : mau;
	c.a = t;
}

float canh(vec2 p, vec2 a, vec2 b) {      // cách đoạn ab bao nhiêu điểm ảnh
	vec2 v = (b - a) * o_px;
	vec2 w = (p - a) * o_px;
	return length(w - v * clamp(dot(w, v) / dot(v, v), 0.0, 1.0));
}

void fragment() {
	vec2 p = (floor((UV * 2.0 - 1.0) * nua * o_px) + 0.5) / o_px;
	float r = length(p);
	float k = max(abs(p.x), abs(p.y));
	vec4 c = vec4(0.0);
	phu(c, vec3(0.008, 0.007, 0.012), 0.34 * smoothstep(6.4, 3.0, r) * step(r, xa + 0.5));
	if (bong > 0.0) {
		phu(c, vec3(0.0), 0.5 * step(r, bong));
	}
	// đường kẻ
	float trong = step(k, 6.03) * step(r, xa);
	vec2 d = abs(p - round(p)) * o_px;
	float e = min(d.x, d.y);
	float nhat = clamp(1.25 - r / 7.5, 0.3, 1.0);
	float chay = exp(-pow((r - song) * 1.6, 2.0)) + 1.6 * exp(-pow((r - xa) * 1.3, 2.0)) * step(xa, 8.6);
	phu(c, m(255.0, 140.0, 36.0), clamp((0.30 * nhat + 0.4 * chay + 0.35 * loe) * clamp(1.0 - e / 4.0, 0.0, 1.0), 0.0, 1.0) * trong);
	vec3 net = mix(m(255.0, 206.0, 110.0), m(255.0, 250.0, 226.0) * 1.3, clamp(chay + loe, 0.0, 1.0));
	phu(c, net, clamp(0.85 * nhat + chay, 0.0, 1.0) * trong * step(e, 0.75));
	vec2 v = abs(abs(p) - 6.0) * o_px;
	phu(c, net, 0.95 * trong * step(min(v.x, v.y), 1.2) * step(5.9, k));
	// chấm sao
	vec2 s = (p - clamp(round(p / 4.0), -1.0, 1.0) * 4.0) * o_px;
	phu(c, m(255.0, 240.0, 180.0), trong * step(abs(s.x) + abs(s.y) * 1.3, 4.2));
	// vòng nối 8 quân
	if (vong > 0.0) {
		vec2 a = abs(p);
		float g = min(canh(a, vec2(4.0, 0.0), vec2(3.0)), canh(a, vec2(3.0), vec2(0.0, 4.0)));
		float ben_trong = step(a.x * 3.0 + a.y, 12.0) * step(a.y * 3.0 + a.x, 12.0);
		phu(c, m(255.0, 160.0, 44.0), 0.22 * vong * ben_trong);
		phu(c, m(214.0, 92.0, 26.0), vong * step(g, 4.0));
		phu(c, m(255.0, 178.0, 48.0), vong * step(g, 2.6));
		phu(c, m(255.0, 250.0, 226.0) * 1.2, vong * step(g, 1.1));
	}
	// hai dải xoáy âm dương
	if (xoay_mo > 0.0) {
		float g = atan(p.y, p.x) - xoay;
		for (int i = 0; i < 2; i++) {
			float t = fract((g + PI * float(i)) / TAU) * TAU / 3.6;
			if (t < 1.0) {
				float lech = abs(r - xoay_r * (1.0 - t * 0.72)) * o_px.x;
				float rong = 15.0 * sin(PI * pow(t, 0.7)) * step(0.15, xoay_mo);
				phu(c, m(255.0, 178.0, 48.0), xoay_mo * step(lech, rong + 2.5) * step(1.0, rong));
				phu(c, i == 0 ? m(255.0, 250.0, 226.0) : m(18.0, 18.0, 30.0), xoay_mo * step(lech, rong) * step(1.0, rong));
			}
		}
	}
	ALBEDO = c.rgb;
	ALPHA = c.a * mo;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
