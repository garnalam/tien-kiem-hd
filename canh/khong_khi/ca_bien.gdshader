shader_type spatial;
// Cá biển 3D: thân uốn theo nhịp quẫy, chìm dưới mặt nước thì nhuốm màu biển, nhảy lên thì rõ màu thật.
// INSTANCE_CUSTOM: x = pha quẫy, y = nhịp quẫy (0..1), z = độ sâu dưới mặt nước (âm = trên không), w = vây xoè (cá chuồn, cá đuối).
render_mode cull_disabled, unshaded, shadows_disabled, depth_draw_never;
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 mau_nuoc : source_color = vec3(0.07, 0.42, 0.55);
uniform float uon = 0.10;
uniform float song = 4.0;
uniform vec2 day = vec2(2.0, 0.9);      // đẩy về phía mắt = độ sâu * x + y; nơi có lá sen nổi thì y nhỏ để lá che được cá
// 0 = cá thường, 1 = cá đuối vỗ cánh, 2 = cá chuồn nhìn từ trên
uniform int kieu = 0;
varying float sau_;
varying float sang;

void vertex() {
	float pha = INSTANCE_CUSTOM.x;
	float nhip = INSTANCE_CUSTOM.y;
	sau_ = INSTANCE_CUSTOM.z;
	sang = 1.0;
	if (kieu == 1) {
		float s = abs(VERTEX.z);
		VERTEX.y += pow(s, 1.5) * 0.34 * sin(pha - s * 1.1);
		sang = 1.0 + 0.16 * cos(pha - s * 1.1) * min(1.0, s);
	} else {
		float duoi = clamp(0.5 - VERTEX.x, 0.0, 1.0);
		float l = sin(VERTEX.x * song + pha) * uon * (0.12 + duoi * duoi) * (0.35 + nhip);
		if (kieu == 2) {
			VERTEX.y += abs(VERTEX.z) * 0.22 * INSTANCE_CUSTOM.w + l * 0.2;
			VERTEX.z *= mix(0.22, 1.0, INSTANCE_CUSTOM.w);
		} else {
			VERTEX.z += l;
			vec3 n = normalize((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz);
			sang = 0.86 + 0.26 * n.y;
		}
	}
	// nằm dưới mặt nước thật, chỉ đẩy độ sâu vẽ về phía mắt để lớp nước đục không che mất; bờ kè, cầu, thuyền vẫn che được
	POSITION = PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
	if (sau_ > 0.0) {
		vec4 gan = PROJECTION_MATRIX * (MODELVIEW_MATRIX * vec4(VERTEX, 1.0) + vec4(0.0, 0.0, sau_ * day.x + day.y, 0.0));
		POSITION.z = gan.z / gan.w * POSITION.w;
	}
}

void fragment() {
	vec4 c = texture(anh, UV);
	if (c.a < 0.35) discard;
	float s = clamp(sau_, 0.0, 1.6);
	float k = sau_ > 0.0 ? clamp(0.10 + s * 0.42, 0.0, 0.80) : 0.0;
	vec3 m = c.rgb * sang;
	if (sau_ > 0.0) m = mix(m, m * m, 0.45) * vec3(0.78, 0.92, 0.98) + vec3(0.02, 0.07, 0.09);      // nước nuốt bớt sáng, lưng cá sẫm lại
	ALBEDO = mix(m, mau_nuoc, k);
	ALPHA = c.a * (sau_ > 0.0 ? clamp(1.0 - s * 0.26, 0.4, 0.96) : 1.0);
}
