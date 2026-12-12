shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
// suong troi cham: anh suong thuy mac cat tu kho (xxlyz1 ui_fengmian), lap ngang, mo dan o mep
uniform sampler2D anh : source_color, filter_nearest, repeat_enable;
uniform vec2 lap = vec2(4.0, 1.0);
uniform float toc = 0.006;
uniform float manh = 0.45;
uniform vec3 mau : source_color = vec3(0.9, 0.94, 0.95);

void fragment() {
	vec4 c = texture(anh, UV * lap + vec2(TIME * toc, 0.0));
	float e = smoothstep(0.0, 0.15, UV.x) * smoothstep(1.0, 0.85, UV.x) * smoothstep(0.0, 0.3, UV.y) * smoothstep(1.0, 0.6, UV.y);
	ALBEDO = mix(c.rgb, mau, 0.65);
	ALPHA = c.a * manh * e;
}
