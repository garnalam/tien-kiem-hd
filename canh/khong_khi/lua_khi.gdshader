shader_type spatial;
// Lửa khí cháy từ khe đất (Biển Lửa): bảng 8 khung x 2 hàng, hàng 0 lửa cao, hàng 1 lửa thấp. INSTANCE_CUSTOM = (lệch nhịp, sáng tối, 0, 0).
// muc 0..1: 0 = lửa hạ sát đất, 1 = phồng cao hết cỡ (canh/lua_tho.gd đặt theo nhịp thở). muc = -1: từng ngọn tự phồng xẹp (lửa dưới khe sâu).
render_mode unshaded, cull_disabled, shadows_disabled, fog_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform float muc = -1.0;
uniform vec3 mau = vec3(1.0, 0.84, 0.62);
varying float hang;
varying float khung;
varying float sang;

void vertex() {
	float p = INSTANCE_CUSTOM.x;
	float m = muc < 0.0 ? 0.62 + 0.38 * sin(TIME * 1.1 + p * TAU) : muc;
	hang = m >= 0.5 ? 0.0 : 1.0;
	float cao = m >= 0.5 ? mix(0.70, 1.0, (m - 0.5) * 2.0) : mix(0.80, 1.45, m * 2.0);
	VERTEX.y *= cao;
	khung = mod(floor(TIME * mix(8.0, 11.0, clamp(m, 0.0, 1.0)) + p * 8.0), 8.0);
	sang = INSTANCE_CUSTOM.y;
}

void fragment() {
	vec4 c = texture(anh, vec2((UV.x + floor(khung + 0.5)) / 8.0, (UV.y + floor(hang + 0.5)) / 2.0));
	if (c.a < 0.5) discard;
	ALBEDO = c.rgb * mau * sang;
}
