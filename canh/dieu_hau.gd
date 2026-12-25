extends Node3D
## Diều hâu (Milvus migrans, đuôi chẻ nông) lượn vòng nhờ gió dựng từ hẻm lên: xoè cánh lượn là chính, lâu lâu mới vỗ vài nhịp.
## Mỗi con một vòng: Vector4(x tâm, độ cao, z tâm, bán kính). Đầu luôn theo hướng bay, thân nghiêng vào trong vòng, vòng lượn trôi dần sang tây rồi về.

@export var luoi: Mesh
@export var chat: ShaderMaterial
@export var vung: Array[Vector4] = []
@export var co := 0.8
## Bóng chim lướt trên mặt đất.
@export var bong_dat := false
var chim: Array = []
var rng := RandomNumberGenerator.new()
var t := 0.0


func _ready() -> void:
	rng.seed = 31
	for i in vung.size():
		var m := MeshInstance3D.new()
		m.mesh = luoi
		m.material_override = chat
		m.extra_cull_margin = 2.0
		add_child(m)
		var b: MeshInstance3D = null
		if bong_dat:
			b = _tao_bong()
		chim.append({"b": b, "m": m, "goc": rng.randf() * TAU, "chieu": 1.0 if i % 2 == 0 else -1.0, "toc": rng.randf_range(4.2, 5.2), "pha": 0.0, "vo": 0.0, "cho": rng.randf_range(4.0, 11.0), "con": 0.0, "lech": rng.randf() * TAU})


func _cho(c: Dictionary, v: Vector4, goc: float, luc: float) -> Vector3:
	var r := v.w * (1.0 + 0.16 * sin(luc * 0.11 + c.lech))
	return Vector3(v.x - 3.0 * sin(luc * 0.05 + c.lech) + cos(goc) * r, v.y + 1.3 * sin(luc * 0.17 + c.lech) + 0.5 * sin(goc * 2.0), v.z + sin(goc) * r * 0.8)


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	t += delta
	for i in chim.size():
		var c: Dictionary = chim[i]
		var v := vung[i]
		c.cho -= delta
		if c.cho <= 0.0:
			c.con = rng.randf_range(1.0, 1.9)                   # một đợt vỗ ngắn
			c.cho = c.con + rng.randf_range(7.0, 15.0)
		c.con -= delta
		c.vo = move_toward(c.vo, 0.85 if c.con > 0.0 else 0.0, delta * 2.4)
		c.pha += delta * TAU * 2.1 * c.vo
		c.goc += c.chieu * c.toc / v.w * delta
		var p := _cho(c, v, c.goc, t)
		var q := _cho(c, v, c.goc + c.chieu * 0.06, t + 0.06 * v.w / c.toc)
		var b := Basis.looking_at((q - p).normalized(), Vector3.UP)
		b = b * Basis(Vector3(0, 0, 1), -c.chieu * (0.42 + 0.08 * sin(t * 0.9 + c.lech)))
		var m: MeshInstance3D = c.m
		m.transform = Transform3D(b.scaled_local(Vector3.ONE * co), p)
		if c.b:                                    # nắng chếch: bóng lệch về phía đông nam so với chim
			var dat := Vector3(p.x + p.y * 0.42, 0.0, p.z + p.y * 0.55)
			dat.y = maxf(MatCao.cao_tai(dat.x, dat.z), -0.5) + 0.07
			c.b.position = dat
			c.b.rotation.y = atan2(-(q.x - p.x), -(q.z - p.z))
		m.set_instance_shader_parameter("pha", c.pha)
		m.set_instance_shader_parameter("vo", c.vo)


func _tao_bong() -> MeshInstance3D:
	var im := Image.create(32, 24, false, Image.FORMAT_RGBA8)
	for y in 24:
		for x in 32:
			var u := absf(x - 15.5) / 15.5
			var canh := absf(y - 9.0 - u * u * 5.0) < 3.4 * (1.0 - u * 0.75)      # hai cánh vuốt về sau
			var than := u < 0.11 and y > 3 and y < 21
			im.set_pixel(x, y, Color(1, 1, 1, 1) if canh or than else Color(1, 1, 1, 0))
	var vl := StandardMaterial3D.new()
	vl.albedo_texture = ImageTexture.create_from_image(im)
	vl.albedo_color = Color(0.10, 0.12, 0.06, 0.34)
	vl.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	vl.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR
	var ph := PlaneMesh.new()
	ph.size = Vector2(2.6, 1.9)
	ph.material = vl
	var b := MeshInstance3D.new()
	b.mesh = ph
	b.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(b)
	return b
