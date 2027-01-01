shader_type spatial;
// Nhân vật: hình phẳng nhưng bắt sáng như có khối, thêm viền sáng ngược.
render_mode cull_disabled, specular_disabled;

uniform sampler2D anh : source_color, filter_linear;
uniform sampler2D khoi : hint_normal, filter_nearest;
uniform float lat = 1.0; // -1 khi hình bị lật ngang
uniform vec3 vien_mau : source_color = vec3(0.75, 0.85, 1.0);
uniform float vien_manh = 0.35;
// Đổi màu áo đỏ (các bé con mặc chung một hình): doi_ao = 1 thì phần đỏ đậm thành ao_mau. Mặc định tắt.
uniform float doi_ao = 0.0;
uniform vec3 ao_mau : source_color = vec3(1.0);

// Màu đỏ của áo: đậm (s > 0.65), sắc quanh 0; tóc nâu và da có s thấp hơn hoặc sắc cam hơn. Cùng ngưỡng với HN.chan_dung().
float la_ao(vec3 c) {
	vec3 s = pow(c, vec3(1.0 / 2.2));
	float lon = max(s.r, max(s.g, s.b));
	float nho = min(s.r, min(s.g, s.b));
	if (lon <= 0.0 || s.r < lon) {
		return 0.0;
	}
	float h = (s.g - s.b) / max(lon - nho, 0.0001) / 6.0;
	return (lon - nho) / lon > 0.65 && h < 0.032 && h > -0.045 ? 1.0 : 0.0;
}

// Lấy mẫu pixel nét nhưng viền pixel mịn đúng 1 điểm màn hình, nên di chuyển không bị rung.
vec2 pixel_min(vec2 uv, vec2 co) {
	vec2 p = uv * co;
	vec2 khe = floor(p + 0.5);
	vec2 rong = max(fwidth(p), vec2(0.0001));
	return (khe + clamp((p - khe) / rong, -0.5, 0.5)) / co;
}

void fragment() {
	vec4 c = texture(anh, pixel_min(UV, vec2(textureSize(anh, 0))));
	if (doi_ao > 0.5 && la_ao(c.rgb) > 0.5) {
		c.rgb = min(ao_mau * pow(max(c.r, max(c.g, c.b)), 1.0) * 1.63, vec3(1.0));
	}
	vec2 xy = texture(khoi, UV).xy * 2.0 - 1.0;
	vec3 n = vec3(xy.x * lat, xy.y, sqrt(max(0.0, 1.0 - dot(xy, xy))));
	ALBEDO = c.rgb;
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	float vien = max(dot(n, normalize(vec3(0.75, 0.45, -0.1))), 0.0) * (1.0 - n.z);
	EMISSION = vien_mau * c.rgb * vien * vien_manh * 2.0 + vien_mau * vien * vien_manh * 0.4;
}
