extends "res://chien_dau/quai.gd"
## Cái bóng vàng dạy Thẩm Dạ ở nhiệm vụ 1 (hình bóng kiếm Kiếm Trủng). Không đánh chết được; mỗi lượt chờ đúng một cách đánh:
## 1 đứng yên chờ ba đòn J liền · 2 giơ kiếm thật chậm rồi bổ, chờ người lướt né · 3 lùi ra xa, chờ chiêu 1. Đánh sai cách thì nó chỉ lùi lại, giơ kiếm chờ.

signal qua_luot(luot: int)          # vừa học xong lượt này
signal di_roi                       # chào xong, tan thành bụi vàng

const VANG := Color(1.0, 0.8, 0.35)
const LUOT_CUOI := 3
var hinh_loai := "bong_kiem"
var ten_goi := "Cái Bóng"
const XA := [5.2, 8.2]              # lượt 3 giữ khoảng cách trong chừng này
var luot := 1
var dem := 0                        # đã trúng mấy đòn J liền
var nghi_luot := 0.0                # vừa qua một lượt: đứng yên một lúc
var goc_dung := Vector3.ZERO
var da_luot := false
var mau_nguoi := 0.0
var cho_dam := 0.8
var ket_ := false
var gio_ket := 0.0
var truot := Vector3.ZERO           # đang lướt lùi tới đây
var con_truot := 0.0


func _ready() -> void:
	loai = hinh_loai
	super()
	so = so.duplicate()
	so.erase("gia_cay")
	so.erase("xa_nha")
	so.ten = ten_goi
	if luot == 2:
		so.li = true
	so.mau = 9999999.0
	so.sat = 60.0
	so.lay = 0.8
	mau = so.mau
	hinh.visible = true
	bong.visible = true
	goc_dung = position
	_doi(DAO)


func con_song() -> bool:
	return not ket_ and super()


func sap_trung() -> bool:
	return not ket_ and luot == 2 and super()


func trung_don(luong: float, luc: Vector3, to := false, loai_sat := "") -> bool:
	if ket_:
		return false
	var r := super(luong, luc * (0.2 if luot == 1 else 0.6), to, loai_sat)
	mau = so.mau
	_ve_thanh()
	if nghi_luot > 0.0:
		return r
	match luot:
		1:
			if nguoi.trang_thai == nguoi.CHEM and not nguoi.la_phan and nguoi.don < 3 and nguoi.la_tha == 0:
				dem = nguoi.don + 1 if nguoi.don <= dem else 0
				if dem >= 3:
					_qua()
			else:
				_lui("Chỉ dùng J thôi.")
		3:
			if nguoi.trang_thai == nguoi.KY_NANG and is_instance_valid(nguoi.chieu_nay) and nguoi.chieu_nay.so == 0:
				_qua()
			else:
				_lui("Bấm 1 để lướt xuyên qua.")
	return r


func _qua() -> void:
	tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "Tốt!", VANG, 1.6)
	tran.vong_phep(position, 3.2, 0.7, VANG)
	var vua := luot
	luot += 1
	dem = 0
	nghi_luot = 1.5
	cho_dam = 0.5
	if luot == 2:
		so.li = true                # giơ kiếm rồi thì không ai ngắt được
	else:
		so.erase("li")
	if luot > LUOT_CUOI:
		nghi_luot = 99.0
	qua_luot.emit(vua)


func _lui(nhac: String) -> void:
	dem = 0
	tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), nhac, Color(1.0, 0.93, 0.75), 1.0)
	_truot_ra(3.5)


## Lướt lùi ra chỗ trống cách người chừng `xa` m, quanh chỗ đứng ban đầu.
func _truot_ra(xa: float) -> void:
	var hay := goc_dung
	var diem := -INF
	for i in 16:
		var p := nguoi.position + Vector3.RIGHT.rotated(Vector3.UP, TAU * i / 16.0) * xa
		if not _trong(p, 1):
			continue
		var d := -p.distance_to(position) * 0.6 - p.distance_to(goc_dung)
		if d > diem:
			diem = d
			hay = p
	truot = hay
	con_truot = 0.6
	tran.bui(position)


