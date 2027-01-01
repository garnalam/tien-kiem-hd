shader_type spatial;
// Hình pixel khi đánh nhau: bắt sáng như có khối, chớp trắng, tan dần;
// phần thò xuống dưới chân (đao, vệt chém) không bị mặt đất cắt mất.
render_mode cull_disabled, specular_disabled;

#include "res://chien_dau/san.gdshaderinc"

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
instance uniform float dat = 0.0;       // mặt sàn chỗ này cao bao nhiêu (m): đứng trên đài thì hình không chìm xuống dưới mặt đài (dung_hinh.gd nen())
uniform float san = 0.06;       // mặt đất của hình này cao bao nhiêu (m): nhiều hình nằm chồng trên đất thì hình trên cao hơn một chút

uniform float nguoc = 0.0;       // 1 = đứng ngược nắng chiều: thành bóng đen, viền trên và hai bên ánh vàng (Lạc Nhật đao nữ); 2 = bóng đen ấm viền cam (tàn ảnh phái Đao)
uniform sampler2D phu : source_color, filter_nearest;   // tấm phủ: vài khung có vệt vẽ lại (phái Đao nam), xem nhan_vat.gd phu_vet()
uniform vec3 phu_doi = vec3(0.0);  // xy: từ điểm ảnh của tấm chính sang điểm ảnh của tấm phủ; z = 1: có phủ
uniform vec4 bo_gay = vec4(0.0);   // giấu cây gậy vẽ sẵn (đoạn đuôi x, y, đầu x, y): chỉ bỏ khúc thò ra ngoài người; chỗ nằm trên người thì gậy lớn che
uniform vec4 chi_tay = vec4(0.0);  // chỉ vẽ bàn tay đang nắm gậy: đoạn gậy (đuôi x, y, đầu x, y) tính bằng điểm ảnh của cả tấm; 0: vẽ cả người
uniform sampler2D ao_cho : filter_nearest, hint_default_black;      // chỗ nào trên tấm là áo quần (trang_bi/<người>/ao_<tấm>.png)
uniform sampler2D ao_mau : filter_nearest, hint_default_black;      // màu cũ -> màu mới, 7 bộ xếp dọc (tools/mau_danh.py)
uniform float ao_bac = 0.0;      // đang mặc bộ nào (1..7), 0 = áo môn phái: để nguyên
// Vũ khí đang đeo thay vào tay lúc ra đòn (tools/lap_tay.py): cây cũ trên tấm được bóc đi, cây mới vẽ đúng thế ấy
uniform sampler2D tay_va : filter_nearest, hint_default_black;      // từng điểm của tấm: 0 giữ nguyên, 1 giữ nguyên nhưng vũ khí nằm trước, 2 xóa, 3 không vẽ vũ khí, từ 4 = màu vá thứ mấy
uniform sampler2D tay_so : filter_nearest, hint_default_black;      // hàng 0: màu vá (đục hẳn = áo quần); hàng 1 + h: thế của cây ở từng khung, mỗi khung 2 điểm (ô góc xoay, 1 + lật, phần 256 của tâm x + 2 lần phần 256 của tâm y) (tâm x + 40, tâm y + 40)
uniform sampler2D tay_cay : source_color, filter_nearest, hint_default_black;      // cây vẽ sẵn 48 góc, 8 x 6 ô 116
uniform vec2 tay_o = vec2(0.0);      // cỡ một ô của tấm; 0 = để nguyên cây cũ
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

vec3 thang(vec3 s) {
	return mix(s / 12.92, pow((s + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), s));
}

// Một điểm ảnh sau khi thay màu áo và thay vũ khí.
vec4 diem(ivec2 o) {
	o = clamp(o, ivec2(0), textureSize(anh, 0) - 1);
	vec4 g = texelFetch(anh, o, 0);
	bool tay = tay_o.x > 0.5 && dot(bo_gay, bo_gay) == 0.0;      // gậy đã hóa cây sống (gay_song.gd): trả về gậy gốc để la_gay() giấu cho hết, khỏi thấy hai cây
	int ma = tay ? int(texelFetch(tay_va, o, 0).r * 255.0 + 0.5) : 0;
	bool thay = tay && (ma == 1 || ma == 2 || ma > 3 || (ma == 0 && g.a < 0.5));
	bool ao = ao_bac > 0.5 && g.a > 0.5 && ma < 2 && texelFetch(ao_cho, o, 0).r > 0.5;
	if (ma == 2) {
		g = vec4(0.0);
	} else if (ma > 3) {
		vec4 v = texelFetch(tay_so, ivec2(ma, 0), 0);
		g = vec4(thang(v.rgb), 1.0);
		ao = ao_bac > 0.5 && v.a > 0.9;
	}
	if (ao) {
		vec3 s = mix(g.rgb * 12.92, 1.055 * pow(max(g.rgb, vec3(0.0)), vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), g.rgb));
		ivec3 b = ivec3(clamp(s * 255.0 + 0.5, 0.0, 255.0)) / 8;
		int i = b.r * 1024 + b.g * 32 + b.b;
		vec4 m = texelFetch(ao_mau, ivec2(i % 256, i / 256 + (int(ao_bac + 0.5) - 1) * 128), 0);
		if (m.a > 0.5) {
			g.rgb = thang(m.rgb);
		}
	}
	if (thay) {
		ivec2 co = ivec2(tay_o + 0.5);
		ivec2 khung = o / co;
		ivec3 a = ivec3(texelFetch(tay_so, ivec2(khung.x * 2, khung.y + 1), 0).rgb * 255.0 + 0.5);
		if (a.g > 0) {
			ivec3 b = ivec3(texelFetch(tay_so, ivec2(khung.x * 2 + 1, khung.y + 1), 0).rgb * 255.0 + 0.5);
			ivec2 q = o - khung * co - (b.rg + ivec2(a.b % 2, a.b / 2) * 256 - 40) + 58;
			if (q.x >= 0 && q.y >= 0 && q.x < 116 && q.y < 116) {
				vec4 w = texelFetch(tay_cay, ivec2(a.r % 8, a.r / 8) * 116 + ivec2(a.g > 1 ? 115 - q.x : q.x, q.y), 0);
				g = w.a > 0.5 ? w : g;
			}
		}
	}
	return g;
}

