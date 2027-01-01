shader_type spatial;
// Vòng tiếng đàn lan trên đất (phái Đàn, chieu_moi_dan.gd): mấy vòng dây rung sát nhau, vòng ngoài sáng nhất. Vẽ đúng cỡ điểm ảnh, nằm theo mặt đất.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float lan = 0.0;       // vòng ngoài đang ở đâu (m)
uniform float rung = 0.10;     // dây rung mạnh yếu (m)
uniform float so_vong = 3.0;
uniform float cach = 0.42;     // các vòng cách nhau (m)
uniform float tan = 0.0;
uniform float goc_y = 0.0;
const vec2 PX = vec2(0.0366667, 0.0672);
varying vec3 the_gioi;
varying flat vec2 tam;

void vertex() {
	tam = MODEL_MATRIX[3].xz;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, goc_y);
	the_gioi = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 p = (floor(the_gioi.xz / PX) + 0.5) * PX - tam;
	float g = atan(p.y, p.x);
	float r = length(p);
	float a = 0.0;
	vec3 mau = vec3(0.0);
	for (float i = 0.0; i < so_vong; i += 1.0) {
		float v = lan - i * cach;
		if (v < 0.12) {
			break;
		}
		float n = floor(6.0 + v * 4.0);                 // số bụng sóng chia chẵn một vòng
		float lech = rung * (1.0 - i / so_vong) * sin(g * n) * sin(TIME * 55.0 + i * 2.0);
		float d = abs(r - v - lech) / (1.0 + 0.7 * abs(sin(g)));      // dây nhìn chéo vẫn dày đều
		if (d < 0.036) {
			mau = i < 0.5 ? vec3(1.0, 0.97, 0.80) : vec3(1.0, 0.80, 0.34);
			a = 1.0;
			break;
		} else if (d < 0.082) {
			mau = i < 0.5 ? vec3(1.0, 0.72, 0.22) : vec3(0.74, 0.42, 0.12);
			a = 1.0;
			break;
		} else if (d < 0.12) {
			mau = vec3(0.30, 0.15, 0.07);
			a = 0.75;
		}
	}
	vec2 o = floor(p / 0.16);
	if (a <= 0.0 || fract(sin(dot(o, vec2(127.1, 311.7))) * 43758.5453) < tan) {
		discard;
	}
	ALBEDO = pow(mau, vec3(1.9)) * 1.2;
	ALPHA = a;
	vec3 v3 = noi_len_san(VERTEX, goc_y, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
