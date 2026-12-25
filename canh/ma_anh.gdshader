shader_type spatial;
// Ma Ảnh: bóng người mờ màu tím, chân tan thành khói, thân gợn nhẹ; lại gần thì nhạt đi.
render_mode unshaded, blend_mix, depth_draw_never, shadows_disabled, cull_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform vec2 o_luoi = vec2(8.0, 7.0);      // số cột, số hàng của bảng hình
uniform vec3 mau : source_color = vec3(0.62, 0.50, 0.86);
uniform float dam = 0.62;
uniform float lech = 0.0;

void fragment() {
	vec2 o = floor(UV * o_luoi);
	vec2 q = UV * o_luoi - o;               // chỗ trong một ô, 0..1
	float hang = floor(q.y * 160.0);
	float gon = floor(sin(hang * 0.22 + TIME * 2.1 + lech) * 1.4 + 0.5) / 160.0;
	vec2 p = vec2(clamp(q.x + gon, 0.004, 0.996), q.y);
	vec4 c = textureLod(anh, (o + p) / o_luoi, 0.0);
	float l = dot(c.rgb, vec3(0.3, 0.59, 0.11));
	float chan = smoothstep(0.88, 0.62, q.y);       // chân ở hàng 140/160: tan dần từ gối xuống
	float nhip = 0.86 + 0.14 * sin(TIME * 1.3 + lech * 3.0);
	ALBEDO = mix(mau * 0.28, mau * 1.15, floor(l * 9.0 + 0.5) / 9.0 + 0.12);
	ALPHA = c.a * dam * nhip * mix(0.10, 1.0, chan);
}
