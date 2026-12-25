shader_type spatial;
// Dải vải, lá cờ căng ngang bay sang tây: gốc buộc ở cột (UV2 không dùng; COLOR.r = 0 ở cột, 1 ở đuôi), sóng chạy dần ra đuôi.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
varying vec2 xz;
varying float doc;

void vertex() {
	vec3 w0 = (MODEL_MATRIX * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	xz = w.xz;
	float u = COLOR.r;
	float pha = w0.x * 1.7 + w0.z * 0.9 + COLOR.g * 5.0;
	float g = 0.80 + 0.35 * sin(TIME * 0.6 + pha) + 0.15 * sin(TIME * 1.7 + pha);
	float t = TIME * 6.2 + pha;
	float k = u * 9.5 - t;
	VERTEX.y += (sin(k) * 0.42 + sin(k * 1.9 + 1.0) * 0.14) * u * g - u * u * (1.0 - clamp(g, 0.0, 1.0)) * 1.6;
	VERTEX.z += cos(k * 0.8) * 0.45 * u * g;
	VERTEX.x += u * u * (1.0 - clamp(g, 0.0, 1.0)) * 0.9;
	doc = cos(k) * u * g;
}

void fragment() {
	vec4 c = texture(anh, UV);
	// sườn sóng ngửa lên thì sáng, úp xuống thì tối
	float s = floor(clamp(doc, -1.0, 1.0) * 3.0 + 0.5) / 3.0;
	ALBEDO = c.rgb * may(xz, TIME) * (1.0 - s * 0.20);
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 0.75, 0.66, 0.0)).xyz);
}
