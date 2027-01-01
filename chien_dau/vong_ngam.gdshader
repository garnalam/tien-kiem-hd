shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;

#include "res://chien_dau/san.gdshaderinc"
// Vòng dưới chân con quái đang nhắm (vong_ngam.gd). Vẽ theo ô điểm ảnh, có viền tối để thấy rõ cả trên tuyết.
// khoa = 0: vòng mảnh liền nét (tự nhắm); khoa = 1: vòng đứt bốn đoạn xoay, bốn mũi nhọn chỉ vào (đang khoá bằng Tab).

uniform vec3 mau : source_color = vec3(1.0, 0.85, 0.4);
uniform float khoa = 0.0;
uniform float hien = 1.0;
uniform float so_o = 48.0;     // vòng rộng bao nhiêu điểm ảnh

// Điểm p có nằm trong nét không; no = nới rộng nét (để lấy viền).
float net(vec2 p, float no) {
	float r = length(p);
	if (khoa < 0.5) {
		return step(abs(r - 0.84), 0.055 + no);
	}
	float goc = TIME * 0.9;
	vec2 q = mat2(vec2(cos(goc), sin(goc)), vec2(-sin(goc), cos(goc))) * p;
	// bốn đoạn cung, hở ở hai trục
	float hep = min(abs(q.x), abs(q.y));
	float cung = step(abs(r - 0.84), 0.06 + no) * step(0.24 - no, hep);
	// bốn mũi nhọn nằm ở chỗ hở, chỉ vào giữa
	float dai = max(abs(q.x), abs(q.y));
	float mui = step(0.52 - no, dai) * step(dai, 0.90 + no) * step(hep, (dai - 0.52) * 0.42 + no);
	return max(cung, mui);
}

void fragment() {
	vec2 p = (floor(UV * so_o) + 0.5) / so_o * 2.0 - 1.0;
	float trong_net = net(p, 0.0);
	float vien = net(p, 2.0 / so_o);
	ALBEDO = mix(vec3(0.05, 0.02, 0.02), mau, trong_net);
	ALPHA = max(trong_net, vien * 0.8) * hien;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
