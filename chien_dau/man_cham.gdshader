shader_type canvas_item;
// Viền xanh tối quanh màn hình lúc thời gian chậm lại.
uniform float luc = 0.0;

void fragment() {
	float xa = length((UV - 0.5) * vec2(1.0, 0.85));
	COLOR = vec4(0.02, 0.07, 0.2, smoothstep(0.28, 0.68, xa) * 0.75 * luc);
}
