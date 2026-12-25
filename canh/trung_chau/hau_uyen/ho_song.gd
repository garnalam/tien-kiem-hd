extends Node3D
## Hồ Hậu uyển: cá chép bơi vòng dưới nước, gợn sóng bắn lên khi nhân vật thi triển chiêu K gần hồ.
## Chỉ là cảnh trang trí: không đụng tới va chạm hay chiến đấu.

const ANH_CA := [preload("res://canh/trung_chau/hau_uyen/ca_chep.png"), preload("res://canh/trung_chau/hau_uyen/ca_chep_vang.png")]
const ANH_GON := preload("res://canh/trung_chau/hau_uyen/gon_song.png")
const MASK := preload("res://canh/trung_chau/hau_uyen/nuoc_o.png")
const U := 1.0 / 24.0
const W0 := 48.0
const D0 := 66.0
const HUONG_ANH := deg_to_rad(45.0)   # cá trong ảnh quay đầu lên phải ~45 độ
const NHIP := [0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1]   # bơi qua lại, không giật khung
const CHIEU := 2                       # nhan_vat.gd: enum { THUONG, CHEM, CHIEU, ... }
# mỗi con: tâm vòng bơi (x, z), bán kính (rx, rz), tốc độ góc, pha, loại ảnh
const DAN_CA := [
	[-12.0, -5.2, 4.2, 2.6, 0.32, 0.0, 0], [-12.5, -5.0, 3.0, 2.0, -0.42, 2.1, 1],
	[12.0, -5.0, 4.0, 2.5, -0.30, 1.0, 0], [11.5, -5.4, 2.6, 1.8, 0.45, 4.0, 0],
	[-12.0, 9.2, 4.0, 2.6, -0.34, 3.0, 1], [12.2, 9.0, 4.2, 2.6, 0.30, 5.0, 0],
	[12.6, 9.4, 2.4, 1.6, -0.5, 0.5, 1]]

@export var muc_tieu: CharacterBody3D
## Dùng chung cho hồ khác: mặt nạ nước (lưới 0.5 đơn vị), chiều sâu bản đồ, đàn cá. Để trống = hồ Hậu uyển.
@export var anh_mask: Texture2D
@export var sau_ban_do := D0
@export var rong_ban_do := W0
@export var dan: Array = []
## Bộ koi nhiều giống (8 cột khung bơi x n hàng giống): mỗi con trong dan thêm [hàng giống, cỡ]. Để trống = cá chép Hậu uyển.
@export var anh_koi: Texture2D
@export var so_giong := 8
## Cá lặn xuống rồi nổi lên liên tục (mờ dần, ngả màu nước khi lặn; gợn nhỏ khi nổi).
@export var lan_noi := false
## Phóng to chung cả đàn koi (cá chép Hậu uyển giữ nguyên).
@export var co_koi := 1.0
var sau_cu: Array[float] = []
var ca: Array[Sprite3D] = []
var gon: Array[Sprite3D] = []
var mask: Image
var t := 0.0
var trang_thai_cu := -1


func _ready() -> void:
	mask = (anh_mask if anh_mask else MASK).get_image()
	if dan.is_empty():
		dan = DAN_CA
	for d in dan:
		var s := Sprite3D.new()
		if anh_koi:
			s.texture = anh_koi
			s.vframes = so_giong
		else:
			s.texture = ANH_CA[d[6]]
		s.hframes = 8
		s.pixel_size = U * 0.8 * (float(d[7]) * co_koi if d.size() > 7 else 1.0)   # cá dài ~1.4 đơn vị, nhỏ hơn người
		sau_cu.append(0.0)
		s.shaded = false
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISABLED
		s.modulate = Color(0.9, 0.97, 0.95, 0.95)   # nằm dưới mặt nước: nhạt, ngả màu nước
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(s)
		ca.append(s)


func la_nuoc(x: float, z: float) -> bool:
	var j := int((x + rong_ban_do / 2.0) * 2.0)
	var i := int((z + sau_ban_do / 2.0) * 2.0)
	if i < 0 or j < 0 or i >= mask.get_height() or j >= mask.get_width():
		return false
	return mask.get_pixel(j, i).r > 0.5


