extends "res://chien_dau/chieu_giao.gd"
## Một lần ra chiêu 1-5 của Mộc côn nam. Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_con_nam.py):
## tools/ghep_con_nam.py ghi sẵn từng nhịp 0,03 giây hình nào nằm đâu (chien_dau/con_nam_hu<n>.gd), người đứng đâu, lúc nào trúng đòn.
## Điểm duyệt = điểm ảnh của ảnh động duyệt tính từ chân người lúc ra chiêu: x về phía trước (ngang) / sang phải (xuống, lên), y xuống màn hình.

const KHUNG := preload("res://chien_dau/moc_gay_nam_kn.gd").CHIEU
const HU := [preload("res://chien_dau/con_nam_hu1.gd"), preload("res://chien_dau/con_nam_hu2.gd"), preload("res://chien_dau/con_nam_hu3.gd"),
	preload("res://chien_dau/con_nam_hu4.gd"), preload("res://chien_dau/con_nam_hu5.gd")]
# khung đòn chính: 1 chưởng đẩy sóng gỗ, 2 nhát vung thứ ba, 3 trận cọc bung, 4 núi giáng, 5 Hầu Vương giáng gậy
const CHAM := [{"trai": 33, "xuong": 33, "len": 33}, {"trai": 19, "xuong": 19, "len": 19}, {"trai": 38, "xuong": 38, "len": 38},
	{"trai": 29, "xuong": 29, "len": 27}, {"trai": 54, "xuong": 53, "len": 52}]
const NGHI := [0.55, 0.6, 0.5, 0.7, 0.9]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp
const NHIP := 0.03          # mỗi nhịp ghi của ảnh động duyệt
const MX := 54.5            # một mét trên ảnh động duyệt: ngang, sâu, cao (một điểm ảnh của hình = 2)
const MZ := 29.7
const MY := 45.7
const NGOC := Color(0.95, 0.85, 0.55)
const TAM := ["kn_con1_0", "kn_con2_0", "kn_con3_0", "kn_con4_0", "kn_con5_0"]      # giữ sẵn trong bộ nhớ

var hu: GDScript            # bảng của chiêu này
var tam: Array = []         # tấm hình
var lop: Array = []         # các lớp hình dùng lại mỗi nhịp
var ke := 0.0               # đánh chéo: đi tới 1 m theo hướng chính thì lệch sang bao nhiêu
var so_nhip := 0
var p_buoc: PackedInt32Array     # bảng của hướng này, đổi sang mảng gọn
var p_ve: PackedInt32Array
var p_nguoi: PackedInt32Array
var p_anh: PackedInt32Array


func _init() -> void:
	bang = KHUNG
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 6.0]
	mau_sang = NGOC
	gan_sat = [0.0, 1.5, 0.0, 0.0, 0.0]


func _vao(_cach: float) -> void:
	hu = HU[so]
	for i in hu.SO_TAM:
		tam.append(load("res://chien_dau/kn_con%d_%d.png" % [so + 1, i]))
	p_buoc = PackedInt32Array(hu.BUOC[mat])
	p_ve = PackedInt32Array(hu.VE[mat])
	p_nguoi = PackedInt32Array(hu.NGUOI[mat])
	p_anh = PackedInt32Array(hu.ANH)
	so_nhip = p_buoc.size() - 1
	dai_tong = dai_tong.duplicate()
	dai_tong[so] = so_nhip * NHIP - tc + 0.05
	if mat == "trai":
		ke = clampf(huong.z / maxf(absf(huong.x), 0.01), -1.0, 1.0)
	else:
		ke = clampf(huong.x / maxf(absf(huong.z), 0.01), -1.0, 1.0)
	match so:
		1: _dat_tam(hu, 3, 2.8, 1.2)
		2: _dat_tam(hu, 4, 0.0, 0.0, true)
		3: _dat_tam(hu, 1, 3.6, 0.42, true)
		4: _dat_tam(hu, 8, 3.4)


## Điểm duyệt (x, y trên đất) + cao bao nhiêu mét -> chỗ trong cảnh. Đánh chéo thì cả thế lệch theo hướng đánh thật.
func _the_gioi(x: float, y: float, cao_: float, theo_nguoi := true) -> Vector3:
	if theo_nguoi:
		x += lech.x * 2.0
		cao_ -= lech.y * 2.0 / MY
	if mat == "trai":
		var f := x / MX
		return goc + Vector3(f * ben, cao_, y / MZ + absf(f) * ke * signf(f))
	var s := y / MZ
	var toi := s * signf(huong.z)        # đi tới theo hướng đánh bao nhiêu mét
	return goc + Vector3(x / MX + toi * ke, cao_, s)


func _lop_moi(i: int) -> Sprite3D:
	while lop.size() <= i:
		var s := Sprite3D.new()
		s.region_enabled = true
		s.pixel_size = 0.0416667
		s.scale = Vector3(0.88, 1.05, 1.0)
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		s.top_level = true
		var vl := ShaderMaterial.new()
		vl.shader = DUNG_HINH.SHADER
		vl.set_shader_parameter("phat", 1.0)
		s.material_override = vl
		add_child(s)
		hinh["c%d" % lop.size()] = s
		lop.append(s)
	return lop[i]


