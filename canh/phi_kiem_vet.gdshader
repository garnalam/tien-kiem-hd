shader_type spatial;
// Vệt kiếm khí: lõi trắng mảnh, quầng màu thon dần về đuôi, hai sợi sáng xoắn quanh lõi, đuôi tan thành sợi.
// UV.x: 0 ở kiếm, 1 ở đuôi. UV.y: ngang vệt.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;

uniform vec3 mau : source_color = vec3(0.25, 0.62, 1.0);
uniform float pha = 0.0;

float bam(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

float nhieu(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1.0, 0.0)), f.x), mix(bam(i + vec2(0.0, 1.0)), bam(i + vec2(1.0, 1.0)), f.x), f.y);
}

float soi(float v, float day) {
	return exp(-v * v / (day * day));
}

void fragment() {
	float u = UV.x;
	float v = UV.y * 2.0 - 1.0;
	float con = 1.0 - u;
	float tan_ = nhieu(vec2(u * 7.0 + TIME * 3.2, v * 5.0 + pha * 9.0));
	float loi = soi(v, 0.05 + 0.12 * con) * pow(con, 0.9);
	float quang = soi(v, 0.12 + 0.36 * con) * pow(con, 1.15) * mix(0.55, 1.0, tan_);
	float xoan = u * 11.0 + TIME * 5.0 + pha;
	float lech = 0.62 * smoothstep(0.1, 0.5, u);
	float day = 0.07;
	float hai = (soi(v - sin(xoan) * lech, day) + soi(v + sin(xoan) * lech, day)) * smoothstep(0.12, 0.35, u) * pow(con, 1.1) * mix(0.3, 1.0, tan_);
	float a = clamp(loi * 0.95 + quang * 0.8 + hai * 0.6, 0.0, 1.0);
	a *= smoothstep(0.0, 0.06, u);
	ALBEDO = mix(mau, vec3(1.0), clamp(loi * 0.95 + hai * 0.3, 0.0, 1.0)) * 1.2;
	ALPHA = a;
}
