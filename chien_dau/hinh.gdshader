shader_type spatial;
// Hình pixel khi đánh nhau: bắt sáng như có khối, chớp trắng, tan dần;
// phần thò xuống dưới chân (đao, vệt chém) không bị mặt đất cắt mất.
render_mode cull_disabled, specular_disabled;

uniform sampler2D anh : source_color, filter_linear;
uniform sampler2D khoi : hint_normal, filter_nearest;
uniform float lat = 1.0;
uniform float trang = 0.0; // 1 = trắng xoá
uniform vec3 nhuom : source_color = vec3(0.0); // màu báo sắp đánh
uniform float tan = 0.0;   // 1 = biến mất
uniform float phat = 0.0;  // 1 = tự phát sáng
uniform vec3 bong_mau : source_color = vec3(0.35, 0.7, 1.0);
uniform float bong = 0.0;  // 1 = thành bóng mờ một màu
uniform vec4 cat = vec4(0.0);   // mặt cắt: chỉ hiện chỗ dot(vị trí, xyz) >= w (sóng chui dần ra từ vũ khí); xyz = 0: không cắt
uniform vec4 cat2 = vec4(0.0);
uniform float lui = 1.0;        // >1: đẩy độ sâu ra xa máy quay, hình trên màn giữ nguyên

// Lấy mẫu pixel nét nhưng viền pixel mịn đúng 1 điểm màn hình, nên di chuyển không bị rung.
vec2 pixel_min(vec2 uv, vec2 co) {
	vec2 p = uv * co;
	vec2 khe = floor(p + 0.5);
	vec2 rong = max(fwidth(p), vec2(0.0001));
	return (khe + clamp((p - khe) / rong, -0.5, 0.5)) / co;
}

void fragment() {
	vec4 c = texture(anh, pixel_min(UV, vec2(textureSize(anh, 0))));
	vec2 o = floor(UV * vec2(textureSize(anh, 0)));
	if (fract(sin(dot(o, vec2(12.9898, 78.233))) * 43758.5453) < tan) {
		discard;
	}
	vec3 cho = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if ((dot(cat.xyz, cat.xyz) > 0.0 && dot(cho, cat.xyz) < cat.w) || (dot(cat2.xyz, cat2.xyz) > 0.0 && dot(cho, cat2.xyz) < cat2.w)) {
		discard;
	}
	vec2 xy = texture(khoi, UV).xy * 2.0 - 1.0;
	vec3 n = vec3(xy.x * lat, xy.y, sqrt(max(0.0, 1.0 - dot(xy, xy))));
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
	ROUGHNESS = 1.0;
	ALBEDO = c.rgb * (1.0 - phat);
	EMISSION = mix(c.rgb * phat + nhuom * c.rgb, vec3(1.0), trang);
	vec3 mo = bong_mau * (0.35 + 0.65 * dot(c.rgb, vec3(0.3, 0.6, 0.1)));
	ALBEDO *= 1.0 - bong;
	EMISSION = mix(EMISSION, mo, bong);
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);

	vec3 v = VERTEX * lui;
	float y = (INV_VIEW_MATRIX * vec4(v, 1.0)).y;
	float cao = CAMERA_POSITION_WORLD.y;
	if (y < 0.06) {
		v *= (cao - 0.06) / (cao - y);
	}
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
