extends "res://chien_dau/chieu_moi.gd"
## Vạn Kiếm Tông (Kim), nam nữ chung. Lối chơi riêng: NUÔI KIẾM BAY (kiem_tran.gd), tối đa sáu thanh sau lưng.
## 1 để lại một thanh dưới đất, bấm lần nữa thì vụt về chỗ nó · 2 biến mất, chỉ còn vệt chém, hiện ra sau lưng địch
## 3 (buff) gọi bốn thanh từ đất, kiếm tự bay đi đánh, có đếm giờ, J gọi thêm · 4 cả đàn kiếm xoay quanh người, vẫn đi lại đánh J được
## 5 (mạnh nhất) cả đàn nhập thành một thanh khổng lồ bổ xuống, hết kiếm

const TAM := ["kn_rn_chem", "kim_giao_k_no", "song", "kiem_bay", "kn_dan_nut", "kn_kiem_troi", "vet_dam",
	"kn_kt_cam", "kn_kt_dam", "kn_kt_cheo", "kn_kt_cheo2", "kn_kt_to", "kn_kt_chop", "kn_kt_chop_to", "kn_kt_vong", "kn_kt_luan_sau", "kn_kt_luan_truoc"]
## Hình riêng của phái (tools: gen_ai/phac_thao_hieu_ung/ve_fx.py): số khung, rộng, cao, điểm neo, mỗi giây mấy khung.
const HINH := {
	"dam": [7, 152, 29, Vector2(75, 14), 22.0], "cheo": [8, 122, 62, Vector2(60, 48), 22.0], "cheo2": [8, 119, 64, Vector2(58, 20), 22.0],
	"to": [9, 185, 114, Vector2(92, 64), 20.0], "chop": [7, 84, 76, Vector2(43, 34), 22.0], "chop_to": [7, 147, 133, Vector2(75, 59), 22.0],
	"vong": [9, 128, 127, Vector2(64, 63), 20.0], "luan_sau": [8, 178, 60, Vector2(88, 42), 29.0], "luan_truoc": [8, 178, 65, Vector2(90, 23), 29.0],
}
const KT := preload("res://chien_dau/kiem_tran.gd")
const CHO_LAI := 2.6            # chiêu 1: kiếm cắm đợi bấm lần nữa bấy nhiêu giây
const T_AN := 0.78              # chiêu 2: hiện ra lại sau bấy nhiêu giây
const SO_NHAT := 7
const T_VONG := 3.2             # chiêu 4: kiếm xoay bao lâu
const TRE_LEN := 0.42           # chiêu 5: giơ kiếm chờ đàn kiếm nhập lại

const T_BUFF := 12.0            # chiêu 3: kiếm ở lại bao lâu
const T_THEM := 8.0             # chiêu 1, 2, 4 gọi thêm kiếm: ở lại ít nhất bấy lâu

var kt: Node3D
var lan := 1                    # chiêu 1: 2 = lần bấm sau, vụt về chỗ kiếm
var cam: Sprite3D               # chiêu 1: thanh kiếm đang cắm dưới đất
var cam_cho := Vector3.ZERO
var cho_bong := 0.0
var toi_nhip := 0.0
var lon: Sprite3D               # chiêu 5: thanh khổng lồ
var nhap := 0
var co_lon := 1.0
var luan: Node3D               # chiêu 4: vòng kiếm quanh người


func _init() -> void:
	mau_vai = VANG_KIM
	dong_tac = [[[DAM, -99, 99, 1.0]], [[J, -4, 0, 1.6], [JJJ, 0, 99, 1.1, T_AN - 0.08]], [[K, -1, 99, 1.1, 0.12]],
		[[JJJ, -99, 1, 1.6]], [[K, -99, -3, 1.3], [K, -2, -2, 1.0, TRE_LEN], [K, -1, 99, 1.25]]]
	doan_chinh = [0, 0, 0, 0, 2]
	nghi = [0.12, T_AN + 0.32, 0.25, 0.12, 0.3]
	dai_tong = [CHO_LAI + 0.6, 1.6, T_BUFF + 1.0, T_VONG + 0.8, 1.6]


func _ready() -> void:
	kt = KT.cua(nguoi)
	kt.sat = sat
	bong_dam = so in [0, 1, 3]
	if lan == 2:
		dong_tac[0] = [[JJ, -1, 99, 1.15, 0.12]]
		nghi[0] = 0.22
	super()


