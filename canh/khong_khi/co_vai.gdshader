shader_type spatial;
// Vải buộc trên cọc bay theo gió. UV.x = 0 ở cọc, 1 ở đuôi; UV.y = 0 mép trên, 1 mép dưới. INSTANCE_CUSTOM = (lệch nhịp, cỡ, sáng tối, 0).
// Tấm vải được trải dần từ cọc ra theo hướng tại từng khúc, nên gợn sóng mà không bị giãn dài ra như cao su.
render_mode cull_disabled, specular_disabled;
#include "res://canh/khong_khi/gio.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
uniform float dai = 2.1;
uniform float rong = 0.80;
/// Gió thổi về đâu: 1 = sang đông, -1 = sang tây.
uniform float chieu = -1.0;
const int KHUC = 14;
varying vec3 phap;
varying vec2 xz;
varying float nhat;

void vertex() {
	vec3 goc = (MODEL_MATRIX * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
	float ph = INSTANCE_CUSTOM.x * TAU, t = TIME;
	float den = t - goc.x * 0.10 * chieu;                                             // cơn gió đi qua từng cọc một
	float g = clamp(0.70 + 0.26 * sin(den * 0.83) + 0.20 * sin(den * 1.93 + 1.3) + 0.10 * sin(t * 3.7 + ph), 0.22, 1.08);
	float u = UV.x, v = UV.y, ds = u / float(KHUC);
	vec3 p = vec3(0.0), huong = vec3(chieu, 0.0, 0.0);
	float th = 0.0, be = 0.0;
	for (int i = 0; i < KHUC; i++) {
		float s = (float(i) + 0.5) * ds;
		float bien = pow(s, 0.55) * mix(0.55, 1.0, g);
		th = bien * (0.82 * sin(s * 7.2 - t * 8.6 + v * 1.1 + ph) + 0.36 * sin(s * 13.5 - t * 14.3 + v * 2.3 + ph * 2.0)) + 0.22 * sin(t * 0.9 + ph) * s + 0.10;
		be = smoothstep(0.0, 0.55, s) * mix(1.15, 0.10, smoothstep(0.2, 0.95, g)) + s * 0.24 * sin(s * 5.2 - t * 6.9 + 0.8 + ph);
		huong = vec3(cos(be) * cos(th) * chieu, -sin(be), cos(be) * sin(th));
		p += huong * ds * dai;
	}
	float b2 = be * 0.8;
	vec3 len = vec3(sin(b2) * cos(th) * chieu, cos(b2), sin(b2) * sin(th));
	float w = rong * mix(1.0, 0.80, u);
	p += len * (0.5 - v) * w;
	p.z += (v - 0.35) * u * 0.12 * sin(u * 9.0 - t * 11.0 + ph);                      // mép dưới vẫy trễ hơn mép trên
	VERTEX = p * INSTANCE_CUSTOM.y;
	phap = normalize(cross(huong, len));
	xz = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xz;
	nhat = INSTANCE_CUSTOM.z;
}

void fragment() {
	vec4 c = texture(anh, UV);
	float a = c.a;
	if (!IN_SHADOW_PASS) {                                                            // che nhân vật thì thưa đi, như vat_the.gdshader
		vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
		if (VERTEX.z > nv.z + 1.4) {
			float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
			ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
			float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
			if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) a = 0.0;
		}
	}
	vec3 n = normalize(phap);
	vec3 nhin = (INV_VIEW_MATRIX * vec4(VIEW, 0.0)).xyz;
	if (dot(n, nhin) < 0.0) n = -n;                                                   // mặt đang ngoảnh về máy quay
	float nang = dot(n, normalize(vec3(0.43, 0.62, 0.55)));
	float s = nang > 0.0 ? nang : -nang * 0.45;                                       // nắng ở mặt kia thì vải mỏng hắt sáng qua
	s = floor(smoothstep(0.12, 0.86, s) * 5.0 + 0.5) / 5.0;
	vec3 mau = c.rgb * mix(vec3(0.38, 0.30, 0.38), vec3(1.08, 1.05, 1.0), s);
	if (nang < 0.0) mau *= vec3(1.12, 0.92, 0.80);
	ALBEDO = mau * may(xz, TIME) * nhat;
	ALPHA = a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 0.75, 0.66, 0.0)).xyz);
}
