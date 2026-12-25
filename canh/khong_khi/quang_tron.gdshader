shader_type spatial;
// Quầng sáng tròn quanh đèn đá, bệ lửa lúc chiều tối: tấm luôn quay về máy quay, chia nấc cho hợp nét điểm ảnh, lập lòe theo từng đèn.
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, fog_disabled, cull_disabled;
uniform vec3 mau : source_color = vec3(1.0, 0.56, 0.2);
varying float pha;

void vertex() {
	pha = INSTANCE_CUSTOM.x;
	float to = length(MODEL_MATRIX[0].xyz);
	vec4 v = VIEW_MATRIX * vec4(MODEL_MATRIX[3].xyz, 1.0);
	v.xyz += vec3(VERTEX.xy * to, 0.9);          // nhích về phía máy quay để thân đèn không cắt ngang quầng
	POSITION = PROJECTION_MATRIX * v;
}

void fragment() {
	vec2 q = (floor(UV * 40.0) + 0.5) / 40.0 * 2.0 - 1.0;
	float a = pow(max(0.0, 1.0 - length(q)), 2.0);
	a *= 0.88 + 0.08 * sin(TIME * 6.3 + pha * 9.0) + 0.04 * sin(TIME * 13.1 + pha * 23.0);
	ALBEDO = mau * floor(a * 18.0 + 0.5) / 18.0 * 0.62;
}
