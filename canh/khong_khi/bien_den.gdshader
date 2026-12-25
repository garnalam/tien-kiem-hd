shader_type spatial;
// Mặt biển Bãi San Hô (như bien.gdshader, thêm nước đen loang và sóng vỡ ở mép rạn). Mặt biển: sóng nhô thật, nhìn thấy đáy ở chỗ nông, soi bóng thuyền và kè, bọt vỗ bờ, gió lướt thành vệt.
// ban_do: r = sát đá, chân cầu, mạn thuyền; g = độ nông (1 = mép cát); b = vũng kín gió.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
#include "res://canh/khong_khi/song.gdshaderinc"
uniform sampler2D ban_do : filter_linear, repeat_disable;
uniform sampler2D day_bien : source_color, filter_nearest, repeat_disable;
uniform sampler2D phan_chieu : source_color, filter_linear, repeat_disable, hint_default_transparent;
// nuoc_den: r = nước đen (1 = lõi lạch), g = mép rạn chỗ sóng vỡ, b = ngoài khơi.
uniform sampler2D nuoc_den : filter_linear, repeat_disable;
uniform sampler2D nhieu : filter_linear, repeat_enable;
uniform vec2 goc = vec2(-64.0, -60.0);
uniform vec2 co = vec2(128.0, 108.0);
uniform vec3 sau : source_color = vec3(0.045, 0.30, 0.50);
uniform vec3 vua : source_color = vec3(0.07, 0.46, 0.62);
uniform vec3 nong : source_color = vec3(0.30, 0.76, 0.74);
uniform vec3 troi : source_color = vec3(0.62, 0.85, 0.94);
varying vec2 xz;
varying float cao;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	cao = cao_song(xz, t);
	VERTEX.y += cao;
}

vec3 nh(vec2 q) {
	return textureLod(nhieu, q / 64.0, 0.0).rgb;
}

