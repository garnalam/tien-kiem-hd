shader_type spatial;
// Thân lốc cát: mấy lớp ống lồng nhau, vệt cát xoắn quanh thân, viền mỏng tan, một bên nắng một bên khuất. Lưới do canh/loc_cat.gd dựng:
// UV = (vòng quanh, độ cao 0..1), UV2 = (cỡ lớp, 0 thân | 1 váy bụi sát đất).
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
#include "res://canh/khong_khi/loc_cat.gdshaderinc"
uniform vec3 sang : source_color = vec3(1.0, 0.84, 0.58);
uniform vec3 toi : source_color = vec3(0.46, 0.25, 0.13);
varying vec3 ngoai;
varying vec3 cho;

float _bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
// nhiễu khép kín theo vòng quanh (n ô một vòng) nên không lộ đường nối
float _vong(vec2 p, float n) {
	vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
	float x0 = mod(i.x, n), x1 = mod(i.x + 1.0, n);
	return mix(mix(_bam(vec2(x0, i.y)), _bam(vec2(x1, i.y)), f.x), mix(_bam(vec2(x0, i.y + 1.0)), _bam(vec2(x1, i.y + 1.0)), f.x), f.y);
}

void vertex() {
	float a = UV.x * TAU, h = UV.y;
	vec3 r = vec3(cos(a), 0.0, sin(a));
	if (UV2.y > 0.5) {
		float ph = 1.0 + 0.16 * sin(a * 3.0 - gio_loc * 5.0);
		VERTEX = r * (0.35 + 2.0 * h) * ph * UV2.x * mix(0.4, 1.0, lon) + vec3(0.0, 0.10 + 1.05 * sin(h * 2.3) * UV2.x * lon, 0.0);
	} else {
		VERTEX = truc(h) + r * rong(h) * UV2.x;
	}
	ngoai = r;
	cho = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	bool vay = UV2.y > 0.5;
	float h = floor(UV.y * (vay ? 20.0 : 104.0)) / (vay ? 20.0 : 104.0);
	float a = floor(UV.x * 120.0) / 120.0;
	float lech = UV2.x * 7.3;
	float s = a + h * (vay ? 0.35 : 1.15) + gio_loc * (vay ? 0.62 : 0.95) + lech;          // quay quanh trục, vệt xoắn dần lên
	float n = 0.62 * _vong(vec2(s * 9.0, h * (vay ? 2.0 : 5.0) - gio_loc * 1.3 + lech), 9.0) + 0.38 * _vong(vec2(s * 27.0, h * (vay ? 5.0 : 17.0) - gio_loc * 3.0), 27.0);
	vec3 nhin = normalize(CAMERA_POSITION_WORLD - cho);
	float mat = abs(dot(normalize(vec3(nhin.x, 0.0, nhin.z)), ngoai));
	float al = mix(0.30, 1.0, smoothstep(0.34, 0.66, n)) * smoothstep(0.02, 0.60, mat);
	if (vay) {
		al *= 0.62 * smoothstep(0.0, 0.2, UV.y) * (1.0 - smoothstep(0.45, 1.0, UV.y));
	} else {
		al *= mix(0.86, 0.46, UV2.x) * (1.0 - pow(UV.y, 2.2)) * smoothstep(0.0, 0.05, UV.y);
	}
	float nang = 0.5 + 0.5 * dot(ngoai, normalize(vec3(0.92, 0.0, 0.39)));
	vec3 c = mix(toi, sang, clamp(smoothstep(0.12, 0.92, nang) * 0.85 + (n - 0.42) * 1.15, 0.0, 1.0));
	ALBEDO = floor(c * 22.0 + 0.5) / 22.0;
	ALPHA = floor(al * lon * 10.0 + 0.5) / 10.0;
}
