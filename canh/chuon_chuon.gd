extends Node3D
## Chuồn chuồn đỏ quanh đám sen: treo mình tại chỗ, cánh rung mờ, rồi vụt sang chỗ khác theo đường thẳng, đầu luôn quay về hướng bay.

## Vector3(x, z, lệch nhịp) của đám sen.
@export var cho: PackedVector3Array = []
@export var luoi: Mesh
@export var chat: Material
@export var co := 0.85
var con: Array = []
var rng := RandomNumberGenerator.new()


func _ready() -> void:
	rng.seed = 17
	for c in cho:
		var m := MeshInstance3D.new()
		m.mesh = luoi
		m.material_override = chat
		m.scale = Vector3.ONE * co
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(m)
		var p := Vector3(c.x, 0.1, c.y)
		m.position = p
		con.append({"nut": m, "nha": p, "tu": p, "toi": p, "t": 1.0, "cho": rng.randf_range(0.4, 2.5), "dai": 1.0, "huong": rng.randf() * TAU, "pha": c.z, "ngam": false})


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	var gio := Time.get_ticks_msec() / 1000.0
	for c in con:
		var m: MeshInstance3D = c.nut
		if c.t >= 1.0:
			c.cho -= delta
			if c.cho < 0.3 and not c.ngam:      # quay đầu nhắm hướng trước rồi mới lao
				c.ngam = true
				c.tu = c.toi
				c.toi = c.nha + Vector3(rng.randf_range(-2.0, 2.0), rng.randf_range(-0.5, 0.7), rng.randf_range(-1.1, 1.1))
				var d: Vector3 = c.toi - c.tu
				c.dai = maxf(0.18, d.length() / 5.5)
				c.huong = atan2(-d.x, -d.z)
			if c.cho < 0.0:
				c.ngam = false
				c.t = 0.0
				c.cho = rng.randf_range(0.6, 3.2)
		else:
			c.t = minf(1.0, c.t + delta / c.dai)
		m.rotation.y = lerp_angle(m.rotation.y, c.huong, 1.0 - exp(-14.0 * delta))
		var u := smoothstep(0.0, 1.0, c.t)
		if c.ngam:
			u = 0.0
		m.position = (c.tu as Vector3).lerp(c.toi, u) + Vector3(sin(gio * 2.3 + c.pha) * 0.05, sin(gio * 3.1 + c.pha) * 0.06, 0.0)
		# cánh rung: ép nhẹ bề ngang theo nhịp rất nhanh cho ra vệt nhoè
		m.scale.x = co * (0.86 + 0.14 * sin(gio * 71.0 + c.pha * 3.0))
