shader_type spatial;
// Vết nứt than còn đỏ trên thân cây cháy: sáng lên tối xuống chậm, mỗi đoạn một nhịp. Khoét quanh nhân vật như vat_the.gdshader.
render_mode unshaded, cull_disabled, shadows_disabled;
uniform sampler2D anh : source_color, filter_nearest;
uniform vec3 nhan_vat = vec3(0.0);
uniform float ban_kinh = 1.9;
varying vec3 w;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec3 c = texture(anh, UV).rgb;
	float n = 0.5 + 0.5 * sin(TIME * 0.9 + w.x * 0.8 + w.y * 1.7) * sin(TIME * 0.53 + w.z * 0.9 - w.y * 0.6);
	n = floor(n * 6.0 + 0.5) / 6.0;
	ALBEDO = mix(vec3(0.16, 0.05, 0.04), c * vec3(1.05, 0.78, 0.6), 0.18 + 0.82 * n);
	ivec2 o = ivec2(FRAGCOORD.xy / 2.0);
	float nguong = float((o.x & 1) * 2 + ((o.x ^ o.y) & 1)) / 4.0 + 0.2;
	vec3 nv = (VIEW_MATRIX * vec4(nhan_vat + vec3(0.0, 1.1, 0.0), 1.0)).xyz;
	if (VERTEX.z > nv.z + 1.4) {
		float r = length(VERTEX.xy / -VERTEX.z - nv.xy / -nv.z) * -nv.z;
		if (smoothstep(ban_kinh, ban_kinh * 0.55, r) > nguong) discard;
	}
}
