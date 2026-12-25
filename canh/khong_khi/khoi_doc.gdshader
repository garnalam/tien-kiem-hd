shader_type spatial;
// Khói độc tím bò sát đất: từng làn cuộn chậm, đứt quãng, mép tan dần. Tính trên lưới ô thô cho hợp tranh điểm ảnh.
render_mode unshaded, cull_disabled, shadows_disabled, depth_draw_never;
uniform vec2 co = vec2(20.0, 12.0);
uniform float manh = 0.5;
uniform float lech = 0.0;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float on(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), f.x), f.y);
}
float tang(vec2 p) { return on(p) * 0.55 + on(p * 2.1 + 7.0) * 0.3 + on(p * 4.3 + 3.0) * 0.15; }

void fragment() {
	vec2 p = floor(UV * co * 9.0) / 9.0;
	float t = TIME * 0.16 + lech;
	vec2 xo = vec2(tang(p * 0.34 + vec2(t, -t * 0.4)), tang(p * 0.34 + vec2(5.2 - t * 0.7, 1.3))) * 2.6;
	float n = tang(vec2(p.x * 0.30 - t * 1.3, p.y * 0.52) + xo + lech);
	vec2 q = (p / co - 0.5) * 2.0;
	float mep = 1.0 - smoothstep(0.25, 1.0, length(q) + (on(p * 0.6 + lech) - 0.5) * 0.35);
	float a = smoothstep(0.42, 0.74, n) * mep;
	a = floor(a * 5.0 + 0.5) / 5.0;
	ALBEDO = mix(vec3(0.24, 0.11, 0.30), vec3(0.56, 0.32, 0.62), smoothstep(0.5, 0.8, n));
	ALPHA = a * manh;
}
