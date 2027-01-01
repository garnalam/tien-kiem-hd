shader_type spatial;
// Tia mài và giọt mực của phái Tiêu (chien_dau/ve_tieu.gd tia(), MultiMesh): bay theo đường ném, chạm đất nảy lên một nhịp rồi tắt. Card đồ hoạ tự tính đường bay, máy chỉ ghi một lần lúc bắn ra.
// Ma trận chở số liệu: gốc = chỗ bắn ra; cột x = vận tốc; cột y = (lúc bắn, sống bao lâu, mặt đất cao bao nhiêu); cột z = (cỡ 0..1 hay số điểm ảnh của giọt mực, 0 tia / 1 mực, sức rơi).
render_mode unshaded, cull_disabled, skip_vertex_transform;

#include "res://chien_dau/net_tieu.gdshaderinc"

uniform float gio = 0.0;
instance uniform float dat = 0.0;
varying flat vec4 ab;
varying flat vec4 so_;       // tuổi 0..1, cỡ, loại, còn sống
varying vec2 luoi;

vec3 cho(vec3 p, vec3 v, float t, float g, float san) {
	float y0 = max(p.y - san - 0.06, 0.01);
	float tc = (v.y + sqrt(v.y * v.y + 2.0 * g * y0)) / g;
	if (t < tc) {
		return p + v * t - vec3(0.0, 0.5 * g * t * t, 0.0);
	}
	vec3 q = p + vec3(v.x, 0.0, v.z) * tc;
	float t2 = t - tc;
	q += vec3(v.x * 0.45, 0.0, v.z * 0.45) * t2;
	q.y = san + 0.06 + max((g * tc - v.y) * 0.34 * t2 - 0.5 * g * t2 * t2, 0.0);
	return q;
}

void vertex() {
	vec3 p = MODEL_MATRIX[3].xyz;
	vec3 v = MODEL_MATRIX[0].xyz;
	vec3 s = MODEL_MATRIX[1].xyz;
	vec3 z = MODEL_MATRIX[2].xyz;
	float t = gio - s.x;
	bool con = s.y > 0.0 && t >= 0.0 && t <= s.y;
	so_ = vec4(clamp(t / max(s.y, 0.001), 0.0, 1.0), z.x, z.y, con ? 1.0 : 0.0);
	if (con) {
		vec3 a = cho(p, v, t, z.z, s.z);
		vec3 b = cho(p, v, max(t - (z.y > 0.5 ? 0.045 : 0.032), 0.0), z.z, s.z);
		ab = vec4(len_luoi(a, INV_VIEW_MATRIX), len_luoi(b, INV_VIEW_MATRIX));
		vec2 d = ab.zw - ab.xy;
		d = length(d) > 0.0001 ? normalize(d) : vec2(1.0, 0.0);
		float le = (z.y > 0.5 ? z.x * 0.5 + 1.5 : 3.0) * O;
		vec2 lech = d * VERTEX.x * 2.0 * le + vec2(-d.y, d.x) * VERTEX.y * 2.0 * le;
		vec3 w = (VERTEX.x < 0.0 ? a : b) + INV_VIEW_MATRIX[0].xyz * lech.x + INV_VIEW_MATRIX[1].xyz * lech.y;
		luoi = len_luoi(w, INV_VIEW_MATRIX);
		VERTEX = (VIEW_MATRIX * vec4(w, 1.0)).xyz;
	} else {
		ab = vec4(0.0);
		luoi = vec2(0.0);
		VERTEX = vec3(0.0, 0.0, 1000.0);
	}
}

void fragment() {
	if (so_.w < 0.5) {
		discard;
	}
	vec2 p = (floor(luoi / O) + 0.5) * O;
	vec2 c = cach_doan(p, ab.xy, ab.zw);
	float k = so_.x;
	float rong;
	float m;
	bool vien = false;
	if (so_.z > 0.5) {
		rong = max(so_.y * (1.0 - k * 0.6) * (1.0 - 0.6 * c.y), 1.1);
		m = c.y < 0.6 && k < 0.8 ? 6.0 : 3.0 + k;
	} else {
		rong = so_.y > 0.75 && k < 0.6 && c.y < 0.5 ? 2.0 : 1.1;
		m = min(k * 3.4 + c.y * 1.8, 5.0);
		vien = k < 0.45;
	}
	if (c.x > rong * 0.5 * O) {
		if (!vien || c.x > (rong * 0.5 + 1.0) * O) {
			discard;
		}
		m = 8.0;
	}
	ALBEDO = bang_mau(m);
	vec3 v = noi_len_san(VERTEX, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = q.z / q.w;
}
