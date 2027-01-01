shader_type spatial;
// Lớp nhựa phủ đúng theo hình con quái (next_pass của hinh.gdshader): mép trên gợn, mép dưới chảy thành từng dòng, vẫn thấy nét con quái bên dưới.
render_mode unshaded, cull_disabled, shadows_disabled;
#include "res://chien_dau/san.gdshaderinc"
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 mau_rieng[16];
instance uniform float dat = 0.0;
uniform float chan = 0.0;    // chân ở độ cao nào (m)
uniform float cao = 2.0;
uniform float o_h = 0.02;    // một điểm ảnh bằng bao nhiêu phần chiều cao
uniform float tren = 0.0;    // nhựa phủ từ đây (phần chiều cao)...
uniform float duoi = 0.0;    // ...xuống tới đây
uniform float an = 0.0;      // 0: phủ kín; >0: ăn thủng lỗ chỗ, 1 = hết
uniform float gio = 0.0;
float hat(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float min_(vec2 p) { vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hat(i), hat(i + vec2(1, 0)), f.x), mix(hat(i + vec2(0, 1)), hat(i + vec2(1, 1)), f.x), f.y); }
float a_(vec2 o) { return texelFetch(anh, ivec2(o), 0).a; }
void fragment() {
	vec2 o = floor(UV * vec2(textureSize(anh, 0)));
	vec4 c = texelFetch(anh, ivec2(o), 0);
	vec3 cho = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float h = (cho.y - chan) / cao;
	float cot = floor(o.x / 5.0);
	float fx = abs(mod(o.x, 5.0) - 2.0);
	float dong = hat(vec2(cot, 3.0));
	float day = duoi - (0.03 + 0.17 * dong * dong) * (0.7 + 0.3 * sin(gio * 2.0 + dong * 6.0)) + fx * fx * 0.6 * o_h;
	float dinh = tren + (sin(o.x * 0.32 + gio * 5.0) + sin(o.x * 0.13 - gio * 3.0)) * 1.3 * o_h;
	if (c.a < 0.5 || h > dinh || h < day) { discard; }
	float sang = dot(pow(max(c.rgb, vec3(0.0)), vec3(0.4545)), vec3(0.3, 0.6, 0.1));
	int m = sang < 0.13 ? 5 : sang < 0.24 ? 4 : sang < 0.50 ? 3 : sang < 0.75 ? 2 : 1;
	// mép trên của mọi khối bắt sáng, mép dưới và hai bên tối: nhìn ra lớp nhựa dày
	if (a_(o + vec2(0, 1)) < 0.5 || a_(o + vec2(1, 0)) < 0.5) { m = 5; }
	else if (a_(o - vec2(0, 1)) < 0.5) { m = 2; }
	else if (a_(o - vec2(0, 2)) < 0.5) { m = 1; }
	else if (a_(o - vec2(0, 3)) < 0.5) { m = 2; }
	float d = (h - day) / o_h;
	if (d < 1.3) { m = 5; } else if (d < 5.0 && fx < 1.5) { m = d < 3.4 ? 2 : 1; } else if (d < 7.0 && fx < 1.5) { m = 2; }
	if ((dinh - h) / o_h < 1.2) { m = 1; }
	// vệt bóng loáng trượt dần xuống
	float loang = fract((o.y + o.x * 0.5) / 34.0 - gio * 0.9 + 0.3 * min_(o / 7.0));
	if (loang < 0.07 && m > 1 && m < 5) { m -= 1; }
	if (an > 0.0) {
		float n = min_(o / 9.0 + vec2(0.0, gio * 0.35)) * 0.8 + min_(o / 4.0 + 7.0) * 0.2;
		float e = n - an;
		if (e < 0.0) { discard; }
		if (e < 0.03) { m = 1; } else if (e < 0.08) { m = 2; }
	}
	ALBEDO = mau_rieng[m];
	vec3 v = noi_len_san(VERTEX * 0.9985, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
