// Sàn cao thấp của cả cảnh (đài, bậc, bục), MatCao vẽ sẵn thành tấm hình độ cao.
// Hình của chiêu lấn vào đài thì phần đó vẽ đè lên mặt đài, không bị đài che mất.
global uniform sampler2D san_canh : filter_linear, repeat_disable;
global uniform vec4 san_vung;          // góc x, z và 1/rộng, 1/sâu (m); z = 0: cảnh phẳng

const float CAO_HON = 2.6;             // vách cao hơn chỗ ra chiêu quá bấy nhiêu thì vẫn che chiêu như thường (đất dốc thì không bao giờ che)

// x: mặt sàn cao bao nhiêu; y: 1 = đất dốc (cồn cát, sườn đồi).
vec2 san_tai(vec2 p) {
	vec2 h = vec2(0.0);
	for (int i = 0; i < 4; i++) {      // dò rộng ra một chút, mép đài không lẹm vào hình
		vec2 o = (p + 0.18 * vec2(i % 2 == 0 ? -1.0 : 1.0, i < 2 ? -1.0 : 1.0) - san_vung.xy) * san_vung.zw;
		if (o == clamp(o, 0.0, 1.0)) {
			h = max(h, textureLod(san_canh, o, 0.0).rg);
		}
	}
	return h;
}

// Đất dốc: điểm này phải nâng lên / hạ xuống bao nhiêu để nằm theo mặt đất thật.
float theo_doc(vec2 p, float goc_y) {
	if (san_vung.z <= 0.0) {
		return 0.0;
	}
	vec2 s = san_tai(p);
	return s.y > 0.5 ? clamp(s.x - goc_y, -2.5, 2.5) : 0.0;
}

// Hình bị đẩy ra xa máy quay (lui > 1, bóng lướt nằm sau người): lấy chỗ xa nhất trên đường nhìn mà chưa chui xuống đất.
// Không dùng noi_len_san cho nó được: trên sườn dốc nó bị kéo quá tay, bóng nhảy ra trước che mất người.
vec3 lui_toi_dat(vec3 v, float lui, float dat, float day, mat4 ve_the_gioi) {
	for (int i = 0; i < 16; i++) {
		vec3 x = v * mix(lui, 1.0, float(i) / 16.0);
		vec3 w = (ve_the_gioi * vec4(x, 1.0)).xyz;
		float mat = dat + day;
		if (san_vung.z > 0.0) {
			mat = max(mat, san_tai(w.xz).x + day);
		}
		if (w.y >= mat) {
			return x;
		}
	}
	return v;
}

// Đưa điểm v (toạ độ máy quay) lại gần máy quay cho tới khi nằm trên mặt sàn: hình trên màn giữ nguyên, chỉ đổi độ sâu.
// dat: mặt sàn chỗ ra chiêu; day: hình cao hơn mặt sàn bao nhiêu (m).
vec3 noi_len_san(vec3 v, float dat, float day, mat4 ve_the_gioi, float cao_may) {
	for (int i = 0; i < 4; i++) {
		vec3 w = (ve_the_gioi * vec4(v, 1.0)).xyz;
		float mat = dat + day;
		if (san_vung.z > 0.0) {
			vec2 h = san_tai(w.xz);
			mat = h.y > 0.5 || h.x < max(dat, 0.0) + CAO_HON ? max(mat, h.x + day) : mat;
		}
		if (w.y >= mat || mat >= cao_may) {
			break;
		}
		v *= (cao_may - mat) / (cao_may - w.y);
	}
	return v;
}
