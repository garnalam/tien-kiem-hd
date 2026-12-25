extends "res://canh/lua_chay.gd"
## Phép tập "học bắt trước, học ném sau" của Xích Viêm Giáo: thầy phóng một chiếc tiêu rực lửa, tiêu dội qua các cột đá
## rồi học trò bắt bằng tay, tung trả lại thầy. Có người đứng gần đường tiêu bay, hay một trong hai đang nói chuyện, thì ai cầm tiêu giữ lại, không ném.
## Tệp này tự chọn khung hình cho hai người lúc ném và bắt, nên phải chạy sau canh/nguoi_cho.gd (process_priority).

@export var thay: Node3D
@export var tro: Node3D
@export var luoi: Mesh
@export var anh: Texture2D
## Tâm các cột tiêu dội vào, theo thứ tự; y là độ cao chỗ chạm.
@export var cot: PackedVector3Array
@export var ban_kinh_cot := 0.86
## Người chơi cách đường tiêu bay chưa tới ngần này thì không ném.
@export var chua := 2.6
@export var toc := 19.0

const NHIP := 8.0
const TUOI := 0.24                    # vệt lửa sống bấy nhiêu giây
const DIEM := 16
const HUONG_MAY := Vector3(0, 0.545, 0.839)
## Bàn tay cầm tiêu ở từng khung của hàng 6 (thầy ném sang phải) và hàng 6, 7 (học trò quay sang trái).
const TAY_NEM := [Vector2(-0.5, 0.9), Vector2(-0.95, 2.25), Vector2(-1.02, 1.6), Vector2(1.5, 1.6), Vector2(1.42, 1.55), Vector2(1.2, 1.37), Vector2(0.7, 1.05), Vector2(0.28, 1.0)]
const TAY_TRA := [Vector2(0.55, 1.28), Vector2(0.9, 1.3), Vector2(-0.35, 1.9), Vector2(-1.05, 2.05)]
const TAY_BAT := Vector2(-0.62, 2.15)
const TAY_CHO := Vector2(0.34, 1.35)

var tieu: MeshInstance3D
var viec := "thay_cam"
var g := 0.0
var duong: PackedVector3Array = []
var moc: PackedFloat32Array = []      # quãng đường tới từng điểm
var chang := 0
var quay := 0.0
var vet := ImmediateMesh.new()
var di := 0.0                         # quãng tiêu đã bay của lần ném này (chạy lố sau khi bắt để vệt lửa thu dần)
var toe: GPUParticles3D
var duoi: GPUParticles3D


func _ready() -> void:
	process_priority = 10
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF      # vị trí tự tính theo từng khung hình
	tieu = MeshInstance3D.new()
	tieu.mesh = luoi
	var v := StandardMaterial3D.new()
	v.albedo_texture = anh
	v.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	v.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	v.cull_mode = BaseMaterial3D.CULL_DISABLED
	v.emission_enabled = true
	v.emission_texture = anh
	v.emission_energy_multiplier = 0.5
	tieu.material_override = v
	add_child(tieu)
	var k := MeshInstance3D.new()
	k.mesh = vet
	var w := StandardMaterial3D.new()
	w.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	w.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	w.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	w.cull_mode = BaseMaterial3D.CULL_DISABLED
	w.vertex_color_use_as_albedo = true
	k.material_override = w
	k.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	k.custom_aabb = AABB(Vector3(-18, -3, -16), Vector3(36, 8, 36))
	add_child(k)
	duoi = _hat(34, 0.5, Vector2(0.2, 0.9), 0.12, 0.13,
		_mau([Color(1, 0.95, 0.6, 1), Color(1, 0.6, 0.15, 0.9), Color(0.9, 0.2, 0.05, 0.0)]), true, 1.2)
	duoi.local_coords = false
	duoi.visibility_aabb = AABB(Vector3(-20, -6, -20), Vector3(40, 12, 40))
	toe = _hat(22, 0.5, Vector2(2.4, 5.2), 0.06, 0.09,
		_mau([Color(1, 1, 0.85, 1), Color(1, 0.72, 0.25, 1), Color(1, 0.3, 0.05, 0.0)]), true, -9.0)
	toe.one_shot = true
	toe.explosiveness = 1.0
	toe.emitting = false
	(toe.process_material as ParticleProcessMaterial).spread = 70.0
	den = OmniLight3D.new()
	den.light_color = Color(1, 0.6, 0.25)
	den.omni_range = 5.0
	den.light_energy = 0.0
	add_child(den)
	# đường bay: tay thầy -> mặt từng cột -> tay học trò
	var tam: PackedVector3Array = [_tay(thay, TAY_NEM[3])]
	tam.append_array(cot)
	tam.append(_tay(tro, TAY_BAT))
	duong = tam.duplicate()
	for i in range(1, tam.size() - 1):
		var a := tam[i - 1] - tam[i]
		var b := tam[i + 1] - tam[i]
		a.y = 0.0
		b.y = 0.0
		duong[i] = tam[i] + (a.normalized() + b.normalized()).normalized() * ban_kinh_cot
	moc = [0.0]
	for i in range(1, duong.size()):
		moc.append(moc[i - 1] + duong[i].distance_to(duong[i - 1]))


func _tay(ai: Node3D, t: Vector2) -> Vector3:
	return ai.position + Vector3(t.x, t.y, 0.22)


func _khung(ai: Node3D, hang: int, f: int, lat: bool) -> void:
	if ai.dang_noi:
		return
	ai.hinh.frame = hang * ai.hinh.hframes + clampi(f, 0, 7)
	ai.hinh.flip_h = lat
	ai.vl.set_shader_parameter("lat", -1.0 if lat else 1.0)