func _truoc(cach: float) -> void:
	match so:
		0:
			if lan == 2:
				quang_lao = _phang(cam_cho - goc).length()
				an = true
				_chop(goc)
			else:
				quang_lao = cach + 1.8 if cach >= 0.0 else 5.0
				_cam_kiem(goc)
		3: _tinh_lao(cach, 1.4, 0.0)
		4: _gop_kiem()


func _lam(delta: float) -> void:
	match so:
		0:
			_lao(delta, 0.0 if lan == 2 else tc + 0.1)
			if lan == 1:
				_doi_bam_lai()
			elif t >= tc:
				an = false
		1: _loan_vu(delta)
		2:
			cho_bong -= delta
			if _con_buff() and t > tc + 1.0 and (not is_instance_valid(kt) or kt.so() == 0):      # chiêu 5 đã dùng hết kiếm
				_tat_buff()
		3:
			_lao(delta)
			_vong_xoay()
		4: _bo_xuong()
	if an and _trong_chieu():
		nguoi.vet.visible = false


# ---------------- hình chung

## Chiêu 1, 2, 4 có chớp vàng riêng, tắt chớp xanh chung lúc trúng đòn.
func _trung(q: Node3D, nhan: float, luc: Vector3, nang := false, hat := 0.0) -> bool:
	tran.no_an = so in [0, 1, 3]
	var dinh := super(q, nhan, luc, nang, hat)
	tran.no_an = false
	return dinh


## Loé sáng chỗ người vừa biến mất hay vừa hiện ra.
func _chop(p: Vector3) -> void:
	_hinh("chop", p + Vector3(0, 0.95, 0.2), 0.9)
	_den(p + Vector3(0, 1.0, 0.5), 4.0, 4.0, 0.25)


## Vệt sáng thẳng từ a tới b, tan trong `giay` giây.
func _vet_thang(a: Vector3, b: Vector3, rong: float, giay: float, cao_ := 0.95) -> void:
	var v := _phang(b - a)
	if v.length() < 0.3:
		return
	var m: MeshInstance3D = _nhuom(tran.mat_phang("vet_dam", tran, v.normalized(), Vector2(v.length() + 1.0, rong), 0.5), VANG_KIM)
	m.position = (a + b) * 0.5 + Vector3(0, cao_, 0)
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, giay)
	tw.tween_callback(m.queue_free)


## Một hình của phái, mặt quay về máy quay. gan: kéo lại gần máy quay bấy nhiêu mét cho khỏi bị quái che.
func _hinh(ten_: String, p: Vector3, co := 1.0, guong := false, gan := 0.6) -> Sprite3D:
	var h: Array = HINH[ten_]
	var s: Sprite3D = tran.hinh_dong("kn_kt_" + ten_, h[0], 1, h[0], h[1], h[2], h[3], p + KT.MAY * gan, h[4], guong, co, 1.0)
	_bao_san(s)
	return s


## Vòng vàng nằm sát đất, bán kính cỡ 2,3 m khi co = 1.
func _vong_dat(p: Vector3, co := 1.0) -> void:
	var s := _hinh("vong", MatCao.san(p) + Vector3(0, 0.06, 0), 1.0, false, 0.0)
	s.basis = Basis(Vector3(0.88 * co, 0, 0), Vector3(0, 0, -0.88 * co), Vector3.UP)


## Vệt đâm vàng thon dài nằm suốt đường a -> b.
func _vet_dam(a: Vector3, b: Vector3) -> void:
	var v := _phang(b - a)
	if v.length() < 0.3:
		return
	var s := _hinh("dam", (a + b) * 0.5 + Vector3(0, 0.95, 0), 1.0, false, 0.5)
	var x := v.normalized()
	var z := (KT.MAY - x * KT.MAY.dot(x)).normalized()
	s.basis = Basis(x * 0.88 * (v.length() + 1.4) / 5.57, z.cross(x) * 1.06, z)


