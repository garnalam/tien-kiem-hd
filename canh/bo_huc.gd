extends Node3D
## Hai bò mộng thử sức. Một hiệp: đứng cách nhau cào đất gườm nhau, cúi đầu thủ thế rồi phi thẳng vào nhau, sừng va nhau bật ngược lại (bụi tung),
## ghì sừng: lúc gồng tại chỗ run lên, lúc một con đẩy dấn tới con kia chân cào lùi, thỉnh thoảng cả hai giật lùi nửa bước rồi húc lại;
## cuối cùng một con trượt chân, quay đầu chạy về bên mình, con thắng đuổi theo vài bước rồi dừng lại cào đất. Nghỉ một lúc rồi lại từ đầu.
## Chỉ xô nhau, không có máu.
## Hình (tools/quai_dong_co.py): 44 khung, quay phải; 0-7 đẩy, 8-15 trượt chân, 16-23 cào đất, 24-31 đi, 32-39 phi, 40-43 gồng ghì. Nút đặt ở giữa khoảng đất trọc.

@export var anh_a: Texture2D
@export var khoi_a: Texture2D
@export var anh_b: Texture2D
@export var khoi_b: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
## Nửa bề ngang khoảng đất trọc.
@export var nua_san := 8.0

const TUA := 2.42            # sừng chạm nhau thì mỗi con cách điểm tựa bấy nhiêu
const XA := 7.0              # chỗ đứng gườm nhau
const K_DAY := 0
const K_TRUOT := 8
const K_CAO := 16
const K_DI := 24
const K_PHI := 32
const K_GONG := 40
const GIOI := 1.7             # điểm tựa chỉ xê dịch quanh giữa sân, chừa chỗ cho con thua chạy
const TRON := 0.6             # con thua chạy quá chỗ đứng của mình bấy nhiêu rồi mới dừng
const LAO_LAU := 0.95        # phi vào nhau mất bấy nhiêu giây
enum { GUOM, LAO, VA, DAY, GIAT, TRUOT, DUOI, VE }
var bo: Array[ThuDong] = []
var x := [-XA, XA]
var viec := GUOM
var t := 0.0
var lau := 3.0
var tua := 0.0
var van := 0.0
var dich_van := 0.0
var doi_van := 0.0           # còn bấy nhiêu giây thì đổi thế (ghì / bên này đẩy / bên kia đẩy)
var con := 0.0               # hiệp ghì còn bấy nhiêu giây
var so_giat := 0
var thua := 0
var dong := [0.0, 0.0]
var dau := [0.0, 0.0]
var bui: Array[CPUParticles3D] = []
var no: CPUParticles3D       # bụi tung lúc sừng va nhau
var nv: CharacterBody3D
var rng := RandomNumberGenerator.new()


func _ready() -> void:
	rng.seed = 5
	nv = get_node_or_null(nhan_vat)
	var bong: Node3D = nv.get_node_or_null("BongChan") if nv else null
	bo.append(ThuDong.tao(anh_a, khoi_a, 44, 44.4, bong, 2.7))
	bo.append(ThuDong.tao(anh_b, khoi_b, 44, 44.4, bong, 2.7))
	for i in 2:
		add_child(bo[i])
		bui.append(_tao_bui(16, 0.9))
		bo[i].add_child(bui[i])
	bo[1].quay(false)
	no = _tao_bui(30, 1.1)
	no.one_shot = true
	no.explosiveness = 0.92
	no.emission_box_extents = Vector3(0.5, 0.5, 0.2)
	no.direction = Vector3(0, 1, 0)
	no.spread = 80.0
	no.initial_velocity_min = 1.2
	no.initial_velocity_max = 3.2
	no.scale_amount_max = 1.7
	add_child(no)


