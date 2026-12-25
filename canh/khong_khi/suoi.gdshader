shader_type spatial;
// Mặt suối chảy. Nước trong: thấy sỏi đáy lung linh ở chỗ nông, sẫm dần ra giữa dòng. Mặt nước có gợn nổi khối (sườn gợn hướng nắng thì sáng,
// sườn kia sẫm), những sợi nước mảnh kéo dài theo dòng, bọt ở mép bờ và đuôi bọt sau đá. Mọi thứ trôi xuôi dòng cùng một nhịp.
// UV = (lệch tim dòng, quãng đường dọc dòng) tính bằng đơn vị đất. do_sau: R = độ sâu, G = chỗ nước sủi bọt (quanh đá, đầu thác).
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform sampler2D do_sau : filter_linear, repeat_disable;
uniform vec2 goc = vec2(0.0);
uniform vec2 rong = vec2(1.0);
uniform vec3 nuoc : source_color = vec3(0.36, 0.60, 0.62);
uniform vec3 sau_tham : source_color = vec3(0.16, 0.38, 0.42);
uniform float toc = 1.0;
// >= 0: rãnh, máng, suối trên núi không có trong ảnh độ sâu, dùng luôn độ sâu này
uniform float co_dinh = -1.0;
// alpha > 0: dải nước nằm ngoài ảnh nền, lấy màu đáy này
uniform vec4 day_rieng : source_color = vec4(0.0);
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz.xz;
}

// mặt nước gợn: lớp sóng to trôi nhanh giữa dòng, lớp lăn tăn nhỏ
float _gon(vec2 p, float t) {
	return _nhieu(vec2(p.x * 2.3, p.y * 0.80 - t * 1.60)) * 0.62 + _nhieu(vec2(p.x * 5.1 + 7.0, p.y * 1.70 - t * 2.9)) * 0.38;
}

// sợi nước: đường đồng mức của nhiễu kéo rất dài theo dòng; chia cho độ dốc để sợi đều nét, không phình thành mảng
float _soi(vec2 p, float t, float muc, float day_) {
	vec2 k = vec2(p.x, p.y - t);
	float v = _nhieu(k);
	float g = abs(_nhieu(k + vec2(0.22, 0.0)) - v) / 0.22;
	return step(abs(v - muc), g * day_) * step(0.25, g);
}

void fragment() {
	vec2 q = floor(xz * 20.0) / 20.0;
	vec2 p = floor(UV * 20.0) / 20.0;
	float t = TIME * toc;
	vec2 d = texture(do_sau, (q - goc) / rong).rg;
	if (co_dinh >= 0.0) d = vec2(co_dinh * (1.0 - COLOR.r * COLOR.r * 0.8), 0.0);
	float sau = clamp(d.r * 1.15, 0.0, 1.0);
	float h = _gon(p, t);
	float hx = _gon(p + vec2(0.12, 0.0), t) - h;
	float hy = _gon(p + vec2(0.0, 0.12), t) - h;
	// đáy nhìn qua nước: lệch theo sườn gợn nên sỏi lung linh
	vec2 lech = vec2(hx, hy) * 2.2;
	vec3 day = texture(anh, (q + lech - goc) / rong).rgb;
	if (day_rieng.a > 0.0) day = day_rieng.rgb * (0.86 + 0.28 * _nhieu(floor((q + lech) * 5.0)));
	float s = floor(sau * 8.0 + 0.5) / 8.0;
	vec3 c = mix(day * vec3(0.84, 0.98, 0.98), mix(nuoc, sau_tham, s), 0.20 + 0.52 * s);
	// khối gợn: ba bậc sáng tối
	float nang = hx * 5.0 - hy * 7.0;
	float bac = floor(clamp(nang + 0.5, 0.0, 1.0) * 3.0 + 0.5) / 3.0;
	c *= 0.84 + 0.30 * bac;
	c = mix(c, vec3(0.82, 0.93, 0.91), 0.34 * step(0.95, bac) * step(0.56, h) * (0.35 + 0.65 * sau));       // lưng gợn bắt trời
	// sợi nước trôi: hai lớp lệch tốc độ, chỗ sâu rõ hơn
	float soi = max(_soi(vec2(p.x * 3.6 + 11.0, p.y * 0.105), t * 0.22, 0.50, 0.050), _soi(vec2(p.x * 5.6 + 31.0, p.y * 0.14), t * 0.34, 0.42, 0.040));
	soi *= step(0.46, _nhieu(vec2(p.x * 1.1 + 5.0, p.y * 0.26 - t * 0.56)));                                // đứt quãng thành từng đoạn dài
	c = mix(c, vec3(0.86, 0.95, 0.93), soi * (0.22 + 0.38 * sau));
	float lap = _nhieu(vec2(p.x * 9.0 + t * 0.5, p.y * 4.0 - t * 3.4));
	c += vec3(0.40, 0.38, 0.26) * step(0.86, lap) * step(0.62, h) * step(0.30, sau);                        // nắng lấp lánh
	// bọt: viền mỏng ở mép nước, đuôi bọt dài sau đá và ở đầu thác (bọt bị dòng kéo thành vệt)
	float vet = _nhieu(vec2(p.x * 6.0, p.y * 1.3 - t * 2.6));
	float mep = smoothstep(0.10, 0.0, d.r + (h - 0.5) * 0.14) * step(0.34, _nhieu(vec2(p.x * 5.0, p.y * 3.0 - t * 1.1)));
	float sui = d.g * (0.45 + 0.95 * vet);
	float bot = max(mep, step(0.52, sui));
	c = mix(c, vec3(0.93, 0.97, 0.95), bot * 0.88);
	c = mix(c, vec3(0.86, 0.94, 0.93), 0.35 * step(0.30, sui) * (1.0 - bot));                               // quầng bọt loãng quanh chỗ sủi
	ALBEDO = c * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
