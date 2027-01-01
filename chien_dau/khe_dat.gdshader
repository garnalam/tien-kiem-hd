shader_type spatial;
// Đường xẻ toác trên mặt đất (phái Rìu, chiêu 4, chieu_moi_riu.gd): lòng khe đen, đáy khe ánh vàng, hai mép đá vỡ dựng lên. Chạy dài dần theo `dai`, toác rộng theo `mo`, khép lại theo `tan`.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform vec2 goc_xz = vec2(0.0);    // đầu đường xẻ
uniform vec2 huong_xz = vec2(1.0, 0.0);
uniform float het = 12.0;           // dài nhất (m)
uniform float dai = 0.0;            // đã xẻ tới đâu (m)
uniform float mo = 0.0;             // 0 khe hẹp, 1 toác rộng
uniform float tan = 0.0;            // 0 còn, 1 khép hẳn
uniform float goc_y = 0.0;
const vec2 PX = vec2(0.0366667, 0.0672);
varying vec3 the_gioi;

float so(float x) {
	return fract(sin(x * 127.1 + 3.7) * 43758.5453);
}

// Đường gấp khúc: mỗi nấc một góc nhọn.
float gap(float x, float mam) {
	float i = floor(x);
	return mix(so(i + mam), so(i + 1.0 + mam), fract(x)) - 0.5;
}

void vertex() {
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, goc_y);
	the_gioi = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 p = (floor(the_gioi.xz / PX) + 0.5) * PX - goc_xz;
	float x = dot(p, huong_xz);
	float y = dot(p, vec2(-huong_xz.y, huong_xz.x)) + gap(x * 1.6, 5.0) * 0.55 * smoothstep(0.0, 1.0, x);
	if (x < 0.0 || x > dai) {
		discard;
	}
	float thon = smoothstep(0.0, 0.5, x) * smoothstep(0.0, 1.6, dai - x + 0.25) * (1.0 - 0.25 * x / het);      // nhọn hai đầu
	float r = (mix(0.15, 0.50, mo) + 0.16 * gap(x * 3.3, 40.0 + sign(y) * 9.0)) * thon * (1.0 - tan);
	float d = abs(y);
	float mep = r + mix(0.12, 0.34, mo) * (0.6 + 0.9 * so(floor(x * 3.6) + sign(y) * 17.0)) * (1.0 - tan);
	vec3 mau;
	float a = 1.0;
	if (d < r * 0.13) {
		mau = vec3(1.0, 0.90, 0.55);
	} else if (d < r * 0.32) {
		mau = vec3(0.86, 0.42, 0.10);
	} else if (d < r) {
		mau = vec3(0.10, 0.05, 0.035);
	} else if (d < mep) {
		// mép đá vỡ từng miếng: miếng sáng miếng tối, sát khe có gờ sáng
		float m = so(floor(x * 3.6) + sign(y) * 17.0 + 60.0);
		mau = mix(vec3(0.38, 0.24, 0.13), vec3(0.70, 0.50, 0.27), floor(m * 3.0) / 2.0);
		if (d < r + 0.05) {
			mau = vec3(0.88, 0.70, 0.42);
		} else if (fract(x * 3.6) < 0.12 || d > mep - 0.05) {
			mau = vec3(0.17, 0.10, 0.06);
		}
	} else {
		// vết nứt nhỏ toé ngang ra hai bên
		float o = x * 1.35 + sign(y) * 0.37;
		float k = floor(o);
		float n = abs(fract(o) - 0.5 + 0.3 * gap(d * 4.0, k * 7.0));
		if (n > 0.045 || d > mep + 0.75 * so(k + 3.0) * (0.35 + 0.65 * mo) * (1.0 - tan)) {
			discard;
		}
		mau = vec3(0.20, 0.11, 0.07);
		a = 0.8;
	}
	ALBEDO = pow(mau, vec3(1.9)) * 1.2;
	ALPHA = a;
	vec3 v3 = noi_len_san(VERTEX, goc_y, 0.045, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
