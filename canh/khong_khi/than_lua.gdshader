shader_type spatial;
// Than hồng dưới bếp lửa: tro xám, kẽ than đỏ rực thở theo gió.
render_mode unshaded, depth_draw_never, shadows_disabled, blend_premul_alpha;
uniform sampler2D nhieu : filter_linear, repeat_enable;
uniform float cd = 1.4;

void fragment() {
	vec2 p = (floor(UV * cd * 24.0) + 0.5) / (cd * 24.0);
	vec2 q = p * 2.0 - 1.0;
	float r = length(q) + (texture(nhieu, p * 0.35).r - 0.5) * 0.45;
	float n = texture(nhieu, p * 0.55 + 0.2).g;
	float ke = 1.0 - smoothstep(0.02, 0.17, abs(n - 0.5));                                       // kẽ nứt giữa các cục than
	float tho = 0.55 + 0.75 * texture(nhieu, p * 0.22 + vec2(TIME * 0.045, TIME * 0.06)).b;
	float k = clamp((ke * 0.85 + 0.25) * tho * (1.0 - smoothstep(0.45, 1.0, r)) * 2.1, 0.0, 1.0);
	float a = 1.0 - smoothstep(0.70, 0.98, r);
	if (a < 0.02) discard;
	vec3 m = mix(vec3(0.05, 0.03, 0.035), vec3(0.85, 0.12, 0.01), smoothstep(0.12, 0.45, k));
	m = mix(m, vec3(1.0, 0.55, 0.12), smoothstep(0.45, 0.95, k));
	ALBEDO = m * a;
	ALPHA = a * 0.88;
}
