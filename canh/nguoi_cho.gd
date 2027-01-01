extends Node3D
## Người trong chợ (không đánh nhau): đi dạo theo lối rồi dừng ngó hàng, hoặc đứng bán và mời chào.
## Ảnh: ô 160, chân ở (80, 140), 8 khung mỗi hàng. Hàng: 0 đứng-lên, 1 đứng-xuống, 2 đứng-trái,
## 3 đi-lên, 4 đi-xuống, 5 đi-trái, 6 (nếu có) động tác riêng nhìn xuống: mời chào, khuấy nồi, nhào lộn...

const SHADER := preload("res://nhan_vat/khoi.gdshader")   # cùng cách tô sáng với nhân vật chính
const O := 160
## PixelLab vẽ người cao ~105 điểm ảnh, nhân vật chính ~70: thu lại cho cùng cỡ.
const TI := 0.68
const HANG := {"len": 0, "xuong": 1, "trai": 2}

@export var anh: Texture2D
@export var khoi: Texture2D
## To nhỏ so với người lớn (trẻ con < 1).
@export var co := 1.0
## Đơn vị mỗi giây khi đi.
@export var toc := 1.3
## Các điểm đi lần lượt rồi quay vòng; để trống thì đứng một chỗ.
@export var duong: PackedVector3Array
## Hướng nhìn khi đứng yên: len / xuong / trai / phai.
@export var huong_dung := "xuong"
## Lúc đứng, bao nhiêu phần thời gian làm động tác riêng (hàng 6).
@export var rieng := 0.4
## Lật ngang động tác riêng (thợ rèn đập búa quay sang phải).
@export var lat_rieng := false
## Khung hình mỗi giây của động tác riêng.
@export var nhip := 9.0
## Người đứng sau quầy: cộng thêm tầm bắt chuyện để khách đứng trước bàn vẫn nói được.
@export var xa_them := 0.0
## Tới mỗi điểm thì có bao nhiêu phần dừng lại ngó hàng.
@export var hay_dung := 0.4
## Có việc ở từng điểm (cùng số phần tử với duong): đứng bao nhiêu giây (0 = đi qua luôn).
@export var dung_tai: PackedFloat32Array
## Nhìn hướng nào khi đứng ở điểm đó: len / xuong / trai / phai / rieng (làm động tác riêng); "" = giữ hướng đang đi.
@export var nhin_tai: PackedStringArray
## Chọn điểm có việc kế tiếp ngẫu nhiên thay vì đi vòng theo thứ tự.
@export var ngau_nhien := false
## > 0: đứng một chỗ, cứ bấy nhiêu giây làm động tác riêng một lần theo đồng hồ chung (hai người tập võ khớp đòn, cung thủ khớp mũi tên canh/ten_bay.gd).
@export var chu_ky := 0.0
## Lật gương động tác theo chu_ky (hình vẽ chém sang phải thì thành chém sang trái).
@export var lat_viec := false
## Theo chu_ky: giữa hai lần làm động tác vẫn thở (hàng đứng có hoạt cảnh); tắt thì đứng im ở khung đầu.
@export var tho := false
## Hình cầm vũ khí dài vẽ lệch về một bên ô (người quay phải thì thân ở bên trái ô): bù lại bấy nhiêu đơn vị cho thân đứng đúng chỗ.
@export var lech := 0.0

var hinh: Sprite3D
var vl: ShaderMaterial
var so_hang := 6
var vi := 0
var nghi := 0.0
var dong_ho := 0.0
var khung := 0.0
var dang := "dung"
var huong := "xuong"
var phai := false
var nhin := ""          # hướng của việc đang làm ở điểm dừng
var liec := 0.0         # còn bao lâu thì liếc đi chỗ khác / quay lại việc
var dang_noi := false   # đang nói chuyện với nhân vật chính: đứng yên, quay mặt về phía họ


## Người có sẵn trong bản đồ đứng gần chỗ `p` nhất (không quá `xa` mét): cầu nước, quạt bay, mũi tên hỏi xem ai đang ném mình đi.
static func gan_cho(cha: Node, p: Vector3, xa := 4.0) -> Node3D:
	var ra: Node3D = null
	for n in cha.get_children():
		if n is Node3D and "huong_dung" in n:
			var d := Vector2(n.position.x - p.x, n.position.z - p.z).length()
			if d < xa:
				xa = d
				ra = n
	return ra


