shader_type spatial;
// Hiệu ứng trong mờ thật (trận pháp, ánh trăng, vũng nước đang tan): cùng thông số với hinh.gdshader nhưng hòa màu với phía sau thay vì lấm tấm hạt.
render_mode unshaded, cull_disabled, depth_draw_never;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_linear;
uniform float tan = 0.0;        // 1 = biến mất
uniform float phat = 1.0;
uniform float trang = 0.0;      // 1 = trắng xoá
uniform float lui = 1.0;        // >1: đẩy độ sâu ra xa máy quay, hình trên màn giữ nguyên
instance uniform float dat = 0.0;       // mặt sàn chỗ này cao bao nhiêu (m): đứng trên đài thì hình không chìm xuống dưới mặt đài (dung_hinh.gd nen())
uniform float san = 0.06;       // mặt đất của hình này cao bao nhiêu (m): nhiều hình nằm chồng trên đất thì hình trên cao hơn một chút

vec2 pixel_min(vec2 uv, vec2 co) {
	vec2 p = uv * co;
	vec2 khe = floor(p + 0.5);
	vec2 rong = max(fwidth(p), vec2(0.0001));
	return (khe + clamp((p - khe) / rong, -0.5, 0.5)) / co;
}

void fragment() {
	vec4 c = texture(anh, pixel_min(UV, vec2(textureSize(anh, 0))));
	ALBEDO = mix(c.rgb * phat, vec3(1.0), trang);
	ALPHA = c.a * (1.0 - tan);
	vec3 v = noi_len_san(VERTEX * lui, dat, san, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y);
	vec4 p = PROJECTION_MATRIX * vec4(v, 1.0);
	DEPTH = p.z / p.w;
}
