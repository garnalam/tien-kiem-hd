shader_type spatial;
// Cổ thụ và tán lá lớn: như vat_the.gdshader, thêm "mo": nhân vật đi vào phía sau cây (trong thành) thì
// phần trên cao thưa dần để không che sân. Bóng đổ xuống đất vẫn giữ nguyên.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform float mo : hint_range(0.0, 1.0) = 0.0;
/// Từ độ cao này trở lên thì bắt đầu thưa (hết hẳn ở cao_mo + 2.4).
uniform float cao_mo = 2.6;
varying vec2 xz;
varying float cao;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	cao = w.y;
	float g = gio(TIME);
	float dua = sin(TIME * 1.5 + w.x * 0.45 + w.z * 0.35) * 0.22 + sin(TIME * 4.1 + w.x * 2.3 + w.y * 2.9) * 0.05;
	VERTEX.x += dua * g * COLOR.r;
	VERTEX.y += sin(TIME * 3.3 + w.x * 2.9 + w.z * 2.1) * 0.03 * g * COLOR.r;
	VERTEX.z += (0.12 + sin(TIME * 2.6 + w.x * 2.4) * 0.16) * g * COLOR.g;
}

void fragment() {
	vec4 c = texture(anh, UV);
	float a = c.a;
	if (!IN_SHADOW_PASS) {
		ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
		float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
		vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
		if (VERTEX.z > nv.z + 1.4) {
			float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
			if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) a = 0.0;
		}
		if (mo * smoothstep(cao_mo, cao_mo + 2.4, cao) * 1.05 > nguong) a = 0.0;
	}
	ALBEDO = c.rgb * may(xz, TIME);
	ALPHA = a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
}
