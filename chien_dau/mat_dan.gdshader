shader_type spatial;
// Mặt đất hoá thành cây đàn tranh khổng lồ (phái Đàn, chiêu 5, chieu_moi_dan.gd): thân gỗ nẹp vàng, bảy dây có ngựa đàn, gảy dây nào dây ấy rung. Vẽ đúng cỡ điểm ảnh, nằm theo mặt đất.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform vec2 goc_xz = vec2(0.0);       // đầu đàn, sát chỗ người đứng
uniform vec2 huong_xz = vec2(1.0, 0.0);
uniform float dai = 11.0;
uniform float rong = 2.5;              // nửa bề ngang (m)
uniform float hien = 0.0;              // 0..1: đàn hiện dần từ người ra xa
uniform float tan = 0.0;
uniform float sang = 0.0;              // tiếng cuối: cả đàn loé lên
uniform float goc_y = 0.0;
uniform float gay[7];                  // mỗi dây đang rung mạnh bao nhiêu, 0..1
const vec2 PX = vec2(0.0366667, 0.0672);
varying vec3 the_gioi;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, goc_y);
	the_gioi = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 p = (floor(the_gioi.xz / PX) + 0.5) * PX - goc_xz;
	float x = dot(p, huong_xz);
	float y = dot(p, vec2(-huong_xz.y, huong_xz.x));
	float nua = rong * mix(1.0, 0.8, x / dai);          // đàn tranh thon về cuối
	float cong = 1.25 * pow(abs(y) / rong, 2.4);         // hai đầu cong
	float dx = min(x - 0.1 - cong * 0.8, dai - cong - x);
	float mep = min(nua - abs(y), dx);
	if (mep < 0.0 || x > hien * dai || so(floor(p / 0.2)) < tan) {
		discard;
	}
	vec3 mau;
	float a = 0.93;
	if (mep < 0.09) {
		mau = vec3(0.13, 0.06, 0.04);
	} else if (mep < 0.27) {
		mau = mep < 0.18 ? vec3(1.0, 0.80, 0.36) : vec3(0.78, 0.47, 0.15);
	} else if (mep < 0.34) {
		mau = vec3(0.13, 0.06, 0.04);
	} else {
		// ván gỗ: thớ chạy dọc thân đàn
		float van = floor((y + 9.0) / 0.52);
		float tho = so(vec2(floor(x / 0.55 + so(vec2(van, 3.0)) * 5.0), floor(y / 0.0672)));
		mau = mix(vec3(0.27, 0.13, 0.08), vec3(0.37, 0.19, 0.11), so(vec2(van, 1.0)));
		mau *= tho < 0.22 ? 0.78 : tho > 0.86 ? 1.18 : 1.0;
		if (fract((y + 9.0) / 0.52) < 0.12) {
			mau = vec3(0.17, 0.08, 0.05);
		}
	}
	mau = mix(mau, vec3(1.0, 0.78, 0.36), 0.45 * sang);
	for (int j = 0; j < 7; j++) {
		float yj = nua * 0.76 * (float(j) - 3.0) / 3.0;
		float xj = dai * (0.30 + 0.065 * float(j));      // ngựa đàn xếp chéo
		float r = max(gay[j], sang * 0.8);
		float lech = 0.17 * r * sin(3.14159 * clamp(x / dai, 0.0, 1.0)) * sin(TIME * 66.0 + float(j) * 2.0) + 0.06 * r * sin(x * 2.6) * sin(TIME * 90.0);
		float d = abs(y - yj - lech);
		float nx = abs(x - xj);
		float ny = abs(y - yj);
		if (nx < 0.24 && ny < 0.30 && nx + ny * 0.55 < 0.27) {      // ngựa đàn ngà, viền tối
			mau = nx + ny * 0.55 > 0.21 ? vec3(0.13, 0.06, 0.04) : nx < 0.06 ? vec3(1.0, 0.96, 0.84) : vec3(0.80, 0.64, 0.44);
			a = 1.0;
		}
		if (mep > 0.12) {
			if (d < 0.036 + 0.02 * r) {
				mau = mix(vec3(0.93, 0.74, 0.42), vec3(1.0, 0.98, 0.85), clamp(r * 2.0, 0.0, 1.0));
				a = 1.0;
			} else if (d < 0.036 + 0.12 * r) {
				mau = vec3(1.0, 0.66, 0.18);
				a = 1.0;
			} else if (r < 0.05 && y - yj > 0.0 && d < 0.10) {
				mau *= 0.62;                                  // bóng dây trên mặt gỗ
			}
		}
	}
	if (x > hien * dai - 0.16 && hien < 1.0) {
		mau = vec3(1.0, 0.95, 0.72);
	}
	ALBEDO = pow(mau, vec3(1.9)) * 1.2;
	ALPHA = a;
	vec3 v3 = noi_len_san(VERTEX, goc_y, 0.045, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
