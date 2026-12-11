shader_type spatial;
// Nhân vật: hình phẳng nhưng bắt sáng như có khối, thêm viền sáng ngược.
render_mode cull_disabled, specular_disabled;

uniform sampler2D anh : source_color, filter_linear;
uniform sampler2D khoi : hint_normal, filter_nearest;
uniform float lat = 1.0; // -1 khi hình bị lật ngang
uniform vec3 vien_mau : source_color = vec3(0.75, 0.85, 1.0);
uniform float vien_manh = 0.35;

// Lấy mẫu pixel nét nhưng viền pixel mịn đúng 1 điểm màn hình, nên di chuyển không bị rung.
vec2 pixel_min(vec2 uv, vec2 co) {
	vec2 p = uv * co;
	vec2 khe = floor(p + 0.5);
	vec2 rong = max(fwidth(p), vec2(0.0001));
	return (khe + clamp((p - khe) / rong, -0.5, 0.5)) / co;
}

void fragment() {
	vec4 c = texture(anh, pixel_min(UV, vec2(textureSize(anh, 0))));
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