func _tao_bui(so: int, song: float) -> CPUParticles3D:
	var p := CPUParticles3D.new()
	var m := StandardMaterial3D.new()
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES
	m.vertex_color_use_as_albedo = true
	m.albedo_color = Color(0.86, 0.70, 0.48, 0.55)
	var q := QuadMesh.new()
	q.size = Vector2(0.62, 0.62)
	var im := Image.create(12, 12, false, Image.FORMAT_RGBA8)      # đốm bụi tròn, nhạt dần ra mép
	for y in 12:
		for c in 12:
			im.set_pixel(c, y, Color(1, 1, 1, floorf(clampf(1.0 - Vector2(c - 5.5, y - 5.5).length() / 6.0, 0.0, 1.0) * 4.0 + 0.5) / 4.0))
	m.albedo_texture = ImageTexture.create_from_image(im)
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	q.material = m
	p.mesh = q
	p.amount = so
	p.lifetime = song
	p.lifetime_randomness = 0.4
	p.local_coords = false
	p.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX
	p.emission_box_extents = Vector3(1.3, 0.04, 0.25)
	p.direction = Vector3(-0.3, 1, 0)
	p.spread = 40.0
	p.gravity = Vector3(-0.8, -0.7, 0)
	p.initial_velocity_min = 0.4
	p.initial_velocity_max = 1.2
	p.scale_amount_min = 0.4
	p.scale_amount_max = 1.2
	var g := Gradient.new()
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0)])
	p.color_ramp = g
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	p.emitting = false
	return p


func _doi(v: int, giay: float) -> void:
	viec = v
	t = 0.0
	lau = giay


## Sừng va nhau: bụi tung ở chỗ chạm.
func _va_sung() -> void:
	no.position = Vector3(tua, 0.9, 0.2)
	no.restart()
	no.emitting = true