## Người ném đang vắng (nhiệm vụ cất đi) hoặc đang dở nói chuyện: đồ ném của người ấy cũng phải thôi.
static func dang_nghi(n: Node3D) -> bool:
	return is_instance_valid(n) and (not n.visible or n.dang_noi)


func _ready() -> void:
	so_hang = anh.get_height() / O
	hinh = Sprite3D.new()
	hinh.texture = anh
	hinh.hframes = anh.get_width() / O
	hinh.vframes = so_hang
	hinh.pixel_size = 0.0416667
	hinh.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	# Đổ bóng thật xuống đất như nhân vật chính (tắt bóng thì trông như tờ giấy cắm xuống)
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	hinh.scale = Vector3(0.88, 1.05, 1.0) * co * TI
	hinh.position.y = 60.0 * 0.0416667 * 1.05 * co * TI
	vl = ShaderMaterial.new()
	vl.shader = SHADER
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", khoi)
	hinh.material_override = vl
	add_child(hinh)
	var bong := get_tree().current_scene.get_node_or_null("NhanVat/BongChan")
	if bong:
		var b: Node3D = bong.duplicate()
		b.scale = Vector3.ONE * 0.8 * co
		add_child(b)
	add_to_group("nguoi_cho")
	khung = randf() * 8.0
	dong_ho = randf() * 3.0
	_dat_huong_dung()
	toc *= randf_range(0.9, 1.1)
	if duong.size() > 1:
		vi = randi() % duong.size()
		position = duong[vi]
		if is_zero_approx(position.y):
			position.y = MatCao.cao_tai(position.x, position.z)   # vào cảnh đã đứng sẵn trên nền cao thì không chìm chân
		if _co_viec():
			_toi_diem(vi)          # bắt đầu ở một chỗ (có thể đang làm việc)
		else:
			vi = (vi + 1) % duong.size()


## Đẩy ra khỏi người đứng quá gần (người chợ khác, nhân vật chính) để không chồng lên nhau.
func _tranh() -> Vector3:
	var d := Vector3.ZERO
	var ai: Array = get_tree().get_nodes_in_group("nguoi_cho")
	var nv := get_tree().current_scene.get_node_or_null("NhanVat")
	if nv:
		ai.append(nv)
	for n: Node3D in ai:
		if n == self:
			continue
		var c := global_position - n.global_position      # Phu Xe nằm trong nút TramXe nên phải tính theo thế giới
		c.y = 0.0
		var l := c.length()
		if l < 1.3 and l > 0.001:
			d += c / l * (1.3 - l) * 2.5
	return d


func _co_viec() -> bool:
	return duong.size() > 1 and dung_tai.size() == duong.size()


func _diem_ke(i: int) -> int:
	var ke := (i + 1) % duong.size()
	if not ngau_nhien or dung_tai[i] <= 0.0:
		return ke
	# ngẫu nhiên: sang một điểm có việc khác (điểm đi qua thì đi theo thứ tự)
	var co: Array[int] = []
	for j in duong.size():
		if j != i and dung_tai[j] > 0.0:
			co.append(j)
	return co.pick_random() if co.size() > 0 else ke


## Tới điểm i: điểm có việc thì đứng lại, quay đúng hướng việc đó.
func _toi_diem(i: int) -> void:
	vi = _diem_ke(i)
	var t := dung_tai[i]
	if t <= 0.0:
		return
	nghi = t * randf_range(0.7, 1.4)
	nhin = nhin_tai[i] if i < nhin_tai.size() else ""
	liec = randf_range(2.5, 6.0)
	_quay_viec()


func _quay_viec() -> void:
	dang = "dung"
	if nhin == "rieng" and so_hang > 6:
		dang = "rieng"
		huong = "xuong"
		phai = false
	elif nhin != "" and nhin != "rieng":
		huong = "trai" if nhin == "phai" else nhin
		phai = nhin == "phai"


