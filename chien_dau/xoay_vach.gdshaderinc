#include "res://chien_dau/san.gdshaderinc"

uniform float r_duoi = 2.6;
uniform float r_tren = 3.0;
uniform float cao = 1.0;
uniform float pha = 0.0;
uniform float hien = 1.0;
uniform float day_ruot = 0.10;      // ruột nước đặc bao nhiêu (lốc lớn thì đặc hơn)
uniform float thua = 0.5;           // càng lớn dải nước càng thưa
uniform float dai_soi = 4.0;        // mấy sợi quấn chéo quanh vách
instance uniform float dat = 0.0;

const float HANG = 0.0436;          // một điểm ảnh theo chiều đứng
varying vec3 cho;                   // x, z: hướng; y: độ cao (m)

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	float h = clamp(VERTEX.y + 0.5, 0.0, 1.0);
	vec2 huong = normalize(VERTEX.xz);
	float r = mix(r_duoi, r_tren, pow(h, 1.5));
	r *= 1.0 + 0.05 * h * sin(h * 7.0 - TIME * 5.0);
	cho = vec3(huong.x, h * cao, huong.y);
	VERTEX = vec3(huong.x * r, h * cao, huong.y * r);
	VERTEX.y += theo_doc((MODEL_MATRIX * vec4(VERTEX, 1.0)).xz, MODEL_MATRIX[3].y) * (1.0 - 0.6 * h);
	VERTEX.x += 0.10 * cao * h * h * sin(TIME * 2.3) * step(2.0, cao);      // lốc cao thì ngả nghiêng
}

void fragment() {
	float quay = floor(pha * 10.0) / 10.0;
	float y = (floor(cho.y / HANG) + 0.5) * HANG;
	float h = y / cao;
	float r = mix(r_duoi, r_tren, pow(h, 1.5));
	float goc = atan(cho.z, cho.x);
	goc = (floor(goc * r / 0.0367) + 0.5) * 0.0367 / r;
	float vong = goc / 6.2831853;
	// mỗi sợi nước quấn chéo lên, dày mỏng khác nhau
	float bac = 0.24;
	float y2 = y / bac - vong * dai_soi;
	float hang = floor(y2);
	float trong_ = fract(y2);
	float ma = mod(hang, dai_soi);
	float nhanh = 1.0 + 0.0 * ma;
	float chay = fract(vong * 2.0 - quay * nhanh / 3.14159265 + so(vec2(ma, 7.0)) + floor(hang / dai_soi) * 0.37);
	float dai = (0.62 - 0.30 * h) * (1.0 - thua * so(vec2(ma, floor(hang / dai_soi))));
	float x = chay / max(dai, 0.01);      // 0 = đuôi, 1 = đầu sợi
	vec3 mau = mix(vec3(0.05, 0.30, 0.62), vec3(0.16, 0.56, 0.86), h);
	float a = day_ruot * (1.0 - 0.4 * h);
	if (x < 1.0) {
		float day_ = 0.40 * smoothstep(0.0, 0.7, x) * (1.0 - smoothstep(0.93, 1.0, x));
		float xa = abs(trong_ - 0.5);
		if (xa < day_ * 0.45) {
			mau = vec3(0.90, 1.0, 1.0);
			a = 0.92;
		} else if (xa < day_) {
			mau = vec3(0.34, 0.78, 1.0);
			a = 0.78;
		} else if (xa < day_ + 0.10 && x > 0.2) {
			mau = vec3(0.05, 0.28, 0.62);
			a = max(a, 0.55);
		}
	}
	if (y < 0.10 && so(floor(vec2((goc - quay) * r * 4.0, 2.0))) > 0.35) {      // bọt sát đất
		mau = vec3(0.86, 0.99, 1.0);
		a = 0.85;
	}
	a *= 1.0 - smoothstep(0.86, 1.0, h) * step(0.5, 1.0 - so(vec2(floor(goc * r * 6.0), 5.0)));
	ALBEDO = pow(mau, vec3(1.7));
	ALPHA = clamp(a * hien, 0.0, 1.0);
	vec3 v3 = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
