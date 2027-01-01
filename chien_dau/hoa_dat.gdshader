shader_type spatial;
// Hoa phấn trong suốt nở trên mặt đất (Mộng Điệp), kèm một vòng sáng lan ra.
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;
uniform vec2 luoi = vec2(5.0, 2.0);
uniform float khung = 0.0;
uniform float mo = 1.0;
uniform float sang = 0.0;      // vừa nở thì rực lên
uniform float vong = -1.0;     // bán kính vòng sáng, 1 = mép hoa

void fragment() {
	vec2 co = vec2(textureSize(anh, 0)) / luoi;
	vec2 p = (floor(UV * co) + 0.5) / co;
	vec4 c = texture(anh, (vec2(mod(khung, luoi.x), floor(khung / luoi.x)) + p) / luoi);
	float r = length(p * 2.0 - 1.0);
	float v = vong > 0.0 ? smoothstep(0.09, 0.0, abs(r - vong)) * clamp(1.6 - vong * 1.4, 0.0, 1.0) : 0.0;
	ALBEDO = mix(pow(c.rgb, vec3(1.25)) * vec3(0.66, 0.68, 0.6) * (1.0 + 0.35 * sang), vec3(0.95, 0.8, 0.45), v);
	ALPHA = max(c.a * 0.9, v) * mo;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
