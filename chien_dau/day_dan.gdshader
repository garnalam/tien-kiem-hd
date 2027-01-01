shader_type spatial;
// Một sợi dây đàn căng giữa hai điểm (phái Đàn, day_dan.gd): lõi trắng kem, viền vàng, mép nâu đậm cho nổi trên cát; rung như dây thật, tắt dần. Vẽ đúng cỡ điểm ảnh.
render_mode unshaded, cull_disabled, depth_draw_never;

uniform float dai = 4.0;       // dây dài bao nhiêu (m)
uniform float cao = 1.0;       // tấm vẽ cao bao nhiêu (m)
uniform float rung = 0.0;      // biên độ rung (m)
uniform float tin = -1.0;      // tiếng đàn đang chạy tới đâu trên dây (0..1), âm = không có
uniform float tan = 0.0;
const float PX = 0.0366667;

void fragment() {
	float x = (floor(UV.x * dai / PX) + 0.5) * PX;
	float y = (floor((0.5 - UV.y) * cao / PX) + 0.5) * PX;
	float k = 3.14159 / dai;
	float bung = sin(x * k);
	float lech = rung * (0.7 * bung * sin(TIME * 62.0) + 0.45 * sin(x * k * 3.0) * sin(TIME * 91.0 + 1.0) + 0.3 * sin(x * k * 7.0) * sin(TIME * 47.0));
	float g = tin < 0.0 ? 9.0 : abs(x - tin * dai);
	float phong = max(0.0, 1.0 - g / 0.55);            // cục tiếng đàn phồng lên chỗ đang chạy
	lech += phong * 0.13 * sin(x * 24.0 - TIME * 70.0);
	float d = abs(y - lech);
	float r = 0.028 + 0.05 * phong;
	vec3 mau;
	if (d < r) {
		mau = vec3(1.0, 0.97, 0.82);
	} else if (d < r + 0.037 + 0.03 * phong) {
		mau = vec3(1.0, 0.73, 0.24);
	} else if (d < r + 0.075 + 0.03 * phong) {
		mau = vec3(0.36, 0.17, 0.07);
	} else {
		discard;
	}
	if (fract(sin(floor(x / 0.11) * 91.7) * 4375.5) < tan) {      // đứt thành từng khúc
		discard;
	}
	ALBEDO = pow(mau, vec3(1.9)) * 1.2;
}
