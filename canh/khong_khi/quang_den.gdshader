shader_type spatial;
// Quầng vàng đèn giấy hắt xuống nước: tròn bẹt, vỡ thành vệt theo gợn sóng, lung linh như lửa nến.
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled;
instance uniform float lech = 0.0;
varying vec2 xz;

void vertex() {
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
}

void fragment() {
	vec2 p = floor(xz * 14.0) / 14.0;
	vec2 q = (floor(UV * vec2(47.0, 39.0)) / vec2(47.0, 39.0) - 0.5) * 2.0;
	float r = length(q);
	float vet = 0.62 + 0.38 * sin(p.y * 9.0 + sin(p.x * 3.0 + TIME * 1.3) * 1.2 - TIME * 1.6);
	float lua = 0.86 + 0.09 * sin(TIME * 7.0 + lech * 5.0) + 0.05 * sin(TIME * 12.7 + lech);
	float a = pow(max(0.0, 1.0 - r), 1.6) * mix(vet, 1.0, max(0.0, 1.0 - r * 2.2)) * lua;
	ALBEDO = vec3(1.0, 0.66, 0.24) * floor(a * 7.0 + 0.5) / 7.0 * 0.55;
}
