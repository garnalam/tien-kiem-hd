shader_type spatial;
// Vòng sóng loang trên mặt nước chỗ cá nhảy, giọt rơi.
render_mode unshaded, depth_draw_never, shadows_disabled;
uniform vec3 mau = vec3(0.86, 0.97, 0.98);
instance uniform float tuoi = 0.0;

void fragment() {
	vec2 p = floor((UV * 2.0 - 1.0) * 22.0) / 22.0;
	float r = length(p);
	float v = step(0.80, r) * step(r, 0.93) + step(0.46, r) * step(r, 0.55) * step(tuoi, 0.75);
	if (v < 0.5) discard;
	ALBEDO = mau;
	ALPHA = (1.0 - tuoi) * 0.75;
}
