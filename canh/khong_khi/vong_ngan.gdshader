shader_type spatial;
// Vòng sóng tiếng ngân trên miệng chum: ba vòng mảnh nối nhau nở ra rồi nhạt dần, nét vuông điểm ảnh.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
uniform vec3 mau = vec3(1.0, 0.92, 0.7);
uniform float t = 0.0;

void fragment() {
	vec2 p = ((floor(UV * 72.0) + 0.5) / 72.0 - 0.5) * 2.0;
	float r = length(p);
	float v = 0.0;
	for (int i = 0; i < 3; i++) {
		float q = t - float(i) * 0.26;
		if (q > 0.02 && q < 1.0) {
			v = max(v, (1.0 - q) * step(abs(r - 0.14 - q * 0.82), 0.020));
		}
	}
	ALBEDO = mau;
	ALPHA = v * 0.9;
}
