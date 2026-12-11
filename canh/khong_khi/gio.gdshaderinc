// Dùng chung: gió giật và bóng mây trôi, để lá, hoa và mặt đất cùng nhịp.
float gio(float t) {
	return 0.75 + 0.35 * sin(t * 0.37) + 0.2 * sin(t * 0.91 + 1.7);
}

float _bam(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

float _nhieu(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(_bam(i), _bam(i + vec2(1.0, 0.0)), f.x),
			mix(_bam(i + vec2(0.0, 1.0)), _bam(i + vec2(1.0, 1.0)), f.x), f.y);
}

// 1 = nắng, nhỏ hơn 1 = dưới bóng mây
float may(vec2 xz, float t) {
	vec2 p = xz * 0.085 - vec2(t * 0.05, t * 0.018);
	float n = _nhieu(p) * 0.68 + _nhieu(p * 2.3 + 7.0) * 0.32;
	return mix(1.0, 0.62, smoothstep(0.46, 0.64, n));
}
