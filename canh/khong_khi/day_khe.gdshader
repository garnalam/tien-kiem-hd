shader_type spatial;
// Đáy khe nứt ở Đồng Tuyết Trắng: ánh tím của Quỷ Môn hắt lên theo nhịp thở chậm, có vệt sáng trườn dọc khe.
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
	float n = mem(p * 1.5 + vec2(TIME * 0.22, -TIME * 0.15)) * 0.6 + mem(p * 3.4 - vec2(TIME * 0.3, TIME * 0.12)) * 0.4;
	float tho = 0.78 + 0.22 * sin(TIME * 1.15 + xz.x * 0.35);
	float k = floor(smoothstep(0.30, 0.78, n) * tho * 6.0 + 0.5) / 6.0;
	ALBEDO = mix(vec3(0.15, 0.06, 0.34), vec3(0.72, 0.40, 1.0), k);
}
