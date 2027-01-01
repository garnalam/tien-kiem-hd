shader_type spatial;
// Bong bóng nước lớn (chien_dau/bong_nuoc.gd): trong suốt, vành sáng, ánh nước lượn bên trong, méo nhẹ như bong bóng thật. Đo bằng mét, gốc ở tâm.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float r = 1.4;
uniform float hien = 1.0;
uniform float dac = 0.16;        // ruột đậm bao nhiêu
uniform float gan = 0.9;         // kéo về phía máy quay bao nhiêu mét
instance uniform float dat = 0.0;

const float PX = 0.0366667;
varying vec2 cho;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void vertex() {
	cho = VERTEX.xy;
}

void fragment() {
	float g = floor(TIME * 12.0) / 12.0;
	vec2 p = (floor(cho / PX) + 0.5) * PX;
	float goc = atan(p.y, p.x);
	float r2 = r * (1.0 + 0.030 * sin(goc * 2.0 + g * 4.0) + 0.014 * sin(goc * 5.0 - g * 5.0));
	float d = length(p) / r2;
	if (d > 1.0) {
		discard;
	}
	vec2 u = p / r2;
	vec3 mau = mix(vec3(0.30, 0.72, 0.98), vec3(0.06, 0.32, 0.66), clamp(0.5 - u.y * 0.7, 0.0, 1.0));
	float a = dac + 0.34 * smoothstep(0.55, 1.0, d);
	// dải nước lượn vòng trong bong bóng
	float dai = sin(u.y * 9.0 + sin(u.x * 3.0 + g * 2.2) * 1.4 - g * 2.5);
	if (dai > 0.90 && d > 0.35) {
		mau = vec3(0.55, 0.9, 1.0);
		a += 0.28 * d;
	}
	if (d > 1.0 - 0.075 / r) {      // vành
		mau = u.x * -0.5 + u.y > -0.1 ? vec3(0.90, 1.0, 1.0) : vec3(0.36, 0.76, 1.0);
		a = 0.95;
	} else if (d > 1.0 - 0.16 / r) {
		mau = vec3(0.24, 0.62, 0.92);
		a = 0.55;
	}
	// ánh sáng cong ở góc trên trái, đốm nhỏ góc dưới phải
	float dv = abs(length(u) - 0.76);
	if (dv < 0.045 && goc > 1.75 && goc < 2.75) {
		mau = vec3(1.0);
		a = 0.95;
	}
	if (length(u - vec2(0.52, -0.50)) < 0.07) {
		mau = vec3(0.9, 1.0, 1.0);
		a = 0.8;
	}
	// bọt li ti nổi lên
	vec2 o = vec2(floor(p.x / 0.36), floor((p.y - g * 1.3) / 0.5));
	vec2 b = fract(vec2(p.x / 0.36, (p.y - g * 1.3) / 0.5)) * vec2(0.36, 0.5) - vec2(0.1 + 0.16 * so(o + 3.0), 0.25);
	float db = length(b);
	if (so(o) > 0.7 && db < 0.07 && db > 0.03 && d < 0.88) {
		mau = vec3(0.86, 0.98, 1.0);
		a = 0.85;
	}
	ALBEDO = pow(mau, vec3(1.7));
	ALPHA = clamp(a * hien, 0.0, 1.0);
	vec3 v3 = VERTEX * (1.0 - gan / max(length(VERTEX), 2.0));
	v3 = noi_len_san(v3, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
