extends Node3D
## Tập chiêu với cọc: trúng đủ cả bộ trong một lần ra chiêu thì xong. Bước nhiệm vụ đổi được:
##   chieu: 0 = chiêu 1, 1 = chiêu 2 (sẵn); bo: [[độ lệch so với cho, ...], ...] nhiều bộ làm lần lượt (sẵn: năm cọc xếp vòng)
##   kieu: "go" · "vong" (vòng vàng) · "tuyet" (ụ tuyết); thang: các cọc phải nằm trên đường thẳng trước mặt, lệch không quá bấy nhiêu m
##   gong: chiêu bồi sức chứ không đánh trúng ai (Rìu 2): ra chiêu xong, trong bấy nhiêu giây phải đánh trúng đủ bộ cọc bằng đòn nào cũng được
##   mac: cùng với gong, chiêu khoác lên người rồi vẫn đang là chiêu ấy khi bấm J (Quạt nữ 2): đếm ngay lúc còn khoác
##   tre: chiêu bay xa, thu cung rồi mà mũi tên còn chưa tới (Cung): đợi thêm bấy nhiêu giây mới tính là hụt
##   gan: đáp xuống cách cọc không quá bấy nhiêu m; nhac, sai: dòng nhắc; dong: chữ trên bảng ("%d/%d"); dem_tu: nhát thứ mấy

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const COC := preload("res://ui/nhiem_vu/coc_go.gd")
const VAT := preload("res://ui/nhiem_vu/vat_nv.gd")

var may: Node3D
var so: Dictionary
var coc: Array[Node3D] = []
var xong := false
var lan := 0                    # lần ra chiêu gần nhất
var nhieu_nhat := 0
var thu := 0                    # đang ở bộ thứ mấy
var tu := Vector3.ZERO          # chỗ đứng và hướng của lần ra chiêu ấy
var huong := Vector3.ZERO
var gong_tu := 0                # lúc bắt đầu tính (khung vật lí)
var gong_con := 0.0
var doi_tre := 0.0


func _bo() -> Array:
	if so.has("bo"):
		return so.bo
	var vong := []
	for i in 5:
		vong.append(Vector3.RIGHT.rotated(Vector3.UP, TAU * i / 5.0 + PI * 0.5) * 2.0)
	return [vong]


func _ready() -> void:
	thu = clampi(int(NV._t().dem), 0, _bo().size() - 1)
	_dat_bo()
	ChuyenCanh.bao(so.get("nhac", "Bấm 2: Mai Hoa Kiếm Vũ. Trúng cả năm cọc trong một lần ra chiêu."), 6.0)


func _dat_bo() -> void:
	for c in coc:
		if is_instance_valid(c):
			c.queue_free()
	coc.clear()
	var goc := get_tree().current_scene.get_node_or_null("VatThe/nguoi_go_046/Hinh") as MeshInstance3D
	var chat: Material = goc.material_override if goc else VAT.chat_lieu("res://canh/kim/vo_duong/bang_mau.png")
	for d: Vector3 in _bo()[thu]:
		var c := COC.new()
		c.tran = may.nguoi.tran
		c.nguoi = may.nguoi
		c.chat = chat
		c.chieu = so.get("chieu", 1)
		c.kieu = so.get("kieu", "go")
		c.position = so.cho + d
		c.position.y = MatCao.cao_tai(c.position.x, c.position.z)
		may.nguoi.tran.add_child(c)
		coc.append(c)


func _exit_tree() -> void:
	for c in coc:
		if is_instance_valid(c):
			c.queue_free()


func dong() -> String:
	var dau := "Nhát %d: " % (int(so.dem_tu) + thu) if so.has("dem_tu") else ""
	return dau + so.get("dong", "Chiêu 2 trúng %d/%d cọc") % [nhieu_nhat, coc.size()]


## Bộ này đã sẵn sàng cho đánh chưa (kich_hac.gd: đợi con hạc nhảy xong).
func _san_sang() -> bool:
	return true


func _tinh(c: Node3D) -> bool:
	if so.has("tre"):
		return c.luc_trung > gong_tu
	if c.trung_boi != lan:
		return false
	if so.has("thang"):
		var v: Vector3 = c.position - tu
		v.y = 0.0
		if v.dot(huong) < 0.0 or absf(v.cross(huong).y) > so.thang:
			return false
	return not so.has("gan") or c.xa_nguoi < so.gan