bool la_da(vec2 o) {
	vec4 c = texelFetch(anh, ivec2(o), 0);
	vec3 s = pow(c.rgb, vec3(0.4545));
	return c.a > 0.5 && s.r > 0.72 && s.g < s.r * 0.89 && s.g > s.r * 0.6 && s.b > s.r * 0.55;
}

// Bàn tay: màu da nằm sát cây gậy, kèm viền tối một điểm ảnh quanh nó.
bool la_tay(vec2 o) {
	vec2 d = chi_tay.zw - chi_tay.xy;
	vec2 q = o + 0.5 - chi_tay.xy;
	float k = clamp(dot(q, d) / max(dot(d, d), 1.0), 0.0, 1.0);
	if (length(q - d * k) > 6.5) {
		return false;
	}
	return la_da(o) || la_da(o + vec2(1.0, 0.0)) || la_da(o - vec2(1.0, 0.0)) || la_da(o + vec2(0.0, 1.0)) || la_da(o - vec2(0.0, 1.0));
}

// Điểm này thuộc khúc gậy thò ra ngoài người: hai bên cây gậy ở khúc ấy đều trống.
bool la_gay(vec2 o) {
	vec2 d = bo_gay.zw - bo_gay.xy;
	float dai = max(length(d), 1.0);
	vec2 u = d / dai;
	vec2 n = vec2(-u.y, u.x);
	vec2 q = o + 0.5 - bo_gay.xy;
	float s = dot(q, u);
	float le = s > dai - 13.0 ? 13.0 : 6.5;      // đầu gậy to hơn thân
	if (s < -4.0 || s > dai + 13.0 || abs(dot(q, n)) > le) {
		return false;
	}
	vec2 tam = bo_gay.xy + u * s;
	return texelFetch(anh, ivec2(tam + n * (le + 1.0)), 0).a < 0.5 && texelFetch(anh, ivec2(tam - n * (le + 1.0)), 0).a < 0.5 && !la_da(o);
}

void fragment() {
	vec2 cho_lay = pixel_min(UV, vec2(textureSize(anh, 0)));
	vec4 c;
	if (ao_bac > 0.5 || tay_o.x > 0.5) {
		vec2 p = cho_lay * vec2(textureSize(anh, 0)) - 0.5;
		ivec2 g = ivec2(floor(p));
		vec2 f = p - floor(p);
		c = mix(mix(diem(g), diem(g + ivec2(1, 0)), f.x), mix(diem(g + ivec2(0, 1)), diem(g + ivec2(1, 1)), f.x), f.y);
	} else {
		c = texture(anh, cho_lay);
	}
	vec2 o = floor(UV * vec2(textureSize(anh, 0)));
	if (fract(sin(dot(o, vec2(12.9898, 78.233))) * 43758.5453) < tan) {
		discard;
	}
	if (dot(bo_gay, bo_gay) > 0.0 && la_gay(o)) {
		discard;
	}
	if (dot(chi_tay, chi_tay) > 0.0 && !la_tay(o)) {
		discard;
	}
	if (phu_doi.z > 0.5) {
		vec4 f = texelFetch(phu, ivec2(o + phu_doi.xy), 0);
		c.rgb = f.a > 0.5 ? f.rgb : c.rgb;
	}
	vec3 cho = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if ((dot(cat.xyz, cat.xyz) > 0.0 && dot(cho, cat.xyz) < cat.w + dot(rang, fract(o.yx * 37.0 / 45.0))) || (dot(cat2.xyz, cat2.xyz) > 0.0 && dot(cho, cat2.xyz) < cat2.w)) {
		discard;
	}
	float la_nuoc = nuoc > -0.5 && cho.y < nuoc + dat ? 1.0 : 0.0;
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
		bool am = nguoc > 1.5;
		vec3 den = am ? vec3(0.011, 0.005, 0.006) + c.rgb * vec3(0.075, 0.016, 0.012) : vec3(0.016, 0.0027, 0.016) + c.rgb * vec3(0.09, 0.012, 0.018);
		if (texture(anh, giua - vec2(0.0, b.y)).a < 0.5) {
			den = am ? vec3(1.0, 0.36, 0.045) : vec3(1.0, 0.63, 0.16);
		} else if (texture(anh, giua + vec2(b.x, 0.0)).a < 0.5) {
			den = am ? vec3(0.62, 0.10, 0.02) : vec3(0.9, 0.36, 0.06);
		}
		float ng = min(nguoc, 1.0);
		ALBEDO *= 1.0 - ng;
		EMISSION = mix(EMISSION, mix(den, vec3(1.0), trang), ng);
	}
	NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);

	// phần dưới chân (mũi giáo, lưỡi rìu chỉ xuống) nhận nắng như ở ngay trên mặt đất, khỏi bị nền che thành xanh tối
	LIGHT_VERTEX = (VIEW_MATRIX * vec4(cho.x, max(cho.y, max(san, nen) + 0.15), cho.z, 1.0)).xyz;

	vec3 v = lui > 1.0 ? lui_toi_dat(VERTEX, lui, dat, max(san, nen), INV_VIEW_MATRIX) : VERTEX;
	v = noi_len_san(v, dat, max(san, nen), INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
