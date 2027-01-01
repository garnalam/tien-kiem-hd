shader_type spatial;
// Viền tối mảnh quanh cây rìu đá khổng lồ cho tách khỏi nền.
render_mode cull_front, unshaded, shadows_disabled;
instance uniform float hien = 99.0;
instance uniform float tan = 0.0;
varying vec3 cho_;
float hat_(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
void vertex() { cho_ = VERTEX; VERTEX += normalize(NORMAL + normalize(vec3(0.0, VERTEX.yz) + 0.0001) * 0.6) * 0.055; }
void fragment() {
	float a = hat_(floor(cho_ * 3.0)) * 0.7 + hat_(floor(cho_ * 12.0)) * 0.3;
	if (cho_.x > hien - a * 1.3 || a < tan) { discard; }
	ALBEDO = vec3(0.012, 0.011, 0.012);
}
