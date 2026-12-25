shader_type spatial;
// Sứa trôi dưới mặt nước: hình 8 khung nằm trên mặt nước, ngả màu biển, rung nhẹ theo khúc xạ, giữa dù sáng lên theo nhịp co bóp.
render_mode unshaded, shadows_disabled, depth_draw_never, cull_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 mau_nuoc : source_color = vec3(0.07, 0.38, 0.56);
instance uniform float khung = 0.0;

void fragment() {
	vec2 q = UV;
	q.x += floor(sin(q.y * 14.0 + TIME * 1.6) * 1.4) / 56.0;
	if (q.x < 0.0 || q.x > 1.0) discard;
	vec4 c = texture(anh, vec2((q.x + khung) / 8.0, q.y));
	if (c.a < 0.5) discard;
	float toi = step(dot(c.rgb, vec3(0.333)), 0.16);          // nét viền đen dưới nước chỉ còn là viền xanh sẫm
	vec3 m = mix(c.rgb, mau_nuoc * 0.72, toi);
	ALBEDO = mix(m, mau_nuoc, 0.26 + 0.22 * q.y);
	ALPHA = mix(0.78, 0.42, q.y);
}
