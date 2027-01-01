shader_type spatial;
// Mặt xoáy nước nằm trên đất (chien_dau/xoay_nuoc.gd): các dải nước cuốn vào tâm, chừa con mắt ở giữa. Đo bằng mét, gốc ở tâm.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float r = 2.8;
uniform float mat_r = 0.7;       // con mắt ở giữa, nước không phủ
uniform float pha = 0.0;         // đã quay bao nhiêu (radian)
uniform float hien = 1.0;
instance uniform float dat = 0.0;

const float PX = 0.0366667;
const float PZ = 0.0672;
varying vec2 cho;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	cho = VERTEX.xz;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, MODEL_MATRIX[3].y - 0.05);
}

void fragment() {
	vec2 p = (floor(cho / vec2(PX, PZ)) + 0.5) * vec2(PX, PZ);
	float g = floor(TIME * 12.0) / 12.0;
	float quay = floor(pha * 8.0) / 8.0;
	float d = length(p);
	float goc = atan(p.y, p.x);
	float r2 = r * (1.0 + 0.030 * sin(goc * 5.0 - quay * 5.0) + 0.018 * sin(goc * 9.0 - quay * 9.0 + g));
	if (d > r2 || d < mat_r * 0.72) {
		discard;
	}
	float u = d / r2;
	float cuon = goc - quay + 2.6 * log(max(u, 0.05));      // toạ độ đi theo dải nước
	vec3 mau = mix(vec3(0.0, 0.29, 0.47), vec3(0.0, 0.47, 0.72), u);
	float a = 0.82 * smoothstep(mat_r * 0.72, mat_r * 1.35, d);
	// ba dải lớn sáng tối xen nhau
	float dai = fract(cuon * 3.0 / 6.2831853);
	if (dai < 0.34) {
		mau = vec3(0.06, 0.60, 0.84);
		a += 0.10;
	}
	if (dai < 0.05 + 0.05 * u || (dai > 0.31 && dai < 0.34)) {
		mau = dai < 0.2 ? vec3(0.80, 0.98, 1.0) : vec3(0.42, 0.82, 1.0);
		a = 0.86 * smoothstep(mat_r * 0.7, mat_r * 1.2, d);
	}
	// sợi nước mảnh
	float soi = fract(cuon * 11.0 / 6.2831853);
	float o = floor(cuon * 11.0 / 6.2831853);
	float doan = fract(u * 2.6 + so(vec2(mod(o, 11.0), 3.0)) + quay * 0.16);
	if (soi < 0.16 && doan < 0.55) {
		mau = vec3(0.50, 0.88, 1.0);
		a = max(a, 0.66);
	}
	// bọt trắng ở mép ngoài
	float mep = r2 - d;
	if (mep < 0.12) {
		mau = so(floor(vec2((goc - quay) * r * 5.0, 1.0))) > 0.3 ? vec3(0.92, 1.0, 1.0) : vec3(0.45, 0.84, 1.0);
		a = 0.92;
	}
	ALBEDO = pow(mau, vec3(1.7));
	ALPHA = clamp(a * hien, 0.0, 1.0);
	vec3 v3 = noi_len_san(VERTEX, dat, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