func _dat_huong_dung() -> void:
	huong = "trai" if huong_dung == "phai" else huong_dung
	phai = huong_dung == "phai"


## Hộp thoại gọi: dừng việc đang làm, quay về phía người nói chuyện.
func bat_dau_noi(p: Vector3) -> void:
	dang_noi = true
	var d := p - global_position
	if absf(d.x) > absf(d.z):
		huong = "trai"
		phai = d.x > 0.0
	else:
		huong = "len" if d.z < 0.0 else "xuong"
		phai = false


func het_noi() -> void:
	dang_noi = false
	dong_ho = 0.0
	liec = randf_range(1.0, 2.5)    # nói xong một lúc mới quay lại việc


func _process(delta: float) -> void:
	_cu_dong(delta)
	if lech != 0.0:
		@warning_ignore("integer_division")
		hinh.position.x = lech if (hinh.frame / hinh.hframes == HANG["trai"]) == hinh.flip_h else -lech


func _cu_dong(delta: float) -> void:
	if dang_noi:
		khung = fmod(khung + delta * 6.0, 8.0)
		hinh.frame = HANG[huong] * hinh.hframes + int(khung)
		hinh.flip_h = phai
		vl.set_shader_parameter("lat", -1.0 if phai else 1.0)
		return
	if chu_ky > 0.0 and so_hang > 6:
		var g := fmod(Time.get_ticks_msec() / 1000.0, chu_ky) * nhip
		_dat_huong_dung()
		hinh.frame = 6 * hinh.hframes + int(g) if g < 8.0 else HANG[huong] * hinh.hframes + (int(Time.get_ticks_msec() * 0.006) % 8 if tho else 0)
		hinh.flip_h = lat_viec if g < 8.0 else phai
		vl.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
		return
	if duong.size() > 1 and nghi <= 0.0:
		var den := duong[vi] - position
		den.y = 0.0
		if den.length() < 0.15:
			if _co_viec():
				_toi_diem(vi)
			else:
				vi = (vi + 1) % duong.size()
			if not _co_viec() and randf() < hay_dung:
				nghi = randf_range(1.5, 4.5)
				dong_ho = 0.0
				huong = ["len", "xuong", "trai", "trai"].pick_random()
				phai = randf() < 0.5
		else:
			var b := den.normalized() * toc * delta
			position += b if b.length() < den.length() else den
			position += _tranh() * delta
			position.y = MatCao.cao_tai(position.x, position.z)   # đi trên hiên, qua cầu
			dang = "di"
			if absf(den.x) > absf(den.z):
				huong = "trai"
				phai = den.x > 0.0
			else:
				huong = "len" if den.z < 0.0 else "xuong"
	else:
		nghi -= delta
		dong_ho -= delta
		if _co_viec():
			# đang làm việc ở điểm dừng: chủ yếu nhìn vào việc, thỉnh thoảng liếc quanh 1-2 giây rồi quay lại
			liec -= delta
			if liec <= 0.0:
				if dang == "liec":
					_quay_viec()
					liec = randf_range(3.0, 7.0)
				else:
					var cu := huong + str(phai)
					dang = "liec"
					while huong + str(phai) == cu:
						huong = ["len", "xuong", "trai"].pick_random()
						phai = randf() < 0.5
					liec = randf_range(0.8, 1.8)
		elif dong_ho <= 0.0:
			# Đứng: xen kẽ thở và động tác riêng (chỉ khi có hàng 6 và đang nhìn xuống)
			dang = "rieng" if so_hang > 6 and randf() < rieng else "dung"
			if dang == "rieng":
				huong = "xuong"
				phai = lat_rieng
			elif duong.size() <= 1:
				_dat_huong_dung()
			dong_ho = randf_range(2.0, 4.0)
	var fps: float = {"dung": 6.0, "liec": 6.0, "di": 10.0 * toc / 1.3, "rieng": nhip}[dang]
	khung = fmod(khung + delta * fps, 8.0)
	var h: int = HANG[huong]
	if dang == "di":
		h += 3
	elif dang == "rieng":
		h = 6
	hinh.frame = h * hinh.hframes + int(khung)
	hinh.flip_h = phai
	vl.set_shader_parameter("lat", -1.0 if phai else 1.0)
