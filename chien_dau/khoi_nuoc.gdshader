shader_type spatial;
// Khối nước chụp lên một vùng tròn (chien_dau/khoi_nuoc.gd): nhìn chéo từ trên xuống nên thấy vách nước phía trước và mặt nước bầu dục bên trên.
// Tấm phẳng dựng vuông góc với cao_nuocướng nhìn; toạ độ tính bằng mét trên màn, gốc ở mép trước, chỗ khối nước chạm đất.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform float r = 3.0;          // bán kính (m)
uniform float cao_nuoc = 1.5;          // mặt nước đang cao bao nhiêu (m)
uniform float hien = 1.0;       // đậm nhạt
uniform float trang = 0.0;      // trăng soi trên mặt nước: 0 = không, 1 = tròn cao_nuocết cỡ
uniform float xoay = 0.0;       // nước đang rút: vân kéo về tâm
uniform vec2 khung = vec2(8.0, 6.0);
instance uniform float dat = 0.0;

const float PX = 0.0366667;
const float NGANG = 0.545;          // chiều sâu trên mặt đất nhìn còn bao nhiêu
const float DUNG = 0.838;          // chiều đứng nhìn còn bao nhiêu

varying vec2 cho;

float so(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

// Vân nắng dưới đáy nước.
float van(vec2 p, float g) {
	vec2 q = p * 1.5;
	for (int i = 0; i < 3; i++) {
		q += vec2(sin(q.y * 1.7 + g * 1.1 + float(i)), cos(q.x * 1.5 - g * 0.9 + float(i) * 2.0)) * 0.55;
	}
	return abs(sin(q.x) * cos(q.y));
}

void vertex() {
	cho = vec2(VERTEX.x, VERTEX.y);
}

void fragment() {
	float g = floor(TIME * 12.0) / 12.0;
	vec2 p = (floor(cho / PX) + 0.5) * PX;
	float yd = r * NGANG;                       // tâm đáy
	float ym = yd + cao_nuoc * DUNG;                  // tâm mặt nước
	float goc = atan(p.y - ym, p.x);
	float r2 = r * (1.0 + 0.018 * sin(goc * 7.0 + g * 3.0) + 0.012 * sin(goc * 13.0 - g * 4.0));
	vec2 m = vec2(p.x, (p.y - ym) / NGANG);     // chỗ này trên mặt nước (m, tính từ tâm)
	float dm = length(m);
	bool mat_nuoc = dm < r2;
	float rong2 = r2 * r2 - p.x * p.x;
	float w = rong2 > 0.0 ? sqrt(rong2) * NGANG : -1.0;
	bool vach = w > 0.0 && p.y > yd - w && p.y <= ym;
	if (!mat_nuoc && !vach) {
		discard;
	}
	vec3 mau;
	float a;
	if (mat_nuoc) {
		vec2 k = m;
		if (xoay > 0.0) {
			float g2 = atan(m.y, m.x) + xoay * 3.0 / (0.6 + dm);
			k = vec2(cos(g2), sin(g2)) * (dm + xoay * 2.0);
		}
		float v = van(k, g * 1.6);
		mau = mix(vec3(0.03, 0.22, 0.50), vec3(0.10, 0.42, 0.74), 1.0 - dm / r2);
		a = 0.44;
		if (v < 0.10) {
			mau = vec3(0.45, 0.85, 1.0);
			a = 0.6;
		} else if (v < 0.2) {
			mau = vec3(0.16, 0.55, 0.85);
			a = 0.45;
		}
		float vong_ = abs(fract(dm * 0.55 - g * 0.6) - 0.5);      // gợn loang ra
		if (vong_ < 0.035 && dm > 0.5) {
			mau = vec3(0.6, 0.92, 1.0);
			a = 0.5;
		}
		if (trang > 0.0) {      // bóng trăng, từng cao_nuocàng điểm ảnh lay theo gợn
			vec2 t = vec2(p.x + PX * floor(2.5 * sin(p.y * 9.0 + g * 5.0)), (p.y - ym) / 0.72);
			float rt = r * 0.42 * trang;
			float dt = length(t);
			if (dt < rt) {
				float ho = sin(t.x * 2.3 + 1.0) * sin(t.y * 2.9 + 2.0) + 0.45 * sin(t.x * 5.0 + 0.7) * sin(t.y * 4.4);      // vết sẫm trên trăng
				mau = ho > 0.45 ? vec3(0.40, 0.58, 0.78) : ho > 0.15 ? vec3(0.55, 0.73, 0.89) : vec3(0.70, 0.86, 0.96);
				a = 0.58;
				if (dt > rt - 0.09) {      // viền trăng sắc nét
					mau = vec3(0.88, 0.98, 1.0);
					a = 0.85;
				}
			} else if (dt < rt * 1.35) {
				mau = mix(vec3(0.42, 0.72, 0.92), mau, (dt / rt - 1.0) / 0.35);
				a = max(a, 0.5 - 0.6 * (dt / rt - 1.0));
			}
		}
		if (r2 - dm < 0.13) {      // mép bọt trắng
			mau = so(floor(vec2(goc * r * 6.0, g * 3.0))) > 0.35 ? vec3(0.92, 1.0, 1.0) : vec3(0.5, 0.86, 1.0);
			a = 0.92;
		}
	} else {
		float sau = clamp((ym - w - p.y) / max(cao_nuoc * DUNG, 0.01), 0.0, 1.0);      // 0 = sát mặt nước, 1 = sát đất
		mau = mix(vec3(0.10, 0.44, 0.74), vec3(0.02, 0.14, 0.36), sau);
		a = 0.54 + 0.12 * sau;
		float cot = floor((p.x + 0.12 * p.y) / 0.11);      // tia nắng xiên
		if (so(vec2(cot, floor(g * 1.5))) > 0.82) {
			mau += vec3(0.10, 0.20, 0.22) * (1.0 - sau);
		}
		float mep = p.y - (yd - w);
		if (mep < 0.09) {      // bọt chỗ chạm đất
			mau = vec3(0.75, 0.95, 1.0);
			a = 0.85;
		}
	}
	// bọt li ti nổi lên khắp trong nước
	vec2 o = vec2(floor(p.x / 0.44), floor((p.y - g * 1.1) / 0.6));
	vec2 b = fract(vec2(p.x / 0.44, (p.y - g * 1.1) / 0.6)) * vec2(0.44, 0.6) - vec2(0.12 + 0.2 * so(o + 3.0), 0.3);
	float db = length(b);
	if (so(o) > 0.62 && db < 0.075 && db > 0.03 && p.y < ym + (mat_nuoc ? 0.0 : 9.0)) {
		mau = vec3(0.86, 0.98, 1.0);
		a = 0.9;
	}
	ALBEDO = pow(mau, vec3(1.7));
	ALPHA = clamp(a * hien, 0.0, 1.0);
	vec3 v3 = VERTEX * (1.0 - 1.25 / max(length(VERTEX), 2.0));      // kéo về phía máy quay: phủ lên cả quái đang ngập trong nước
	v3 = noi_len_san(v3, dat, 0.06, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 q = PROJECTION_MATRIX * vec4(v3, 1.0);
	DEPTH = q.z / q.w;
}
