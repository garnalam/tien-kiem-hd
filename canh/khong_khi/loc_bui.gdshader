shader_type spatial;
// Bụi quanh lốc cát: INSTANCE_CUSTOM = (số riêng a, số riêng b, cỡ, loại): loại 0 = hạt cát, vụn cỏ bay xoáy theo thân; 1 = cụm bụi cuộn quanh gốc.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
#include "res://canh/khong_khi/loc_cat.gdshaderinc"
uniform vec3 sang : source_color = vec3(1.0, 0.84, 0.58);
uniform vec3 toi : source_color = vec3(0.46, 0.25, 0.13);
varying flat vec4 rieng;
varying float dam;
varying float nang;

float _bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float _nh(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(_bam(i), _bam(i + vec2(1.0, 0.0)), f.x), mix(_bam(i + vec2(0.0, 1.0)), _bam(i + vec2(1.0)), f.x), f.y); }

void vertex() {
	rieng = INSTANCE_CUSTOM;
	vec3 p; float co = rieng.z; vec2 q = VERTEX.xy; float a;
	if (rieng.w < 0.5) {
		float h = fract(rieng.x + gio_loc * (0.13 + 0.12 * rieng.y));
		a = rieng.y * TAU * 7.0 - gio_loc * mix(8.5, 4.6, h);
		p = truc(h) + vec3(cos(a), 0.0, sin(a)) * (rong(h) * (0.75 + 0.75 * rieng.x) + 0.12);
		dam = lon * smoothstep(0.0, 0.06, h) * (1.0 - smoothstep(0.65, 1.0, h)) * 0.95;
	} else {
		float d = fract(rieng.x + gio_loc * (0.28 + 0.14 * rieng.y));                 // cuộn từ gốc văng ra rồi tan
		a = rieng.y * TAU * 5.0 - gio_loc * 3.1 + d * -1.4;
		p = vec3(cos(a), 0.0, sin(a)) * (0.45 + 2.1 * d) * mix(0.4, 1.0, lon) + vec3(0.0, 0.28 + 0.75 * d, 0.0);
		co *= 0.55 + 0.9 * d;
		dam = lon * smoothstep(0.0, 0.15, d) * (1.0 - smoothstep(0.35, 1.0, d)) * 0.62;
	}
	nang = 0.5 + 0.5 * dot(vec2(cos(a), sin(a)), normalize(vec2(0.92, 0.39)));
	vec4 mv = VIEW_MATRIX * MODEL_MATRIX * vec4(p, 1.0);
	mv.xy += q * co;
	POSITION = PROJECTION_MATRIX * mv;
	VERTEX = mv.xyz;
}

void fragment() {
	float al = 1.0, s = nang;
	if (rieng.w > 0.5) {
		vec2 u = floor(UV * 16.0 + 0.5) / 16.0 - 0.5;
		float n = _nh(u * 5.0 + rieng.xy * 40.0 + vec2(0.0, gio_loc * 0.5));
		al = 1.0 - smoothstep(0.18, 0.50, length(u) + (n - 0.5) * 0.34);
		s = clamp(nang * 0.7 + 0.08 - u.y * 0.9 + (n - 0.5) * 0.5, 0.0, 1.0);
	} else {
		s = floor(fract(rieng.x * 17.0) * 4.0) / 3.6;
	}
	ALBEDO = mix(toi, sang, s);
	ALPHA = floor(al * dam * 8.0 + 0.5) / 8.0;
}
