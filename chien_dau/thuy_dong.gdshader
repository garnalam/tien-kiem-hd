shader_type spatial;
// Thân rồng Thủy Long: dải nước uốn lượn nối từ đầu trượng tới cổ rồng (thuy_long_bay.gd dựng lưới mỗi khung).
// UV.x = vị trí dọc thân tính bằng pixel (24 pixel một mét), UV.y = 0 mép trên .. 1 mép dưới.
// Vân nước chien_dau/thuy_dong.png (tools/ve_dong_nuoc.py) trôi về phía đầu rồng, hai mép gợn sóng có viền tối.
render_mode cull_disabled, specular_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest, repeat_enable;
uniform float troi = 0.0;   // vân trôi bao nhiêu pixel
uniform float tan = 0.0;    // 1 = tan hết
uniform float phat = 0.55;  // tự phát sáng như hình rồng
uniform float day = 24.0;   // số hàng pixel ngang thân (chiều cao vân thuy_dong.png)
const vec3 VIEN = vec3(0.004, 0.035, 0.118);

void fragment() {
	float x = floor(UV.x);
	float y = floor(UV.y * day);
	// mép trên là ngọn bọt tung, mép dưới gợn nhẹ
	float e1 = 1.0 + 0.8 * sin(x * 0.09 - TIME * 8.0) + 0.5 * sin(x * 0.033 + TIME * 3.0);
	float e2 = 0.8 + 0.6 * sin(x * 0.11 + TIME * 7.0 + 1.0) + 0.4 * sin(x * 0.04 - TIME * 3.0);
	if (y < e1 || y > day - 1.0 - e2) {
		discard;
	}
	float n = fract(sin(dot(vec2(x, y), vec2(12.9898, 78.233))) * 43758.5453);
	if (n < tan) {
		discard;
	}
	vec3 c = texture(anh, vec2((x - troi + 0.5) / 128.0, (y + 0.5) / day)).rgb;
	if (y < e1 + 1.0 || y > day - 2.0 - e2) {
		c = VIEN;
	}
	ROUGHNESS = 1.0;
	ALBEDO = c * (1.0 - phat);
	EMISSION = c * phat;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
