extends Node3D
## Nhiệm vụ 1 của Chu Dã: trận thứ bảy. Đao đỏ lên thì bấm J, dùng chỗ sứt móc văng đao đối thủ, đủ ba lần; rồi họ thả thêm hai người vào, một lần Xích Lửa quét trúng cả ba.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const KN := preload("res://chien_dau/ky_nang.gd")
const NGUOI := preload("res://ui/nhiem_vu/nguoi_moc.gd")
const CAN := 3

var may: Node3D
var so: Dictionary
var ds: Array[Node3D] = []
var trung: Array[Node3D] = []        # đã trúng trong lần quét này
var quet := 0                        # chiêu quét cả bọn: Xích Lửa là chiêu 1, bộ chiêu mới thì Vòng Than là chiêu 2
var ten_quet := ""
var lan := 0
var het := false
var cho_nhac := 1.0


func _ready() -> void:
	quet = 1 if KN.la_moi(may.nguoi.bo_hinh) else 0
	ten_quet = KN.chieu(may.nguoi.bo_hinh)[quet].ten
	var da := clampi(int(NV._t().dem), 0, CAN)
	_them(so.cho, 2 if da < CAN else 3, da)
	if da >= CAN:
		_vay()


func _them(p: Vector3, luot: int, da := 0) -> Node3D:
	var x := NGUOI.new()
	x.tran = may.nguoi.tran
	x.nguoi = may.nguoi
	x.luot = luot
	x.quet = quet
	x.ten_quet = ten_quet
	x.so_moc = da
	x.position = Vector3(p.x, MatCao.cao_tai(p.x, p.z), p.z)
	may.nguoi.tran.add_child(x)
	x.moc_them.connect(_moc)
	x.trung_xich.connect(_trung)
	ds.append(x)
	return x


func _exit_tree() -> void:
	for x in ds:
		if is_instance_valid(x):
			x.queue_free()


func dong() -> String:
	return "Thắng rồi" if het else ten_quet + " trúng cả ba" if ds.size() >= CAN else "Móc đao %d/%d" % [ds[0].so_moc if is_instance_valid(ds[0]) else 0, CAN]


func cho_toi() -> Vector3:
	return ds[0].global_position if not ds.is_empty() and is_instance_valid(ds[0]) else so.cho


func _moc(n: int) -> void:
	NV.ghi_kich(n)
	if n >= CAN:
		await get_tree().create_timer(2.2, false).timeout
		if is_inside_tree():
			may.hoi_day()
			_vay()


## Họ mở cửa thả thêm hai người nữa.
func _vay() -> void:
	ds[0].luot = 3
	ds[0].so.erase("li")
	ds[0].goc_vay = Vector3.RIGHT
	for i in 2:
		var g: Vector3 = [Vector3(-0.8, 0, -0.75), Vector3(-0.8, 0, 0.75)][i]
		_them(so.cho + [Vector3(-7.4, 0, -3.0), Vector3(-7.4, 0, 3.0)][i], 3).goc_vay = g
	may.nguoi.hoi_kn[may.nguoi.bo_hinh][quet] = 0.0
	cho_nhac = 0.0
	ChuyenCanh.bao("Họ thả thêm hai người nữa! Đợi cả ba lại gần rồi bấm %d: %s." % [quet + 1, ten_quet], 5.0)


func _trung(ai: Node3D) -> void:
	if not ai in trung:
		trung.append(ai)


func _process(delta: float) -> void:
	if het or may.dang_noi():
		return
	if cho_nhac > 0.0:
		cho_nhac -= delta
		if cho_nhac <= 0.0:
			may.cho_bao.clear()
			ChuyenCanh.bao("Đao mẻ rồi. Hắn giơ đao, đao đỏ lên thì bấm J để móc bằng chỗ mẻ.", 6.0)
	var nv: CharacterBody3D = may.nguoi
	if nv.trang_thai == nv.KY_NANG and is_instance_valid(nv.chieu_nay) and nv.chieu_nay.so == quet:
		if lan != nv.chieu_nay.get_instance_id():
			lan = nv.chieu_nay.get_instance_id()
			trung.clear()
	elif lan != 0:
		lan = 0
		if ds.size() >= CAN and trung.size() >= CAN:
			_thang()
			return
		if ds.size() >= CAN:
			nv.hoi_kn[nv.bo_hinh][quet] = 0.0
			nv.noi_luc = nv.noi_luc_toi_da
			ChuyenCanh.bao("Mới trúng %d người. Đợi cả ba áp sát rồi quét lại." % trung.size(), 3.0)


func _thang() -> void:
	het = true
	may.nguoi.bat_tu = 4.0
	for x in ds:
		x.thua()
	may.nguoi.tran.rung(0.3)
	await get_tree().create_timer(2.6, false).timeout
	if is_inside_tree():
		NV.xong_kich()
