shader_type spatial;
// Kén hổ phách trong suốt (Hổ Phách Lưu Ly): mọc dần từ dưới lên, có vệt sáng lướt qua, chớp khi đỡ đòn.
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;
uniform vec2 luoi = vec2(5.0, 1.0);
uniform float khung = 0.0;
uniform float hien = 1.0;      // đã mọc cao tới đâu (0..1)
uniform float mo = 1.0;
uniform float chop = 0.0;
uniform float lung = 0.0;     // 1 = lớp sau lưng
uniform float quet = -1.0;     // vệt sáng đang ở đâu

void fragment() {
	vec2 co = vec2(textureSize(anh, 0)) / luoi;
	vec2 p = (floor(UV * co) + 0.5) / co;
	vec4 c = texture(anh, (vec2(khung, 0.0) + p) / luoi);
	float cao = 1.0 - p.y + 0.03 * sin(p.x * 40.0);
	if (cao > hien) {
		discard;
	}
	float mep = hien < 1.0 ? smoothstep(0.07, 0.0, hien - cao) : 0.0;
	float v = smoothstep(0.07, 0.0, abs(p.x + p.y * 0.5 - quet)) * 0.45;
	vec2 giua = (p - 0.5) * vec2(2.15, 2.12);
	float s = smoothstep(0.6, 0.95, length(giua)) * step(length(giua), 1.0);      // chỉ sáng ở viền: giữa kén luôn trong, thấy rõ mặt và đàn
	ALBEDO = mix(pow(c.rgb, vec3(1.15)) * 0.86, vec3(1.0, 0.9, 0.62), clamp(max(mep, chop * mix(0.7, 0.35, lung)), 0.0, 1.0));
	ALPHA = clamp(c.a + s * (v * 0.5 + mep * 0.5 + chop * 0.45), 0.0, 1.0) * mo;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
