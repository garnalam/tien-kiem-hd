shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled;
uniform sampler2D anh : source_color, filter_nearest;
varying flat vec2 o;

void vertex() {
	float dat = step(0.001, INSTANCE_CUSTOM.y);
	float khung = mod(floor(TIME * 6.0 + INSTANCE_CUSTOM.x * 3.0), 6.0);
	o = vec2(mix(khung, floor(mod(INSTANCE_CUSTOM.x * 5.0, 2.0)), dat), INSTANCE_CUSTOM.z);
	vec3 v = VERTEX * INSTANCE_CUSTOM.w;
	vec3 goc = MODEL_MATRIX[3].xyz;
	vec3 the_gioi = dat > 0.5 ? goc + vec3(v.x, 0.0, -v.y) : goc + INV_VIEW_MATRIX[0].xyz * v.x + INV_VIEW_MATRIX[1].xyz * v.y;
	MODELVIEW_MATRIX = VIEW_MATRIX;
	VERTEX = the_gioi;
}

void fragment() {
	vec4 c = texture(anh, (o + clamp(UV, 0.01, 0.99)) / vec2(6.0, 3.0));
	ALBEDO = c.rgb * 0.92;
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.5;
}
