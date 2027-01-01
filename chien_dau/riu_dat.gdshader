shader_type spatial;
// Mặt đá của phái Rìu (MultiMesh): mỗi bản là một tam giác vẽ bằng ô điểm ảnh, ghép nhiều tam giác thành tảng đá.
// Ma trận chở số liệu: gốc = đỉnh a; cột x = b - a; cột y = c - a; cột z = (màu + 16 * màu lốm đốm + 256 * độ dày đốm 0..9, nở viền mấy điểm ảnh + phần lẻ đã tan, nhích về phía máy quay).
render_mode unshaded, cull_disabled, skip_vertex_transform;
#include "res://chien_dau/net_tieu.gdshaderinc"
instance uniform float dat = 0.0;
varying flat vec4 ab;
varying flat vec2 c_;
varying flat vec3 so_;
varying vec2 luoi;
float hat_(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz;
	so_ = MODEL_MATRIX[2].xyz;
	ab = vec4(len_luoi(a, INV_VIEW_MATRIX), len_luoi(a + MODEL_MATRIX[0].xyz, INV_VIEW_MATRIX));
	c_ = len_luoi(a + MODEL_MATRIX[1].xyz, INV_VIEW_MATRIX);
	float le = (floor(so_.y) + 1.5) * O;
	vec2 thap = min(min(ab.xy, ab.zw), c_) - le;
	vec2 cao = max(max(ab.xy, ab.zw), c_) + le;
	luoi = mix(thap, cao, VERTEX.xy + 0.5);
	vec3 w = a + INV_VIEW_MATRIX[0].xyz * (luoi.x - ab.x) + INV_VIEW_MATRIX[1].xyz * (luoi.y - ab.y);
	vec3 v = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	VERTEX = v * (1.0 - so_.z / max(length(v), 1.0));
}
float cheo(vec2 a, vec2 b, vec2 p) { return (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x); }
void fragment() {
	vec2 o = floor(luoi / O);
	vec2 p = (o + 0.5) * O;
	float s = sign(cheo(ab.xy, ab.zw, c_));
	bool trong = cheo(ab.xy, ab.zw, p) * s >= 0.0 && cheo(ab.zw, c_, p) * s >= 0.0 && cheo(c_, ab.xy, p) * s >= 0.0;
	if (!trong) {
		float xa = min(min(cach_doan(p, ab.xy, ab.zw).x, cach_doan(p, ab.zw, c_).x), cach_doan(p, c_, ab.xy).x);
		if (xa > max(floor(so_.y + 0.001), 0.3) * O) { discard; }
	}
	if (hat_(o) < fract(so_.y + 0.001) - 0.002) { discard; }
	int k = int(so_.x + 0.5);
	int m = k % 16;
	vec2 g = floor(o / vec2(2.0, 1.0));
	if (hat_(g + 7.0) * 10.0 < float(k / 256)) { m = (k / 16) % 16; }
	ALBEDO = mau_rieng[m];
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
