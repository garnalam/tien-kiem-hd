shader_type spatial;
// Chùm sáng đèn hải đăng: đậm ở gốc, mờ dần ra xa và ra hai mép.
render_mode unshaded, blend_add, cull_disabled, depth_draw_never, shadows_disabled;
uniform vec3 mau : source_color = vec3(1.0, 0.92, 0.66);
uniform float manh = 0.30;

void fragment() {
	float mep = 1.0 - abs(UV.y * 2.0 - 1.0);
	ALBEDO = mau;
	ALPHA = manh * pow(1.0 - UV.x, 1.6) * smoothstep(0.0, 0.7, mep);
}
