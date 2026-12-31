shader_type spatial;
// Cột khói lửa đốt (canh/lua_chay.gd): khói mỏng bốc thẳng rồi cuộn xoáy, loe ra, ngả theo gió và tan dần. Bên hứng nắng sáng, bên khuất tối, sát lửa hắt cam.
render_mode unshaded, depth_draw_never, shadows_disabled, cull_disabled, blend_mix;
uniform sampler2D nhieu : filter_linear, repeat_enable;
uniform vec2 co = vec2(5.0, 7.0);        // bề ngang, bề cao tấm khói (m)
uniform float day = 0.22;                // nửa bề ngang cột khói sát lửa (m)
uniform float gio = 0.0;                 // gió: âm là ngả sang tây
uniform float dam = 0.6;
uniform float lech = 0.0;
uniform vec3 toi : source_color = vec3(0.30, 0.27, 0.27);
uniform vec3 sang : source_color = vec3(0.80, 0.77, 0.74);
uniform vec3 lua : source_color = vec3(1.0, 0.48, 0.16);

void vertex() {
	vec3 phai = normalize(vec3(INV_VIEW_MATRIX[0].x, 0.0, INV_VIEW_MATRIX[0].z));
	MODELVIEW_MATRIX = VIEW_MATRIX * mat4(vec4(phai, 0.0), vec4(0.0, 1.0, 0.0, 0.0), vec4(cross(phai, vec3(0.0, 1.0, 0.0)), 0.0), MODEL_MATRIX[3]);
}

float khoi(vec2 q, float t) {            // q: mét, gốc ở ngọn lửa
	float u = q.y / co.y;
	float giua = gio * 0.085 * q.y * q.y * (1.0 - 0.45 * u) + (sin(q.y * 1.25 - t * 1.15) * 0.17 + sin(q.y * 2.3 - t * 1.9 + 1.0) * 0.07) * smoothstep(0.2, 3.0, q.y);
	float x = q.x - giua;
	vec2 w = vec2(texture(nhieu, vec2(x * 0.10 + lech, -q.y * 0.085 + t * 0.075)).r, texture(nhieu, vec2(x * 0.10 - lech, -q.y * 0.085 + t * 0.075 + 0.4)).g) - 0.5;
	x += w.x * (0.35 + 0.30 * q.y);
	float y = q.y + w.y * (0.3 + 0.16 * q.y);
	float r = day * 0.8 + 0.20 * pow(max(q.y, 0.0), 1.12);
	float cot = exp(-x * x / (r * r) * 1.35);
	float s = 1.0 / (1.0 + 0.30 * q.y);                                                          // lên cao thì cuộn khói to dần
	float n = texture(nhieu, vec2(x * 0.30 * s + lech, -y * 0.17 * s + t * 0.115)).b * 0.60 + texture(nhieu, vec2(x * 0.62 * s, -y * 0.40 * s + t * 0.215)).r * 0.28 + texture(nhieu, vec2(x * 1.25 * s, -y * 0.85 * s + t * 0.38)).g * 0.12;
	return max(cot * (0.62 + 0.55 * n) - mix(0.40, 0.60, smoothstep(0.0, 0.9, u)) + (n - 0.5) * 0.95 * cot, 0.0) * 2.4;
}

void fragment() {
	vec2 lu = co * 24.0;
	vec2 p = (floor(UV * lu) + 0.5) / lu;
	vec2 q = vec2((p.x - 0.5) * co.x, (1.0 - p.y) * co.y);
	float t = TIME * 1.35 + lech * 7.0;
	float d = khoi(q, t);
	if (d < 0.015) discard;
	float chan = khoi(q + vec2(0.13, 0.15), t) * 0.60 + khoi(q + vec2(0.32, 0.36), t) * 0.40;   // khói dày bao nhiêu về phía mặt trời
	float nang = clamp(exp(-chan * 1.9) * 0.95 + 0.10 - d * 0.10, 0.0, 1.0);
	float u = q.y / co.y;
	vec3 m = mix(toi, sang, nang);
	m = mix(m, sang, smoothstep(0.35, 1.0, u) * 0.40);
	m += lua * exp(-q.y * 1.9) * 0.50;
	float mep = 1.0 - smoothstep(0.72, 1.0, abs(p.x * 2.0 - 1.0));
	ALBEDO = m;
	ALPHA = clamp((1.0 - exp(-d * 2.1)) * dam * smoothstep(0.0, 0.07, u) * pow(1.0 - u, 0.75) * mep, 0.0, 0.92);
}
