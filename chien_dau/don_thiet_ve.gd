extends Node3D
## Hiệu ứng đòn của Thiết Vệ Giáp (trùm Tháp Thiết Vệ), gắn dưới con trùm; chỉ là hình, sát thương nằm ở quai.gd. Hình vẽ: tools/ve_don_thiet_ve.py
## Nửa giây hạ người kéo thương, khí xanh dồn về mũi; rồi vút đi: khí nổ sau lưng, mũi khoan gió, bóng mờ kéo theo, gió lướt sát sàn; trúng thì chớp xuyên.

const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const PX := Vector2(0.0366667, 0.04375)      # cỡ một điểm ảnh ngoài map
const KHUNG_THIET_VE := 35
const XANH := Color(0.35, 0.68, 1.0)

var chu: CharacterBody3D
var tran: Node3D
var mui: Sprite3D
var tu_khi: Sprite3D
var bong_cho := 0.0
var gio_san := 0.0
var gio := 0.0
var tan := -1.0          # mũi khoan gió đang tan được bao lâu; âm = chưa tan


func _ready() -> void:
	mui = _tam("tv_mui", 8, 184, 72, Vector2(160, 36))
	tu_khi = _tam("tv_tu", 8, 88, 88, Vector2(44, 44))


func _tam(ten: String, so: int, w: int, h: int, neo: Vector2) -> Sprite3D:
	var s := DUNG_HINH.tao(ten, so, 1, false)
	s.material_override.set_shader_parameter("phat", 1.2)
	s.set_meta("neo", Vector2(w * 0.5 - neo.x, neo.y - h * 0.5))
	s.visible = false
	add_child(s)
	return s


func _dau() -> float:
	return -1.0 if chu.hinh.flip_h else 1.0


## Điểm (x, y) trong ô hình 200x136 của trùm, tính ra chỗ so với chân nó.
func _diem(x: float, y: float) -> Vector3:
	return Vector3((x - 100.0) * PX.x * _dau(), chu.hinh.position.y + (68.0 - y) * PX.y, 0.12)


func _dat(s: Sprite3D, p: Vector3) -> void:
	var n: Vector2 = s.get_meta("neo")
	s.flip_h = _dau() < 0.0
	s.offset = Vector2(n.x * _dau(), n.y)
	s.position = p


## Khung hình trong lúc lấy đà (t từ 0 tới lay): người hạ thấp dần, khí dồn về mũi thương.
func lay_da(t: float) -> int:
	var u: float = clampf(t / chu.so.lay, 0.0, 0.999)
	tu_khi.frame = int(u * 8.0)
	_dat(tu_khi, _diem([148, 144, 139, 137][mini(int(u * 6.0), 3)], 82))
	_hien(tu_khi)
	return 12 + mini(int(u * 6.0), 3)


## Bật hình lên đúng chỗ ngay khung đầu (không thì nó trôi từ chỗ cũ tới).
func _hien(s: Sprite3D) -> void:
	if not s.visible:
		s.visible = true
		s.reset_physics_interpolation()


## Vừa phóng đi.
func phong() -> void:
	tu_khi.visible = false
	gio = 0.0
	tan = -1.0
	bong_cho = 0.0
	gio_san = 0.0
	tran.rung(0.22)
	var s: Sprite3D = tran.hinh_dong("tv_phong", 9, 1, 9, 176, 128, Vector2(64, 64), chu.position + Vector3(-0.5 * _dau(), 1.9, 0.2), 24.0, _dau() > 0.0, 1.0, 1.2)      # hình quay ngược: gió giật về sau
	s.rotation.z = _nghieng(chu.huong_lao)


## Đang lao: mũi khoan gió quấn thương, bóng mờ rớt lại sau, gió lướt sát mặt sàn.
func lao(delta: float) -> void:
	gio += delta
	mui.frame = int(gio * 30.0) % 4
	_dat(mui, _diem(179, 78))
	var h: Vector3 = chu.huong_lao
	mui.rotation.z = _nghieng(h) - 0.14 * _dau()      # thương hơi chúc xuống
	_hien(mui)
	bong_cho -= delta
	if bong_cho <= 0.0:
		bong_cho = 0.075
		_bong_mo()
	gio_san -= delta
	if gio_san <= 0.0:
		gio_san = 0.066
		_gio_san(h)


## Lao chéo lên hay xuống thì mũi gió nghiêng theo một chút (hình trùm chỉ vẽ nhìn ngang).
func _nghieng(h: Vector3) -> float:
	return clampf(atan2(-h.z * 0.6, maxf(absf(h.x), 0.35)), -0.45, 0.45) * _dau()


func _bong_mo() -> void:
	var s := DUNG_HINH.tao("thiet_ve", KHUNG_THIET_VE, 1, false)
	s.frame = chu.hinh.frame
	s.flip_h = chu.hinh.flip_h
	s.scale = chu.hinh.scale
	s.material_override.set_shader_parameter("bong", 1.0)
	s.material_override.set_shader_parameter("bong_mau", XANH)
	s.material_override.set_shader_parameter("lui", 1.15)      # bóng luôn nằm sau lưng trùm, kể cả lúc nó lao lên phía trên
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	s.position = chu.position + chu.hinh.position - Vector3(0, 0, 0.08)
	var tw := s.create_tween()
	tw.tween_interval(0.1)
	tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.2)
	tw.tween_callback(s.queue_free)


## Gió lướt sát mặt sàn hai bên chân, trôi ngược lại rồi tan ngay, không để lại vết gì.
func _gio_san(h: Vector3) -> void:
	var m: MeshInstance3D = tran.mat_phang("tv_gio_0", tran, h, Vector2(3.0, 1.9), 0.0)
	var vl: ShaderMaterial = m.material_override
	m.position = chu.position + h * 0.4 + Vector3(0, 0.05, 0)
	var tw := m.create_tween()
	for k in [1, 2]:
		tw.tween_interval(0.055)
		tw.tween_callback(vl.set_shader_parameter.bind("anh", load("res://chien_dau/tv_gio_%d.png" % k)))
	tw.tween_method(DUNG_HINH.chinh.bind(vl, "tan"), 0.0, 1.0, 0.13)
	tw.tween_callback(m.queue_free)
	m.create_tween().tween_property(m, "position", m.position - h * 0.7, 0.24)


## Đâm trúng người: chớp xuyên ngay chỗ người đứng.
func trung(cho: Vector3) -> void:
	tran.rung(0.45)
	var s: Sprite3D = tran.hinh_dong("tv_no", 9, 1, 9, 176, 128, Vector2(64, 64), cho + Vector3(0, 1.75, 0.25), 24.0, _dau() < 0.0, 1.0, 1.2)
	s.rotation.z = _nghieng(chu.huong_lao)
	het()


## Hết đà (hay trúng rồi): mũi gió tan ra.
func het() -> void:
	tan = 0.0


## Bị hạ hay bị ngắt giữa chừng thì tắt hết.
func _process(delta: float) -> void:
	if chu.trang_thai != chu.DANH:
		tu_khi.visible = false
		if mui.visible and tan < 0.0:
			tan = 0.0
	if tan >= 0.0:
		tan += delta
		mui.frame = 4 + mini(int(tan * 18.0), 3)
		if tan > 0.22:
			mui.visible = false
			tan = -1.0
