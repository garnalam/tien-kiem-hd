// Sóng biển dùng chung cho mặt nước, cá, vật nổi. Bản GDScript giống hệt: canh/mat_bien.gd.
const vec2 GIO = vec2(0.77, 0.64);
uniform float t = 0.0;
uniform float he_song = 1.0;

// vũng phía nam kín gió thì sóng nhỏ, ra khơi thì lớn dần
float do_song(float z) {
	return he_song * mix(1.35, 0.35, smoothstep(-24.0, 14.0, z));
}

float cao_song(vec2 p, float g) {
	return do_song(p.y) * (0.085 * sin(dot(p, vec2(0.34, 0.50)) - g * 1.25) + 0.055 * sin(dot(p, vec2(-0.42, 0.72)) - g * 1.62 + 1.0) + 0.032 * sin(dot(p, vec2(0.98, 0.55)) - g * 2.2 + 2.0));
}

vec2 doc_song(vec2 p, float g) {
	return do_song(p.y) * (0.085 * vec2(0.34, 0.50) * cos(dot(p, vec2(0.34, 0.50)) - g * 1.25) + 0.055 * vec2(-0.42, 0.72) * cos(dot(p, vec2(-0.42, 0.72)) - g * 1.62 + 1.0) + 0.032 * vec2(0.98, 0.55) * cos(dot(p, vec2(0.98, 0.55)) - g * 2.2 + 2.0));
}
