shader_type spatial;
// Khe cửa đồng Ma Cung: ánh tím hắt ra theo nhịp thở chậm của ai đó bên trong; vệt sáng trải xuống thềm khi `ngang` = 1.
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
uniform float ngang = 0.0;

void fragment() {
	float hit = pow(0.5 + 0.5 * sin(TIME * 1.15), 2.2);                    // hít vào chậm, thở ra
	float x = abs(floor(UV.x * 40.0) / 40.0 + 0.0125 - 0.5) * 2.0;
	float y = floor(UV.y * 40.0) / 40.0;
	float khe = smoothstep(0.10, 0.02, x) + pow(max(0.0, 1.0 - x), 5.0) * 0.55;
	float dai = mix(smoothstep(0.0, 0.10, y) * smoothstep(1.0, 0.92, y), pow(1.0 - y, 1.6), ngang);
	float a = khe * dai * mix(0.12, 1.0, hit) * mix(1.0, 0.42, ngang);
	ALBEDO = mix(vec3(0.42, 0.13, 0.86), vec3(0.78, 0.58, 1.0), smoothstep(0.10, 0.0, x) * (1.0 - ngang)) * floor(a * 12.0 + 0.5) / 12.0;
}
