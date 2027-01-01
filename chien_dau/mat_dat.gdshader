shader_type spatial;
// Hình nằm trên mặt đất, nhìn đúng góc máy: mặt gương, bóng soi dưới nước, trời sao, vòng thái cực, bóng đổ của cá.
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;

#include "res://chien_dau/san.gdshaderinc"

uniform sampler2D anh : source_color, filter_nearest;
uniform vec4 vung = vec4(0.0, 0.0, 1.0, 1.0);   // phần của tấm hình: x, y, rộng, cao (0..1)
uniform float mo = 1.0;
uniform float sang = 0.0;       // 1 = trắng xoá
uniform float nhan = 1.0;       // nhân độ sáng
uniform float goc = 0.0;        // xoay trong mặt đất (hình tròn)
uniform float mem = 0.0;        // rìa hình tròn tan dần trong khoảng này (0: không cắt tròn)
uniform float soi = 0.0;        // 1 = bóng dưới nước: nhuộm xanh theo độ sáng
uniform float toi = 0.0;        // 1 = bóng đổ một màu tối
uniform vec4 bau = vec4(0.0);   // chỉ hiện trong hình bầu dục này: tâm x, z, nửa rộng x, z (m)

varying vec3 cho;

void vertex() {
	cho = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	if (mem > 0.0) {
		p = vec2(p.x * cos(goc) + p.y * sin(goc), -p.x * sin(goc) + p.y * cos(goc)) * 0.92;
	}
	vec4 c = texture(anh, vung.xy + clamp(p * 0.5 + 0.5, 0.001, 0.999) * vung.zw);
	float a = c.a;
	if (mem > 0.0) {
		a *= clamp((1.0 - r) / mem, 0.0, 1.0);
	}
	if (bau.z > 0.0 && length((cho.xz - bau.xy) / bau.zw) > 0.985) {
		a = 0.0;
	}
	vec3 m = c.rgb * nhan;
	if (soi > 0.5) {
		float l = dot(pow(max(c.rgb, vec3(0.0)), vec3(0.4545)), vec3(0.3, 0.59, 0.11));
		m = pow(clamp((vec3(6.0, 46.0, 122.0) + vec3(215.0, 200.0, 135.0) * pow(l, 0.7)) / 255.0, 0.0, 1.0), vec3(2.2));
	}
	m = mix(m, vec3(0.0014, 0.006, 0.021), toi);
	ALBEDO = mix(m, vec3(1.0), sang);
	ALPHA = a * mo;
	vec4 sau = PROJECTION_MATRIX * vec4(noi_len_san(VERTEX, -99.0, 0.04, INV_VIEW_MATRIX, CAMERA_POSITION_WORLD.y), 1.0);
	DEPTH = sau.z / sau.w;
}