func _physics_process(delta: float) -> void:
	if ket_:
		_chao(delta)
		return
	nghi_luot = maxf(nghi_luot - delta, 0.0)
	if luot > LUOT_CUOI and mang <= 0.0 and pu_giay <= 0.0 and nguoi.trang_thai == nguoi.THUONG and cao <= 0.0:      # đợi chiêu 1 múa xong rồi mới chào
		ket_ = true
		remove_from_group("quai")
		velocity = Vector3.ZERO
		_nhin(nguoi.position.x - position.x)
		return
	if mang <= 0.0 and pu_giay <= 0.0 and dung <= 0.0 and trang_thai in [DAO, DUOI]:
		_the(delta)
		return
	var truoc := trang_thai
	super(delta * (0.5 if trang_thai == DANH and not _dang_chop() else 1.0))      # giơ kiếm chậm, đỏ lên rồi thì bổ nhanh như thường
	if truoc == DANH:
		if nguoi.trang_thai == nguoi.LUOT:
			da_luot = true
			if _dang_chop():
				da_danh = true              # lướt lúc kiếm đang đỏ là né được, dù lướt sớm hay muộn
		if trang_thai != DANH:
			_xong_nhat()


## Bổ xong một nhát ở lượt 2: người đã lướt mà không trúng thì qua.
func _xong_nhat() -> void:
	cho_dam = 1.1
	if luot != 2 or nghi_luot > 0.0:
		return
	if nguoi.mau < mau_nguoi:
		nguoi.mau = nguoi.mau_toi_da
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "Kiếm đỏ lên thì lướt.", Color(1.0, 0.93, 0.75), 1.0)
	elif da_luot:
		_qua()


## Đứng chờ, bước tới hoặc giữ khoảng cách tùy lượt.
func _the(delta: float) -> void:
	nhip += delta
	dong_ho += delta
	day = day.move_toward(Vector3.ZERO, 35.0 * delta)
	var v := nguoi.position - position
	v.y = 0.0
	var xa := v.length()
	var khung: int = so.dung[int(nhip * 5.0) % so.dung.size()]
	velocity = Vector3.ZERO
	if con_truot > 0.0:
		con_truot -= delta
		var t := truot - position
		t.y = 0.0
		if t.length() < 0.3:
			con_truot = 0.0
		else:
			velocity = t.normalized() * minf(12.0, t.length() / maxf(delta, 0.001))
	elif nghi_luot <= 0.0 and nguoi.trang_thai != nguoi.KY_NANG:
		if luot == 1 and position.distance_to(goc_dung) > 2.5:
			velocity = (goc_dung - position).normalized() * so.toc
		elif luot == 2:
			cho_dam -= delta
			if xa > so.tam * 0.8:
				velocity = v.normalized() * so.toc * 0.8
			elif cho_dam <= 0.0:
				da_luot = false
				da_danh = false
				mau_nguoi = nguoi.mau
				_nhin(v.x)
				_doi(DANH)
				return
		elif luot == 3:
			if xa < XA[0]:
				_truot_ra(6.8)
			elif xa > XA[1]:
				velocity = v.normalized() * so.toc
	if velocity.length() > 0.1 and con_truot <= 0.0:
		tho += delta * velocity.length()
		khung = so.di[int(tho * 5.4) % so.di.size()]
	_nhin(v.x)
	velocity += day
	velocity.y = 0.0
	move_and_slide()
	position.y = MatCao.cao_tai(position.x, position.z)
	hinh.position = Vector3(0, 0.0975 + int(so.chan) * 0.04375, 0)
	hinh.frame = khung


## Hạ kiếm, quỳ chào, rồi tan thành bụi vàng.
func _chao(delta: float) -> void:
	gio_ket += delta
	thanh.visible = false
	thanh_mau.visible = false
	hinh.position = Vector3(0, 0.0975 + int(so.chan) * 0.04375, 0)
	hinh.rotation.z = 0.0
	if gio_ket < 0.9:
		hinh.frame = so.dung[0]
	elif gio_ket < 2.6:
		hinh.frame = so.nga[mini(int((gio_ket - 0.9) / 0.14), 3)]
	else:
		var i := 4 + int((gio_ket - 2.6) / 0.22)
		hinh.frame = so.nga[mini(i, so.nga.size() - 1)]
		vl.set_shader_parameter("tan", clampf((gio_ket - 3.1) / 0.6, 0.0, 1.0))
		bong.visible = gio_ket < 3.2
		if gio_ket > 3.8:
			tran.no(position + Vector3(0, 1.2, 0), 1.2, VANG)
			di_roi.emit()
			queue_free()
