shader_type spatial;
// Bụi tung lúc chạy (canh/bui_chay.gd): cụm bụi 8 khung và vụn đất bay cầu vồng. Màu lấy ngay từ ảnh mặt đất chỗ đó: cát thì vàng, tuyết thì trắng, cỏ thì xanh úa.
// INSTANCE_CUSTOM = (giờ sinh, hàng ảnh 0-5 hoặc 6 = hạt vụn, sống bao lâu, số ngẫu nhiên); COLOR = vận tốc lúc đầu + độ đậm.
render_mode depth_draw_never, shadows_disabled, specular_disabled, cull_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform sampler2D dat : source_color, filter_nearest;
uniform vec4 vung = vec4(0.0);        // góc tây bắc và cỡ của ảnh đất (x, z, rộng, sâu); cỡ 0: không có ảnh đất
uniform vec3 mau_san : source_color = vec3(0.72, 0.64, 0.50);
uniform float gio_nay = 0.0;
uniform vec3 gio = vec3(0.0);         // gió đẩy bụi trôi
varying flat vec3 mau;
varying flat float khung;
varying flat float hang;
varying flat float dam;

void vertex() {
	float t = gio_nay - INSTANCE_CUSTOM.x;
	float u = t / max(INSTANCE_CUSTOM.z, 0.01);
	hang = floor(INSTANCE_CUSTOM.y + 0.5);
	vec3 goc = MODEL_MATRIX[3].xyz;
	if (t < 0.0 || u >= 1.0) {
		VERTEX = vec3(0.0, -90.0, 0.0);
	} else {
		vec4 tong4 = vec4(mau_san * 0.02, 0.02);
		if (vung.z > 0.0) {
			for (int i = 0; i < 9; i++) {
				vec2 o = vec2(float(i % 3) - 1.0, float(i / 3) - 1.0) * 0.37;
				vec4 k = textureLod(dat, clamp((goc.xz + o - vung.xy) / vung.zw, 0.001, 0.999), 0.0);
				tong4 += vec4(k.rgb, 1.0) * step(0.5, k.a);
			}
		}
		vec3 tong = tong4.rgb / tong4.a;
		float s = dot(tong, vec3(0.3, 0.59, 0.11));
		vec3 to = vec3(1.0 / 24.0);
		vec3 p = goc;
		if (hang > 5.5) {
			p += COLOR.xyz * t + vec3(0.0, -4.9 * t * t, 0.0);
			p.y = max(p.y, goc.y + 0.03);
			to *= INSTANCE_CUSTOM.w > 0.7 ? 2.6 : 1.7;
			mau = tong * 0.72;
			dam = 1.0 - smoothstep(0.75, 1.0, u);
		} else {
			float ham = (1.0 - exp(-3.2 * t)) / 3.2;       // bung nhanh rồi khựng lại trong không khí
			p += COLOR.xyz * ham + gio * t * t * 0.5;
			to *= 32.0;
			mau = mix(mix(tong, vec3(s), 0.05), vec3(1.0), 0.24);
			dam = COLOR.a;
		}
		khung = floor(min(u, 0.999) * 8.0);
		bool lat = fract(INSTANCE_CUSTOM.w * 7.0) > 0.5;
		vec3 phai = INV_VIEW_MATRIX[0].xyz;
		vec3 len_ = INV_VIEW_MATRIX[1].xyz;
		vec3 w = p + phai * VERTEX.x * to.x * (lat ? -1.0 : 1.0) + len_ * (VERTEX.y + (hang > 5.5 ? 0.0 : 0.44)) * to.y;
		VERTEX = (inverse(MODEL_MATRIX) * vec4(w, 1.0)).xyz;
	}
}

void fragment() {
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 1.0, 0.0, 0.0)).xyz);      // hắt sáng như mặt đất
	if (hang > 5.5) {
		ALBEDO = mau;
		ALPHA = dam;
	} else {
		vec4 a = texture(anh, (vec2(khung, hang) + clamp(UV, 0.01, 0.99)) / vec2(8.0, 6.0));
		if (a.a < 0.05) discard;
		ALBEDO = min(mau * mix(0.66, 1.18, smoothstep(0.25, 0.95, a.r)), vec3(1.0));
		ALPHA = a.a * dam;
	}
	ROUGHNESS = 1.0;
}
