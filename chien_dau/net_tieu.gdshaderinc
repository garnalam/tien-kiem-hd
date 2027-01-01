// Chung cho nét mực và tia mài của phái Tiêu (net_tieu.gdshader, tia_mai.gdshader): vẽ một đoạn thẳng bằng ô điểm ảnh, lưới bám theo thế giới nên nét không trôi khi máy quay đi.
#include "res://chien_dau/san.gdshaderinc"

const float O = 0.0366667;       // một điểm ảnh của game (m)

// Bảng màu: 0..5 lửa từ trắng tới đỏ sẫm, 6 mực, 7 viền cam, 8 viền nâu.
uniform vec3 mau_rieng[16];       // phái khác mượn nét này thì đưa bảng màu của mình vào (ve_gay.gd): 0..5 sáng tới sẫm, 6 mực, 7 viền...
uniform bool dung_rieng = false;

vec3 bang_mau(float i) {
	int k = int(i);
	if (dung_rieng) {
		return mau_rieng[k];
	}
	vec3 m = k <= 0 ? vec3(1.0, 0.984, 0.902) : k == 1 ? vec3(1.0, 0.886, 0.549) : k == 2 ? vec3(1.0, 0.698, 0.235) : k == 3 ? vec3(0.961, 0.416, 0.110)
		: k == 4 ? vec3(0.710, 0.173, 0.063) : k == 5 ? vec3(0.353, 0.078, 0.063) : k == 6 ? vec3(0.071, 0.039, 0.051) : k == 7 ? vec3(0.941, 0.392, 0.102) : vec3(0.290, 0.071, 0.063);
	return pow(m, vec3(2.2));
}

// Toạ độ trên lưới màn hình của một điểm trong thế giới.
vec2 len_luoi(vec3 w, mat4 may) {
	return vec2(dot(w, may[0].xyz), dot(w, may[1].xyz));
}

// x: cách đoạn a b bao xa; y: ở đâu trên đoạn (0 đầu a, 1 đầu b).
vec2 cach_doan(vec2 p, vec2 a, vec2 b) {
	vec2 d = b - a;
	float u = clamp(dot(p - a, d) / max(dot(d, d), 0.000001), 0.0, 1.0);
	return vec2(length(p - a - d * u), u);
}