void fragment() {
	vec2 p = floor(xz * 14.0) / 14.0;
	vec3 k = texture(ban_do, (p - goc) / co).rgb;
	float lang = k.b;
	vec2 doc = doc_song(p, t);
	// gợn nhỏ chạy theo gió, hai lớp đan nhau
	vec3 c1 = nh(p * vec2(0.9, 1.7) - GIO * t * 0.95);
	vec3 c2 = nh(p * vec2(1.3, 2.5) + vec2(t * 0.34, -t * 0.22) + 9.0);
	vec3 lon = nh(p * vec2(0.085, 0.14) - GIO * t * 0.10);
	float gon = c1.r - c2.g;
	// gió giật: mảng sẫm, gợn lăn tăn, lướt từ khơi vào
	float giat = smoothstep(0.52, 0.78, nh(p * vec2(0.075, 0.12) - GIO * t * 0.42 + 21.0).g) * (1.0 - 0.75 * lang);

	// màu nước: sâu thì sẫm, đỉnh sóng trong hơn
	vec3 m = mix(sau, vua, smoothstep(0.25, 0.75, lon.r));
	m = mix(m, nong, smoothstep(0.0, 1.0, k.g) * 0.72 + lang * 0.10);
	m += vec3(0.02, 0.10, 0.09) * smoothstep(0.02, 0.20, cao);
	m *= 1.0 - 0.10 * giat;

	// đáy biển ở chỗ nông, khúc xạ lay theo gợn
	float trong_ = smoothstep(0.12, 0.78, k.g);
	float mang = smoothstep(0.055, 0.0, abs(gon));
	if (trong_ > 0.02) {
		vec3 d = texture(day_bien, (p + vec2(c1.g - 0.5, c2.r - 0.5) * 0.30 - goc) / co).rgb;
		d *= mix(vec3(0.20, 0.72, 0.78), vec3(0.66, 0.98, 0.92), smoothstep(0.25, 1.0, trong_));
		d += vec3(0.20, 0.24, 0.18) * mang;                        // lưới nắng dưới đáy
		m = mix(m, d, trong_ * 0.74);
	}

	// trời hắt ở sườn sóng quay về phía mắt, bóng thuyền và kè rung theo gợn
	float hat = smoothstep(-0.10, 0.16, doc.y + gon * 0.20 + (c2.b - 0.5) * 0.10);
	m = mix(m, troi, (0.06 + 0.20 * hat) * (1.0 - 0.55 * trong_));
	vec2 lay = vec2((c1.b - 0.5) * 0.9 + doc.x * 1.2, (c2.r - 0.5) * 1.5 + doc.y * 2.0);
	vec4 bong = texture(phan_chieu, (p + lay - goc) / co);
	m = mix(m, bong.rgb * vec3(0.62, 0.82, 0.90), bong.a * (0.50 - 0.25 * trong_ - 0.16 * hat));

	// gợn lăn tăn và mép sóng sáng
	m += vec3(0.05, 0.11, 0.11) * mang * (0.30 + 0.5 * k.r);
	float lan = sin(dot(p, GIO) * 8.5 - t * 6.5 + c1.g * 5.0);
	m += vec3(0.05, 0.08, 0.08) * giat * step(0.55, lan) * step(0.45, c2.g);

	// bọt đầu sóng ngoài khơi: chỗ đỉnh cao, gió giật
	float ren = step(0.50, c1.g * 0.55 + c2.b * 0.45);
	float dau = nh(p * vec2(0.30, 0.85) - GIO * t * 0.55 + 40.0).b * 0.72 + smoothstep(-0.10, 0.24, cao) * 0.30 + giat * 0.10;
	float mo_khoi = (1.0 - lang) * (1.0 - smoothstep(0.1, 0.45, k.g));
	m = mix(m, vec3(0.88, 0.96, 0.97), step(0.875, dau) * ren * 0.85 * mo_khoi);
	m = mix(m, vec3(0.50, 0.76, 0.84), step(0.81, dau) * step(dau, 0.875) * ren * 0.35 * mo_khoi);

	// bọt ôm chân đá, mạn thuyền, dâng rút theo sóng
	float d1 = k.r + (c1.r - 0.5) * 0.14 + cao * 0.55;
	float bo = step(0.97, d1) * 0.62 * step(0.47, c2.g * 0.6 + c1.b * 0.4) + step(0.955, fract(d1 * 3.0 - t * 0.15)) * smoothstep(0.35, 0.85, k.r) * 0.30;
	m = mix(m, vec3(0.80, 0.93, 0.94), bo * (1.0 - 0.35 * lang));

	// sóng bạc đầu lăn vào bãi cát rồi tan thành ren bọt
	float vao = smoothstep(0.56, 0.74, k.g);
	float f = fract(k.g * 3.4 - t * 0.11 + (lon.g - 0.5) * 0.9 + (c1.r - 0.5) * 0.10 + (c2.g - 0.5) * 0.08);
	float duoi = smoothstep(0.50, 0.95, f);
	m = mix(m, vec3(0.93, 0.98, 0.97), vao * (step(0.93, f) * mix(0.30, 0.90, step(0.40, c2.b)) + step(f, 0.93) * duoi * ren * 0.55));
	float mep = k.g + cao * 0.35 + (c2.r - 0.5) * 0.05;
	m = mix(m, vec3(0.97, 1.0, 0.98), step(0.965, mep) * mix(0.45, 0.85, ren));

	// mép rạn: nước sâu dồn vào chỗ nông thì vỡ thành dải bọt, dâng lên rồi tan
	vec3 w = texture(nuoc_den, (p + (c1.rg - 0.5) * 0.5 - goc) / co).rgb;
	float nhip = 0.5 + 0.5 * sin(t * 0.55 + lon.g * 7.0 + p.x * 0.11);
	float ran = w.g * 1.06 + (lon.r - 0.5) * 0.40 + (c2.r - 0.5) * 0.22;
	m = mix(m, vec3(0.94, 0.99, 0.98), step(0.98 - 0.16 * nhip, ran) * mix(0.35, 0.92, ren));
	m = mix(m, vec3(0.62, 0.88, 0.90), step(0.70 - 0.16 * nhip, ran) * step(0.62, c1.g * 0.5 + c2.b * 0.5) * 0.5);
	m = mix(m, sau * 0.92, w.b * 0.30);

	// nắng loé: hạt nhỏ nhấp nháy, dày ở chỗ gió giật
	float loe = nh(vec2(p.x * 1.7 + t * 0.5, p.y * 7.0)).r * nh(vec2(p.x * 0.28 - t * 0.07, p.y * 0.34 + 4.0)).g;
	m += vec3(0.60, 0.62, 0.50) * step(0.64 - 0.07 * giat + 0.06 * lang + 0.05 * trong_, loe) * step(-0.03, doc.y);

	// nước đen loang chậm: lưỡi đen lấn ra rồi rút, váng dầu ánh tím trôi theo dòng vào bờ
	vec2 loang = vec2(nh(p * 0.16 + vec2(-t * 0.030, t * 0.012)).r, nh(p * 0.16 + vec2(t * 0.018, -t * 0.026) + 17.0).g) - 0.5;
	float den = texture(nuoc_den, (p + loang * 3.4 * (1.0 - 0.8 * lang) - goc) / co).r;
	den += (nh(p * vec2(0.30, 0.62) + vec2(-t * 0.10, 0.0)).b - 0.5) * 0.46 * smoothstep(0.02, 0.30, den) * (1.0 - 0.6 * smoothstep(0.7, 1.0, den));
	m = mix(m, vec3(0.22, 0.13, 0.15), step(0.26, den) * 0.60);
	m = mix(m, vec3(0.075, 0.008, 0.012), step(0.38, den) * 0.84);
	m = mix(m, vec3(0.014, 0.0, 0.001), step(0.50, den) * 0.985);
	float vang = abs(nh(p * vec2(0.34, 1.15) + vec2(-t * 0.16, loang.x)).g - 0.5);
	m += vec3(0.085, 0.018, 0.034) * step(vang, 0.018) * step(0.56, den);
	m += vec3(0.036, 0.008, 0.014) * step(0.018, vang) * step(vang, 0.045) * step(0.56, den);
	m += vec3(0.045, 0.028, 0.038) * step(0.70, nh(p * vec2(0.8, 3.2) + vec2(-t * 0.3, 3.0)).r * nh(p * 0.3 + vec2(0.0, t * 0.05)).g * 1.5) * step(0.56, den) * 0.7;

	ALBEDO = m * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