func _process(delta: float) -> void:
	t += delta
	for k in ca.size():
		var d: Array = dan[k]
		var a: float = d[5] + d[4] * t
		var x: float = d[0] + d[2] * cos(a)
		var z: float = d[1] + d[3] * sin(a)
		var dx: float = -d[2] * sin(a) * d[4]
		var dz: float = d[3] * cos(a) * d[4]
		ca[k].position = Vector3(x, 0.02, z)
		var a_muc := 0.95 if la_nuoc(x, z) else 0.25   # lặn xuống dưới lá sen
		if lan_noi:
			# độ nổi 0..1: mỗi con một nhịp riêng, lúc sát mặt nước rõ nét, lúc lặn sâu mờ và ngả màu nước
			var noi := clampf(0.62 + 0.7 * sin(t * (0.45 + 0.07 * float(k % 5)) + float(d[5]) * 1.7), 0.0, 1.0)   # phần lớn thời gian ở gần mặt nước
			noi = smoothstep(0.0, 1.0, noi)
			a_muc *= lerpf(0.3, 1.0, noi)
			ca[k].modulate = Color(lerpf(0.55, 1.0, noi), lerpf(0.75, 1.0, noi), lerpf(0.82, 1.0, noi), ca[k].modulate.a)
			var co: float = (float(d[7]) if d.size() > 7 else 1.0) * co_koi * lerpf(0.86, 1.0, noi)
			ca[k].pixel_size = U * 0.8 * co
			if noi > 0.97 and sau_cu[k] <= 0.97 and la_nuoc(x, z):
				_tao_gon(Vector3(x + dx * 0.4, 0.05, z + dz * 0.4), 0.28, 0.6)   # đớp mặt nước: gợn nhỏ
			sau_cu[k] = noi
		ca[k].modulate.a = lerpf(ca[k].modulate.a, a_muc, minf(1.0, delta * 3.0))
		ca[k].rotation = Vector3(-PI / 2.0, atan2(-dz, dx) - HUONG_ANH, 0.0)
		var f: int = NHIP[int(t * 10.0 * (1.0 if d.size() <= 7 else clampf(1.3 / float(d[7]), 0.6, 1.4)) + k * 3) % NHIP.size()]
		ca[k].frame = (int(d[6]) * 8 + f) if anh_koi else f
	_gon_song(delta)


func _gon_song(delta: float) -> void:
	if muc_tieu:
		var tt: int = muc_tieu.get("trang_thai")
		if tt == CHIEU and trang_thai_cu != CHIEU:
			_bat_gon(muc_tieu.global_position)
		trang_thai_cu = tt
	for s in gon.duplicate():
		s.set_meta("t", float(s.get_meta("t")) + delta)
		var f := int(float(s.get_meta("t")) * 18.0)
		if f < 0:
			s.visible = false
		elif f >= 18:
			gon.erase(s)
			s.queue_free()
		else:
			s.visible = true
			s.frame = f


func _bat_gon(p: Vector3) -> void:
	# tìm chỗ nước quanh nhân vật, bắn tối đa 3 gợn so le nhau
	var cho: Array[Vector3] = []
	for r in [1.2, 2.0, 2.8, 3.6]:
		for g in 12:
			var a: float = g * TAU / 12.0 + r
			var q: Vector3 = p + Vector3(cos(a) * r, 0.0, sin(a) * r)
			if la_nuoc(q.x, q.z) and q.z > p.z - 0.4:   # chỉ phía trước / hai bên: gợn vẽ đè lên người mới đúng chiều sâu
				cho.append(q)
	cho.shuffle()
	for n in mini(2, cho.size()):
		_tao_gon(Vector3(cho[n].x, 0.05, cho[n].z), 0.5, 0.82, -0.12 * n)   # user 12/12: gợn nhỏ, không quá lớn


func _tao_gon(p: Vector3, co: float, a: float, tre := 0.0) -> void:
	var s := Sprite3D.new()
	s.texture = ANH_GON
	s.hframes = 5
	s.vframes = 4
	s.pixel_size = U * co
	s.shaded = false
	s.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	s.no_depth_test = true
	s.modulate = Color(1, 1, 1, a)
	s.render_priority = 2
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	s.position = p
	s.visible = false
	s.set_meta("t", tre)
	add_child(s)
	gon.append(s)
