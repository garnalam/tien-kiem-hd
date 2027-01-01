shader_type spatial;
// Tàn ảnh: giữ màu áo giáp, phủ ánh thép, trong mờ thật.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_linear;
uniform float tan = 0.0;
uniform float am = 0.45;      // 0 = đúng màu người, 1 = toàn màu thép
uniform vec3 mau : source_color = vec3(0.62, 0.76, 1.0);
uniform float lui = 1.12;
instance uniform float dat = 0.0;
uniform float san = 0.06;

vec2 pixel_min(vec2 uv, vec2 co) {
	vec2 p = uv * co;
	vec2 khe = floor(p + 0.5);
	vec2 rong = max(fwidth(p), vec2(0.0001));
	return (khe + clamp((p - khe) / rong, -0.5, 0.5)) / co;
}

void fragment() {
	vec4 c = texture(anh, pixel_min(UV, vec2(textureSize(anh, 0))));
	float s = dot(c.rgb, vec3(0.3, 0.6, 0.1));
	ALBEDO = mix(c.rgb, mau * (0.10 + 0.95 * s), am);
	ALPHA = c.a * (1.0 - tan);
	vec4 p = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX * lui, dat, san, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = p.z / p.w;
}
