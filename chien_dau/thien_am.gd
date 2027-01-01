extends Node3D
## K phái đàn tranh (nam nữ dùng chung) "Thiên Âm Phá": đàn khổng lồ hiện trên trời ngay khi nhân vật bắt đầu gảy,
## mỗi tiếng gảy một sợi dây giáng xuống; nhịp cuối cả chùm dây cùng giáng, mặt đất nổ vòng âm, hất tung quái.
## Hình: chien_dau/thien_am_<dan|tia|no>.png (tools/vfx_dan_nam.py).

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const MAU := Color(1.0, 0.76, 0.34)
const NY := 0.04375
const CAO := 102.5           # độ cao thân đàn (điểm ảnh)
const GAN := 2.6             # đàn không treo sát người hơn mức này (m)
const GAN_XUONG := 5.0       # đánh xuống: treo xa hơn, đàn phải nằm hẳn trước mặt người
const BAY_RA := 0.42         # đánh xuống: đàn bay từ người ra chỗ treo trong bấy lâu (s)
const SAU := 0.65            # máy quay nghiêng 33 độ: lùi 1 m về phía máy quay thấp đi trên màn hình bằng 0,65 m chiều đứng
const BAN_KINH := 2.3        # vòng trúng đòn (m)
# tiếng gảy lúc lấy đà: [lúc (phần của quãng từ lúc bắt đầu tới nhịp cuối), ngang m, sâu m]
const GAY := [[0.34, -0.9, 0.3], [0.43, 0.8, -0.5], [0.5, 0.1, 0.8], [0.57, -1.5, -0.4],
	[0.64, 1.4, 0.4], [0.7, -0.4, -0.9], [0.76, 0.5, 0.2], [0.81, -1.1, 0.7]]
const CUOI := [[0.0, 0.0], [-0.8, -0.5], [0.8, 0.45], [-1.5, 0.2], [1.5, -0.3], [-0.4, 0.7], [0.45, -0.8], [-2.0, -0.2], [2.0, 0.3]]

var tran: Node3D
var nguoi: CharacterBody3D
var dich: Node3D             # con quái đang nhắm: đàn trôi theo nó tới sát nhịp cuối
var mat := "trai"
var gio_trung := 0.7         # từ lúc bắt đầu tới nhịp cuối (s)

var dan: Sprite3D
var den: OmniLight3D
var t := 0.0
var sau := -1.0              # đồng hồ từ nhịp cuối (âm = chưa tới)
var tan := -1.0              # đồng hồ lúc đàn tan
var so_gay := 0
var so_cuoi := 0
var da_no := false
var cao := CAO               # độ cao thân đàn lúc này (điểm ảnh)
var tia := []                # [hình, tuổi, lệch ngang, lệch sâu]


func _ready() -> void:
	if mat == "xuong":
		position = _cho_treo(position)
	dan = DUNG_HINH.tao("thien_am_dan", 6, 5, false)
	dan.frame = 13
	dan.material_override.set_shader_parameter("phat", 1.15)
	add_child(dan)
	_dat_dan()
	den = OmniLight3D.new()
	den.light_color = MAU
	den.light_energy = 0.0
	den.omni_range = 7.0
	den.position = Vector3(0, 1.8, 0.6)
	add_child(den)


## Chỗ treo đàn (trên mặt đất): về phía địch nhưng không sát người quá.
func _cho_treo(d: Vector3) -> Vector3:
	var v := d - nguoi.position
	v.y = 0.0
	if v.length() < 0.1:
		v = Vector3.BACK if mat == "xuong" else Vector3.LEFT
	return nguoi.position + v.normalized() * clampf(v.length(), GAN_XUONG if mat == "xuong" else GAN, 10.0)


## Đánh xuống: đàn treo thấp dần theo khoảng cách để luôn nằm dưới chân người trên màn hình, không che sau lưng;
## lúc mới hiện thì bay từ người ra tới chỗ treo.
func _dat_dan() -> void:
	if mat != "xuong":
		dan.position = Vector3(0, CAO * NY, 0.25)
		return
	var xa := position - nguoi.position
	cao = clampf(xa.z * SAU / NY - 42.0, 30.0, 62.0)
	var con := pow(1.0 - clampf(t / BAY_RA, 0.0, 1.0), 3.0)      # 1 = còn ở chỗ người, 0 = đã tới nơi
	dan.position = Vector3(-xa.x * con, cao * NY, 0.25 - (xa.z - 0.6) * con)


## Nhân vật vung tay nhịp cuối.
func giang() -> void:
	sau = 0.0


