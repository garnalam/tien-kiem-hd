shader_type spatial;
// Hồn quỷ nhốt trong lưỡi hái: vệt sáng tím trườn dọc lưỡi, sáng dần theo `sang` (canh/hon_hai.gd). UV.x chạy từ cán tới mũi, UV.y từ sống lưng xuống mép mài.
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
uniform float sang = 0.0;
uniform float pha = 0.0;

float nhieu(vec2 p) {
	vec2 i = floor(p), f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	vec4 h = fract(sin(vec4(dot(i, vec2(12.9, 78.2)), dot(i + vec2(1, 0), vec2(12.9, 78.2)), dot(i + vec2(0, 1), vec2(12.9, 78.2)), dot(i + vec2(1, 1), vec2(12.9, 78.2)))) * 43758.5);
	return mix(mix(h.x, h.y, f.x), mix(h.z, h.w, f.x), f.y);
}

void fragment() {
	vec2 q = vec2(floor(UV.x * 64.0) / 64.0, floor(UV.y * 9.0) / 9.0);
	float n = nhieu(vec2(q.x * 7.0 - TIME * 1.6 + pha, q.y * 2.4 + TIME * 0.5));
	float vet = smoothstep(0.52, 0.86, n);
	float mep = smoothstep(0.55, 1.0, q.y) * 0.55;                        // mép mài sáng đều một vệt mảnh
	float a = (vet * 0.95 + mep) * smoothstep(0.0, 0.10, UV.x) * (0.80 + 0.20 * sin(TIME * 5.0 + pha * 3.0));
	ALBEDO = mix(vec3(0.34, 0.09, 0.80), vec3(0.80, 0.58, 1.0), vet * vet) * floor(a * sang * 10.0 + 0.5) / 10.0;
}
