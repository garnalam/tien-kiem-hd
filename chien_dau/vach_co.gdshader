shader_type spatial;
// Vách sáng nối các quân cờ (cot = 0) và cột sáng phụt lên từ giao điểm (cot = 1). UV.x: mét dọc vách / 0..1 ngang cột, UV.y: 0 chân, 1 ngọn.
render_mode unshaded, blend_add, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform float cot = 0.0;
uniform float cao_px = 46.0;
uniform float rong_px = 16.0;
uniform float mo = 1.0;
uniform float len = 1.0;      // đã dựng lên bao nhiêu
uniform float loe = 0.0;
uniform vec3 quan[8];         // chỗ 8 quân cờ: vách không vẽ đè lên quân

varying vec3 cho;

void vertex() {
	cho = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

float bay(vec2 p) {
	ivec2 q = ivec2(p) & ivec2(3);
	int b[16] = {0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5};
	return (float(b[q.y * 4 + q.x]) + 0.5) / 16.0;
}

void fragment() {
	float y = floor(UV.y * cao_px);
	float t = (y + 0.5) / cao_px / max(len, 0.01);
	float x = floor(cot > 0.5 ? UV.x * rong_px : UV.x * 27.27 + 4096.0);
	if (t > 1.0) {
		discard;
	}
	float b = bay(vec2(x, y));
	vec3 c = vec3(0.0);
	if (cot > 0.5) {
		float d = abs(UV.x * 2.0 - 1.0) / (1.0 - t * 0.55);
		if (d > 1.0 || (1.0 - t) * 1.5 < b) {
			discard;
		}
		c = d < 0.3 ? vec3(1.0, 0.95, 0.75) : d < 0.65 ? vec3(0.95, 0.55, 0.12) : vec3(0.75, 0.22, 0.02);
	} else {
		for (int i = 0; i < 8; i++) {      // so trên màn hình, tính bằng điểm ảnh
			vec3 w = cho - quan[i];
			vec2 q = vec2(w.x / 0.0366667, (w.y - w.z * 0.65) / 0.04375 - 9.0);
			if (length(q / vec2(25.0, 17.5)) < 1.0) {
				discard;
			}
		}
		float song = 0.5 + 0.5 * sin(y * 0.5 - TIME * 9.0);
		c = vec3(0.8, 0.42, 0.07) * (step(b, (1.0 - t) * 0.75) * 0.75 + 0.12 + 0.12 * song * (1.0 - t));
		if (t > 1.0 - 1.6 / (cao_px * max(len, 0.01))) {
			c = vec3(1.0, 0.8, 0.4);
		}
		c *= COLOR.a;
	}
	ALBEDO = c * (1.0 + loe);
	ALPHA = mo;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
