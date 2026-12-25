shader_type spatial;
// Mòng biển 3D vỗ cánh thật: cánh gồm hai đoạn. Hạ xuống thì duỗi thẳng, nâng lên thì gập cổ tay, đầu cánh trễ nhịp sau gốc cánh.
// COLOR.g = 1 là cánh; thân, đuôi đứng yên. Chim quay đầu về -Z, cánh trải theo X.
render_mode cull_disabled, specular_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform float khuyu = 0.66;
// mặt dưới cánh sáng tới đâu (mòng biển trắng 0.62, diều hâu nâu 0)
uniform float sang_duoi = 0.62;
instance uniform float pha = 0.0;
instance uniform float vo = 0.0;
instance uniform float vat_canh = 0.0;
varying float canh;

void vertex() {
	canh = COLOR.g;
	if (COLOR.g > 0.5) {
		float h = sign(VERTEX.x);
		float s = abs(VERTEX.x);
		float trong_ = min(s, khuyu);
		float ngoai = max(0.0, s - khuyu);
		// lượn: gốc cánh hơi vểnh, đầu cánh hơi cụp, rung nhẹ theo gió
		float rung = sin(TIME * 3.1 + pha * 0.1 + h) * 0.03;
		float a = mix(0.20 + rung, 0.16 + 0.66 * sin(pha), vo) + h * vat_canh;
		float b = mix(-0.30 + rung * 2.0, -0.14 + 0.52 * sin(pha - 1.05), vo);
		float gap = vo * max(0.0, cos(pha - 0.25)) * 0.85 + (1.0 - vo) * 0.16;
		float y = trong_ * sin(a) + ngoai * cos(gap) * sin(a + b);
		float x = trong_ * cos(a) + ngoai * cos(gap) * cos(a + b);
		float n = a + step(khuyu, s) * b;
		VERTEX = vec3(h * x, VERTEX.y + y, VERTEX.z + ngoai * sin(gap));
		NORMAL = normalize(vec3(-h * sin(n), cos(n), 0.0));
	}
}

void fragment() {
	vec4 c = texture(anh, UV);
	vec3 m = c.rgb;
	// mặt dưới cánh sáng hơn, chỉ đầu cánh còn đen
	if (canh > 0.5 && !FRONT_FACING) m = mix(m, vec3(0.86, 0.89, 0.93), sang_duoi * smoothstep(0.10, 0.32, dot(m, vec3(0.333))));
	ALBEDO = m;
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
}
