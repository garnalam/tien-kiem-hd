shader_type spatial;
// Hình sau lưng con số: chí mạng = chùm gai lòng vàng mép đỏ nổ ra rồi rỗng ruột; sát thương chuẩn = tấm giáp thép bị đường trắng xẻ đôi, hai nửa rời ra.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, blend_mix, shadows_disabled, skip_vertex_transform;

uniform bool chuan = false;
uniform float k = 0.0;
uniform float gieo = 0.0;
const vec2 LUOI = vec2(96.0, 60.0);

float h1(float a) {
	return fract(sin(a * 91.7 + gieo) * 43758.5453);
}

void vertex() {      // luôn quay mặt về máy quay
	vec3 c = (VIEW_MATRIX * MODEL_MATRIX * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
	VERTEX = c + vec3(VERTEX.xy, 0.0);
	NORMAL = vec3(0.0, 0.0, 1.0);
}

// Tấm khiên: ngang trên, nhọn dưới; âm là ở trong.
float khien(vec2 p) {
	float r = p.y > -4.0 ? 15.0 : 15.0 * sqrt(clamp(1.0 - (-4.0 - p.y) / 18.0, 0.0, 1.0));
	return max(abs(p.x) - r, max(p.y - 15.0 - abs(p.x) * 0.12, -22.0 - p.y));
}

void fragment() {
	vec2 p = floor((UV - 0.5) * LUOI) + 0.5;
	p.y = -p.y;
	vec3 m = vec3(0.0);
	float a = 0.0;
	if (!chuan) {
		float g = atan(p.y * 1.5, p.x);
		float o = (g / 6.2831853 + 0.5) * 13.0;
		float i = floor(o);
		float gai = pow(1.0 - abs(fract(o) * 2.0 - 1.0), 1.5);
		float no = 1.0 - pow(1.0 - clamp(k / 0.28, 0.0, 1.0), 3.0);
		float R = (15.0 + (12.0 + 20.0 * h1(i)) * gai) * no;
		float r = length(p * vec2(1.0, 1.5));
		float ruot = 42.0 * pow(clamp((k - 0.22) / 0.78, 0.0, 1.0), 0.8);
		if (r < R && r > ruot) {
			a = 1.0;
			float mep = min(R - r, (r - ruot) * (k > 0.22 ? 1.0 : 9.0));
			m = mep < 1.6 ? vec3(0.28, 0.0, 0.05) : r > R * 0.7 || mep < 3.6 ? vec3(0.93, 0.16, 0.08) : vec3(1.0, 0.78, 0.3);
		}
	} else {
		float mo = clamp((k - 0.2) / 0.8, 0.0, 1.0);
		float nut = p.x - (abs(fract((p.y + 40.0) / 9.0) - 0.5) * 9.0 - 2.2);      // vết nứt chữ chi
		float ben = nut < 0.0 ? -1.0 : 1.0;
		vec2 q = p - vec2(ben * (1.0 + 13.0 * (1.0 - pow(1.0 - mo, 2.0))), -9.0 * mo * mo);
		float gq = -ben * 0.5 * mo;
		q = mat2(vec2(cos(gq), sin(gq)), vec2(-sin(gq), cos(gq))) * q;
		float nq = q.x - (abs(fract((q.y + 40.0) / 9.0) - 0.5) * 9.0 - 2.2);
		float d = khien(q);
		if (d < 0.0 && nq * ben > 0.0) {
			a = 1.0 - smoothstep(0.55, 1.0, k);
			m = d > -1.6 || abs(nq) < 1.3 ? vec3(0.09, 0.13, 0.36) : d > -3.6 ? vec3(0.72, 0.82, 1.0) : q.x < 0.0 ? vec3(0.33, 0.46, 0.8) : vec3(0.24, 0.34, 0.66);
		}
		// đường xẻ trắng vụt ngang qua số
		float ra = clamp(k / 0.16, 0.0, 1.0);
		float duoi = clamp((k - 0.14) / 0.3, 0.0, 1.0);
		float x = (p.x + p.y * 0.0 + 46.0) / 92.0;
		float y = p.y - p.x * 0.28;
		float w = 2.6 * sin(3.14159 * clamp(x, 0.0, 1.0)) * (1.0 - duoi);
		if (x < ra && x > duoi && abs(y) < w + 1.0) {
			a = 1.0;
			m = abs(y) < w ? vec3(1.0) : vec3(0.35, 0.6, 1.0);
		}
	}
	if (a < 0.02) {
		discard;
	}
	ALBEDO = pow(m, vec3(2.2));
	ALPHA = a;
}
