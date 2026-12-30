shader_type spatial;
// Màn sương sớm đọng dưới chân vách núi, trôi chậm sang ngang, tan dần lên trên. Tính trên ô thô cho hợp tranh điểm ảnh.
render_mode unshaded, cull_disabled, shadows_disabled, depth_draw_never;
uniform vec3 mau : source_color = vec3(0.86, 0.84, 0.82);
uniform float manh = 0.4;
uniform vec2 o = vec2(220.0, 40.0);

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float nh(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	vec2 u = floor(UV * o) / o;
	float cao = 1.0 - u.y;
	float t = TIME * 0.05 + NODE_POSITION_WORLD.x;
	float n = nh(vec2(u.x * 5.0 - t, cao * 1.6)) * 0.62 + nh(vec2(u.x * 13.0 - t * 1.7, cao * 3.4 + 7.0)) * 0.38;
	float a = smoothstep(0.28, 0.8, n) * smoothstep(0.0, 0.34, cao) * (1.0 - smoothstep(0.25, 1.0, cao + (n - 0.5) * 0.4));
	a *= smoothstep(0.0, 0.2, u.x) * smoothstep(1.0, 0.8, u.x);
	ALBEDO = mau;
	ALPHA = floor(a * 7.0 + 0.5) / 7.0 * manh;
}
