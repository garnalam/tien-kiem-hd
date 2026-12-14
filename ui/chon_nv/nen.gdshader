shader_type canvas_item;
// Nền màn chọn nhân vật: đại điện ban đêm (gen_ai/ui/chon_nv/nen2_dien_0.png, 640x360, phóng x2).
// Cờ 5 hệ bay nhẹ, khói hương uốn lên, nến lập loè, sao trong cửa trăng nhấp nháy,
// sàn bóng gợn, bệ đá và cửa trăng ánh màu hệ đang chọn. Mọi toạ độ tính trong ảnh 640x360.
uniform vec3 mau_he = vec3(1.0, 0.85, 0.35);
uniform float doi = 0.0;   // loé khi đổi nhân vật (1 -> 0)

float bam(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }

float hop(vec2 p, vec4 r) { // r = x0, y0, x1, y1
	return step(r.x, p.x) * step(p.x, r.z) * step(r.y, p.y) * step(p.y, r.w);
}

void fragment() {
	vec2 p = UV * vec2(640.0, 360.0);
	float t = TIME;
	vec2 lech = vec2(0.0);
	// cờ: đuôi cờ đung đưa, đầu cờ đứng yên
	float co = hop(p, vec4(0.0, 0.0, 196.0, 222.0));
	lech.x += co * sin(t * 1.3 + p.x * 0.06 + p.y * 0.015) * smoothstep(20.0, 215.0, p.y) * 1.6;
	// bóng cờ dưới sàn gợn theo
	float bong_co = hop(p, vec4(0.0, 262.0, 196.0, 360.0));
	lech.x += bong_co * sin(p.y * 0.7 + t * 2.0) * 1.2;
	// khói hương ba lư
	float khoi = hop(p, vec4(226.0, 178.0, 246.0, 210.0)) + hop(p, vec4(393.0, 172.0, 413.0, 205.0)) + hop(p, vec4(456.0, 240.0, 478.0, 292.0));
	lech.x += khoi * sin(p.y * 0.45 - t * 3.0) * 1.4;
	lech.y += khoi * (fract(t * 0.8) - 0.5) * 2.0;
	// sàn bóng trước bệ gợn nhẹ
	float san = smoothstep(305.0, 315.0, p.y);
	lech.x += san * sin(p.y * 0.9 + t * 1.6) * 0.6;
	vec4 c = texture(TEXTURE, UV - lech * TEXTURE_PIXEL_SIZE);
	float sang = dot(c.rgb, vec3(0.299, 0.587, 0.114));
	// cửa trăng: sao nhấp nháy, kính ánh màu hệ
	float cua = 1.0 - smoothstep(86.0, 92.0, length(p - vec2(320.0, 116.0)));
	float sao = cua * step(0.55, sang) * step(0.5, bam(floor(p) + floor(t * 3.0)));
	c.rgb += sao * 0.45;
	c.rgb += cua * mau_he * (0.06 + 0.03 * sin(t * 1.4) + doi * 0.35);
	// bệ đá: vòng khắc sáng lan ra theo màu hệ
	vec2 db = (p - vec2(320.0, 267.0)) / vec2(116.0, 38.0);
	float rb = length(db);
	float be = (1.0 - smoothstep(0.92, 1.02, rb)) * smoothstep(0.32, 0.6, sang);
	float song = 0.5 + 0.5 * sin(rb * 14.0 - t * 2.4);
	c.rgb += be * mau_he * (0.12 + 0.22 * song + doi * 0.7);
	// quầng sáng mờ trên mặt bệ
	c.rgb += mau_he * (1.0 - smoothstep(0.0, 1.1, rb)) * (0.05 + doi * 0.25);
	// nến lập loè
	vec2 nen[7] = vec2[](vec2(211.0, 225.0), vec2(217.0, 230.0), vec2(249.0, 228.0), vec2(418.0, 222.0),
		vec2(443.0, 308.0), vec2(493.0, 315.0), vec2(502.0, 305.0));
	float lua = 0.0;
	for (int i = 0; i < 7; i++) {
		float rung = 0.75 + 0.25 * sin(t * (9.0 + float(i)) + float(i) * 2.1) * sin(t * 4.3 + float(i));
		lua += (1.0 - smoothstep(0.0, 22.0, length(p - nen[i]))) * rung;
	}
	c.rgb += lua * vec3(1.0, 0.62, 0.28) * 0.16;
	COLOR = c;
}
