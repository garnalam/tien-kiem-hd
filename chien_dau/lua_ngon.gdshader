shader_type spatial;
// Ngọn lửa pixel cháy trên đất (chien_dau/bien_lua.gd, MultiMesh). Tấm 1,2 x 1,5 m, gốc ở chân.
// INSTANCE_CUSTOM: x cỡ ngọn lửa (0 = tắt, 1 = thường, quá 1 = đang bùng), y số riêng của đốm, z mức bùng sáng.
render_mode unshaded, cull_disabled;

#include "res://chien_dau/san.gdshaderinc"

const float PX = 0.0366667;
const float PY = 0.04375;
const float DEN = 0.20;      // cứ chừng này phần thì một ngọn lửa đen viền cam
varying vec2 cho;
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

// Một lưỡi lửa: 0 ở mép, 1 ở lõi.
float luoi(vec2 p, float lech, float cao_, float rong, float g, float s) {
	float u = p.y / cao_;
	if (u > 1.0) {
		return -1.0;
	}
	float x = p.x - lech - (0.16 * sin(g * 6.0 + s * 9.0 + u * 4.0) + 0.10 * (van(vec2(p.y * 5.0 - g * 5.0, s * 31.0)) - 0.5)) * u;
	float w = rong * pow(1.0 - u, 0.75) * (0.55 + 0.75 * van(vec2(p.y * 4.5 - g * 4.5, s * 17.0 + lech * 5.0))) * (0.75 + 0.5 * min(u * 4.0, 0.5));
	return 1.0 - abs(x) / max(w, 0.001);
}

void vertex() {
	cho = VERTEX.xy;
	rieng = INSTANCE_CUSTOM.xyz;
	if (fract(rieng.y * 57.31) < DEN && rieng.x > 0.05) {      // ngọn đen cao hơn, đứng trước các ngọn cam
		rieng.x = min(rieng.x * 1.3 + 0.12, 1.35);
		VERTEX.z += 0.30;
	}
	mat = MODEL_MATRIX[3].y;
}

void fragment() {
	if (rieng.x < 0.05) {
		discard;
	}
	float s = rieng.y;
	float g = floor(TIME * 12.0 + s * 12.0) / 12.0;
	vec2 p = (floor(cho / vec2(PX, PY)) + 0.5) * vec2(PX, PY);
	float c = rieng.x;
	p.x /= mix(1.0, c, 0.6);
	float thap = 0.78 + 0.22 * sin(g * 5.0 + s * 20.0);
	float i = luoi(p, 0.0, 0.86 * c * thap, 0.24, g, s);
	i = max(i, luoi(p, -0.26, 0.52 * c * (1.6 - thap), 0.15, g, s + 0.37));
	i = max(i, luoi(p, 0.25, 0.60 * c * (1.55 - thap), 0.16, g, s + 0.71));
	if (i <= 0.0) {
		// tàn lửa bay lên
		float k = floor(s * 7.0);
		float len = fract(g * 0.7 + s);
		vec2 tan = vec2((fract(s * 13.0) - 0.5) * 0.7 + 0.1 * sin(len * 9.0 + k), 0.45 * c + len * 0.8);
		if (abs(p.x - tan.x) > PX * 0.6 || abs(p.y - tan.y) > PY * 0.6 || c < 0.6) {
			discard;
		}
		i = 0.5;
	}
	i *= 1.0 - 0.45 * p.y / (0.9 * c);
	i += rieng.z * 0.10;
	vec3 mau = vec3(0.26, 0.03, 0.03);
	if (i > 0.80) {
		mau = vec3(1.0, 0.90, 0.52);
	} else if (i > 0.54) {
		mau = vec3(1.0, 0.62, 0.13);
	} else if (i > 0.30) {
		mau = vec3(1.0, 0.36, 0.05);
	} else if (i > 0.14) {
		mau = vec3(0.84, 0.15, 0.04);
	}
	if (fract(s * 57.31) < DEN) {
		mau = i > 0.70 ? vec3(0.24, 0.07, 0.06) : i > 0.17 ? vec3(0.10, 0.035, 0.045) : vec3(1.0, 0.45, 0.09);
	}
	ALBEDO = pow(mau, vec3(2.0)) * 1.2;
	vec3 v3 = noi_len_san(VERTEX, mat, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
