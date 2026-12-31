shader_type spatial;
// Biển mây dưới đảo nổi: từng cụm mây trôi chậm, sáng ở gờ trên, tính trên ô thô cho hợp tranh điểm ảnh.
// Dùng nhiều tấm chồng nhau: tấm dưới cùng phủ kín (kin = 1), tấm trên thưa dần, đá đảo đâm xuyên qua.
render_mode unshaded, shadows_disabled, cull_disabled;
uniform vec3 toi : source_color = vec3(0.13, 0.15, 0.34);
uniform vec3 vua : source_color = vec3(0.27, 0.30, 0.55);
uniform vec3 sang : source_color = vec3(0.50, 0.53, 0.80);
uniform float phu = 0.5;        // 0..1: mây dày bao nhiêu
uniform float kin = 0.0;        // 1 = phủ kín, chỗ không mây là màu tối
uniform float dam = 0.8;
uniform float co = 0.06;        // mây to nhỏ
uniform vec2 toc = vec2(0.35, 0.05);
uniform float o = 6.0;          // số ô mỗi đơn vị
uniform float lech = 0.0;
varying vec2 w;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float nh(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), f.x), f.y);
}
float may(vec2 p) {
	vec2 q = p + vec2(nh(p * 0.7 + 3.1), nh(p * 0.7 + 9.7)) * 1.3;
	return nh(q) * 0.52 + nh(q * 2.1 + 4.0) * 0.28 + nh(q * 4.7 + 1.7) * 0.14 + nh(q * 10.0) * 0.06;
}

void vertex() { w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz; }

void fragment() {
	vec2 g = floor(w * o) / o;
	vec2 p = (g + toc * TIME + lech) * vec2(co, co * 1.9);
	float n = may(p);
	float tr = may(p - vec2(0.0, co * 2.2));          // so với chỗ ngay phía bắc: gờ trên của cụm mây hứng trăng
	float d = smoothstep(1.0 - phu - 0.16, 1.0 - phu + 0.22, n);
	float s = clamp((n - tr) * 5.0 + 0.42 + (n - 0.5) * 1.2, 0.0, 1.0);
	s = floor(s * 6.0 + 0.5) / 6.0;
	vec3 c = s < 0.5 ? mix(toi, vua, s * 2.0) : mix(vua, sang, s * 2.0 - 1.0);
	float a = floor(d * 7.0 + 0.5) / 7.0;
	ALBEDO = mix(c, mix(toi, c, a), kin);
	ALPHA = mix(a * dam, 1.0, kin);
}
