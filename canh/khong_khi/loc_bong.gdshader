shader_type spatial;
// Bóng cột lốc đổ xuống cát: UV.y = 0 ở gốc, 1 ở ngọn.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
uniform float lon = 1.0;
uniform float gio_loc = 0.0;

void fragment() {
	vec2 u = floor(vec2(UV.x, 1.0 - UV.y) * vec2(56.0, 120.0)) / vec2(56.0, 120.0);
	float lech = 0.05 * sin(u.y * 9.0 - gio_loc * 1.6) * u.y;
	float r = 0.10 + 0.34 * pow(u.y, 1.2);
	ALBEDO = vec3(0.20, 0.10, 0.06);
	ALPHA = floor(0.60 * lon * (1.0 - smoothstep(r * 0.35, r, abs(u.x - 0.5 + lech))) * (1.0 - smoothstep(0.15, 1.0, u.y)) * smoothstep(0.0, 0.05, u.y) * 12.0 + 0.5) / 12.0;
}
