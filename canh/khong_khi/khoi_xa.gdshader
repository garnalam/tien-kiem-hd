shader_type spatial;
// Cột khói mỏng ở rất xa, sau rừng: bốc chậm, nghiêng theo gió, tan dần lên trên. Tính trên lưới ô thô cho hợp tranh điểm ảnh.
render_mode unshaded, cull_disabled, shadows_disabled, depth_draw_never;
uniform vec3 mau : source_color = vec3(0.80, 0.82, 0.74);
uniform float manh = 0.5;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float on(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	vec2 u = floor(UV * vec2(84.0, 204.0)) / vec2(84.0, 204.0);
	float cao = 1.0 - u.y;
	float t = TIME * 0.22;
	float giua = 0.32 + cao * 0.22 + (on(vec2(cao * 3.0 - t * 0.7, 2.0)) - 0.5) * 0.28 * cao;
	float rong = 0.05 + cao * 0.2;
	float n = on(vec2(u.x * 7.0, cao * 6.0 - t * 1.6)) * 0.6 + on(vec2(u.x * 15.0 + 4.0, cao * 13.0 - t * 2.6)) * 0.4;
	float a = (1.0 - smoothstep(rong * 0.2, rong, abs(u.x - giua))) * smoothstep(0.22, 0.62, n + 0.18);
	a *= smoothstep(0.0, 0.08, cao) * (1.0 - smoothstep(0.35, 1.0, cao));
	ALBEDO = mau;
	ALPHA = floor(a * 6.0 + 0.5) / 6.0 * manh;
}
