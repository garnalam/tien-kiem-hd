shader_type particles;
// Cánh hoa chao theo gió, chạm đất thì nằm lại rồi tan.
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform vec3 tam = vec3(0.0);
uniform vec3 rong = vec3(17.0, 0.0, 13.0);

float ng(uint n) {
	n = (n << 13U) ^ n;
	n = n * (n * n * 15731U + 789221U) + 1376312589U;
	return float(n & 0x7fffffffU) / 2147483647.0;
}

void start() {
	uint s = NUMBER * 7U + RANDOM_SEED;
	float a = ng(s);
	float b = ng(s + 1U);
	float c = ng(s + 2U);
	float d = ng(s + 3U);
	TRANSFORM = mat4(1.0);
	TRANSFORM[3].xyz = tam + vec3((a * 2.0 - 1.0) * rong.x - 4.0, mix(3.5, 9.0, b), (c * 2.0 - 1.0) * rong.z - 3.0);
	// x: lệch pha, y: thời gian nằm đất, z: màu (0 hồng, 1 trắng, 2 lá), w: độ hiện
	CUSTOM = vec4(d * 6.283, 0.0, d < 0.62 ? 0.0 : (d < 0.9 ? 1.0 : 2.0), 0.0);
	VELOCITY = vec3(0.0);
}

void process() {
	float p = CUSTOM.x;
	float g = gio(TIME);
	if (TRANSFORM[3].y > 0.06) {
		VELOCITY = vec3(g * 1.1 + 0.6 * sin(TIME * 1.5 + p), -0.75 - 0.3 * sin(TIME * 2.3 + p * 2.0), 0.2 + 0.5 * cos(TIME * 1.1 + p * 1.7));
	} else {
		VELOCITY = vec3(0.0);
		TRANSFORM[3].y = 0.05;
		CUSTOM.y += DELTA;
	}
	float tuoi = 1.0 - smoothstep(2.0, 3.5, CUSTOM.y);
	CUSTOM.w = tuoi;
}