func _physics_process(delta: float) -> void:
	delta = minf(delta, 0.1)
	t += delta
	var lui := 0.0                                         # cả hai cùng bật ra khỏi điểm tựa bấy nhiêu
	if viec == VA:
		lui = 0.42 * sin(PI * clampf(t / lau, 0.0, 1.0))
	elif viec == GIAT:                                     # từ từ rút đầu về, rồi dộng tới thật nhanh
		lui = 0.62 * (smoothstep(0.0, 0.30, t) if t < 0.30 else 1.0 - smoothstep(0.30, 0.40, t))
	for i in 2:
		var h := 1.0 if i == 0 else -1.0                  # hướng con này nhìn về phía con kia
		var k := 0
		var bui_len := false
		var lac := 0.0
		if viec != VE and viec != DUOI:
			bo[i].quay(i == 0)
		match viec:
			GUOM:                                           # hai con cào đất lệch nhịp nhau; sắp lao thì cúi đầu thủ thế
				var u := fmod(t + i * 0.9, 2.4)
				k = K_CAO + mini(int(u * 6.0), 7) if u < 1.4 else K_CAO
				bui_len = u > 0.4 and u < 1.1
				if t > lau - 0.45:
					k = K_GONG
					bui_len = false
			LAO:                                            # phi nhanh dần, hai con tới điểm tựa cùng lúc
				var cu: float = x[i]
				x[i] = lerpf(dau[i], tua - h * TUA, pow(clampf(t / LAO_LAU, 0.0, 1.0), 1.7))
				dong[i] = fmod(dong[i] + absf(x[i] - cu) / 3.0 * 8.0, 8.0)
				k = K_PHI + int(dong[i])
				bui_len = true
			VA:
				x[i] = tua - h * (TUA + lui)
				k = K_GONG + (0 if t < lau * 0.55 else 1)
			GIAT:
				x[i] = tua - h * (TUA + lui)
				k = K_GONG + (2 if t < 0.30 else 0)
			DAY:
				x[i] = tua - h * TUA
				if absf(van) < 0.22:                        # ghì nhau: bốn chân bám đất, cả người gồng run lên
					dong[i] = fposmod(dong[i] + delta * 3.2, 4.0)
					k = K_GONG + int(dong[i]) % 4
					lac = (rng.randf() - 0.5) * 0.05
				else:                                       # con đang thắng thế dấn tới, con kia chân cào ngược
					dong[i] = fposmod(dong[i] + delta * (3.5 + 6.0 * clampf(van * h, -1.0, 1.2)), 8.0)
					k = K_DAY + int(dong[i]) % 8
					bui_len = true
			TRUOT:
				if i == thua:                               # trượt chân, bị đẩy lùi rồi gượng dậy
					k = K_TRUOT + mini(int(t * 6.5), 7)
					x[i] += -h * 2.7 * delta * smoothstep(0.8, 0.1, t)
					bui_len = t < 0.7
				else:                                        # con thắng theo đà dấn thêm nửa bước rồi khựng lại
					x[i] += h * 1.6 * delta * smoothstep(0.5, 0.0, t)
					k = K_DAY + int(t * 9.0) % 8 if t < 0.5 else K_GONG
			DUOI:
				var cu: float = x[i]
				if i == thua:                               # quay đầu chạy về bên mình, gần tới thì chậm lại
					var dich := -h * (XA + TRON)
					var xa := absf(dich - cu)
					if xa > 0.02:
						bo[i].quay(dich > cu)
						x[i] = move_toward(cu, dich, (6.4 if xa > 1.5 else 2.0) * delta)
						dong[i] = fmod(dong[i] + absf(x[i] - cu) / (3.0 if xa > 1.5 else 2.1) * 8.0, 8.0)
						k = (K_PHI if xa > 1.5 else K_DI) + int(dong[i])
						bui_len = xa > 1.5
					else:
						k = K_TRUOT + 7
				elif t < 0.6:                               # con thắng đuổi theo vài bước
					x[i] = cu + h * 2.3 * delta
					dong[i] = fmod(dong[i] + absf(x[i] - cu) / 2.1 * 8.0, 8.0)
					k = K_DI + int(dong[i])
				else:                                        # rồi dừng lại cào đất
					var u := fmod(t - 0.6, 2.0)
					k = K_CAO + mini(int(u * 6.0), 7) if u < 1.4 else K_CAO
					bui_len = u > 0.4 and u < 1.1
			VE:
				var dich := -h * XA
				var cho := 0.7 if i == thua else 0.3
				var cu: float = x[i]
				if t > cho and absf(dich - cu) > 0.02:
					x[i] = move_toward(cu, dich, 1.25 * delta)
					dong[i] = fmod(dong[i] + absf(x[i] - cu) / 2.1 * 8.0, 8.0)
					k = K_DI + int(dong[i])
					bo[i].quay(dich > cu)
				else:
					k = K_TRUOT + 7
					if t > cho:
						bo[i].quay(i == 0)
		bo[i].khung(k)
		if bui[i].emitting != bui_len:
			bui[i].emitting = bui_len
		bo[i].position = Vector3(x[i], 0.0, 0.12 * i)      # lệch nhau một chút cho sừng hai con không nhấp nháy chồng nhau
		bo[i].hinh.position.x = lac
	var gioi := minf(GIOI, nua_san - TUA - 2.6)
	match viec:
		GUOM:
			if t > lau:
				tua = rng.randf_range(-0.8, 0.8)
				dau = [x[0], x[1]]
				_doi(LAO, LAO_LAU)
		LAO:
			if t >= lau:
				van = 0.0
				dich_van = 0.0
				doi_van = rng.randf_range(0.5, 1.0)
				thua = rng.randi() % 2
				so_giat = rng.randi_range(1, 2)
				con = rng.randf_range(7.0, 10.0)
				_va_sung()
				_doi(VA, 0.34)
		VA:
			if t > lau:
				_doi(DAY, 0.0)
		DAY:                                                  # giằng co từng đợt: ghì, bên này dấn, bên kia dấn
			con -= delta
			doi_van -= delta
			if doi_van <= 0.0:
				doi_van = rng.randf_range(0.7, 1.6)
				dich_van = 0.0 if rng.randf() < 0.35 else rng.randf_range(0.6, 1.5) * (1.0 if rng.randf() < 0.5 else -1.0)
				if absf(tua) > gioi - 0.8:
					dich_van = -signf(tua) * absf(dich_van)
			if con < 1.3:
				dich_van = -1.9 if thua == 0 else 1.9
			van = lerpf(van, dich_van, 1.0 - exp(-5.0 * delta))
			tua = clampf(tua + van * delta, -gioi, gioi)
			if con <= 0.0:
				_doi(TRUOT, 2.3)
			elif so_giat > 0 and con > 2.6 and absf(van) < 0.15 and rng.randf() < delta * 0.9:
				so_giat -= 1
				van = 0.0
				_doi(GIAT, 0.40)
		GIAT:
			if t > lau:
				_va_sung()
				_doi(VA, 0.28)
		TRUOT:
			if t > lau:
				_doi(DUOI, 3.2)
		DUOI:
			if t > lau and absf(absf(x[thua]) - XA - TRON) < 0.03:
				_doi(VE, 20.0)
		VE:
			if t > 2.0 and absf(x[0] + XA) < 0.03 and absf(x[1] - XA) < 0.03:
				_doi(GUOM, rng.randf_range(4.0, 7.0))
	if nv:
		for i in 2:
			ThuDong.day_nguoi(nv, position + bo[i].position, 2.3, 1.0, delta)
