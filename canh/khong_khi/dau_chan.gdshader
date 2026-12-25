shader_type spatial;
// Một dấu chân lún trong tuyết: đế và gót, mép dưới sáng, nhạt dần khi tuyết lấp. INSTANCE_CUSTOM.x = giờ in dấu.
render_mode depth_draw_never, shadows_disabled, specular_disabled;
uniform vec3 mau : source_color = vec3(0.6, 0.63, 0.84);
uniform float doi = 16.0;
uniform float gio_nay = 0.0;
varying float tuoi;

void vertex() { tuoi = (gio_nay - INSTANCE_CUSTOM.x) / doi; }

float de(vec2 p) { return max(1.0 - length((p - vec2(0.0, -0.32)) / vec2(0.62, 0.52)), 1.0 - length((p - vec2(0.0, 0.60)) / vec2(0.48, 0.32))); }

void fragment() {
	vec2 p = (floor(UV * vec2(7.0, 11.0)) + 0.5) / vec2(7.0, 11.0) * 2.0 - 1.0;
	float a = step(0.0, de(p));
	float mep = step(0.0, de(p - vec2(0.0, 0.18))) * (1.0 - a);
	if (a + mep < 0.5 || tuoi > 1.0) discard;
	ALBEDO = mix(mau, vec3(0.98, 0.96, 1.0), mep);
	ALPHA = (a * 0.95 + mep * 0.8) * smoothstep(1.0, 0.45, tuoi);
	ROUGHNESS = 1.0;
}
