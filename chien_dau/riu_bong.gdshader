shader_type spatial;
// Bóng rìu đá khổng lồ. Mỗi bản: gốc = chỗ tay cầm; cột x = hướng cán; cột y = (bên lưỡi: 1 cùng chiều kim đồng hồ, -1 ngược lại; tan; nhích về máy quay). Quay theo lưới điểm ảnh nên không bị nhoè.
render_mode unshaded, cull_disabled, skip_vertex_transform;
#include "res://chien_dau/net_tieu.gdshaderinc"
uniform sampler2D tam : source_color, filter_nearest, repeat_disable;
uniform vec2 neo = vec2(6.0, 52.0);
instance uniform float dat = 0.0;
varying flat vec2 g;
varying flat vec2 d;
varying flat vec3 so_;
varying flat float co_;
varying vec2 luoi;
float hat_(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz;
	so_ = MODEL_MATRIX[1].xyz;
	co_ = MODEL_MATRIX[2].x;      // nhìn dọc theo cán thì cây rìu ngắn lại
	g = len_luoi(a, INV_VIEW_MATRIX);
	d = normalize(len_luoi(a + MODEL_MATRIX[0].xyz, INV_VIEW_MATRIX) - g + vec2(0.00001, 0.0));
	float le = 142.0 * O;
	vec3 w = a + INV_VIEW_MATRIX[0].xyz * VERTEX.x * 2.0 * le + INV_VIEW_MATRIX[1].xyz * VERTEX.y * 2.0 * le;
	luoi = len_luoi(w, INV_VIEW_MATRIX);
	vec3 v = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	VERTEX = v * (1.0 - so_.z / max(length(v), 1.0));
}
void fragment() {
	vec2 e = floor(luoi / O) + 0.5 - g / O;
	ivec2 q = ivec2(floor(neo + vec2(dot(e, d) / co_, dot(e, vec2(d.y, -d.x)) / so_.x) + 0.5));
	ivec2 co = textureSize(tam, 0);
	if (q.x < 0 || q.y < 0 || q.x >= co.x || q.y >= co.y) { discard; }
	vec4 c = texelFetch(tam, q, 0);
	// rã thành cục: từng ô 5 điểm ảnh rụng dần
	if (c.a < 0.5 || (hat_(floor(vec2(q) / 5.0)) * 0.75 + hat_(vec2(q)) * 0.25) < so_.y) { discard; }
	ALBEDO = c.rgb * 0.95;
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
