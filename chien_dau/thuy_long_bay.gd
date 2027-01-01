extends Node3D
## Chiêu K của Thủy trượng, "Thủy Long Ngâm": một con rồng nước thật (hình AI vẽ, chien_dau/thuy_rong.png,
## tools/ve_rong_thang.py) chui ra từ đầu trượng, trườn uốn lượn theo đường sóng như rắn bơi tới chỗ quái,
## rồi lao đầu vào cột nước phun lên ở cuối đường (tran.cot_nuoc). Quái dọc đường bay bị quét trúng.
## Hình rồng thẳng được dán lên một dải lưới dựng lại mỗi khung theo đường cong, nên uốn mượt ở mọi hướng
## (ngang, dọc, chéo, góc nào cũng được): đầu rồng giữ cứng (không méo) và xoay theo hướng thân; thân, vây,
## đuôi uốn theo sóng. Gần cuối đường rồng duỗi ra rồi bổ nhào xuống đất, cột nước phun lên đúng chỗ đó.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const SHADER := preload("res://chien_dau/hinh.gdshader")
const MAU := Color(0.45, 0.85, 0.95)
const CO := 1.0                # hình đã vẽ đúng cỡ pixel nhân vật
const PW := 0.88 / 24.0 * CO   # một pixel hình rồng theo chiều dài (m)
const PH := 1.05 / 24.0 * CO   # một pixel hình rồng theo bề ngang thân (m)
const HANG_GIUA := 39.0        # hàng pixel của đường giữa thân trên hình thẳng
const COT_DAU := 76.0          # pixel từ mõm tới hết đầu: đoạn này giữ cứng
const DOAN := 128              # số đốt lưới
const SONG_DAI := 6.0          # bước sóng của đường trườn (m)
const BIEN := 0.85             # biên độ trườn (m); lớn quá thì chỗ cong gắt thân bị gập
const TROI_SONG := 4.0         # sóng trôi dọc thân từ đầu về đuôi (rad/s): thân luôn uốn, không đứng khựng
const NHAO := 3.5              # đoạn cuối đường (m) rồng duỗi ra và bổ nhào xuống đất

var huong := Vector3.LEFT      # hướng bay (mặt đất)
var mat := "trai"              # hướng mặt nhân vật lúc tung chiêu: trai, xuong, len
var lat := false               # (giữ cho tương thích) bay sang phải
var sat := 30.0                # sát thương khi rồng quét qua; cột nước cuối đường mạnh hơn
var goc := Vector3.ZERO        # chỗ đứng người tung chiêu (mặt đất)
var tam_xa := 17.0             # đầu rồng bay xa chừng này tính từ đầu trượng thì lao xuống
var ban_kinh := 1.6
var tran: Node3D
var nguoi: CharacterBody3D
var da_trung := {}
var t := 0.0
var tia := 0.0
var di_dau := 0.0              # đầu rồng đã đi bao xa dọc đường bay (m)
var pha := 0.0
var dai_rong := 0.0
var cao_anh := 1.0
var dau_truong := Vector3.ZERO
var cao_bay := 2.0
var ben := Vector3.UP          # hướng trườn sang ngang của đường sóng (vuông góc hướng bay trên màn hình)
var dau_lat := 1.0             # 1 hay -1: chọn mặt dải lưới để lưng rồng ở phía trên màn hình
var huong_dau := Vector3.ZERO  # hướng đầu rồng, xoay êm theo cổ
var nhin_ve := Vector3(0, 0.545, 0.839)
var luoi := ImmediateMesh.new()
var vl := ShaderMaterial.new()
var den: OmniLight3D
var diem: Array[Vector3] = []
var da_lao := false


func _ready() -> void:
	var cam := get_viewport().get_camera_3d()
	var cam_ngang := Vector3.RIGHT
	var cam_doc := Vector3(0, 0.839, -0.545)
	if cam:
		nhin_ve = cam.global_transform.basis.z
		cam_ngang = cam.global_transform.basis.x
		cam_doc = cam.global_transform.basis.y
	# Đầu trượng lúc đâm (đo trên khung đánh trúng của hình nhân vật; hướng chéo dùng hình gần nhất)
	match mat:
		"xuong":
			dau_truong = goc + Vector3(0.55, 0.9, 0.3)
		"len":
			dau_truong = goc + Vector3(0.66, 1.4, -0.8)
		_:
			dau_truong = goc + Vector3(signf(huong.x) * 1.21, 0.83, 0)
	cao_bay = goc.y + 2.1
	# Sóng trườn vuông góc với hướng bay như nhìn trên màn hình
	var tren_man := Vector2(huong.dot(cam_ngang), huong.dot(cam_doc)).normalized()
	ben = (cam_ngang * -tren_man.y + cam_doc * tren_man.x).normalized()
	if huong.cross(nhin_ve).dot(cam_doc) < -0.05:
		dau_lat = -1.0
	huong_dau = huong
	var anh: Texture2D = load("res://chien_dau/thuy_rong.png")
	dai_rong = anh.get_width() * PW
	cao_anh = anh.get_height()
	vl.shader = SHADER
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("phat", 0.45)
	var than := MeshInstance3D.new()
	than.mesh = luoi
	than.top_level = true
	than.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(than)
	than.global_transform = Transform3D.IDENTITY
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 4.0
	den.omni_range = 7.0
	den.top_level = true
	add_child(den)


