shader_type spatial;
// Năm nét sao trên Tế Đàn sáng dần khi có người đứng giữa sao. Sáng chạy từ năm cột vào giữa, gần cột nào ngả màu cột ấy.
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
uniform vec2 cot[5];
uniform vec3 mau[5] : source_color;
uniform vec2 tam = vec2(0.0, 2.0);
uniform float sang = 0.0;
varying vec3 vt;

void vertex() { vt = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }

void fragment() {
	if (sang < 0.01) { discard; }
	vec2 p = (floor(vt.xz * 24.0) + 0.5) / 24.0;
	float d = 9.0;
	float r_goc = 1.0;
	for (int i = 0; i < 5; i++) {
		vec2 a = cot[i];
		vec2 b = cot[(i + 2) % 5];
		vec2 ab = b - a;
		float t = clamp(dot(p - a, ab) / dot(ab, ab), 0.0, 1.0);
		float k = distance(p, a + ab * t);
		if (k < d) { d = k; r_goc = min(t, 1.0 - t) * 2.0; }
	}
	vec3 m = vec3(0.58, 0.42, 0.92);
	for (int i = 0; i < 5; i++) { m = mix(m, mau[i], 0.75 * smoothstep(8.0, 2.5, distance(p, cot[i]))); }
	float toi = smoothstep(0.0, 0.12, sang * 1.12 - r_goc);                    // sáng lan từ đầu sao vào giữa
	float song = 0.80 + 0.20 * sin(r_goc * 9.0 - TIME * 2.4);
	float net = step(d, 0.30) * 0.34 + 0.26 * pow(max(0.0, 1.0 - d / 1.0), 2.0);
	ALBEDO = m * floor(net * toi * song * 14.0 + 0.5) / 14.0;
}
