shader_type spatial;
// Cây giáo của phái Giáo (ve_thuong.py), như cung_net.gdshader nhưng cắt được cán: cột z.z = chỉ hiện bấy nhiêu điểm ảnh tính từ mũi (0 = cả cây). Mỗi bản: gốc = điểm neo (đầu mũi tên / tay cầm cung); cột x = hướng;
// cột y = (0 hình thật / 1 bóng mực, tan, nhích về máy quay); cột z = (ô thứ mấy, 0, 0). Quay theo lưới điểm ảnh nên không bị nhoè.
render_mode unshaded, cull_disabled, skip_vertex_transform;
#include "res://chien_dau/net_tieu.gdshaderinc"
uniform sampler2D tam : source_color, filter_nearest, repeat_disable;
uniform vec4 o_cat[6];
uniform vec2 neo_cat[6];
instance uniform float dat = 0.0;
varying flat vec2 g;
varying flat vec2 d;
varying flat vec3 so_;
varying flat vec4 o_;
varying flat vec2 neo_;
varying flat float cat_;
varying vec2 luoi;
float hat_(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz;
	so_ = MODEL_MATRIX[1].xyz;
	int k = int(MODEL_MATRIX[2].x + 0.5);
	o_ = o_cat[k];
	neo_ = neo_cat[k];
	cat_ = MODEL_MATRIX[2].z;
	g = len_luoi(a, INV_VIEW_MATRIX);
	d = len_luoi(a + MODEL_MATRIX[0].xyz, INV_VIEW_MATRIX) - g;
	d = length(d) > 0.0001 ? normalize(d) : vec2(1.0, 0.0);
	float le = (length(o_.zw) + 3.0) * O;
	vec3 w = a + INV_VIEW_MATRIX[0].xyz * VERTEX.x * 2.0 * le + INV_VIEW_MATRIX[1].xyz * VERTEX.y * 2.0 * le;
	luoi = len_luoi(w, INV_VIEW_MATRIX);
	vec3 v = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	VERTEX = v * (1.0 - so_.z / max(length(v), 1.0));
}
vec4 lay(vec2 p) {
	vec2 n = d.x < 0.0 ? vec2(d.y, -d.x) : vec2(-d.y, d.x);
	vec2 e = (p - g) / O;
	ivec2 q = ivec2(floor(neo_ + vec2(dot(e, d), -dot(e, n)) + 0.5));
	if (q.x < 0 || q.y < 0 || q.x >= int(o_.z) || q.y >= int(o_.w)) { return vec4(0.0); }
	if (cat_ > 1.5 && neo_.x - float(q.x) > cat_ + 3.0 * hat_(vec2(float(q.y), 3.0))) { return vec4(0.0); }
	return texelFetch(tam, ivec2(o_.xy) + q, 0);
}
void fragment() {
	vec2 p = (floor(luoi / O) + 0.5) * O;
	vec4 c = lay(p);
	if (c.a < 0.5 || hat_(floor(luoi / O)) < so_.y) { discard; }
	vec3 m = c.rgb * 0.9;
	if (so_.x > 0.5) {
		float quanh = min(min(lay(p + vec2(O, 0.0)).a, lay(p - vec2(O, 0.0)).a), min(lay(p + vec2(0.0, O)).a, lay(p - vec2(0.0, O)).a));
		m = quanh < 0.5 ? (so_.y < 0.35 ? mau_rieng[7] : mau_rieng[4]) : mau_rieng[6];
	}
	ALBEDO = m;
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
