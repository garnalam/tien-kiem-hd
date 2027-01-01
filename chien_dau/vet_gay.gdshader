shader_type spatial;
// Vệt vung của phái Gậy (chien_dau/vet_gay.gd): lưỡi gió xanh lá theo đầu gậy, chia vạch như nét cọ pixel.
// UV.x: 0 = vừa quét qua, 1 = sắp tan; UV.y: 0 = phía tay cầm, 1 = đầu gậy; COLOR.a: đậm nhạt từng khúc; UV2.x: đo dọc theo vệt.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float phai = 0.0;
instance uniform float dat = 0.0;

float so(float x) {
	return fract(sin(x * 127.1 + 3.7) * 43758.5453);
}

void fragment() {
	float v = clamp(UV.y, 0.0, 0.999);
	float vach = floor(v * 18.0);
	float dai = mix(0.15, 1.0, pow(v, 1.3)) * (0.55 + 0.45 * so(vach));      // càng gần đầu gậy vạch càng dài
	float u = floor(UV.x * 24.0) / 24.0 + phai;
	if (u > dai) {
		discard;
	}
	float gan = 1.0 - u / dai;
	vec3 m = vec3(0.10, 0.34, 0.14);
	m = gan > 0.25 ? vec3(0.22, 0.56, 0.20) : m;
	m = gan > 0.5 ? vec3(0.45, 0.80, 0.30) : m;
	m = v > 0.86 && gan > 0.35 || so(vach + 9.0) > 0.8 && gan > 0.6 ? vec3(0.90, 1.0, 0.78) : m;
	ALBEDO = m;
	ALPHA = clamp(COLOR.a, 0.0, 1.0) * mix(0.35, 0.9, gan) * smoothstep(0.0, 0.25, v);
	vec3 p3 = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(p3, 1.0);
	DEPTH = p.z / p.w;
}
