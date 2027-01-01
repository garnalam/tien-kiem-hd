shader_type spatial;
// Nét mực, lõi lửa, tia chớp của phái Tiêu (chien_dau/ve_tieu.gd, MultiMesh): mỗi bản là một đoạn thẳng.
// Ma trận chở số liệu: gốc = đầu a; cột x = b - a; cột y = (rộng đầu a, rộng đầu b tính bằng điểm ảnh, dáng: 0 thon đều, 1 phình giữa; phần lẻ 0..0,98 = đã tan bao nhiêu); cột z = (màu đầu a, màu đầu b, nhích về phía máy quay mấy mét).
render_mode unshaded, cull_disabled, skip_vertex_transform;

#include "res://chien_dau/net_tieu.gdshaderinc"

instance uniform float dat = 0.0;
varying flat vec4 ab;
varying flat vec4 so_;
varying flat float dang;
varying vec2 luoi;

void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz;
	vec3 b = a + MODEL_MATRIX[0].xyz;
	so_ = vec4(MODEL_MATRIX[1].xy, MODEL_MATRIX[2].xy);
	dang = MODEL_MATRIX[1].z;
	ab = vec4(len_luoi(a, INV_VIEW_MATRIX), len_luoi(b, INV_VIEW_MATRIX));
	vec2 d = ab.zw - ab.xy;
	d = length(d) > 0.0001 ? normalize(d) : vec2(1.0, 0.0);
	float le = (max(so_.x, so_.y) * 0.5 + 1.5) * O;
	vec2 lech = d * VERTEX.x * 2.0 * le + vec2(-d.y, d.x) * VERTEX.y * 2.0 * le;
	vec3 w = (VERTEX.x < 0.0 ? a : b) + INV_VIEW_MATRIX[0].xyz * lech.x + INV_VIEW_MATRIX[1].xyz * lech.y;
	luoi = len_luoi(w, INV_VIEW_MATRIX);
	vec3 v = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	VERTEX = v * (1.0 - MODEL_MATRIX[2].z / max(length(v), 1.0));
}

void fragment() {
	vec2 p = (floor(luoi / O) + 0.5) * O;
	vec2 c = cach_doan(p, ab.xy, ab.zw);
	float rong = floor(dang + 0.001) > 0.5 ? mix(so_.x, so_.y, c.y) * sin(PI * clamp(c.y, 0.02, 0.98)) : mix(so_.x, so_.y, c.y);
	if (c.x > max(rong * 0.5, 0.55) * O) {
		discard;
	}
	if (fract(sin(dot(floor(luoi / O), vec2(127.1, 311.7))) * 43758.5453) < fract(dang + 0.001) - 0.002) {
		discard;
	}
	ALBEDO = bang_mau(mix(so_.z, so_.w, c.y));
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