func _da_gong() -> int:
	var n := 0
	for c in coc:
		c.da_du = lan != 0 and c.luc_trung > gong_tu
		n += int(c.da_du)
	return n


## Khoác sức lên người xong rồi mới đánh.
func _gong(delta: float) -> void:
	var nv: CharacterBody3D = may.nguoi
	if nv.trang_thai == nv.KY_NANG and is_instance_valid(nv.chieu_nay) and nv.chieu_nay.so == so.get("chieu", 1):
		if lan != nv.chieu_nay.get_instance_id():
			lan = nv.chieu_nay.get_instance_id()
			nhieu_nhat = 0
			gong_con = 0.0
			gong_tu = Engine.get_physics_frames()
			if so.get("mac", false):
				ChuyenCanh.bao(so.nhac_gong, 2.5)
		if so.get("mac", false):
			nhieu_nhat = _da_gong()
			if nhieu_nhat >= coc.size():
				_dat()
		return
	if lan == 0:
		return
	if so.get("mac", false):
		gong_con = 0.001
	elif gong_con <= 0.0:
		gong_con = so.gong
		gong_tu = Engine.get_physics_frames()
		ChuyenCanh.bao(so.get("nhac_gong", "Được rồi! Giờ đánh cọc đi."), 2.5)
	gong_con -= delta
	nhieu_nhat = _da_gong()
	if nhieu_nhat >= coc.size():
		_dat()
	elif gong_con <= 0.0:
		lan = 0
		nhieu_nhat = 0
		_da_gong()
		nv.hoi_kn[nv.bo_hinh][so.get("chieu", 1)] = 0.0
		nv.noi_luc = nv.noi_luc_toi_da
		ChuyenCanh.bao(so.get("sai", "Hết sức rồi. Bấm 2 lại."), 3.0)


func _process(delta: float) -> void:
	var nv: CharacterBody3D = may.nguoi
	if xong or not _san_sang():
		return
	if so.has("gong"):
		_gong(delta)
		return
	if nv.trang_thai == nv.KY_NANG and is_instance_valid(nv.chieu_nay) and nv.chieu_nay.so == so.get("chieu", 1):
		if lan != nv.chieu_nay.get_instance_id():
			lan = nv.chieu_nay.get_instance_id()
			tu = nv.chieu_nay.goc
			nhieu_nhat = 0
			gong_tu = Engine.get_physics_frames()
			doi_tre = so.get("tre", 0.0)
		huong = Vector3(nv.chieu_nay.huong.x, 0, nv.chieu_nay.huong.z).normalized()
		nhieu_nhat = coc.filter(_tinh).size()
	elif lan != 0:
		if doi_tre > 0.0 and nhieu_nhat < coc.size():
			doi_tre -= delta
			nhieu_nhat = coc.filter(_tinh).size()
			return
		if nhieu_nhat >= coc.size():
			_dat()
			return
		lan = 0
		nhieu_nhat = 0
		nv.hoi_kn[nv.bo_hinh][so.get("chieu", 1)] = 0.0                # tập thì ra chiêu lại ngay được
		nv.noi_luc = nv.noi_luc_toi_da
		ChuyenCanh.bao(so.get("sai", "Chưa đủ năm cọc. Đứng vào giữa rồi thử lại."), 3.0)


## Tuyết trên cả bộ cọc cùng rơi một lúc.
func _dat() -> void:
	xong = true
	for c in coc:
		c.roi_tuyet()
	var nv: CharacterBody3D = may.nguoi
	nv.tran.rung(0.25)
	if so.get("mac", false) and is_instance_valid(nv.chieu_nay) and "het_2" in nv.chieu_nay:
		nv.chieu_nay.het_2 = 0.0            # tập xong thì cởi áo luôn, khỏi đợi hết mười giây
	await get_tree().create_timer(1.4).timeout
	if thu + 1 >= _bo().size():
		NV.xong_kich()
		return
	thu += 1
	NV.ghi_kich(thu)
	nv.hoi_kn[nv.bo_hinh][so.get("chieu", 1)] = 0.0
	nv.noi_luc = nv.noi_luc_toi_da
	lan = 0
	nhieu_nhat = 0
	_dat_bo()
	xong = false
