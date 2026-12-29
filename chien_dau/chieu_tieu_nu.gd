extends "res://chien_dau/chieu_truong_chung.gd"
## Một lần ra chiêu 1-5 của Hỏa phi tiêu nữ (Nhật Sa). Hình hiệu ứng và dáng người phát lại y như ảnh động đã duyệt (tools/gif_chieu_tieu_nu.py):
## tools/ghep_tieu_nu.py ghi sẵn từng nhịp 0,03 giây hình nào nằm đâu (chien_dau/tieu_nu_hu<n>.gd), chân cô đi đâu, lúc nào quái trúng đòn.
## 1 Lưu Ly Vũ, 2 Tứ Phương Tiếp Tiêu, 3 Ảo Ảnh Hoàng Sa, 4 Kim Tiêu Vũ (múa cầm tiêu len giữa bầy, mỗi con một nhát, vệt vàng bừng sáng cùng lúc), 5 Nhật Thực: mặt trăng che mặt trời, trời tối, bóng thật của mọi con quái
## trong vùng nhật thực đứng dậy sau lưng chúng (bóng làm theo quái thật, tấm kn_tnu_bong.png), một nhát tiêu là cả vùng cùng trúng.

const KHUNG := preload("res://chien_dau/hoa_tieu4_kn.gd").CHIEU
const HU := [preload("res://chien_dau/tieu_nu_hu1.gd"), preload("res://chien_dau/tieu_nu_hu2.gd"), preload("res://chien_dau/tieu_nu_hu3.gd"),
	preload("res://chien_dau/tieu_nu_hu4.gd"), preload("res://chien_dau/tieu_nu_hu5.gd")]
const BONG := preload("res://chien_dau/tieu_nu_bong.gd")
const NGHI := [0.5, 0.5, 0.6, 0.6, 0.9]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp
const NANG := Color(1.0, 0.72, 0.32)
const TAM := ["kn_tnu1_0", "kn_tnu2_0", "kn_tnu3_0", "kn_tnu4_0", "kn_tnu5_0", "kn_tnu_bong"]      # giữ sẵn trong bộ nhớ
const VUNG5 := 3.4          # m: bán kính vùng nhật thực
const LOAI_BONG := {"ma": 0, "khi": 1, "coc": 2}

var bong: Array = []        # chiêu 5: [quái, lớp bóng, giờ bắt đầu đứng dậy]


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_tnu"
	cham = []
	for h: GDScript in HU:
		cham.append(h.CHAM)
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 4.0]
	mau_sang = NANG


func _chay(delta: float) -> void:
	super._chay(delta)
	if so == 4:
		_nhat_thuc()


## Chiêu 5: trời tối theo mặt trăng che, bóng thật của từng con trong vùng đứng dậy, chớp vàng cùng lúc, bị nhát cắt rồi tan.
func _nhat_thuc() -> void:
	var M: Array = hu.MOC      # trời bắt đầu tối, tối hẳn, bóng lộ, nhát cắt, hết
	var het: float = so_nhip * NHIP
	var toi := clampf((t - M[0]) / (M[1] - M[0]), 0.0, 1.0) * 0.6
	if t > het - 0.35:
		toi *= clampf((het - t) / 0.35, 0.0, 1.0)
	_toi_troi(toi)
	if t >= M[2] and _mot_lan("bong"):
		var tam_ := _cho_nguoi()
		var i := 0
		for q: Node3D in _quai():
			var w := q.position - tam_
			w.y = 0.0
			if w.length() > VUNG5:
				continue
			var s := DUNG_HINH.tao("kn_tnu_bong", 6, 3, false)
			s.top_level = true
			s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			s.material_override.set_shader_parameter("phat", 1.0)
			add_child(s)
			var c := DUNG_HINH.tao("kn_tnu_bong", 6, 3, false)      # nhát cắt + chớp loé trên bóng
			c.top_level = true
			c.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
			c.material_override.set_shader_parameter("phat", 1.3)
			c.visible = false
			add_child(c)
			bong.append([q, s, M[2] + 0.07 * i, c])
			i += 1
	var o: Vector2 = BONG.O
	for e: Array in bong:
		if not is_instance_valid(e[0]):
			e[1].visible = false
			e[3].visible = false
			continue
		var q: Node3D = e[0]
		var s: Sprite3D = e[1]
		var c: Sprite3D = e[3]
		var u := clampf((t - e[2]) / 0.32, 0.0, 1.0)
		var vb: float = t - M[3]
		var mo: float = 1.0 if vb < 0.1 else 1.0 - clampf((vb - 0.1) / 0.3, 0.0, 1.0)
		if u <= 0.0 or mo <= 0.0:
			s.visible = false
			c.visible = false
			continue
		var loai: int = LOAI_BONG.get(q.loai, 0)
		s.frame = loai * 2 + (1 if vb >= 0.0 and vb < 0.16 else 0)
		u = u * u * (3.0 - 2.0 * u)
		var cao_ := o.y * 0.5 - BONG.DAY      # điểm ảnh từ chân bóng tới tâm ô
		var chan := Vector3(q.position.x, 0.0, q.position.z - 0.35)
		s.global_transform = Transform3D(Basis.from_scale(Vector3(0.88, 1.05 * u, 1.0)), chan + Vector3(0, cao_ * NY * u, 0))
		s.visible = true
		_mo(s, mo * 0.97)
		# chớp loé lúc khựng, rồi nhát cắt nhật hoa chém ngang bóng
		var k := -1
		if vb >= 0.0 and vb < 0.16:
			k = 10 + mini(7, int(vb * 50.0))
		elif vb >= 0.1 and vb < 0.48:
			k = 6 + mini(3, int((vb - 0.1) * 16.0))
		if k < 0:
			c.visible = false
			continue
		c.frame = k
		c.flip_h = q.position.x < _cho_nguoi().x
		c.global_position = chan + Vector3(0, 33.0 * NY, 0.05)      # cao bằng giữa bóng như ảnh động
		c.visible = true
		_mo(c, 1.0 if k < 10 else 0.95)


func _exit_tree() -> void:
	if so == 4:
		_toi_troi(0.0)
