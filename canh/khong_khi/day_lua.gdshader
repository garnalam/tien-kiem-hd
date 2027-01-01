shader_type spatial;
// Đáy khe lửa ở Biển Lửa: khí cháy phủ kín, ruột vàng, viền cam, chỗ khí mới phun ra còn xanh; trườn chậm dọc khe.
render_mode unshaded, shadows_disabled, fog_disabled;
varying vec2 xz;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float mem(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + vec2(1, 1)), f.x), f.y);
}

void vertex() { xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz; }

void fragment() {
	vec2 p = floor(xz * 12.0) / 12.0;
	float n = mem(p * vec2(1.3, 0.8) + vec2(TIME * 0.10, TIME * 0.55)) * 0.6 + mem(p * vec2(3.2, 2.0) + vec2(-TIME * 0.2, TIME * 0.9)) * 0.4;
	n += 0.05 * sin(TIME * 1.1 + xz.y * 0.3);
	vec3 c = vec3(0.30, 0.05, 0.04);
	c = mix(c, vec3(0.86, 0.22, 0.03), step(0.30, n));
	c = mix(c, vec3(1.0, 0.40, 0.04), step(0.42, n));
	c = mix(c, vec3(1.0, 0.62, 0.10), step(0.60, n));
	c = mix(c, vec3(1.0, 0.80, 0.30), step(0.74, n));
	float x = mem(p * 1.1 - vec2(TIME * 0.12, 0.0));
	c = mix(c, vec3(0.42, 0.42, 1.0), step(0.80, x) * step(n, 0.42));
	ALBEDO = c;
}
