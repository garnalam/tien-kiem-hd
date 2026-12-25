shader_type spatial;
// Màn thác: nước xanh trong uốn qua mép rồi vỡ thành từng tia trắng rơi nhanh dần; tia dày tia mỏng cố định theo chỗ đá, trên đó có từng đợt
// nước sáng chạy xuống. Càng xuống càng trắng, mép xơ, đoạn cuối tách thành tia rời rồi tan vào sương hẻm (cùng màu sương với vach_hem).
// UV = (lệch tim, mét đã rơi); COLOR.r = |lệch| / nửa rộng.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform vec3 nuoc : source_color = vec3(0.40, 0.64, 0.68);
uniform vec3 mau_suong : source_color = vec3(0.78, 0.79, 0.78);
uniform float y_tren = -4.0;
uniform float y_duoi = -14.0;
uniform float day = 0.80;
varying vec3 w;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float x = floor(UV.x * 20.0) / 20.0;
	float roi = floor(UV.y * 20.0) / 20.0;
	float u = sqrt(roi + 0.30) * 2.6 - TIME * 2.9;            // rơi nhanh dần: vệt càng xuống càng dài
	float tia = _nhieu(vec2(x * 5.5 + 3.0, 1.5)) * 0.6 + _nhieu(vec2(x * 13.0, 7.5)) * 0.4;      // tia dày, tia mỏng: đứng yên theo bề ngang
	float a = _nhieu(vec2(x * 7.0, u * 0.42));               // vệt dài chạy xuống
	float b = _nhieu(vec2(x * 16.0 + 5.0, u * 0.95));        // vệt mảnh
	float dot_ = _nhieu(vec2(x * 1.7 + 20.0, u * 0.9));      // từng đợt nước
	float v = tia * 0.34 + a * 0.30 + b * 0.18 + dot_ * 0.18;
	float vo = smoothstep(0.15, 1.5, roi);                    // 0 = nước còn liền ở mép, 1 = đã vỡ trắng
	float mep = COLOR.r + (b - 0.5) * 0.26 * vo + (a - 0.5) * 0.20 * vo;
	float ho = smoothstep(3.0, 9.0, roi) * 0.34;              // xuống thấp tia tách rời nhau
	if (mep > 0.95 || tia * 0.6 + a * 0.4 < ho) discard;
	float bac = floor(clamp((v - 0.30) * 2.4, 0.0, 1.0) * 4.0 + 0.5) / 4.0;
	vec3 lien = nuoc * (0.86 + 0.30 * bac) + vec3(0.30, 0.28, 0.24) * step(0.75, bac) * step(0.6, a);    // mép thác: nước xanh, có vệt sáng
	vec3 trang = mix(vec3(0.62, 0.80, 0.84), vec3(0.96, 0.98, 0.98), bac);
	vec3 m = mix(lien, trang, clamp(vo * (0.55 + 0.75 * bac), 0.0, 1.0));
	m *= mix(0.84, 1.0, smoothstep(0.95, 0.55, COLOR.r));     // hai mép màn nước hơi tối: màn nước có bề dày
	float s = clamp((y_tren - w.y) / (y_tren - y_duoi), 0.0, 1.0) * day;
	s = floor(s * 16.0 + 0.5) / 16.0;
	ALBEDO = m * may(w.xz, TIME) * (1.0 - s);
	EMISSION = mau_suong * s * 0.72 + m * 0.10 * (1.0 - s);
	ROUGHNESS = 1.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 0.75, 0.66, 0.0)).xyz);
}