## Hai nhát chém chéo nhau trên người một con. it: chỉ một nhát.
func _chem_cheo(q: Node3D, guong := false, it := false) -> void:
	var p := q.position + Vector3(0, 0.95, 0.2)
	_hinh("cheo2" if guong else "cheo", p)
	_hen(0.04, func() -> void:
		_hinh("chop", p, 0.8 if it else 1.0)
		if not it:
			_hinh("cheo" if guong else "cheo2", p))


## Các con nằm dọc đường a -> b, lệch không quá rong mét.
func _doc_duong(a: Vector3, b: Vector3, rong: float) -> Array[Node3D]:
	var ra: Array[Node3D] = []
	var v := _phang(b - a)
	var n := v.normalized()
	for q: Node3D in _quai():
		var w := _phang(q.position - a)
		var doc := clampf(w.dot(n), 0.0, v.length())
		if maxf((w - n * doc).length() - float(q.so.get("than", 0.4)) + 0.4, 0.0) <= rong:
			ra.append(q)
	return ra


# ---------------- 1. Xuyên Liêm: lướt xuyên địch, kiếm cắm lại chỗ xuất phát; bấm lần nữa thì vụt về, chém ngược một đường

func _cam_kiem(p: Vector3) -> void:
	cam_cho = MatCao.san(p)
	cam = DUNG_HINH.tao("kn_kt_cam", 8, 1, false)
	cam.material_override.set_shader_parameter("phat", 1.0)
	cam.offset.y = 31.0
	cam.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(cam)
	DUNG_HINH.nen(cam, cam_cho.y)
	cam.position = cam_cho
	_vong_dat(cam_cho, 0.7)


func _chieu_1() -> void:
	if lan == 2:
		_ve_kiem()
		return
	_vet_dam(goc, goc + huong * quang_lao)
	var lat := false
	for q in _doc_duong(goc, goc + huong * (quang_lao + 0.5), 1.1):
		_danh(q, 2.6 if q == dich or not _co_dich() else 1.0, 0.5)
		_chem_cheo(q, lat, q != dich and _co_dich())
		lat = not lat
	tran.rung(0.2)
	nguoi.cho_lai[0] = self


func _doi_bam_lai() -> void:
	if not is_instance_valid(cam):
		return
	cam.frame = int(t * 11.0) % 8
	if t > tc and _mot_lan("nhip%d" % int((t - tc) / 0.6)):
		_vong_dat(cam_cho, 0.5)
	if t > tc + CHO_LAI or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0:
		_nho_kiem()


## Thanh kiếm dưới đất bay về sau lưng.
func _nho_kiem() -> void:
	if nguoi.cho_lai.get(0) == self:
		nguoi.cho_lai.erase(0)
	if is_instance_valid(cam):
		cam.queue_free()
		if is_instance_valid(kt) and not kt.tan_roi:
			kt.giu(T_THEM)
			kt.them(cam_cho + Vector3(0, 0.7, 0), Vector3.DOWN)
	cam = null


## Người chơi bấm 1 lần nữa (nhan_vat.gd hỏi): còn kiếm dưới đất thì ra lần hai, không tốn chân khí.
func bam_lai() -> bool:
	if not is_instance_valid(cam) or nguoi.bo_hinh != bo_dau:
		return false
	var v := _phang(cam_cho - nguoi.position)
	if v.length() > 0.5:
		nguoi.ngam = v.normalized()
		nguoi._quay(Vector2(v.x, v.z).normalized())
	nguoi._tha_chieu(0, {"lan": 2, "cam": cam, "cam_cho": cam_cho})
	cam = null
	return true


func _exit_tree() -> void:
	super()
	if is_instance_valid(cam):
		cam.queue_free()
	if is_instance_valid(lon):
		lon.queue_free()
	if is_instance_valid(luan):
		luan.queue_free()


func _ve_kiem() -> void:
	an = false
	var tu := goc
	var den := nguoi.position
	_vet_dam(tu, den)
	_nho_kiem()
	_chop(den)
	var trung := _doc_duong(tu, den, 1.35)
	for q in trung:
		_danh(q, 0.6, 0.3)
	_hen(0.13, func() -> void:      # người đã đứng yên, vết chém mới bung
		for q in trung:
			if not is_instance_valid(q) or not q.con_song():
				continue
			var chinh: bool = q == dich or trung.size() == 1
			_chem_cheo(q, false, not chinh)
			if chinh:
				_hinh("chop_to", q.position + Vector3(0, 0.95, 0.2), 0.8)
			_danh(q, 2.8 if chinh else 1.2, 5.0, true)
		if not trung.is_empty():
			tran.rung(0.38))


