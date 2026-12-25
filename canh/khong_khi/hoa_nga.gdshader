shader_type spatial;
// Biển hoa: từng khóm lay nhẹ, sóng gió đi từ tây sang đông tới đâu thì ngả rạp và hắt sáng tới đó. COLOR.r = độ mềm (0 gốc, 1 ngọn).
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
#include "res://canh/khong_khi/song_gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform float rap = 0.50;
uniform float sang = 0.30;
varying vec2 xz;
varying float gon;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	gon = song_gio(vec2(-w.x, w.z), TIME) * COLOR.r;
	float k = COLOR.r * (0.08 + sin(TIME * 1.7 + w.x * 0.9 + w.z * 0.7) * 0.07) + gon * rap;
	VERTEX.x += k;
	VERTEX.y -= k * k * 0.30;
}

void fragment() {
	vec4 c = texture(anh, UV);
	float a = c.a;
	vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
	if (VERTEX.z > nv.z + 0.5) {
		float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
		ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
		float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
		if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) a = 0.0;
	}
	ALBEDO = c.rgb * may(xz, TIME) * (1.0 + gon * sang);
	ALPHA = a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
}
