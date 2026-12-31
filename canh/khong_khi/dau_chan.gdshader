shader_type spatial;
// Một dấu chân lún xuống cát, tuyết: nhân tối chính màu đất bên dưới nên nền nào cũng rõ; vách phía xa sẫm hơn, gờ phía gần máy quay sáng lên.
// Nhạt dần khi cát, tuyết lấp. INSTANCE_CUSTOM.x = giờ in dấu, .z = 1 là dấu móng ngựa.
render_mode unshaded, blend_mul, depth_draw_never, shadows_disabled, fog_disabled;
uniform vec3 toi = vec3(0.24, 0.28, 0.56);        // lòng dấu chân: nhân màu đất với chừng này
uniform vec3 go = vec3(1.18);                     // gờ đất bị đùn lên
uniform float doi = 20.0;
uniform float gio_nay = 0.0;
varying float tuoi;
varying flat float mong;
varying flat vec2 gan;                            // hướng về phía máy quay, tính theo khung của dấu chân

void vertex() {
	tuoi = (gio_nay - INSTANCE_CUSTOM.x) / doi;
	mong = INSTANCE_CUSTOM.z;
	gan = normalize(vec2(MODEL_MATRIX[0].z, MODEL_MATRIX[2].z) + vec2(0.0001)) * vec2(0.26, 0.17);
}

float de(vec2 p) {
	if (mong > 0.5) {                             // móng ngựa: vành cong hở phía sau
		float d = length(p / vec2(0.84, 0.72));
		return p.y > 0.36 && abs(p.x) < 0.34 ? -1.0 : min(1.0 - d, d - 0.40);
	}
	float rong = p.y < 0.0 ? 0.60 : (p.y < 0.34 ? 0.36 : 0.50);      // đế giày: mũi rộng, eo thắt, gót
	float tron = p.y < -0.62 ? 0.24 : (p.y > 0.72 ? 0.14 : 0.0);     // bo mũi, bo gót
	return min(rong - tron - abs(p.x), 0.86 - abs(p.y));
}

void fragment() {
	vec2 p = (floor(UV * vec2(8.0, 12.0)) + 0.5) / vec2(8.0, 12.0) * 2.0 - 1.0;
	float a = step(0.0, de(p));
	float sau = a * (1.0 - step(0.0, de(p - gan)));      // vách phía xa, khuất sáng
	float mep = (1.0 - a) * step(0.0, de(p - gan));      // gờ phía gần
	if (a + mep < 0.5 || tuoi > 1.0) discard;
	vec3 k = mix(mix(toi, toi * 0.62, sau), go, mep);
	ALBEDO = mix(vec3(1.0), k, smoothstep(1.0, 0.40, tuoi));
}