# ---------------- 2. Loạn Vũ Kim Tuyến: người tan vào vệt kiếm, bảy đường chém từ khắp phía, hiện ra sau lưng địch rồi vết chém cuối mới bung

func _chieu_2() -> void:
	an = true
	mien = true
	_chop(goc2)


func _loan_vu(_delta: float) -> void:
	if t < tc:
		return
	var con := T_AN - (t - tc)
	if con > 0.05:
		var toi := goc2 + huong * 3.2
		if _co_dich():
			var qua := _phang(dich.position - goc2)
			toi = dich.position + (qua.normalized() if qua.length() > 0.3 else huong) * 1.5
		var v := _phang(toi - nguoi.position) / con
		van = v.limit_length(40.0)
		for i in SO_NHAT:
			if t - tc >= 0.04 + i * 0.095 and _mot_lan("nhat%d" % i):
				_nhat(i)
		return
	if _mot_lan("hien"):
		an = false
		mien = false
		_chop(nguoi.position)
		for g: float in [0.1, 0.15]:      # hai vệt lớn bắt chéo, vung ra ngay trước lúc chạm
			_hen(g, func() -> void: _hinh("to", _cho_cuoi() + Vector3(0, 0.95, 0.2), 1.0, g > 0.12, 0.9))
		_hen(0.17, _nhat_cuoi)


func _nhat(i: int) -> void:
	var q: Node3D = dich if _co_dich() else null
	if q == null:
		var gan := 4.0
		for x: Node3D in _quai():
			if _cach(x, goc2 + huong * 1.8) < gan:
				gan = _cach(x, goc2 + huong * 1.8)
				q = x
		dich = q
	var p := q.position if q else goc2 + huong * 1.8
	var goc_ := i * 2.4 + 0.4
	var n := Vector3(cos(goc_), 0, sin(goc_) * 0.8)
	_bong_nguoi(p - n * 1.7, p + n * 1.7, i)
	_hinh("cheo" if i % 2 == 0 else "cheo2", p + Vector3(0, 0.9 + 0.15 * (i % 3), 0.2), 1.0, i % 4 > 1, 0.7)
	_hinh("chop", p + Vector3(0, 0.9, 0.3), 0.7)
	if q:
		_danh(q, 0.55, 0.2)
		for x: Node3D in _quai():      # con đứng sát bên bị vệt kiếm quệt nhẹ
			if x != q and _cach(x, p) < 1.5:
				_danh(x, 0.2, 0.2)


## Bóng người vàng lao ngang qua, tay vung kiếm.
func _bong_nguoi(a: Vector3, b: Vector3, i: int) -> void:
	var don: int = [J, JJ][i % 2]
	var dn: Dictionary = nguoi.cb.DON[don]
	var s := DUNG_HINH.tao(nguoi.ten_combo, nguoi.cb.COT, nguoi.cb.HANG, false)
	s.frame = don * int(nguoi.cb.COT) + int(dn.trung)
	s.flip_h = b.x > a.x
	_nhuom(s, VANG_KIM.lightened(0.25), 0.9)
	s.scale = nguoi.hinh_danh.scale
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	tran.add_child(s)
	DUNG_HINH.nen(s, _mat_san())
	var cao_ := Vector3(0, nguoi.goc_danh, 0)
	var tw := s.create_tween()
	tw.tween_method(func(u: float) -> void:
		s.position = a.lerp(b, minf(u * 1.4, 1.0)) + cao_
		s.material_override.set_shader_parameter("tan", clampf(u * 0.46 - 0.1, 0.0, 1.0) if u < 0.9 else u * 5.0 - 4.0), 0.0, 1.0, 0.26)
	tw.tween_callback(s.queue_free)


func _cho_cuoi() -> Vector3:
	return dich.position if _co_dich() else nguoi.position - huong * 1.5


