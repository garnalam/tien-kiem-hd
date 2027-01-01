extends "res://ui/nhiem_vu/kich_goc.gd"
## Được bổ đúng một nhát (Nghiêm Thạch 1): các chỗ quanh tảng đá, đứng vào một chỗ, bấm phím. Đúng chỗ thì đá tách đôi, sai thì hết ngày, mai thử lại.
## so.da: như vat của vat_nv.gd; so.diem: [chỗ so với cho, ...]; so.dung: số thứ tự đúng; so.chieu: phải bổ bằng chiêu phím 1

const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")
var vong: Array[Node3D] = []
var da: Node3D
var nua: Node3D
var ngay := 1
var lan := 0
var dang_toi := false


func _ready() -> void:
	ngay = 1 + int(NV._t().dem)
	da = VAT.new()
	da.so = so.da
	add_child(da)
	da.global_position = dat(so.cho)
	for d: Vector3 in so.diem:
		var v := VONG.tao(so.cho + d, 0.95)
		add_child(v)
		vong.append(v)
	ChuyenCanh.bao(so.nhac, 7.0)


func dong() -> String:
	return "Ngày %d: bổ một nhát" % ngay


func _process(_delta: float) -> void:
	if het or ban() or dang_toi:
		return
	var n := nv()
	var o := -1
	for i in so.diem.size():
		var p: Vector3 = so.cho + so.diem[i]
		var trong := Vector2(n.global_position.x - p.x, n.global_position.z - p.z).length() < 1.15
		vong[i].material_override.albedo_color.a = 1.0 if trong else 0.45
		if trong:
			o = i
	if n.trang_thai != n.KY_NANG or not is_instance_valid(n.chieu_nay) or n.chieu_nay.get_instance_id() == lan:
		return
	lan = n.chieu_nay.get_instance_id()
	if o < 0:
		ChuyenCanh.bao("Chọn chỗ đứng đã: vào một trong các vòng quanh tảng đá.", 3.0)
		_hoi(n)
		return
	dang_toi = true
	await get_tree().create_timer(1.0, false).timeout
	if o == int(so.dung):
		n.tran.no(so.cho + Vector3(0, 1.4, 0.4), 2.2, Color(1.0, 0.85, 0.6))
		n.tran.song_dat(dat(so.cho), 1.8)
		n.tran.rung(0.6)
		da.create_tween().tween_property(da, "scale", Vector3(1.0, 0.45, 1.0), 0.25)
		noi(so.cho + Vector3(0, 1.6, 0), "Rắc!", VANG, 1.8)
		xong(2.4)
		return
	n.tran.bui(so.cho)
	noi(so.cho + Vector3(0, 1.6, 0), "Cạch.", KEM, 1.4)
	await get_tree().create_timer(1.2, false).timeout
	khoa(true)
	await ChuyenCanh._man_toi(1.0)
	ngay += 1
	NV.ghi_kich(ngay - 1)
	_hoi(n)
	await get_tree().create_timer(0.5, false).timeout
	khoa(false)
	ChuyenCanh.bao(so.get("sai", "Sai chỗ rồi. Mỗi ngày chỉ được một nhát. Hôm sau."), 4.0)
	dang_toi = false
	await ChuyenCanh._man_toi(0.0)


func _hoi(n: CharacterBody3D) -> void:
	n.hoi_kn[n.bo_hinh][0] = 0.0
	n.noi_luc = n.noi_luc_toi_da
