// Dáng cột lốc cát, dùng chung cho thân cột và hạt bụi: gốc thắt, càng lên càng loe, thân uốn và ngả về phía sau hướng đi.
uniform float gio_loc = 0.0;       // đồng hồ riêng của lốc
uniform float lon = 1.0;           // 0..1: đang nổi lên / tan đi
uniform float cao_cot = 7.8;
uniform vec2 nga_sau = vec2(0.0);  // ngả ngược hướng đi (x, z)

float rong(float h) {
	return (0.30 + 1.75 * pow(h, 1.3)) * (1.0 + 0.13 * sin(h * 8.0 - gio_loc * 2.6)) * mix(0.55, 1.0, lon);
}

vec3 truc(float h) {
	float s = 0.55 * h;
	return vec3(sin(gio_loc * 1.25 + h * 3.4) * s + nga_sau.x * h * h, h * cao_cot * mix(0.25, 1.0, lon), cos(gio_loc * 0.95 + h * 2.8) * s * 0.6 + nga_sau.y * h * h);
}