func _nhat_cuoi() -> void:
	var p := _cho_cuoi()
	_hinh("chop_to", p + Vector3(0, 1.0, 0.2), 1.0, false, 1.0)
	_vong_dat(p, 1.3)
	if _co_dich():
		_danh(dich, 2.2, 6.0, true)
		tran.rung(0.42)
	for k: float in [-0.5, 0.5]:
		if is_instance_valid(kt) and not kt.tan_roi:
			kt.giu(T_THEM)
			kt.them(p + Vector3(k, 1.0, 0), Vector3(k, 1, 0).normalized(), 0.1)


# ---------------- 4. Phong Luân Kiếm: đàn kiếm xoè thành vòng xoay quanh người; người vẫn chạy, vẫn đánh J

func _chieu_4() -> void:
	if not is_instance_valid(kt) or kt.tan_roi:
		return
	var them_ := maxi(4 - kt.so(), 1)
	for i in them_:
		kt.them(nguoi.position + Vector3(0, 1.0, 0), Vector3.RIGHT.rotated(Vector3.UP, i * 2.0))
	kt.giu(T_THEM)
	kt.vong = self
	da["vong"] = t + T_VONG
	toi_nhip = t + 0.06
	_vong_dat(nguoi.position, 1.3)
	_dung_luan()
	tran.rung(0.15)


## Bốn thanh kiếm lớn xoay liền một vòng, nửa sau lưng và nửa trước mặt vẽ riêng nên người nằm đúng ở giữa. Kiếm bay thật ẩn đi trong lúc này.
func _dung_luan() -> void:
	luan = Node3D.new()
	nguoi.add_child(luan)
	for e: Array in [["luan_sau", Vector3(0, 0.7, -0.6)], ["luan_truoc", Vector3(0, 0.7, 0) + KT.MAY * 1.3]]:
		var h: Array = HINH[e[0]]
		var s := DUNG_HINH.tao("kn_kt_" + e[0], h[0], 1, false)
		s.material_override.set_shader_parameter("phat", 1.0)
		s.offset = Vector2(h[1] * 0.5 - h[3].x, h[3].y - h[2] * 0.5)
		s.position = e[1]
		luan.add_child(s)
	_bao_san(luan)


func _tan_luan() -> void:
	if not is_instance_valid(luan):
		return
	var l := luan
	luan = null
	var tw := l.create_tween().set_parallel()
	for s: Sprite3D in l.get_children():
		tw.tween_method(DUNG_HINH.chinh.bind(s.material_override, "tan"), 0.0, 1.0, 0.2)
	tw.chain().tween_callback(l.queue_free)


func _vong_xoay() -> void:
	if not da.has("vong"):
		return
	if is_instance_valid(luan):
		for s: Sprite3D in luan.get_children():
			s.frame = int(t * 29.0) % 8
		_bao_san(luan)
	if not is_instance_valid(kt) or kt.vong != self or nguoi.bo_hinh != bo_dau or nguoi.mau <= 0.0:      # chiêu 5 đã lấy kiếm đi
		da.erase("vong")
		_tan_luan()
		return
	if t >= da.vong:
		da.erase("vong")
		kt.vong = null
		_tan_luan()
		_vong_dat(nguoi.position, 1.5)
		_vung(nguoi.position, 3.3, 1.0, 13.0, true)
		tran.rung(0.28)
		return
	if t < toi_nhip:
		return
	toi_nhip += 0.27
	for q in _vung(nguoi.position, 2.8, 0.14 + 0.035 * kt.so(), 0.3):
		_hinh("chop", q.position + Vector3(0, 0.9, 0.2), 0.7, false, 1.0)


# ---------------- 5. Nhất Kiếm Phân Sơn (mạnh nhất): đàn kiếm nhập thành một thanh khổng lồ trên tay, bổ dọc một đường dài. Càng nhiều kiếm càng to

func _gop_kiem() -> void:
	nhap = kt.lay_het(nguoi.position + Vector3(0, 3.0, 0), 0.32) if is_instance_valid(kt) else 0
	co_lon = 1.0 + 0.06 * nhap
	lon = DUNG_HINH.tao("kn_kiem_troi", 8, 3, false)
	lon.material_override.set_shader_parameter("phat", 1.15)
	lon.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	lon.visible = false
	tran.add_child(lon)


func _tam_xa() -> float:
	return 0.7 + 6.8 * co_lon + 1.2


