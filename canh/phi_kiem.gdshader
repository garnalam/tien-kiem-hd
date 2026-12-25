shader_type spatial;
// Thân phi kiếm: pixel rõ nhưng mép mượt khi xoay, tự sáng, có vệt lóe chạy từ chuôi ra mũi.
render_mode cull_disabled, specular_disabled, depth_prepass_alpha;

uniform sampler2D anh : source_color, filter_linear;
uniform vec3 mau : source_color = vec3(0.25, 0.62, 1.0);
uniform float pha = 0.0;
uniform float ruc = 0.0;
varying float doc;
varying float canh;

void vertex() {
	canh = step(abs(NORMAL.z), 0.5);      // thành bên: lúc xoay ngang thân thì lóe sáng như lưỡi bắt nắng
	doc = VERTEX.x;             // mũi kiếm ở -3, chuôi ở +3
}

void fragment() {
	vec2 co = vec2(textureSize(anh, 0));
	vec2 p = UV * co;
	vec2 moc = floor(p + 0.5);
	vec2 uv = (moc + clamp((p - moc) / max(fwidth(p), vec2(0.0001)), -0.5, 0.5)) / co;
	vec4 c = texture(anh, uv);
	c = mix(c, vec4(mix(mau, vec3(1.0), 0.65), 1.0), canh * 0.85);
	float luoi = smoothstep(1.2, 0.4, doc);
	float lia = fract(TIME * 0.36 + pha * 0.31) * 14.0;
	float loe = smoothstep(0.55, 0.0, abs(doc + (lia - 4.0))) * luoi;
	float sang = dot(c.rgb, vec3(0.3, 0.6, 0.1));
	ALBEDO = c.rgb * 0.5;
	EMISSION = c.rgb * 0.52 + mau * luoi * sang * (0.16 + 0.35 * ruc) + vec3(1.0) * loe * 0.75;
	ROUGHNESS = 1.0;
	ALPHA = c.a;
}
