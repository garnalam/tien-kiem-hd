shader_type spatial;
// Nốt nhạc tạc bằng đá (bản phác phái Đàn): khối thật, ăn nắng, đổ bóng như đá trong map; khe nứt hực sáng khi đàn gảy.
render_mode cull_disabled, specular_disabled;
uniform sampler2D anh : source_color, filter_nearest;      // vân đá của map (riu_van_da.png)
uniform vec3 sac : source_color = vec3(0.80, 0.76, 0.70);
uniform vec3 mau_khe : source_color = vec3(1.0, 0.55, 0.16);
uniform float khe_toi = 0.38;      // khe lúc chưa sáng tối tới đâu
uniform float doc_truc = 0.0;      // 1: khối dài theo trục Z (cánh tay), khe nứt trải theo cả bề dài
uniform float bu = 0.0;      // bù sáng cho phía khuất nắng
instance uniform float sang = 0.0;
instance uniform float nong = 0.0;
varying vec3 cho_;
varying vec3 ng_;
vec2 hat2(vec2 p) { return fract(sin(vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)))) * 43758.5453); }
void vertex() { cho_ = VERTEX; ng_ = NORMAL; }
void fragment() {
	vec2 c2 = doc_truc > 0.5 && abs(ng_.z) < 0.6 ? vec2(cho_.x + cho_.y, cho_.z) : cho_.xy;
	vec2 p = (floor(c2 / 0.0366667) + 0.5) * 0.0366667 * 1.9 + 40.0;
	vec2 o = floor(p); float a = 9.0; float b = 9.0;
	for (int j = -1; j <= 1; j++) { for (int i = -1; i <= 1; i++) {
		vec2 g = o + vec2(float(i), float(j)); float d = length(p - g - hat2(g));
		if (d < a) { b = a; a = d; } else if (d < b) { b = d; }
	} }
	float khe = step(b - a, 0.055);
	// hông khối: trải vân theo bề dày, khỏi kéo thành sọc như thớ gỗ
	vec2 uv = abs(ng_.z) < 0.62 ? (vec2(180.0, 218.0) + floor(vec2(cho_.x + cho_.y, cho_.z) / 0.0366667) + 0.5) / vec2(512.0, 280.0) : UV;
	vec3 m = texture(anh, uv).rgb * sac * COLOR.r;
	ALBEDO = mix(m, m * khe_toi, khe);
	EMISSION = m * bu + mau_khe * khe * sang * 1.5 + vec3(1.0, 0.95, 0.85) * nong;
	ROUGHNESS = 1.0;
}
