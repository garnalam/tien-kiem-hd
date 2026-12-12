shader_type spatial;
// Như vat_the.gdshader nhưng ảnh là một dải khung nằm ngang (so_khung khung), chạy lặp theo fps.
// Lưới có UV 0..1 cho một khung.
// Màu đỉnh: r = lá cây đung đưa, g = vải phất phơ.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform int so_khung = 16;
uniform float fps = 10.0;
uniform float lech = 0.0;   // lệch pha để các vật không chạy đều nhau
varying vec2 xz;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	float g = gio(TIME);
	float dua = sin(TIME * 1.5 + w.x * 0.45 + w.z * 0.35) * 0.028 * VERTEX.y + sin(TIME * 4.1 + w.x * 2.3 + w.y * 2.9) * 0.03;
	VERTEX.x += dua * g * COLOR.r;
	VERTEX.y += sin(TIME * 3.3 + w.x * 2.9 + w.z * 2.1) * 0.018 * g * COLOR.r;
	VERTEX.z += (0.12 + sin(TIME * 2.6 + w.x * 2.4) * 0.16) * g * COLOR.g;
	VERTEX.x += sin(TIME * 1.9 + w.x) * 0.06 * g * COLOR.g;
}

void fragment() {
	float k = mod(floor(TIME * fps + lech), float(so_khung));
	vec4 c = texture(anh, vec2((clamp(UV.x, 0.001, 0.999) + k) / float(so_khung), UV.y));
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
	ALBEDO = c.rgb * may(xz, TIME);
	ALPHA = a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
}
