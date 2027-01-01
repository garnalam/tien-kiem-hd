shader_type spatial;
// Tàn lửa nhỏ bay dọc sợi dây lửa nối phi tiêu với tay (chien_dau/hoi_tieu.gd, MultiMesh). INSTANCE_CUSTOM: x sáng tối, y số riêng.
render_mode unshaded, cull_disabled;

#include "res://chien_dau/san.gdshaderinc"

varying flat vec2 rieng;
varying flat float mat;

void vertex() {
	rieng = INSTANCE_CUSTOM.xy;
	mat = MODEL_MATRIX[3].y - 0.12;
}

void fragment() {
	if (rieng.x < 0.08) {
		discard;
	}
	vec3 mau = mix(vec3(0.85, 0.16, 0.03), vec3(1.0, 0.80, 0.30), rieng.x);
	ALBEDO = pow(mau, vec3(2.0)) * 1.4;
	vec3 v3 = noi_len_san(VERTEX, mat, 0.05, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
