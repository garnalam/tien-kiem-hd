shader_type spatial;
// Mặt đất cháy sém dưới các ngọn lửa (chien_dau/bien_lua.gd, MultiMesh): than đen, khe nứt đỏ rực. Vân tính theo chỗ trên bản đồ nên các tấm cạnh nhau liền một mảng.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

const vec2 PX = vec2(0.0366667, 0.0672);
varying vec3 the_gioi;
varying vec2 rieng_uv;
varying flat vec3 rieng;
varying flat float mat;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

float van(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(so(i), so(i + vec2(1.0, 0.0)), f.x), mix(so(i + vec2(0.0, 1.0)), so(i + vec2(1.0, 1.0)), f.x), f.y);
}

void vertex() {
	mat = MODEL_MATRIX[3].y;
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, mat);
	the_gioi = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	rieng_uv = UV * 2.0 - 1.0;
	rieng = INSTANCE_CUSTOM.xyz;
}

void fragment() {
	vec2 p = (floor(the_gioi.xz / PX) + 0.5) * PX;
	float d = length(rieng_uv) + 0.30 * (van(p * 3.0) - 0.5);
	float m = smoothstep(0.05, 0.6, rieng.x);
	if (d > 0.85 * m) {
		discard;
	}
	float g = floor(TIME * 8.0) / 8.0;
	float nut = abs(van(p * 2.6) - 0.5) + 0.35 * abs(van(p * 6.0 + 9.0) - 0.5);
	float ruc = 0.5 + 0.5 * van(p * 1.3 + vec2(g * 0.7, -g * 0.5));
	vec3 mau = vec3(0.10, 0.035, 0.03);
	float a = 0.42;
	if (nut < 0.045 + 0.05 * ruc) {
		mau = vec3(1.0, 0.72, 0.22);
		a = 0.85;
	} else if (nut < 0.12 + 0.07 * ruc) {
		mau = vec3(0.95, 0.30, 0.05);
		a = 0.72;
	}
	if (d > 0.68 * m) {
		mau = mix(mau, vec3(0.85, 0.24, 0.05), 0.55);
		a *= 0.55;
	}
	ALBEDO = pow(mau, vec3(1.9)) * (1.1 + rieng.z);
	ALPHA = a;
	vec3 v3 = noi_len_san(VERTEX, mat, 0.03, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
