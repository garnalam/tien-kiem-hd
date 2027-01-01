shader_type spatial;
// Lụa, phấn, cánh hoa của đàn nữ: một lưới duy nhất, màu lấy theo đỉnh. UV.x < 0: không dùng hình.
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;

void fragment() {
	vec4 c = vec4(pow(COLOR.rgb, vec3(2.2)), COLOR.a);
	if (UV.x >= 0.0) {
		vec4 h = texture(anh, UV);
		if (h.a < 0.5) {
			discard;
		}
		c.rgb *= h.rgb;
	}
	ALBEDO = c.rgb;
	ALPHA = c.a;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