func _physics_process(delta: float) -> void:
	t += delta
	if sau < 0.0 and tan < 0.0:
		if nguoi.trang_thai != nguoi.CHIEU:
			tan = 0.0        # bị ngắt giữa chừng: đàn tan, không giáng
		elif is_instance_valid(dich) and dich.con_song() and t < gio_trung * 0.85:
			position = position.move_toward(_cho_treo(dich.position), 3.0 * delta)
		while tan < 0.0 and so_gay < GAY.size() and t >= GAY[so_gay][0] * gio_trung:
			_giang_day(GAY[so_gay][1], GAY[so_gay][2])
			so_gay += 1
			tran.rung(0.05)
	if sau >= 0.0:
		sau += delta
		while so_cuoi < CUOI.size() and sau >= 0.02 + so_cuoi * 0.012:
			_giang_day(CUOI[so_cuoi][0], CUOI[so_cuoi][1])
			so_cuoi += 1
		if not da_no and sau >= 0.07:
			da_no = true
			_no()
		if tan < 0.0 and sau >= 0.4:
			tan = 0.0
	_ve_dan(delta)
	_ve_tia(delta)
	if tan >= 14.0 / 18.0 and tia.is_empty():
		queue_free()


func _ve_dan(delta: float) -> void:
	_dat_dan()
	_lui(dan)
	if tan >= 0.0:
		tan += delta
		var k := int(tan * 18.0)
		dan.visible = k < 14
		dan.frame = mini(k, 13)
		den.light_energy = move_toward(den.light_energy, 0.0, 5.0 * delta)
		return
	var h := 13 - int(t * (65.0 if mat == "xuong" else 34.0))      # đánh xuống: hiện nhanh để thấy đàn bay ra
	dan.frame = h if h > 0 else 14 + int(t * 26.0) % 16
	den.light_energy = move_toward(den.light_energy, 1.6, 6.0 * delta)


## Một sợi dây vàng giáng từ thân đàn xuống đất, vòng sáng loé ở chân.
func _giang_day(x: float, z: float) -> void:
	var s := DUNG_HINH.tao("thien_am_tia", 11, 1, false)
	s.material_override.set_shader_parameter("phat", 1.2)
	s.offset = Vector2(0, 139 - 80)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	s.position = position + Vector3(x, 0.02, z)
	tran.add_child(s)
	# phần dây cao hơn thân đàn (nghiêng theo thân) thì giấu đi
	var tren := position.y + (cao - x * 9.6) * NY + z * SAU
	s.material_override.set_shader_parameter("cat", Vector4(0, -1, 0, -tren))
	tia.append([s, 0.0])
	_ve_mot_tia(s, 0.0)


func _ve_tia(delta: float) -> void:
	for m in tia.duplicate():
		m[1] += delta
		if m[1] >= 0.06 + 11.0 / 22.0:
			m[0].queue_free()
			tia.erase(m)
		else:
			_ve_mot_tia(m[0], m[1])


func _ve_mot_tia(s: Sprite3D, tuoi: float) -> void:
	_lui(s)
	var chua := 0.0      # dây rơi dần xuống: phần dưới chưa hiện
	if tuoi < 0.06:
		chua = 139.0 - 140.0 * (0.45 if tuoi < 0.03 else 0.8)
	s.material_override.set_shader_parameter("cat2", Vector4(0, 1, 0, position.y + chua * NY if chua > 0.0 else -99.0))
	s.frame = maxi(int((tuoi - 0.06) * 22.0), 0)


## Nhân vật nhìn xuống: đàn treo phía trước người trên màn hình, phải nằm sau lưng người để không che đầu.
func _lui(s: Sprite3D) -> void:
	var cam := get_viewport().get_camera_3d()
	if mat != "xuong" or cam == null:
		return
	var gan := cam.global_position.z - s.global_position.z
	if gan > 0.1:
		s.material_override.set_shader_parameter("lui", maxf(1.0, (cam.global_position.z - nguoi.position.z + 0.35) / gan))


## Đánh xuống: đàn treo xa người, con đứng giữa người và đàn (đàn bay qua đầu nó) cũng trúng.
func _tren_duong(q: Node3D) -> bool:
	var d := position - nguoi.position
	var v := q.position - nguoi.position
	d.y = 0.0
	v.y = 0.0
	var doc := v.dot(d.normalized())
	if mat != "xuong":            # hướng khác thì chỉ con đang áp sát người
		return v.length() < 0.7 or (v.length() < 1.6 and doc > 0.5 * v.length())
	return (doc > 0.0 or v.length() < 0.7) and doc < d.length() and (v - d.normalized() * doc).length() < 1.6


func _exit_tree() -> void:
	for m in tia:
		if is_instance_valid(m[0]):
			m[0].queue_free()


func _no() -> void:
	tran.hieu_ung_dat("thien_am_no", 4, 3, 12, 208, 176, Vector2(104, 101), position, 17.0, false, 1.15)
	tran.rung(0.45)
	den.light_energy = 5.0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		if not q.con_song() or (v.length() > BAN_KINH and not _tren_duong(q)):
			continue
		tran.no(q.position + Vector3(0, 0.8, 0.1), 1.0, tran.mau_no("tho"))
		if q.trung_don(nguoi.sat_thuong_chieu * randf_range(0.9, 1.15), (v.normalized() if v.length() > 0.1 else Vector3.BACK) * 6.0, true):
			nguoi.hoi_noi_luc(nguoi.noi_luc_chem)
			q.hat_tung(7.5)