func _chay(delta: float) -> void:
	var k := mini(int(t / NHIP), so_nhip - 1)
	var u := clampf(t / NHIP - k, 0.0, 1.0)
	# người: chân đứng ở đâu, cao bao nhiêu
	var ng := p_nguoi
	var k2 := mini(k + 1, so_nhip - 1)
	var fx := lerpf(ng[k * 3], ng[k2 * 3], u)
	var fy := lerpf(ng[k * 3 + 1], ng[k2 * 3 + 1], u)
	var fk := lerpf(ng[k * 3 + 2], ng[k2 * 3 + 2], u)
	cao = maxf(0.0, (fk - fy) / MY)
	var chan_toi := _toi_goc(Vector2(fx, fk))
	if t < keo_chot:
		_bam_dich(1.0 - exp(-10.0 * delta))
	var dn := _keo_nguoi(chan_toi)
	fx += dn.x
	fk += dn.y
	mien = cao > 0.4 or (so == 4 and t < tc + 0.3)
	van = Vector3.ZERO
	if _trong_chieu():
		var toi := _the_gioi(fx, fk, 0.0, false) - goc
		toi.y = 0.0
		van = (goc + toi - _cho_nguoi()) / delta
		van.y = 0.0
		van = van.limit_length(40.0)
		goc2 = _cho_nguoi()
	var hk := ng[k * 3 + 2]
	# hình hiệu ứng của nhịp này
	var b := p_buoc
	var v := p_ve
	var a := p_anh
	var n := 0
	if k < so_nhip and t < so_nhip * NHIP:
		for j in range(b[k], b[k + 1]):
			var o := j * 6
			var id := v[o]
			var s := _lop_moi(n)
			n += 1
			var tx: Texture2D = tam[a[id * 5]]
			if s.texture != tx:
				s.texture = tx
				s.material_override.set_shader_parameter("anh", tx)
			s.region_rect = Rect2(a[id * 5 + 1], a[id * 5 + 2], a[id * 5 + 3], a[id * 5 + 4])
			s.flip_h = mat == "trai" and ben < 0.0
			var cx := float(v[o + 1])
			var cy := float(v[o + 2])
			var dk := v[o + 3]
			var doi := _keo_hinh(k, id, cx, cy, dk, chan_toi)
			cx += doi.x
			cy += doi.y
			var vl: ShaderMaterial = s.material_override
			vl.set_shader_parameter("lui", 1.5 if dk == 9997 else 1.0)
			var gk := float(hk - 3 if dk == 9999 else hk + 3 if dk == 9998 else cy if dk == 9997 else dk + doi.y)
			s.global_position = _the_gioi(cx, gk, (gk - cy) / MY)
			vl.set_shader_parameter("tan", 1.0 - v[o + 4] / 100.0)
			s.visible = true
	for i in range(n, lop.size()):
		lop[i].visible = false
	# rung màn hình
	var r: float = hu.RUNG[mat][k]
	if r > 0.0 and t < so_nhip * NHIP:
		tran.rung(r * 0.05)
	# trúng đòn
	var ds: Array = hu.DON[mat]
	for i in ds.size():
		var e: Array = ds[i]
		if t < e[0] or not _mot_lan("don%d" % i):
			continue
		var trung := false
		var doi := _keo_o(_toi_goc(Vector2(e[1], e[2])), chan_toi) if e[0] >= keo_tu else _keo_nguoi(chan_toi)
		if e[6] == 1:
			trung = _doc_duong(absf((e[1] + doi.x) / MX if mat == "trai" else (e[2] + doi.y) / MZ), e[3], e[4], e[5], "don%d" % i)
		else:
			trung = _vung(_the_gioi(e[1] + doi.x, e[2] + doi.y, 0.0), e[3], e[4], e[5], "don%d" % i)
		if trung:
			_dung_hinh(0.03 if e[4] < 1.0 else 0.1)      # đòn nhỏ liên tục khựng ít cho khỏi lệch nhịp
			tran.rung(0.12 + 0.12 * e[4])
	if so >= 3:
		_nhin(huong * (2.4 if mat == "trai" else 3.0) if t < so_nhip * NHIP - 0.3 else Vector3.ZERO)


## Trúng các con đứng dọc đường từ chỗ ra chiêu tới den mét, rộng mỗi bên rong mét.
func _doc_duong(den: float, rong: float, nhan: float, hat: float, dot: String) -> bool:
	var trung := false
	for q: Node3D in _quai():
		if da.has([dot, q]) or not _tren_duong(q, -0.5, den + 0.5, rong):
			continue
		da[[dot, q]] = true
		if _trung(q, nhan, huong * (5.0 if hat > 0.0 else 0.3), hat > 0.0, hat):
			trung = true
	return trung


func _nhin(v: Vector3) -> void:      # máy quay ngó theo chỗ đánh xa
	if tran.may_quay and "ngo_chieu" in tran.may_quay:
		tran.may_quay.ngo_chieu = v


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)
