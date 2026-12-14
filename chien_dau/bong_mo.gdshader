shader_type spatial;
// Bóng người mờ (lướt, múa chiêu): một màu, cộng sáng, nhạt dần đều theo "mo" (1 = rõ, 0 = mất).
// Khác hinh.gdshader: không tan thành chấm, mà mờ dần cả hình như vệt ảnh để lại.
render_mode cull_disabled, specular_disabled, unshaded, blend_add, depth_draw_never;

uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 bong_mau : source_color = vec3(1.0, 0.5, 0.2);
uniform float mo = 1.0;

void fragment() {
	vec4 c = texture(anh, UV);
	float sang = 0.45 + 0.55 * dot(c.rgb, vec3(0.3, 0.6, 0.1));
	ALBEDO = bong_mau * sang * mo * 1.4;
	ALPHA = c.a * mo;
}