func _physics_process(delta: float) -> void:
	t += delta
	# Lao vút ra rồi chậm dần; khi đầu đã lao vào cột nước thì thân trôi nhanh vào theo
	var toc := 15.0 if da_lao else lerpf(13.0, 8.5, clampf(di_dau / tam_xa, 0.0, 1.0))
	di_dau += toc * delta
	pha += TROI_SONG * delta
	if not da_lao and di_dau >= tam_xa:
		da_lao = true
		var cho := _duong(tam_xa)
		tran.cot_nuoc(Vector3(cho.x, 0, cho.z) + huong * 0.3, sat * 1.4, da_trung)
	if di_dau - dai_rong >= tam_xa:
		queue_free()
		return
	_dung()
	if not da_lao:
		_quet()
	tia -= delta
	while tia <= 0.0:
		tia += 0.06
		_tia_nuoc()


## Điểm trên đường bay cách đầu trượng d mét: đi thẳng theo hướng, nâng dần từ tầm trượng lên tầm bay,
## trườn sang ngang theo sóng (sóng lớn dần khi ra khỏi trượng cho đuôi chui ra êm).
func _duong(d: float) -> Vector3:
	var p := dau_truong + huong * d
	var nhao := smoothstep(tam_xa - NHAO, tam_xa, d)
	p.y = lerpf(lerpf(dau_truong.y, cao_bay, smoothstep(0.0, 2.5, d)), goc.y + 0.2, nhao * nhao)
	var bien := BIEN * (1.0 + 0.18 * sin(1.7 * t)) * smoothstep(0.0, 2.0, d) * (1.0 - nhao)
	return p + ben * (bien * sin(TAU / SONG_DAI * d + pha))


## Dựng lại dải lưới con rồng: chỉ phần thân đã ra khỏi trượng và chưa lao vào cột nước mới hiện.
func _dung() -> void:
	var b0 := maxf(0.0, di_dau - tam_xa)            # phần đầu đã chui vào cột nước
	var b1 := minf(dai_rong, di_dau)                # phần đuôi còn trong trượng
	luoi.clear_surfaces()
	diem.clear()
	if b1 - b0 < 0.05:
		return
	var b_dau := COT_DAU * PW                       # đầu rồng giữ cứng, xoay theo hướng cổ
	var d_co := di_dau - b_dau
	var co_p := _duong(maxf(d_co, 0.0))
	var dc := maxf(d_co, 0.15)
	var muon := (_duong(dc + 0.15) - _duong(dc - 0.15)).normalized()
	huong_dau = huong_dau.slerp(muon, 0.35).normalized()
	var co_t := huong_dau
	luoi.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP, vl)
	for i in DOAN + 1:
		var b := lerpf(b0, b1, float(i) / DOAN)       # cách mõm rồng b mét
		var p: Vector3
		var tiep: Vector3
		if b < b_dau:
			p = co_p + co_t * (b_dau - b)
			tiep = co_t
		else:
			var d := di_dau - b
			p = _duong(d)
			tiep = (_duong(d + 0.1) - _duong(d - 0.1)).normalized()
		diem.append(p)
		var ngang := tiep.cross(nhin_ve).normalized() * dau_lat
		var u := b / dai_rong
		luoi.surface_set_uv(Vector2(u, 0.0))
		luoi.surface_add_vertex(p + ngang * (HANG_GIUA * PH))
		luoi.surface_set_uv(Vector2(u, 1.0))
		luoi.surface_add_vertex(p - ngang * ((cao_anh - HANG_GIUA) * PH))
	luoi.surface_end()
	den.global_position = diem[0] + Vector3(0, 0.5, 0.5)


## Quái nằm gần đường bay (từ đầu trượng tới đầu rồng, tính trên mặt đất) thì trúng một lần.
func _quet() -> void:
	var a := Vector3(dau_truong.x, 0, dau_truong.z)
	var ab := huong * minf(di_dau, tam_xa)
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		if da_trung.has(q) or not q.con_song():
			continue
		var p := Vector3(q.position.x, 0, q.position.z)
		var k := clampf((p - a).dot(ab) / maxf(ab.length_squared(), 0.001), 0.0, 1.0)
		if p.distance_to(a + ab * k) > ban_kinh:
			continue
		da_trung[q] = true
		if q.trung_don(sat * randf_range(0.9, 1.15), huong * 9.0, true):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
			tran.rung(0.25)
		tran.no(q.position + Vector3(0, 0.9, 0), 0.9, MAU)


## Tia nước và bọt bắn ra từ một chỗ ngẫu nhiên trên thân rồng.
func _tia_nuoc() -> void:
	if diem.size() < 2:
		return
	var s: Sprite3D = DUNG_HINH.tao("thuy_tia", 7, 1, false)
	s.material_override.set_shader_parameter("phat", 0.6)
	s.position = diem[randi() % diem.size()] + Vector3(randf_range(-0.3, 0.3), randf_range(-0.3, 0.5), 0)
	s.flip_h = randf() < 0.5
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	var tw := s.create_tween()
	tw.tween_property(s, "frame", 6, 0.35).from(0)
	tw.tween_callback(s.queue_free)
