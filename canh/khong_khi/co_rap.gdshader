shader_type spatial;
// Cỏ, bụi, thông trên cao nguyên gió: luôn ngả về tây, sóng gió đi tới đâu rạp thêm tới đó. COLOR.r = độ mềm (0 gốc, 1 ngọn). COLOR.g = vải cờ (0 chỗ buộc, tăng dần xuống đuôi).
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
#include "res://canh/khong_khi/song_gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
// nga: ngả sẵn; rap: rạp thêm khi sóng gió qua; sang: ngọn cỏ hắt sáng
uniform float nga = 0.45;
uniform float rap = 0.55;
uniform float sang = 0.22;
varying vec2 xz;
varying float gon;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	gon = song_gio(w.xz, TIME) * COLOR.r;
	float run = sin(TIME * 7.3 + w.x * 1.9 + w.z * 1.3) * 0.05 + sin(TIME * 2.2 + w.x * 0.6 + w.z * 0.4) * 0.06;
	float k = COLOR.r * (nga + run) + gon * rap;
	VERTEX.x -= k;
	VERTEX.y -= k * k * 0.28;
	// cờ treo dọc: đuôi vải tạt về tây, gió lùa tới thì tạt xa hơn, mặt vải gợn từ trên xuống
	float day_vai = COLOR.g * (0.55 + 0.75 * song_gio(w.xz, TIME) + 0.10 * sin(TIME * 5.3 + w.y * 1.7));
	VERTEX.x -= day_vai;
	VERTEX.y += day_vai * day_vai * 0.22;
	VERTEX.z += COLOR.g * 0.16 * sin(TIME * 6.1 + w.y * 2.6 + w.x);
}

void fragment() {
	vec4 c = texture(anh, UV);
	float a = c.a;
	if (!IN_SHADOW_PASS) {
		vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
		if (VERTEX.z > nv.z + 1.4) {
			float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
			ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
			float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
			if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) a = 0.0;
		}
	}
	ALBEDO = c.rgb * may(xz, TIME) * (1.0 + gon * sang);
	ALPHA = a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
}
