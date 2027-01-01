extends MultiMeshInstance3D
## Bụi tung theo bước chạy của nhân vật (khong_khi.gd tự tạo, map nào cũng có).
## Chạy bộ: mỗi lần bàn chân nện xuống bung một cụm bụi nhỏ và vài hạt đất. Cưỡi ngựa: hai vó sau rồi hai vó trước, bụi cuộn to, đất đá văng ngược lại.
## Vừa phóng đi, phanh gấp hay quặt ngang thì xoẹt ra một đám dày hơn. Dưới nước thì thôi (loi_nuoc.gd lo bọt nước).

const SO := 220
const GIAY_PHI := [2, 3, 5, 6]        # khung (trên 8) lúc vó chạm đất: 2, 3 vó sau; 5, 6 vó trước
var nv: CharacterBody3D
var bat := true
var gio := Vector3.ZERO               # gió của map đẩy bụi trôi
var mem := 0.6                        # đất cứng 0.6; map cát, map tuyết (có in dấu chân) 1.0
var ke := 0
var t := 0.0
var pha_cu := -1
var van_cu := Vector3.ZERO
var nghi := 0.0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.use_custom_data = true
	m.use_colors = true
	m.mesh = QuadMesh.new()
	m.instance_count = SO
	for i in SO:
		m.set_instance_transform(i, Transform3D(Basis(), Vector3(0, -90, 0)))
		m.set_instance_custom_data(i, Color(-99, 0, 0.1, 0))
	multimesh = m
	custom_aabb = AABB(Vector3(-200, -20, -200), Vector3(400, 80, 400))
	var v := ShaderMaterial.new()
	v.shader = preload("res://canh/khong_khi/bui_chay.gdshader")
	v.set_shader_parameter("anh", preload("res://canh/khong_khi/bui_chay.png"))
	v.render_priority = 1
	material_override = v
	var canh := nv.get_parent()
	for n in canh.get_children():
		var sc: Script = n.get_script()
		if sc == null:
			continue
		if sc.resource_path in ["res://canh/dau_chan_tuyet.gd", "res://canh/gio_cat.gd"]:
			mem = 1.0
			if "chieu" in n:
				gio = Vector3(0.9 * n.chieu, 0, 0)
	v.set_shader_parameter("gio", gio)
	_lay_mat_dat(canh.get_node_or_null("MatDat"), v)


func _anh_dat(d: MeshInstance3D) -> Texture2D:
	if d.mesh == null or d.mesh.get_surface_count() == 0:
		return null
	var vl: Material = d.material_override if d.material_override else d.get_active_material(0)
	return (vl as ShaderMaterial).get_shader_parameter("anh") as Texture2D if vl is ShaderMaterial else null


## Ảnh mặt đất của map để nhuộm bụi. Map có đất cao thấp thì MatDat chỉ giữ ảnh 8x8 trống, ảnh thật (nen_*.png) nằm ở lưới đất khác.
func _lay_mat_dat(d: MeshInstance3D, v: ShaderMaterial) -> void:
	if d == null or d.mesh == null:
		return
	var a := _anh_dat(d)
	if a == null or a.get_width() < 64:
		a = null
		for n in d.get_parent().find_children("*", "MeshInstance3D", true, false):
			var k := _anh_dat(n)
			if k and k.get_width() >= 64 and k.resource_path.get_file().begins_with("nen"):
				a = k
				break
	if a == null:
		return
	var hop := d.global_transform * d.mesh.get_aabb()
	v.set_shader_parameter("dat", a)
	v.set_shader_parameter("vung", Vector4(hop.position.x, hop.position.z, hop.size.x, hop.size.z))


func _them(p: Vector3, hang: int, song: float, van: Vector3, dam := 1.0) -> void:
	p.y = maxf(p.y, MatCao.cao_tai(p.x, p.z)) + 0.02
	multimesh.set_instance_transform(ke, Transform3D(Basis(), p))
	multimesh.set_instance_color(ke, Color(van.x, van.y, van.z, dam))
	multimesh.set_instance_custom_data(ke, Color(t, hang, song, randf()))
	ke = (ke + 1) % SO