func _ban() -> bool:
	if thay.dang_noi or tro.dang_noi:
		return true
	var nv := get_tree().current_scene.get_node_or_null("NhanVat") as Node3D
	if nv == null:
		return false
	var p := Vector2(nv.position.x, nv.position.z)
	for i in duong.size():                                # đoạn cuối là đường học trò ném trả về tay thầy
		var a := duong[i]
		var b := duong[(i + 1) % duong.size()]
		if Geometry2D.get_closest_point_to_segment(p, Vector2(a.x, a.z), Vector2(b.x, b.z)).distance_to(p) < chua:
			return true
	return false


func _doi(v: String) -> void:
	viec = v
	g = 0.0


func _process(delta: float) -> void:
	g += delta
	var f := int(g * NHIP)
	var bay := false
	match viec:
		"thay_cam":                                      # thầy cầm tiêu, chờ sân trống
			tieu.position = _tay(thay, TAY_CHO)
			if g > 1.5 and not _ban():
				_doi("nem")
		"nem":
			_khung(thay, 6, f, false)
			tieu.position = _tay(thay, TAY_NEM[mini(f, 3)])
			if f >= 3:
				_doi("bay")
				chang = 1
				di = 0.0
		"bay":
			bay = true
			_khung(thay, 6, 3 + f, false) if f < 5 else null
			var s := g * toc
			var het := moc[moc.size() - 1]
			while chang < moc.size() - 1 and s >= moc[chang]:
				toe.position = duong[chang]
				toe.restart()
				chang += 1
			if s >= het:
				_doi("bat")
				tieu.position = duong[duong.size() - 1]
			else:
				tieu.position = _cho(s)
				if het - s < toc * 0.25:
					_khung(tro, 6, int((0.25 - (het - s) / toc) * NHIP), false)
		"bat":                                           # tay khép lại, người dội về sau theo đà
			_khung(tro, 6, 2 + f, false)
			tieu.position = _tay(tro, TAY_BAT) + Vector3(0.16 * exp(-g * 7.0) * sin(g * 26.0), 0, 0)
			if g > 1.5 and not _ban():
				_doi("tra")
		"tra":
			_khung(tro, 7, f, false)
			tieu.position = _tay(tro, TAY_TRA[mini(f, 3)])
			if f >= 3:
				_doi("ve")
		"ve":
			if f < 5:
				_khung(tro, 7, 3 + f, false)
			var u := minf(g / 0.8, 1.0)
			tieu.position = _tay(tro, TAY_TRA[3]).lerp(_tay(thay, TAY_NEM[4]), u) + Vector3(0, sin(u * PI) * 1.1, 0)
			if g > 0.5:
				_khung(thay, 6, 4, false)
			if u >= 1.0:
				_doi("nhan")
		"nhan":
			_khung(thay, 6, 4 + f, false)
			tieu.position = _tay(thay, TAY_NEM[mini(4 + f, 7)])
			if f >= 3:
				_doi("thay_cam")
	quay += delta * (26.0 if bay else 9.0 if viec == "ve" else 0.0)
	tieu.basis = Basis(Vector3.RIGHT, -0.85) * Basis(Vector3.BACK, -quay) * Basis().scaled(Vector3.ONE * (1.0 if bay else 0.72))
	duoi.position = tieu.position
	duoi.emitting = bay
	den.position = tieu.position
	den.light_energy = move_toward(den.light_energy, 1.6 if bay else 0.0, delta * 8.0)
	_ve_vet(delta)


## Chỗ của tiêu sau khi bay được quãng s (đường gấp khúc qua các cột, hơi vồng lên giữa mỗi chặng).
func _cho(s: float) -> Vector3:
	var i := 1
	while i < moc.size() - 1 and s > moc[i]:
		i += 1
	var u := clampf((s - moc[i - 1]) / (moc[i] - moc[i - 1]), 0.0, 1.0)
	return duong[i - 1].lerp(duong[i], u) + Vector3(0, sin(u * PI) * 0.16, 0)


## Dải lửa kéo sau chiếc tiêu: quầng cam mờ bên ngoài, lõi vàng trắng mảnh bên trong. Dựng thẳng từ đường bay nên máy chậm vẫn liền, gấp khúc đúng ở mặt cột.
func _ve_vet(delta: float) -> void:
	vet.clear_surfaces()
	di = g * toc if viec == "bay" else di + delta * toc
	var dau := minf(di, moc[moc.size() - 1])
	var duoi_ := maxf(di - toc * TUOI, 0.0)
	if viec in ["thay_cam", "nem", "nhan"] or dau - duoi_ < 0.2:
		return
	var q: PackedFloat32Array = []
	for i in DIEM:
		q.append(lerpf(dau, duoi_, float(i) / (DIEM - 1)))
	for m in moc:
		if m < dau and m > duoi_:
			q.append(m)
	q.sort()
	q.reverse()
	_dai(q, 0.34, 1.3, Color(1.0, 0.34, 0.06, 0.45))
	_dai(q, 0.12, 0.9, Color(1.0, 0.86, 0.52, 0.95))


func _dai(q: PackedFloat32Array, rong: float, mu: float, mau: Color) -> void:
	vet.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for s in q:
		var h := _cho(s + 0.08) - _cho(s - 0.08)
		var ngang := h.cross(HUONG_MAY).normalized() if h.length() > 0.01 else Vector3.UP
		var k := pow(clampf(1.0 - (di - s) / (toc * TUOI), 0.0, 1.0), mu)
		var c := Color(mau.r, mau.g * (0.5 + 0.5 * k), mau.b * k, mau.a * k)
		var p := _cho(s)
		for d: float in [-1.0, 1.0]:
			vet.surface_set_color(c)
			vet.surface_add_vertex(p + ngang * d * rong * k)
	vet.surface_end()
