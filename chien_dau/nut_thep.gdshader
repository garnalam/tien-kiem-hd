shader_type spatial;
// Vết nứt thép phủ đúng theo hình con quái (next_pass của hinh.gdshader): tia nứt toả từ chỗ trúng, trắng rực rồi nguội dần về xanh thép.
render_mode unshaded, cull_disabled, shadows_disabled;
#include "res://chien_dau/san.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 mau_rieng[16];
instance uniform float dat = 0.0;
uniform float chan = 0.0;
uniform float cao = 2.0;
uniform float tam = 0.45;     // nứt từ độ cao này (phần chiều cao)
uniform float mo = 0.0;       // lan tới đâu, 1 = khắp người
uniform float nguoi = 0.0;    // 0 trắng rực, 1 nguội hẳn
uniform float gieo = 0.0;
uniform float o_m = 0.0366667;   // một điểm ảnh bằng mấy mét
vec2 h2(vec2 p) { return fract(sin(vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)))) * 43758.5453); }
void fragment() {
	vec2 o = floor(UV * vec2(textureSize(anh, 0)));
	if (texelFetch(anh, ivec2(o), 0).a < 0.5) { discard; }
	vec3 cho = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vec3 goc = NODE_POSITION_WORLD;
	// toạ độ điểm ảnh quanh chỗ trúng; mỗi tia nứt là đường gãy khúc, càng xa càng mảnh, có nhánh con
	vec2 p0 = vec2((cho.x - goc.x) / o_m, ((cho.y - chan) - cao * tam) / o_m);
	float R = length(p0);
	float het = 0.62 * cao / o_m * mo;
	float g0 = atan(p0.y, p0.x);
	float khuc = floor(R / 9.0); float fk = fract(R / 9.0);
	float e = 99.0; float rong = 0.0;
	float so = cao > 2.4 ? 9.0 : 6.0;      // quái nhỏ ít tia thôi kẻo rối
	for (int k = 0; k < 9; k++) {
		float s = float(k);
		if (s >= so) { break; }
		float dai = het * (0.55 + 0.6 * h2(vec2(s, gieo)).x);
		if (R > dai) { continue; }
		float gk = 6.2832 * (s + 0.7 * h2(vec2(s + 3.0, gieo)).y) / so;
		float l0 = (h2(vec2(s, khuc + gieo)).x - 0.5) * 9.0; float l1 = (h2(vec2(s, khuc + 1.0 + gieo)).x - 0.5) * 9.0;
		float d = mod(g0 - gk + 3.14159, 6.2832) - 3.14159;
		if (abs(d) > 1.2) { continue; }
		float ngang = d * R + mix(l0, l1, fk) * min(R / 9.0, 1.0);
		float w = 2.1 * (1.0 - R / dai) + 0.5;
		if (abs(ngang) - w < e - rong) { e = abs(ngang); rong = w; }
		float re = dai * (0.3 + 0.3 * h2(vec2(s, gieo + 5.0)).y);          // nhánh con tách ra ở giữa tia
		float r2 = R - re;
		if (r2 > 0.0 && r2 < dai * 0.32) {
			float n2 = abs(ngang - r2 * (h2(vec2(s, gieo + 8.0)).x > 0.5 ? 0.8 : -0.8));
			if (n2 - 0.7 < e - rong) { e = n2; rong = 0.7; }
		}
	}
	float day = rong * (1.0 - 0.75 * smoothstep(0.35, 1.0, nguoi));
	int m;
	if (e < day) { m = nguoi < 0.3 ? 0 : nguoi < 0.5 ? 1 : nguoi < 0.75 ? 2 : 3; }
	else if (e < day + 1.0 && nguoi < 0.8) { m = 6; }
	else { discard; }
	if (nguoi > 0.7 && h2(o).x < (nguoi - 0.7) / 0.3) { discard; }
	ALBEDO = mau_rieng[m];
	vec3 v = noi_len_san(VERTEX * 0.9985, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
