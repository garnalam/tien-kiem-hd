shader_type spatial;
// Cây gậy trong chiêu, vẽ từ đúng hình vũ khí khai ở ve_gay.gd VU_KHI (MultiMesh). Mỗi bản: gốc = đuôi; cột x = đầu - đuôi; cột y = (0 cành sống / 1 bóng mực, tan, nhích về máy quay).
// Dài hơn hình thì nối thêm khúc thân, ngắn hơn thì bớt khúc đuôi: đầu vũ khí luôn giữ nguyên hình, điểm ảnh không bị kéo giãn.
render_mode unshaded, cull_disabled, skip_vertex_transform;
#include "res://chien_dau/net_tieu.gdshaderinc"
uniform sampler2D tron : source_color, filter_nearest, repeat_disable;      // gậy trơn: để đổ bóng
uniform sampler2D canh : source_color, filter_nearest, repeat_disable;      // cành đang sống: lá, chồi, hoa
uniform vec2 goc_canh = vec2(3.0, 36.0);
uniform float dai_canh = 232.0;
uniform vec2 goc = vec2(3.0, 32.0);     // điểm ảnh của đuôi gậy trong hình
uniform float dai = 101.0;              // từ đuôi tới đầu (điểm ảnh)
uniform vec2 than = vec2(4.0, 44.0);    // khúc thân nối được
instance uniform float dat = 0.0;
varying flat vec4 ab;
varying flat vec3 so_;
varying vec2 luoi;
float hat_(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz;
	vec3 b = a + MODEL_MATRIX[0].xyz;
	so_ = MODEL_MATRIX[1].xyz;
	ab = vec4(len_luoi(a, INV_VIEW_MATRIX), len_luoi(b, INV_VIEW_MATRIX));
	vec2 d = ab.zw - ab.xy;
	d = length(d) > 0.0001 ? normalize(d) : vec2(1.0, 0.0);
	float le = float(textureSize(canh, 0).y) * 0.55 * O;
	vec2 lech = d * VERTEX.x * 2.0 * le + vec2(-d.y, d.x) * VERTEX.y * 2.0 * le;
	vec3 w = (VERTEX.x < 0.0 ? a : b) + INV_VIEW_MATRIX[0].xyz * lech.x + INV_VIEW_MATRIX[1].xyz * lech.y;
	luoi = len_luoi(w, INV_VIEW_MATRIX);
	vec3 v = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	VERTEX = v * (1.0 - so_.z / max(length(v), 1.0));
}
vec4 lay(vec2 p) {
	vec2 d = ab.zw - ab.xy;
	float l = max(length(d), 0.0001);
	d /= l;
	vec2 n = d.x < 0.0 ? vec2(d.y, -d.x) : vec2(-d.y, d.x);      // quay sang trái thì lật, lá không chổng ngược
	float x = dot(p - ab.xy, d) / O;
	float y = dot(p - ab.xy, n) / O;
	if (x < 0.0) { return vec4(0.0); }
	float con = l / O - x;                                        // còn bao xa tới đầu gậy
	if (so_.x < 0.5) {
		float w = dai_canh - con;
		if (w < 2.0) { w = 2.0 + mod(w - 2.0, 6.0); }      // vươn xa hơn cả cành: nối thêm khúc thân trơn ở đuôi
		ivec2 q = ivec2(floor(vec2(goc_canh.x + w, goc_canh.y - y)));
		ivec2 k = textureSize(canh, 0);
		return q.x < 0 || q.y < 0 || q.x >= k.x || q.y >= k.y ? vec4(0.0) : texelFetch(canh, q, 0);
	}
	float u = dai - con;
	if (u < than.y) { u = than.x + mod(u - than.x, than.y - than.x); }
	ivec2 o = ivec2(floor(vec2(goc.x + u, goc.y - y)));
	ivec2 c = textureSize(tron, 0);
	return o.x < 0 || o.y < 0 || o.x >= c.x || o.y >= c.y ? vec4(0.0) : texelFetch(tron, o, 0);
}
void fragment() {
	vec2 p = (floor(luoi / O) + 0.5) * O;
	vec4 c = lay(p);
	if (c.a < 0.5 || hat_(floor(luoi / O)) < so_.y) { discard; }
	vec3 m = c.rgb * 0.82;
	if (so_.x > 0.5) {
		float quanh = min(min(lay(p + vec2(O, 0.0)).a, lay(p - vec2(O, 0.0)).a), min(lay(p + vec2(0.0, O)).a, lay(p - vec2(0.0, O)).a));
		m = quanh < 0.5 ? (so_.y < 0.12 ? mau_rieng[7] : mau_rieng[4]) : mau_rieng[6];
	}
	ALBEDO = m;
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
