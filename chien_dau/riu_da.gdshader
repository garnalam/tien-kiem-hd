shader_type spatial;
// Tảng đá của phái Rìu: ăn nắng, đổ bóng như đá trong map (canh/vat_the.gdshader). Màu đỉnh: độ sáng nhân vào vân đá.
render_mode cull_disabled, specular_disabled;
uniform sampler2D anh : source_color, filter_nearest;

void fragment() {
	ALBEDO = texture(anh, UV).rgb * COLOR.rgb;
	ROUGHNESS = 1.0;
}