func _lech(r: float) -> Vector3:
	return Vector3(randf_range(-r, r), 0, randf_range(-r, r) * 0.7)


## Một cú nện: to = cụm bụi lớn (vó ngựa), so cụm, vun hạt đất; h = hướng đang chạy.
func _nen(p: Vector3, h: Vector3, to: bool, so: int, vun: int, manh := 1.0) -> void:
	for i in so:
		var v := -h * randf_range(0.5, 1.7) * manh + _lech(0.6) + Vector3(-h.z, 0, h.x) * randf_range(-1.0, 1.0) * (1.5 if to else 0.8) * (1.0 + 0.9 * absf(h.z)) + Vector3(0, randf_range(0.2, 0.8), 0)
		_them(p + _lech(0.16), randi_range(3, 5) if to else randi_range(0, 2), randf_range(0.75, 1.15) if to else randf_range(0.42, 0.68), v, 0.72 + 0.2 * mem)
	for i in vun:
		_them(p + _lech(0.1), 6, randf_range(0.35, 0.6), -h * randf_range(0.8, 2.8) * manh + _lech(1.0) + Vector3(0, randf_range(1.3, 2.9), 0))


func _process(delta: float) -> void:
	t += delta
	(material_override as ShaderMaterial).set_shader_parameter("gio_nay", t)
	if nv == null or not bat:
		return
	nghi -= delta
	var van := nv.get_real_velocity()
	van.y = 0.0
	var nhanh := van.length()
	var p := nv.position
	var dat := MatCao.cao_tai(p.x, p.z)
	var truoc := van_cu
	van_cu = van_cu.lerp(van, 1.0 - exp(-14.0 * delta))
	if dat < -0.1 or p.y > dat + 0.25 or not nv.visible or nhanh > 30.0:      # lội nước, đang nhảy, vừa qua cổng
		pha_cu = -1
		return
	var cuoi: bool = nv.cuoi
	var h := van / nhanh if nhanh > 0.5 else Vector3.ZERO
	# phóng đi, phanh gấp, quặt ngang
	if nghi <= 0.0:
		var nguong := 6.5 if cuoi else 5.0
		var tn := truoc.length()
		if tn > nguong and (nhanh < tn * 0.45 or h.dot(truoc / tn) < 0.35):
			nghi = 0.45
			_nen(p + truoc / tn * (0.7 if cuoi else 0.3), -truoc / tn, cuoi, roundi((5 if cuoi else 4) * mem), roundi((9 if cuoi else 5) * mem), 1.5)
		elif tn < 1.6 and nhanh > (3.5 if cuoi else 4.6):
			nghi = 0.45
			_nen(p - h * (0.8 if cuoi else 0.2), h, cuoi, roundi((5 if cuoi else 4) * mem), roundi((8 if cuoi else 4) * mem), 1.4)
	# từng nhịp chân
	var s: AnimatedSprite3D = nv.hinh_ngua if cuoi else nv.hinh
	var dang := String(s.animation)
	if not s.visible or not (dang.begins_with("phi") or dang.begins_with("chay")) or nhanh < 3.0:
		pha_cu = -1
		return
	var pha := s.frame * 8 / maxi(s.sprite_frames.get_frame_count(s.animation), 1)
	if pha == pha_cu:
		return
	pha_cu = pha
	var ngang := Vector3(-h.z, 0, h.x)
	if cuoi:
		if pha in GIAY_PHI:
			var sau := pha < 4
			var ben := 0.16 if pha % 2 == 0 else -0.16
			_nen(p + h * (-0.85 if sau else 0.55) + ngang * ben, h, true, 3 if mem > 0.9 and sau else 2, roundi((4 if sau else 2) * mem), 1.25)
			if sau:
				_nen(p - h * 1.0 - ngang * ben, h, false, 2, 0)
	elif pha == 2 or pha == 6:
		_nen(p - h * 0.12 + ngang * (0.13 if pha == 2 else -0.13), h, false, 3 if mem > 0.9 else 2, roundi(3 * mem))
