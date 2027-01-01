shader_type spatial;
// Cây rìu đá khổng lồ: ăn nắng, đổ bóng. hien: đã tụ tới đâu dọc theo cán (m); tan: vỡ vụn dần.
render_mode cull_disabled, specular_disabled;
uniform sampler2D anh : source_color, filter_nearest;
instance uniform float hien = 99.0;
instance uniform float tan = 0.0;
varying vec3 cho_;
float hat_(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
void vertex() { cho_ = VERTEX; }
void fragment() {
	float a = hat_(floor(cho_ * 3.0)) * 0.7 + hat_(floor(cho_ * 12.0)) * 0.3;
	if (cho_.x > hien - a * 1.3 || a < tan) { discard; }
	ALBEDO = texture(anh, UV).rgb * COLOR.rgb;
	ROUGHNESS = 1.0;
}
