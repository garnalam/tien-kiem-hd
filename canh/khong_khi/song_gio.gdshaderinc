// Sóng gió lùa trên cỏ, dùng sau gio.gdshaderinc: từng dải dài chạy từ đông sang tây, chỗ mạnh chỗ yếu. 0 = lặng, 1 = đỉnh gió.
float song_gio(vec2 p, float t) {
	float lech = (_nhieu(p * vec2(0.09, 0.16) + vec2(t * 0.12, 3.0)) - 0.5) * 7.0;
	float s = sin((p.x + lech) * 0.42 + p.y * 0.13 + t * 2.1);
	return smoothstep(0.35, 1.0, s) * smoothstep(0.30, 0.62, _nhieu(p * vec2(0.05, 0.11) + vec2(t * 0.22, 9.0)));
}
