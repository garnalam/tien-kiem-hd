shader_type spatial;
// Vũng nhựa trên đất, vẽ theo ô điểm ảnh của game: mép loang tự nhiên, viền sẫm, bóng loáng, bong bóng sôi phồng lên rồi vỡ. hut = 1: đất bị ăn mòn thành hố, mép cháy sáng.
render_mode unshaded, cull_disabled, shadows_disabled;
#include "res://chien_dau/net_tieu.gdshaderinc"
instance uniform float dat = 0.0;
uniform vec2 goc;            // tâm (x, z)
uniform float r0 = 40.0;     // bán kính, điểm ảnh
uniform float mo = 0.0;      // đã loang bao nhiêu
uniform float can = 0.0;     // cạn dần, 1 = hết
uniform float gieo = 0.0;
uniform float gio = 0.0;
uniform float soi = 1.0;     // sôi mạnh cỡ nào
uniform float hut = 0.0;
const float NGHIENG = 0.5456;
float hat(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float min_(vec2 p) { vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hat(i), hat(i + vec2(1, 0)), f.x), mix(hat(i + vec2(0, 1)), hat(i + vec2(1, 1)), f.x), f.y); }
float hop(float a, float b, float k) { float h = clamp(0.5 + 0.5 * (b - a) / k, 0.0, 1.0); return mix(b, a, h) - k * h * (1.0 - h); }
float mep(vec2 p, float r) {
	vec2 e = vec2(p.x, p.y / NGHIENG);
	float a = atan(e.y, e.x);
	float d = length(e) - r * (0.86 + 0.13 * sin(3.0 * a + gieo) + 0.09 * sin(5.0 * a + gieo * 2.1) + 0.05 * sin(9.0 * a + gieo * 3.7));
	for (int i = 0; i < 7; i++) {
		if (r0 < 16.0) { break; }
		float h = hat(vec2(float(i), gieo));
		float g = 6.2832 * (float(i) + h * 0.8) / 7.0;
		d = hop(d, length(e - vec2(cos(g), sin(g)) * r * (0.95 + 0.42 * h)) - r * (0.07 + 0.11 * hat(vec2(gieo, float(i)))), 7.0);
	}
	return d;
}
void fragment() {
	vec3 w = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vec2 p = floor(vec2(w.x, w.z * NGHIENG) / O) - floor(vec2(goc.x, goc.y * NGHIENG) / O);
	float r = r0 * mo * (1.0 - 0.45 * can);
	float d = mep(p, r);
	float ran = hat(p + gieo);
	int m = -1;
	if (d < 0.0 && ran >= can * can) {
		if (hut > 0.5) {
			float n = min_(p / vec2(6.0, 4.0) + gieo) * 0.6 + min_(p / vec2(2.6, 2.0)) * 0.4;
			float s = d + n * 12.0;                          // mép lởm chởm như bị gặm
			m = s > 7.0 ? 3 : s > 4.0 ? 1 : s > 2.4 ? 0 : s > 0.6 ? 2 : s > -1.5 ? 4 : 6;
			if (m == 6) {                                    // đáy hố: nhựa còn cháy âm ỉ thành mạch
				float v = abs(min_(p / vec2(8.0, 5.0) + vec2(gieo, gio * 0.25)) - 0.5);
				m = v < 0.035 ? 1 : v < 0.075 ? 3 : v < 0.13 ? 5 : 6;
			}
		} else {
			m = d > (r0 < 16.0 ? -1.4 : -2.0) ? 5 : 3;
			float d2 = mep(p + vec2(3.0, 5.0), r);              // phía dưới phải còn sâu hay đã ra mép
			float d3 = mep(p - vec2(2.0, 4.0), r);
			if (d < -2.0 && d2 > (r0 < 16.0 ? 2.0 : -2.0)) { m = 4; }              // mép trước dày, tối
			if (d < -3.0 && d3 > -2.0) { m = 2; }
			if (d < -3.0 && d3 > 0.5) { m = 1; }              // mép sau bắt sáng
			float n = min_(p / vec2(13.0, 6.0) + vec2(gio * 0.35, gieo)) + 0.35 * min_(p / vec2(5.0, 2.5) - gio * 0.3);
			if (m == 3 && n > 0.80) { m = 2; }
			if (m == 2 && n > 1.02) { m = 1; }
		}
	} else if (r0 > 16.0 && mo > 0.5 && mep(p, r0 * mo) < 3.0 && ran < 0.42 * (1.0 - smoothstep(0.75, 1.0, can))) {
		m = 5;                                                // vết ố còn lại trên gạch
	}
	for (int i = 0; i < 11; i++) {
		if (float(i) >= 11.0 * soi) { break; }
		float f = float(i);
		float ky = 0.45 + 0.55 * hat(vec2(f, 9.0));
		float g = gio / ky + hat(vec2(f, 5.0));
		float lan = floor(g);
		float u = fract(g);
		float a = 6.2832 * hat(vec2(f + 1.0, lan));
		vec2 cho = vec2(cos(a), sin(a) * NGHIENG) * sqrt(hat(vec2(lan, f))) * r * 0.72;
		float to = (2.0 + 5.5 * hat(vec2(lan * 1.7, f + 3.0))) * (1.0 - 0.6 * can) * min(r / 25.0, 1.0);
		if (to < 1.5) { continue; }
		if (u < 0.78) {
			float rr = to * sqrt(u / 0.78);
			vec2 q = p - floor(cho) + vec2(0.0, rr * 0.45);
			float l = length(q);
			if (l < rr + 1.1) { m = 5; }
			if (l < rr) { m = q.y > rr * 0.35 ? 3 : 2; if (length(q + vec2(rr * 0.35, rr * 0.4)) < max(rr * 0.33, 0.8)) { m = 0; } }
		} else {
			float k = (u - 0.78) / 0.22;
			float l = length(vec2(p.x - floor(cho.x), (p.y - floor(cho.y)) / 0.6));
			if (abs(l - to * (1.0 + k * 0.8)) < 0.8 && ran > k * 0.7) { m = 1; }
		}
	}
	if (m < 0) { discard; }
	ALBEDO = mau_rieng[m];
	vec3 v = noi_len_san(VERTEX, dat, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
