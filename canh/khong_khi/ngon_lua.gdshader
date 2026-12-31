shader_type spatial;
// Ngọn lửa cháy liên tục (canh/lua_chay.gd): khí nóng cuộn lên theo hai lớp nhiễu, lưỡi lửa liếm, đứt ngọn; màu theo nhiệt từ đỏ sẫm tới vàng trắng.
// Rìa cộng sáng, lõi che nền nên nền cát sáng hay đêm tối đều rõ. Chân lửa ở gốc nút.
render_mode unshaded, depth_draw_never, shadows_disabled, cull_disabled, blend_premul_alpha;
uniform sampler2D nhieu : filter_linear, repeat_enable;
uniform vec2 o = vec2(56.0, 72.0);       // số điểm ảnh của tấm
uniform float lech = 0.0;
uniform float sang = 1.0;
uniform float ngot = 0.0;                // gió đẩy ngọn ngả sang bên
uniform float nhanh = 1.0;

void vertex() {
	vec2 c = vec2(length(MODEL_MATRIX[0].xyz), length(MODEL_MATRIX[1].xyz));
	MODELVIEW_MATRIX = VIEW_MATRIX * mat4(INV_VIEW_MATRIX[0] * c.x, INV_VIEW_MATRIX[1] * c.y, INV_VIEW_MATRIX[2], MODEL_MATRIX[3]);
}

vec3 mau_nhiet(float k) {
	vec3 m = mix(vec3(0.42, 0.03, 0.005), vec3(0.90, 0.14, 0.015), smoothstep(0.0, 0.28, k));
	m = mix(m, vec3(1.0, 0.38, 0.04), smoothstep(0.22, 0.50, k));
	m = mix(m, vec3(1.0, 0.60, 0.13), smoothstep(0.52, 0.82, k));
	return mix(m, vec3(1.0, 0.82, 0.42), smoothstep(0.74, 1.0, k));
}

void fragment() {
	vec2 p = (floor(UV * o) + 0.5) / o;
	float h = 1.0 - p.y;
	float x = p.x * 2.0 - 1.0;
	float t = TIME * nhanh + lech;
	float lon = texture(nhieu, vec2(lech * 0.13 + 0.31, t * 0.11)).r - 0.5;                  // lửa lúc bùng lúc lụi
	float cuon = texture(nhieu, vec2(x * 0.10 + lech, -h * 0.16 + t * 0.21)).g - 0.5;
	float cuon2 = texture(nhieu, vec2(x * 0.23 - lech, -h * 0.30 + t * 0.43)).r - 0.5;
	x -= (cuon * 1.15 + cuon2 * 0.42) * smoothstep(0.02, 0.75, h) + ngot * h * h;
	float n = texture(nhieu, vec2(x * 0.24 + lech * 0.7, -h * 0.20 + t * 0.40)).b * 0.62 + texture(nhieu, vec2(x * 0.52, -h * 0.38 + t * 0.74)).g * 0.38;
	float cao = 0.80 + lon * 0.30;
	float rong = 0.60 * pow(clamp(1.0 - h / (cao * 1.18), 0.0, 1.0), 0.72) * (0.62 + 0.38 * smoothstep(0.0, 0.16, h));
	float than = 1.0 - abs(x) / (rong + 0.001);
	float f = clamp(than, -2.0, 1.0) * 0.72 + (n - 0.50) * (0.75 + 2.3 * h) - h * 0.34 + 0.10;
	f *= smoothstep(0.0, 0.05, h) * (1.0 - smoothstep(0.86, 1.0, h)) * (1.0 - smoothstep(0.80, 1.0, abs(p.x * 2.0 - 1.0)));
	if (f <= 0.0) discard;
	float k = clamp(f * 1.12, 0.0, 1.0);
	float a = smoothstep(0.0, 0.22, f);
	a *= mix(0.72, 1.0, smoothstep(0.0, 0.14, h));                                             // sát củi lửa trong hơn
	vec3 m = mau_nhiet(k);
	ALBEDO = m * a * sang;
	ALPHA = a * mix(0.62, 0.97, smoothstep(0.08, 0.50, k));
}
