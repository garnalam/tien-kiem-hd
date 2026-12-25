shader_type spatial;
// Vòng đá chạm quanh năm cột Tế Đàn: rãnh chạm phát sáng màu của vùng. suc = 1 sáng đều, càng nhỏ càng tối và chập chờn.
render_mode unshaded, cull_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 mau : source_color = vec3(1.0);
uniform float suc = 1.0;
uniform float pha = 0.0;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;

float nhip(float t) {
	float n = sin(t * 1.3 + pha) * 0.5 + 0.5;
	float chap = step(0.35, fract(sin(floor(t * 7.0 + pha * 3.0) * 12.9898) * 43758.5453));      // chập chờn theo từng nấc thời gian
	float dot_ = smoothstep(0.55, 0.9, sin(t * 0.7 + pha * 1.7) * 0.5 + 0.5);                     // từng cơn
	return mix(mix(0.25, 0.75, n) * mix(1.0, chap, dot_), 0.88 + 0.12 * n, suc);
}

void fragment() {
	// người đứng sau cột thì vòng cũng thưa đi như thân cột (cùng cách với canh/vat_the.gdshader)
	vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
	if (VERTEX.z > nv.z + 1.4) {
		float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
		ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
		float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
		if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) { discard; }
	}
	float l = texture(anh, UV).r;
	float s = floor(nhip(TIME) * 10.0 + 0.5) / 10.0;
	ALBEDO = mau * mix(0.20, 1.0, smoothstep(0.15, 0.85, l)) * mix(0.34, 1.12, s);
}
