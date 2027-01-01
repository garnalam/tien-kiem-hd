shader_type spatial;
// Xoáy nước nhìn từ trên xuống: các dải bọt cuộn vào giữa, quay cùng chiều với người bị cuốn (ui/nhiem_vu/kich_xoay.gd).
render_mode unshaded, depth_draw_never, shadows_disabled, blend_mix;
uniform float goc = 0.0;                    // đã quay bao nhiêu (rad), do mã đặt cho khớp với người
uniform float o_diem = 64.0;                // nửa tấm rộng bấy nhiêu điểm ảnh
uniform vec3 sau : source_color = vec3(0.03, 0.10, 0.24);
uniform vec3 vua : source_color = vec3(0.14, 0.42, 0.62);
uniform vec3 bot : source_color = vec3(0.74, 0.93, 1.0);

void fragment() {
	vec2 p = (floor((UV * 2.0 - 1.0) * o_diem) + 0.5) / o_diem;
	float r = length(p);
	if (r > 1.0) discard;
	float a = atan(p.y, p.x) - goc;
	float x = a * 3.0 - log(r + 0.05) * 5.0;                    // ba cánh cuộn
	float d = 0.5 + 0.5 * sin(x);
	float d2 = 0.5 + 0.5 * sin(x * 2.0 + 1.3 + r * 9.0);
	vec3 m = mix(sau, vua, smoothstep(0.05, 0.75, r));
	m = mix(m, vua * 1.7, step(0.62, d) * 0.55);
	m = mix(m, bot, step(0.90, d) * 0.85);
	m = mix(m, bot, step(0.95, d2) * step(0.35, r) * 0.45);
	ALBEDO = m;
	ALPHA = 0.88 * (1.0 - smoothstep(0.86, 1.0, r));
}
