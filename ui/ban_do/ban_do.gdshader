shader_type canvas_item;
// Bản đồ thế giới (giấy cổ): nước lăn tăn, dung nham chập chờn, sương tím trôi trên Hắc Vực,
// vùng đang rê chuột sáng lên và viền vàng nhấp nháy, các vùng khác tối đi.
// vung: mặt nạ vùng (kênh R = số vùng * 32, 0 = giấy).

uniform sampler2D vung : filter_nearest;
uniform int chon = 0;
uniform float sang = 0.0;      // 0..1, mờ dần khi đổi vùng

int so_vung(vec2 uv) {
	return int(texture(vung, uv).r * 255.0 / 32.0 + 0.5);
}

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	vec2 px = TEXTURE_PIXEL_SIZE;
	vec2 p = floor(UV / px);
	int v = so_vung(UV);
	// nước: điểm ảnh xanh lam lăn tăn theo sóng chéo
	float xanh = step(c.r + 0.1, c.b) * step(c.g, c.b + 0.04);
	c.rgb += xanh * 0.07 * sin(TIME * 2.2 + p.x * 0.35 + p.y * 0.55);
	// dung nham, đèn đỏ: chập chờn
	float lua = step(0.72, c.r) * step(c.g, 0.42) * step(c.b, 0.3);
	c.rgb += lua * vec3(0.16, 0.06, 0.0) * (0.5 + 0.5 * sin(TIME * 6.0 + p.x * 0.7));
	// sương tím trôi trên Hắc Vực
	if (v == 7) {
		float n = sin(p.x * 0.07 + TIME * 0.6) * sin(p.y * 0.1 - TIME * 0.45) + 0.4 * sin((p.x + p.y) * 0.05 + TIME);
		c.rgb = mix(c.rgb, vec3(0.42, 0.24, 0.58), 0.14 * clamp(0.5 + 0.5 * n, 0.0, 1.0));
	}
	// vùng đang chọn
	if (chon > 0 && sang > 0.0) {
		float k = 1.0;
		if (v == chon) {
			k = 1.12 + 0.05 * sin(TIME * 4.0);
		} else if (v > 0) {
			k = 0.8;
		} else {
			k = 0.9;
		}
		c.rgb *= mix(1.0, k, sang);
		if (v == chon) {
			bool bien = so_vung(UV + vec2(px.x, 0.0)) != chon || so_vung(UV - vec2(px.x, 0.0)) != chon
					|| so_vung(UV + vec2(0.0, px.y)) != chon || so_vung(UV - vec2(0.0, px.y)) != chon;
			if (bien) {
				c.rgb = mix(c.rgb, vec3(1.0, 0.86, 0.42), sang * (0.65 + 0.3 * sin(TIME * 5.0 + p.x * 0.2)));
			}
		}
	}
	COLOR = c;
}
