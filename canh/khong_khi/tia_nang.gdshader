shader_type spatial;
render_mode unshaded, blend_add, cull_disabled, shadows_disabled, depth_draw_never;
uniform vec3 mau : source_color = vec3(1.0, 0.86, 0.55);
uniform float manh = 0.11;

void fragment() {
	float ngang = pow(sin(UV.x * PI), 2.0);
	float doc = smoothstep(0.0, 0.25, UV.y) * (1.0 - smoothstep(0.35, 1.0, UV.y));
	float soc = 0.7 + 0.3 * sin(UV.x * 21.0 + TIME * 0.35 + NODE_POSITION_WORLD.x);
	float tho = 0.65 + 0.35 * sin(TIME * 0.45 + NODE_POSITION_WORLD.x * 1.3);
	ALBEDO = mau;
	ALPHA = ngang * doc * soc * tho * manh;
}