func _bo_xuong() -> void:
	if not is_instance_valid(lon):
		return
	DUNG_HINH.nen(lon, _mat_san())
	var hien := maxf(tc - TRE_LEN - 0.05, 0.05)
	if t < hien:
		return
	if _mot_lan("loe"):
		_den(nguoi.position + Vector3(0, 3.0, 0.8), 5.0, 8.0, TRE_LEN + 0.3)
	lon.visible = true
	var lo := clampf((t - hien) / 0.28, 0.0, 1.0)
	var cu := clampf((t - (tc - 0.13)) / 0.13, 0.0, 1.0)      # bổ xuống trong 0,13 giây
	cu *= cu
	var nga := (huong - Vector3(0, 0.1, 0)).normalized()
	var truc := Vector3(-huong.x * 0.12, 1, 0).normalized()
	truc = truc.lerp(nga, cu).normalized() if cu > 0.0 else truc
	var cd := co_lon * lerpf(0.25, 1.0, 1.0 - pow(1.0 - lo, 3.0))
	var chuoi := goc2 if t > tc else nguoi.position      # chỗ chuôi kiếm
	chuoi += Vector3(0, lerpf(1.7, 0.75, cu), 0.1) + huong * 0.6 * cu
	KT._dat(lon, chuoi + truc * 3.15 * cd, truc, cu > 0.0, cd)
	if t < tc:
		lon.frame = 2 + int((t - hien) * 14.0) % 6
	else:
		var sau_ := t - tc
		lon.frame = 0 if sau_ < 0.22 else mini(17 + int((sau_ - 0.22) / 0.06), 23)
		if sau_ > 0.6:
			lon.queue_free()


func _chieu_5() -> void:
	var xa_ := _tam_xa()
	var rong := 1.15 + 0.09 * nhap
	tran.rung(0.5 + 0.05 * nhap)
	_dung_hinh(0.05)
	_vet_thang(goc2 + huong * 0.6, goc2 + huong * xa_, 2.0 + 0.2 * nhap, 0.45, 0.35)
	_den(goc2 + huong * xa_ * 0.5 + Vector3(0, 1.2, 0.6), 6.0, 9.0, 0.45)
	for i in int(xa_ / 1.45):
		_hen(0.018 * i, _nut_duong.bind(goc2 + huong * (1.4 + 1.45 * i)))
	for q in _doc_duong(goc2, goc2 + huong * xa_, rong):
		_danh(q, (4.0 + 1.0 * nhap) * (1.0 if q == dich or not _co_dich() else 0.8), 8.0, true)
		tran.no_vang(q.position + Vector3(0, 0.9, 0.3), 0.9)


func _nut_duong(p: Vector3) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("kn_dan_nut", 4, 1, 4, 128, 64, Vector2(64, 32), p, 5.0, randf() < 0.5, 1.1)
	s.scale *= 0.7 + 0.03 * nhap
	_nhuom(s, VANG_KIM, 0.3)


# ---------------- 3. Kiếm Ảnh Tùy Thân (buff): cắm kiếm, bốn thanh trồi lên từ đất rồi tự bay đi đánh (kiem_tran.gd). Mỗi đòn J gọi thêm một thanh

func _chieu_3() -> void:
	_bat_buff("Kiếm Ảnh Tùy Thân", T_BUFF)
	if is_instance_valid(kt):
		kt.giu(T_BUFF)
		kt.dem_tre = kt.t + 0.8
	_vong_song(nguoi.position, 2.4, VANG_KIM)
	_den(nguoi.position + Vector3(0, 1.0, 0.5), 5.0, 6.0, 0.6)
	tran.rung(0.25)
	for i in 4:
		var a := TAU * i / 4.0 + 0.6
		var p := MatCao.san(nguoi.position + Vector3(cos(a), 0, sin(a) * 0.8) * 1.7)
		if is_instance_valid(kt) and not kt.tan_roi:
			kt.them(p + Vector3(0, 0.75, 0), Vector3.UP, 0.42 + 0.06 * i, true)
		_vong_song(p, 0.7, VANG_KIM, 0.35)
	_vung(nguoi.position, 2.6, 1.0, 6.0, true)


func trung_j(q: Node3D) -> void:
	if cho_bong > 0.0 or not is_instance_valid(kt) or kt.tan_roi:
		return
	cho_bong = 0.18
	kt.them(q.position + Vector3(0, 1.0, 0), Vector3.UP)
