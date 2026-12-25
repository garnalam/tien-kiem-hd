shader_type spatial;
// Quầng sáng mềm quanh kiếm (loi = 0) và bóng kiếm mờ kéo theo sau (loi = 1). Ảnh: r = quầng loang, g = dáng kiếm.
// Trộn thường chứ không cộng sáng: sân tuyết vốn sáng, cộng thêm là bạc thành trắng, mất màu.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;

uniform sampler2D anh : filter_linear;
uniform vec3 mau : source_color = vec3(0.25, 0.62, 1.0);
uniform float manh = 0.6;
uniform float loi = 0.0;

void fragment() {
	vec4 c = texture(anh, UV);
	float a = mix(c.r, c.g, loi);
	ALBEDO = mix(mau, vec3(1.0), 0.25 + 0.3 * a) * 1.15;
	ALPHA = clamp(a * manh, 0.0, 1.0);
}
