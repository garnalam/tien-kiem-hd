shader_type spatial;
// Vệt gió: dải mảnh luôn quay mặt về mắt, chạy dọc đường uốn, đầu nhọn đuôi nhạt; cuon = 1 thì lộn một vòng ở giữa.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
instance uniform float tuoi = 0.0;
instance uniform float cuon = 0.0;
instance uniform float hat = 0.0;
uniform vec3 mau = vec3(0.95, 0.99, 1.0);
varying float doc;

vec3 duong(float u) {
	vec3 p = vec3(u * 13.0, 0.55 * sin(u * 10.0 + hat) + 0.16 * sin(u * 21.0 + hat * 2.0), 0.75 * sin(u * 8.0 + hat * 3.0));
	float v = clamp((u - 0.48) / 0.20, 0.0, 1.0);
	float g = v * TAU;
	p.x += cuon * (-v * 2.4 + sin(g) * 0.85);
	p.y += cuon * (1.0 - cos(g)) * 0.85;
	return p;
}

void vertex() {
	float u = UV.x;
	doc = u;
	vec3 a = (MODELVIEW_MATRIX * vec4(duong(u), 1.0)).xyz;
	vec3 b = (MODELVIEW_MATRIX * vec4(duong(u + 0.01), 1.0)).xyz;
	vec2 d = normalize(b.xy - a.xy + vec2(1e-5));
	float dau = tuoi * 1.45;
	float k = smoothstep(dau - 0.65, dau - 0.15, u) * smoothstep(dau, dau - 0.06, u);
	a.xy += vec2(-d.y, d.x) * (UV.y - 0.5) * 0.055 * k;
	POSITION = PROJECTION_MATRIX * vec4(a, 1.0);
}

void fragment() {
	float dau = tuoi * 1.45;
	float k = smoothstep(dau - 0.65, dau - 0.12, doc) * step(doc, dau);
	if (k < 0.02) discard;
	ALBEDO = mau;
	ALPHA = k * 0.40 * smoothstep(1.0, 0.8, tuoi);
}
