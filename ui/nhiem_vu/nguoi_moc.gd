extends "res://ui/nhiem_vu/bong_thay.gd"
## Đấu sĩ trong trận thứ bảy của Chu Dã (kich_moc.gd). luot 2: giơ đao thật chậm, đao đỏ lên thì bấm J để móc văng nó đi, đủ CAN lần thì thôi.
## luot 3: cả bọn áp sát vây quanh, chờ một lần Xích Lửa quét trúng hết. luot 4: quỳ xuống chịu thua.

signal moc_them(da: int)
signal trung_xich(ai: Node3D)
const CAN := 3
const DO := [0.7, 0.6, 0.5]          # đao đỏ bao lâu ở mỗi lần giơ
const HINH_DAO := ["..................wwww..", ".............wwwwWWWWww.", "knnnnyywwwwwwWWWWWWWWww.", ".....yy..wwwwwwwwwww...."]
const MAU := {"w": Color8(206, 216, 230), "W": Color8(126, 138, 160), "k": Color8(170, 40, 40), "n": Color8(70, 42, 30), "y": Color8(214, 170, 84)}
var so_moc := 0
var quet := 0                        # số chiêu quét cả bọn (kich_moc.gd)
var ten_quet := "Xích Lửa"
var dao: Sprite3D                    # thanh đao vừa bị hất đi
var gio_nhat := 0.0
var cho_nhac := 0.0
var khoi_tay: Texture2D
var bay_cho := Vector3.ZERO


func _ready() -> void:
	hinh_loai = "nv_dau_si"
	ten_goi = "Đấu Sĩ"
	super()
	so.quy = 21
	khoi_tay = load("res://chien_dau/nv_dau_si_tay_khoi.png")
	if luot == 2:
		so.lay = 1.15
	else:
		so.erase("li")


func _exit_tree() -> void:
	if is_instance_valid(dao):
		dao.queue_free()


func _cua() -> float:
	return DO[mini(so_moc, CAN - 1)]


func _dang_chop() -> bool:
	return trang_thai == DANH and not da_danh and dong_ho >= so.lay - _cua()


func trung_don(luong: float, luc: Vector3, to := false, loai_sat := "") -> bool:
	if ket_ or luot > 3:
		return false
	if luot == 3:
		var bang_xich: bool = nguoi.trang_thai == nguoi.KY_NANG and is_instance_valid(nguoi.chieu_nay) and nguoi.chieu_nay.so == quet
		var r := _an(luong, luc * 0.3, to, loai_sat)
		if bang_xich:
			trung_xich.emit(self)
		else:
			_nhac("Bấm %d: %s, quét cả bọn." % [quet + 1, ten_quet])
		return r
	if trang_thai == DANH and nguoi.trang_thai == nguoi.CHEM and nghi_luot <= 0.0:
		if _dang_chop():
			_moc()
			return true
		if not da_danh:
			_nhac("Sớm quá. Đợi đao đỏ lên.")
	return _an(luong, luc * 0.3, to, loai_sat)


## Trúng đòn như quái thường, nhưng máu luôn đầy.
func _an(luong: float, luc: Vector3, to: bool, loai_sat: String) -> bool:
	var nho := luot
	luot = 0                                 # khỏi rơi vào phần chấm điểm của bong_thay
	var r := super.trung_don(luong, luc, to, loai_sat)
	luot = nho
	return r


func _nhac(chu: String) -> void:
	if cho_nhac <= 0.0:
		cho_nhac = 1.6
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), chu, Color(1.0, 0.93, 0.75), 1.0)


## Chỗ sứt móc trúng sống đao: đao văng lên, rơi ra xa, hắn phải chạy đi nhặt.
func _moc() -> void:
	so_moc += 1
	da_danh = true
	vl.set_shader_parameter("nhuom", Color.BLACK)
	_doi(DAO)
	nghi_luot = 2.3
	cho_dam = 0.5
	tran.no(position + Vector3(0, 1.6, 0.2), 1.0, VANG)
	tran.rung(0.25)
	tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "Móc!  %d/%d" % [so_moc, CAN], VANG, 1.5)
	_cam(false)
	var h := (position - nguoi.position) * Vector3(1, 0, 1)
	h = h.normalized() if h.length() > 0.1 else Vector3.RIGHT
	for goc in [0.0, 0.7, -0.7, 1.5, -1.5, 2.4, -2.4, PI]:
		bay_cho = position + h.rotated(Vector3.UP, goc) * 3.0
		if _trong(bay_cho, 1):
			break
	bay_cho.y = MatCao.cao_tai(bay_cho.x, bay_cho.z)
	dao = _hinh_dao()
	tran.add_child(dao)
	var tu := position + Vector3(0, 1.7, 0.1)
	dao.position = tu
	var tw := dao.create_tween()
	tw.tween_method(func(t: float) -> void:
		dao.position = tu.lerp(bay_cho + Vector3(0, 0.25, 0), t) + Vector3(0, 7.0 * t * (1.0 - t), 0)
		dao.rotation.z = -t * TAU * 2.0 * signf(h.x + 0.01), 0.0, 1.0, 0.6)
	tw.tween_callback(func() -> void: tran.bui(bay_cho))
	gio_nhat = 0.85
	moc_them.emit(so_moc)


