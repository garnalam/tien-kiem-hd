shader_type spatial;
// Dải gió kéo sau mũi tên (chien_dau/dai_gio.gd): lõi trắng thuôn dần về đuôi, hai sợi gió xanh ngọc xoắn quanh; chia ô như điểm ảnh cho hợp hình pixel.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform vec3 mau : source_color = vec3(0.45, 0.95, 0.6);
uniform vec3 loi : source_color = vec3(0.93, 1.0, 0.95);
uniform float dai = 3.0;         // dài bao nhiêu mét (để ô điểm ảnh không méo)
uniform float rong = 0.6;
uniform float phai = 0.0;        // 1 = tan hết
instance uniform float dat = 0.0;

void fragment() {
	vec2 o = vec2(max(dai, 0.1), rong) / 0.05;
	vec2 uv = (floor(UV * o) + 0.5) / o;
	float u = uv.x;                      // 0 = đuôi, 1 = sát mũi tên
	float v = abs(uv.y - 0.5) * 2.0;
	float xa = u * dai;
	float loi_day = 0.26 * u * u;
	float soi = 0.62 * smoothstep(1.0, 0.55, u) * smoothstep(0.0, 0.35, u) + 0.1;
	float s1 = abs((uv.y - 0.5) * 2.0 - soi * sin(xa * 3.6 - TIME * 16.0));
	float s2 = abs((uv.y - 0.5) * 2.0 + soi * sin(xa * 3.6 - TIME * 16.0));
	float day = 0.11 * u + 0.03;
	float la_loi = step(v, loi_day);
	float la_soi = max(step(s1, day), step(s2, day));
	ALBEDO = mix(mau, loi, max(la_loi, la_soi * step(0.72, u)));
	float a = max(la_loi * (0.25 + 0.7 * u), la_soi * smoothstep(0.0, 0.5, u) * 0.9);
	ALPHA = a * (1.0 - phai);
	vec3 p3 = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(p3, 1.0);
	DEPTH = p.z / p.w;
}
