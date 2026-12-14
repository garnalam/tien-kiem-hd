shader_type canvas_item;
// Nền màn tiêu đề sống động: cây đào lay gió, mây trôi, mặt hồ lăn tăn, cực quang uốn lượn,
// sao lấp lánh, ấn ngũ hành sáng dần và có vệt sáng chạy quanh vòng. Toạ độ theo ảnh gốc 1672x941.

uniform sampler2D mat_na_gan : filter_linear;   // trắng = cây đào, vách đá gần (lay gió)
uniform vec2 co = vec2(1672.0, 941.0);
uniform vec2 tam_an = vec2(838.0, 150.0);        // tâm ấn ngũ hành
uniform float ban_kinh_an = 150.0;

float bam(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }

float song(vec2 p, float t) {
	return sin(p.x * 0.013 + t * 0.7) * 0.6 + sin(p.y * 0.021 - t * 0.5 + p.x * 0.004) * 0.4;
}

void fragment() {
	vec2 p = UV * co;
	float t = TIME;
	vec2 lech = vec2(0.0);

	// 1. cây đào lay gió (theo mặt nạ), gió mạnh dần rồi lặng
	float gan = texture(mat_na_gan, UV).r;
	float gio = 0.6 + 0.4 * sin(t * 0.45);
	lech.x += gan * gio * (sin(t * 1.6 + p.y * 0.012 + p.x * 0.006) * 1.8 + sin(t * 3.1 + p.x * 0.03) * 0.5);
	lech.y += gan * gio * sin(t * 1.3 + p.x * 0.01) * 0.8;

	// 2. biển mây phía dưới trôi chậm sang phải, cuộn nhẹ
	float may = smoothstep(600.0, 760.0, p.y) * (1.0 - gan);
	lech.x += may * (song(p, t) * 2.2 - 1.0);
	lech.y += may * sin(p.x * 0.017 + t * 0.9) * 0.9;

	// 3. mặt hồ giữa lăn tăn
	vec2 dh = (p - vec2(840.0, 600.0)) / vec2(400.0, 95.0);
	float ho = (1.0 - smoothstep(0.7, 1.0, length(dh))) * (1.0 - gan);
	lech.x += ho * sin(p.y * 0.9 + t * 2.4) * 0.9;

	// 4. cực quang góc trên phải uốn lượn
	vec2 dq = (p - vec2(1420.0, 80.0)) / vec2(300.0, 140.0);
	float cq = 1.0 - smoothstep(0.6, 1.0, length(dq));
	lech.x += cq * sin(p.y * 0.035 + t * 0.9) * 5.0;
	lech.y += cq * sin(p.x * 0.02 + t * 0.6) * 2.0;

	vec4 c = texture(TEXTURE, UV - lech * TEXTURE_PIXEL_SIZE);
	float sang = dot(c.rgb, vec3(0.299, 0.587, 0.114));

	// cực quang sáng tối như dải lụa
	float xanh = clamp((c.g - c.r) * 3.0, 0.0, 1.0);
	c.rgb += cq * xanh * c.rgb * (0.35 + 0.35 * sin(t * 1.2 + p.x * 0.02 - p.y * 0.01));

	// sao trên trời lấp lánh
	float troi = 1.0 - smoothstep(180.0, 320.0, p.y);
	vec2 o = floor(p / 3.0);
	float nhap = 0.5 + 0.5 * sin(t * (1.5 + bam(o) * 3.0) + bam(o + 7.0) * 6.28);
	float sao = smoothstep(0.72, 0.9, sang) * troi * (1.0 - gan);
	c.rgb *= 1.0 + sao * (nhap * 0.9 - 0.35);

	// hồ: đốm sáng lấp lánh trên mặt nước
	vec2 o2 = floor(p / 4.0);
	float lap = step(0.985, bam(o2 + floor(t * 3.0)));
	c.rgb += ho * lap * smoothstep(0.45, 0.8, sang) * 0.45;

	// ấn ngũ hành: thở sáng + vệt sáng chạy quanh vòng
	vec2 da = p - tam_an;
	float r = length(da) / ban_kinh_an;
	float an = 1.0 - smoothstep(0.95, 1.12, r);
	// chỉ nét vẽ của ấn (sáng hơn hẳn trời xung quanh), không phải nền trời sáng gần mặt trời
	vec2 px = TEXTURE_PIXEL_SIZE * 4.0;
	float xq = 0.0;
	xq += dot(texture(TEXTURE, UV + vec2(px.x, 0.0)).rgb, vec3(0.299, 0.587, 0.114));
	xq += dot(texture(TEXTURE, UV - vec2(px.x, 0.0)).rgb, vec3(0.299, 0.587, 0.114));
	xq += dot(texture(TEXTURE, UV + vec2(0.0, px.y)).rgb, vec3(0.299, 0.587, 0.114));
	xq += dot(texture(TEXTURE, UV - vec2(0.0, px.y)).rgb, vec3(0.299, 0.587, 0.114));
	float la_net = smoothstep(0.03, 0.09, sang - xq * 0.25);
	float net = smoothstep(0.45, 0.7, sang) * an * la_net;
	float goc = atan(da.y, da.x);
	float vet = pow(max(0.0, cos(goc - t * 0.9)), 18.0) * smoothstep(0.84, 0.9, r) * (1.0 - smoothstep(0.98, 1.03, r)) * la_net;
	float tho = 0.25 + 0.2 * sin(t * 1.4);
	c.rgb += net * c.rgb * tho + vet * net * vec3(1.0, 0.9, 0.6) * 0.9;

	// mặt trời lặn thở sáng
	float mt = 1.0 - smoothstep(0.0, 120.0, length(p - vec2(838.0, 338.0)));
	c.rgb += mt * vec3(1.0, 0.75, 0.45) * (0.08 + 0.06 * sin(t * 0.8));

	COLOR = c;
}
