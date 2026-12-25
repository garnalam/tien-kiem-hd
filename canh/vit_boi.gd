extends Node3D
## Vịt cổ xanh trên kênh: mỗi vùng một đôi trống mái, thong thả bơi vòng, con mái theo sau con trống; thỉnh thoảng chúi đầu mò rong, đuôi chổng lên trời.

const Bien := preload("res://canh/mat_bien.gd")
@export var luoi_duc: Mesh
@export var luoi_cai: Mesh
@export var chat_duc: Material
@export var chat_cai: Material
@export var vat_vong: ShaderMaterial
## Vector4(x, z, bán kính ngang, bán kính dọc) của vùng bơi.
@export var vung: Array[Vector4] = []
@export var co := 1.35
var vit: Array = []
var rng := RandomNumberGenerator.new()


func _ready() -> void:
	rng.seed = 41
	var q := PlaneMesh.new()
	q.size = Vector2(2, 2)
	for i in vung.size():
		var s := rng.randf() * TAU
		for j in 2:
			var m := MeshInstance3D.new()
			m.mesh = luoi_duc if j == 0 else luoi_cai
			m.material_override = chat_duc if j == 0 else chat_cai
			m.scale = Vector3.ONE * co * (1.0 if j == 0 else 0.92)
			add_child(m)
			var r := MeshInstance3D.new()
			r.mesh = q
			r.material_override = vat_vong
			r.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			add_child(r)
			vit.append({"nut": m, "vong": r, "v": i, "s": s - j * 0.55, "lech": j * 0.35, "pha": rng.randf() * TAU, "mo": rng.randf_range(6.0, 16.0), "chui": -1.0, "tuoi": rng.randf(), "huong": 0.0, "lan": 1.0})


func _tren(v: Vector4, s: float, lech: float) -> Vector2:
	return Vector2(v.x + (v.z - lech) * cos(s), v.y + (v.w - lech * 0.4) * sin(s) + 0.25 * sin(s * 2.0))


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	for c in vit:
		var v: Vector4 = vung[c.v]
		c.mo -= delta
		if c.chui < 0.0 and c.mo < 0.0:
			c.chui = 0.0
		var chui := 0.0
		if c.chui >= 0.0:
			c.chui += delta / 3.4
			chui = smoothstep(0.0, 0.16, c.chui) * smoothstep(1.0, 0.84, c.chui)
			if c.chui >= 1.0:
				c.chui = -1.0
				c.mo = rng.randf_range(9.0, 20.0)
		# đạp chân từng nhịp: lướt nhanh rồi chậm lại; đang mò rong thì đứng yên
		var d := _tren(v, c.s + 0.01, c.lech) - _tren(v, c.s, c.lech)
		var toc: float = (0.55 + 0.20 * sin(Bien.t * 1.7 + c.pha)) * (1.0 - chui)
		c.s += delta * toc * 0.01 / maxf(d.length(), 0.004)
		var p := _tren(v, c.s, c.lech)
		var m: MeshInstance3D = c.nut
		c.huong = atan2(-d.y, d.x)
		var y := Bien.muc + Bien.cao(p.x, p.y)
		m.position = Vector3(p.x, y + 0.02 + 0.015 * sin(Bien.t * 2.6 + c.pha) - 0.10 * chui, p.y)
		m.rotation = Vector3(0.0, c.huong, -1.15 * chui + 0.03 * sin(Bien.t * 2.1 + c.pha))
		c.tuoi += delta / 2.2
		if c.tuoi >= 1.0:
			c.tuoi = 0.0
			c.vong.position = Vector3(p.x, y, p.y)
		c.vong.position.y = y + 0.05
		c.vong.scale = Vector3.ONE * (0.35 + c.tuoi * 0.85)
		c.vong.set_instance_shader_parameter("tuoi", 0.25 + c.tuoi * 0.75)
