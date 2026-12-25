shader_type spatial;
// Mặt đầm nước độc, đứng yên. Chỗ nông thấy đáy bùn, ra xa bờ đục dần thành xám lục. Váng tím loang trôi rất chậm, đổi hình như váng dầu.
// Bong bóng nổi lên từng chỗ, phồng to rồi vỡ thành một vòng gợn lan ra. Quanh cọc và chân sậy có vòng gợn nhỏ. Mép nước có viền bọt bẩn.
// do_sau: R = độ sâu (0 ở mép bờ), G = chỗ có cọc, chân thác (nước động), B = vùng có váng.
render_mode specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform sampler2D do_sau : filter_linear, repeat_disable;
uniform vec2 goc = vec2(0.0);
uniform vec2 rong = vec2(1.0);
uniform vec3 nuoc : source_color = vec3(0.30, 0.35, 0.37);
uniform vec3 sau_tham : source_color = vec3(0.19, 0.22, 0.27);
uniform vec3 vang : source_color = vec3(0.50, 0.33, 0.66);
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz.xz;
}

// váng loang: nhiễu bị chính nó kéo méo, trôi rất chậm
float _vang(vec2 p, float t) {
	vec2 k = p * 0.16 + vec2(t * 0.011, -t * 0.007);
	float m = _nhieu(k * 2.1 + 3.0) - 0.5;
	k += vec2(m, -m * 0.7 + 0.2 * sin(k.x * 3.1 + m * 4.0)) * 0.9;
	return _nhieu(k * 1.7 + vec2(0.0, t * 0.012));
}

void fragment() {
	vec2 q = floor(xz * 20.0) / 20.0;
	float t = TIME;
	vec2 d = texture(do_sau, (q - goc) / rong).rg;
	float sau = clamp(d.r, 0.0, 1.0);
	// mặt nước lăn tăn rất nhẹ: chỉ đủ làm đáy lung linh
	float h = _nhieu(q * 1.3 + vec2(t * 0.10, t * 0.06));
	float hx = (h - 0.5) * 0.16;
	float hy = 0.07 * sin(q.x * 2.3 + h * 6.0 + t * 0.2);
	vec3 day = texture(anh, (q + vec2(hx, hy) * 1.2 - goc) / rong).rgb;
	float s = smoothstep(0.0, 0.75, sau);
	vec3 c = mix(day * vec3(0.80, 0.90, 0.92), mix(nuoc, sau_tham, s), 0.30 + 0.62 * s);
	// trời tím phản chiếu thành từng mảng sáng rộng, ba bậc
	float troi = floor(clamp(_nhieu(q * 0.22 + vec2(t * 0.016, 7.0)) * 1.5 - 0.25, 0.0, 1.0) * 3.0) / 3.0;
	c = mix(c, vec3(0.44, 0.42, 0.56), 0.22 * troi * s);
	// váng tím: lõi đậm, viền nhạt óng
	float v = _vang(q, t);
	float loi = step(0.63, v);
	float vien = step(0.585, v) - loi;
	float cho_vang = step(0.5, texture(do_sau, (q - goc) / rong).b) * step(0.18, sau);
	c = mix(c, vang, 0.34 * loi * cho_vang);
	c = mix(c, vec3(0.70, 0.60, 0.84), 0.42 * vien * cho_vang);
	// bong bóng: mỗi ô 1.7 đơn vị một cái, lệch pha nhau; phồng 60% chu ky, vỡ, vòng gợn lan 40% còn lại
	vec2 o = floor(xz / 1.7);
	float r0 = _bam(o);
	float ky = 5.0 + 6.0 * _bam(o + 5.0);
	float ph = fract(t / ky + r0 * 9.0);
	float lan = floor(t / ky + r0 * 9.0);
	vec2 tam = (o + 0.25 + 0.5 * vec2(_bam(o + lan), _bam(o + lan + 3.0))) * 1.7;
	float kc = length(q + 0.025 - tam);
	float co = step(0.62, _bam(o + lan * 0.37 + 11.0)) * step(0.35, sau);
	float bong = 0.0;
	float gon = 0.0;
	if (ph < 0.6) {
		float rb = 0.05 + 0.09 * ph / 0.6;
		bong = step(kc, rb);
		c = mix(c, vec3(0.56, 0.58, 0.66), co * step(abs(kc - rb), 0.04));                                  // vỏ bong bóng
		c = mix(c, vec3(0.86, 0.84, 0.96), co * step(length(q + 0.025 - tam + vec2(0.05, 0.05) * rb * 8.0), 0.035));   // đốm sáng trên vỏ
	} else {
		float k = (ph - 0.6) / 0.4;
		float rg = 0.14 + 0.62 * k;
		gon = step(abs(kc - rg), 0.035) * (1.0 - k);
		gon += 0.6 * step(abs(kc - rg * 0.55), 0.03) * (1.0 - k) * step(0.25, k);
	}
	c = mix(c, vec3(0.62, 0.62, 0.74), co * min(gon, 1.0) * 0.75);
	// vòng gợn quanh cọc, chân thác: G của ảnh độ sâu
	float vg = step(0.5, fract(d.g * 3.0 - t * 0.35)) * step(0.04, d.g) * d.g;
	c = mix(c, vec3(0.60, 0.62, 0.72), 0.50 * vg);
	// mép nước: vệt ướt sẫm, viền bọt bẩn đứt quãng, nhích ra vào rất chậm
	float bo = sau + (h - 0.5) * 0.05 + 0.012 * sin(t * 0.7 + q.x * 0.8 + q.y * 0.6);
	c *= 1.0 - 0.22 * smoothstep(0.16, 0.0, bo);
	float bot = step(bo, 0.045) * step(0.38, fract(h * 5.0 + sin(q.x * 3.7) * sin(q.y * 4.3) * 0.4));
	c = mix(c, vec3(0.66, 0.64, 0.72), bot * 0.8);
	ALBEDO = c * may(floor(xz * 24.0) / 24.0, TIME);
	ROUGHNESS = 1.0;
}