func _cam(co_dao: bool) -> void:
	hinh.texture = anh_thuong if co_dao else load("res://chien_dau/nv_dau_si_tay.png")
	vl.set_shader_parameter("anh", hinh.texture)
	vl.set_shader_parameter("khoi", khoi_thuong if co_dao else khoi_tay)


func _hinh_dao() -> Sprite3D:
	var a := Image.create(HINH_DAO[0].length(), HINH_DAO.size(), false, Image.FORMAT_RGBA8)
	for y in HINH_DAO.size():
		for x in HINH_DAO[y].length():
			if MAU.has(HINH_DAO[y][x]):
				a.set_pixel(x, y, MAU[HINH_DAO[y][x]])
	var s := Sprite3D.new()
	s.texture = ImageTexture.create_from_image(a)
	s.pixel_size = 0.0416667 * 1.5
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.shaded = true
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	return s


func thua() -> void:
	luot = 4


func _physics_process(delta: float) -> void:
	cho_nhac -= delta
	if gio_nhat > 0.0:
		gio_nhat -= delta
		if gio_nhat <= 0.0:
			truot = bay_cho
			con_truot = 1.4
	elif is_instance_valid(dao) and (con_truot <= 0.0 or position.distance_to(bay_cho) < 0.7):
		dao.queue_free()
		dao = null
		_cam(true)
		con_truot = 0.0
	super(delta)


func _xong_nhat() -> void:
	cho_dam = 0.9
	if luot != 2 or nghi_luot > 0.0:
		return
	if nguoi.mau < mau_nguoi:
		nguoi.mau = nguoi.mau_toi_da
		_nhac("Đao đỏ lên thì bấm J.")
	elif da_luot:
		_nhac("Né thì không móc được. Bấm J.")


func _the(delta: float) -> void:
	if luot == 2 and gio_nhat <= 0.0 and con_truot > 0.0:      # chạy đi nhặt đao, không lướt vèo như cái bóng
		var t := (truot - position) * Vector3(1, 0, 1)
		_buoc(t, delta, 5.5)
		return
	if luot == 3 and nghi_luot <= 0.0:
		var v := (nguoi.position - position) * Vector3(1, 0, 1)
		var toi := nguoi.position + goc_vay * 2.4
		var d := (toi - position) * Vector3(1, 0, 1)
		_buoc(d if d.length() > 0.35 and nguoi.trang_thai != nguoi.KY_NANG else Vector3.ZERO, delta, so.toc)
		_nhin(v.x)
		return
	super(delta)


var goc_vay := Vector3.RIGHT          # đứng ở phía nào của người khi vây


func _buoc(d: Vector3, delta: float, toc: float) -> void:
	nhip += delta
	dong_ho += delta
	con_truot -= delta
	day = day.move_toward(Vector3.ZERO, 35.0 * delta)
	velocity = d.normalized() * toc if d != Vector3.ZERO else Vector3.ZERO
	var khung: int = so.dung[int(nhip * 5.0) % so.dung.size()]
	if velocity.length() > 0.1:
		tho += delta * toc
		khung = so.di[int(tho * 3.4) % so.di.size()]
		_nhin(velocity.x)
	velocity += day
	velocity.y = 0.0
	move_and_slide()
	position.y = MatCao.cao_tai(position.x, position.z)
	hinh.position = Vector3(0, 0.0975 + int(so.chan) * 0.04375, 0)
	hinh.frame = khung


## Quỳ gối chịu thua.
func _chao(delta: float) -> void:
	gio_ket += delta
	thanh.visible = false
	thanh_mau.visible = false
	hinh.position = Vector3(0, 0.0975 + int(so.chan) * 0.04375, 0)
	hinh.rotation.z = 0.0
	hinh.frame = so.dau if gio_ket < 0.25 else so.quy
	if gio_ket > 2.2 and gio_ket - delta <= 2.2:
		di_roi.emit()
