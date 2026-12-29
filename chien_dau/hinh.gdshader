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
uniform vec2 rang = vec2(0.0);  // mép cắt so le theo hàng / theo cột điểm ảnh, không thẳng băng
uniform float nen = 0.0;         // hình đất của chiêu đàn: nằm cao hơn mặt đất bấy nhiêu (m)
uniform float lui = 1.0;        // >1: đẩy độ sâu ra xa máy quay, hình trên màn giữ nguyên
uniform float san = 0.06;       // mặt đất của hình này cao bao nhiêu (m): nhiều hình nằm chồng trên đất thì hình trên cao hơn một chút

uniform float nguoc = 0.0;       // 1 = đứng ngược nắng chiều: thành bóng đen, viền trên và hai bên ánh vàng (Lạc Nhật đao nữ)
uniform float nuoc = -1.0;      // phần hình thấp hơn độ cao này (m) hóa thành nước; -1: không

// Đổi chính hình thành nước: màu theo độ sáng của hình gốc, viền sáng, dải sáng chạy xéo, hàng điểm ảnh gợn qua lại (tools/gif_chieu_truong_nu.py nuoc()).
vec4 thanh_nuoc(vec2 uv, float gio) {
	vec2 co = vec2(textureSize(anh, 0));
	vec2 o = floor(uv * co);
	o.x += floor(sin(o.y * 0.45 + gio * 7.2) + 0.5);
	vec2 tam = (o + 0.5) / co;
	vec4 g = texture(anh, tam);
	float sang = pow(clamp((dot(pow(max(g.rgb, vec3(0.0)), vec3(0.4545)), vec3(0.3, 0.6, 0.1)) - 0.08) / 0.75, 0.0, 1.0), 0.6);
	vec3 m = vec3(0.0, 0.3, 0.68) + vec3(0.58, 0.68, 0.32) * sang;
	m += 0.5 * clamp(1.0 - abs(fract(o.y / 72.0 * 0.6 + o.x / 96.0 * 0.4 + gio * 0.8) - 0.5) / 0.1, 0.0, 1.0);
	vec2 b = 1.0 / co;
	float quanh = min(min(texture(anh, tam + vec2(b.x, 0.0)).a, texture(anh, tam - vec2(b.x, 0.0)).a), min(texture(anh, tam + vec2(0.0, b.y)).a, texture(anh, tam - vec2(0.0, b.y)).a));
	m = quanh < 0.5 ? vec3(0.86, 1.0, 1.0) : m;
	return vec4(pow(clamp(m, 0.0, 1.0), vec3(2.2)), g.a);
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
	vec2 o = floor(UV * vec2(textureSize(anh, 0)));
	if (fract(sin(dot(o, vec2(12.9898, 78.233))) * 43758.5453) < tan) {
		discard;
	}
	vec3 cho = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if ((dot(cat.xyz, cat.xyz) > 0.0 && dot(cho, cat.xyz) < cat.w + dot(rang, fract(o.yx * 37.0 / 45.0))) || (dot(cat2.xyz, cat2.xyz) > 0.0 && dot(cho, cat2.xyz) < cat2.w)) {
		discard;
	}
	float la_nuoc = nuoc > -0.5 && cho.y < nuoc ? 1.0 : 0.0;
	if (la_nuoc > 0.5) {
		c = thanh_nuoc(UV, TIME);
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
	ALBEDO *= 1.0 - la_nuoc;
	EMISSION = mix(EMISSION, mix(c.rgb, vec3(1.0), trang), la_nuoc);
	if (nguoc > 0.01) {
		vec2 b = 1.0 / vec2(textureSize(anh, 0));
		vec2 giua = (o + 0.5) * b;
		vec3 den = vec3(0.016, 0.0027, 0.016) + c.rgb * vec3(0.09, 0.012, 0.018);
		if (texture(anh, giua - vec2(0.0, b.y)).a < 0.5) {
			den = vec3(1.0, 0.63, 0.16);
		} else if (texture(anh, giua + vec2(b.x, 0.0)).a < 0.5) {
			den = vec3(0.9, 0.36, 0.06);
		}
		ALBEDO *= 1.0 - nguoc;
		EMISSION = mix(EMISSION, mix(den, vec3(1.0), trang), nguoc);
	}
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);

	// phần dưới chân (mũi giáo, lưỡi rìu chỉ xuống) nhận nắng như ở ngay trên mặt đất, khỏi bị nền che thành xanh tối
	LIGHT_VERTEX = (VIEW_MATRIX * vec4(cho.x, max(cho.y, 0.15), cho.z, 1.0)).xyz;

	vec3 v = VERTEX * lui;
	float y = (INV_VIEW_MATRIX * vec4(v, 1.0)).y;
	float cao = CAMERA_POSITION_WORLD.y;
	if (y < max(san, nen)) {
		v *= (cao - max(san, nen)) / (cao - y);
	}
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
