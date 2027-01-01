shader_type spatial;
// Viền mực quanh nốt đá: phình khối ra theo hướng ra ngoài của mép (COLOR.gb).
render_mode cull_front, unshaded, shadows_disabled;
void vertex() { VERTEX = COLOR.a < 0.5 ? vec3(0.0) : VERTEX + vec3((COLOR.gb * 2.0 - 1.0) * 0.063, 0.0); }      // a = 0: bậc bên trong khối, không viền
void fragment() { ALBEDO = vec3(0.016, 0.010, 0.008); }
