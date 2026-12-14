shader_type canvas_item;
// Logo: dải sáng chéo quét qua mỗi vài giây, sáng mạnh trên lưỡi kiếm và viền vàng.

uniform float chu_ky = 4.5;
uniform float do_sang = 0.0;   // 0..1, script kéo lên khi logo vừa hiện (loé sáng)

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float t = mod(TIME, chu_ky) / chu_ky;           // 0..1
	float vi_tri = t * 2.2 - 0.6;
	float d = (UV.x + UV.y * 0.45) * 0.7 - vi_tri;
	float dai = exp(-d * d * 900.0);
	float sang = dot(c.rgb, vec3(0.299, 0.587, 0.114));
	float kim_loai = smoothstep(0.5, 0.85, sang);
	c.rgb += dai * (0.15 + kim_loai * 0.8) * vec3(1.0, 0.95, 0.8);
	c.rgb += do_sang * vec3(1.0, 0.9, 0.7);
	COLOR = c;
}
