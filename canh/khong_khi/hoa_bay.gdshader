shader_type particles;
// Cánh hoa rụng từ các cây hoa trong cảnh, theo từng đợt gió; chạm đất thì nằm lại rồi tan.
// Không có cây hoa nào (so_cay = 0) thì không rơi.
#include "res://canh/khong_khi/gio.gdshaderinc"
// chiều gió đẩy lá: 1 = sang đông, âm = sang tây
uniform float chieu = 1.0;
uniform vec3 tam = vec3(0.0);
uniform vec3 rong = vec3(17.0, 0.0, 13.0);
uniform vec4 cay[24];          // xyz: gốc cây, w: bán kính tán
uniform int so_cay = 0;

// 0..1: lúc lặng gió chỉ lác đác vài cánh, lúc gió giật thì rụng nhiều
float dot_gio(float t) {
	return smoothstep(0.95, 1.22, gio(t));
}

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
	float e = ng(s + 4U);
	TRANSFORM = mat4(1.0);
	int i = min(int(a * float(so_cay)), so_cay - 1);
	vec4 k = so_cay > 0 ? cay[i] : vec4(0.0, -50.0, 0.0, 1.0);
	float goc = c * 6.283;
	TRANSFORM[3].xyz = k.xyz + vec3(cos(goc) * k.w * sqrt(b), mix(1.8, 4.2, e), sin(goc) * k.w * sqrt(b) * 0.8);
	// x: lệch pha, y: thời gian nằm đất, z: màu (0 hồng, 1 trắng, 2 lá), w: độ hiện
	CUSTOM = vec4(d * 6.283, 0.0, d < 0.62 ? 0.0 : (d < 0.9 ? 1.0 : 2.0), 0.0);
	if (so_cay == 0 || ng(s + 5U) > 0.12 + 0.88 * dot_gio(TIME)) CUSTOM.y = -1.0;   // khong rung lan nay
	VELOCITY = vec3(0.0);
}

void process() {
	if (CUSTOM.y < 0.0) {
		VELOCITY = vec3(0.0);
		CUSTOM.w = 0.0;
	} else {
		float p = CUSTOM.x;
		float g = gio(TIME);
		if (TRANSFORM[3].y > 0.06) {
			VELOCITY = vec3(chieu * g * 1.1 + 0.6 * sin(TIME * 1.5 + p), -0.55 - 0.25 * sin(TIME * 2.3 + p * 2.0), 0.2 + 0.5 * cos(TIME * 1.1 + p * 1.7));
		} else {
			VELOCITY = vec3(0.0);
			TRANSFORM[3].y = 0.05;
			CUSTOM.y += DELTA;
		}
		CUSTOM.w = 1.0 - smoothstep(2.0, 3.5, CUSTOM.y);
	}
}
