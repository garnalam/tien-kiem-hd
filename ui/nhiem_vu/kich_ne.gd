extends Node3D
## Nhiệm vụ 1 của Yến Sương: đấu tập với sư phụ (co_thay.gd). Né đủ năm nhát rồi dùng chiêu 1 chạm vào tay áo bà.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const KN := preload("res://chien_dau/ky_nang.gd")
const CO := preload("res://ui/nhiem_vu/co_thay.gd")

var may: Node3D
var so: Dictionary
var co: Node3D
var cho_nhac := 1.0


func _ready() -> void:
	co = CO.new()
	co.tran = may.nguoi.tran
	co.nguoi = may.nguoi
	co.position = so.cho
	co.so_ne = clampi(int(NV._t().dem), 0, CO.CAN)
	may.nguoi.tran.add_child(co)
	co.ne_them.connect(func(n: int) -> void: NV.ghi_kich(n))
	co.qua_luot.connect(_qua)
	co.di_roi.connect(func() -> void: NV.xong_kich())


func _exit_tree() -> void:
	if is_instance_valid(co):
		co.queue_free()


func _process(delta: float) -> void:
	if cho_nhac > 0.0:
		cho_nhac -= delta
		if cho_nhac <= 0.0 and is_instance_valid(co):
			may.cho_bao.clear()
			ChuyenCanh.bao("Đừng đánh vội. Kiếm bà đỏ lên thì bấm L để lướt né." if co.luot == 2 else "Bà lùi ra rồi. Bấm 1: %s, bay tới chạm tay áo." % KN.chieu(may.nguoi.bo_hinh)[0].ten, 5.0)


func dong() -> String:
	return "Chạm vào tay áo bà" if not is_instance_valid(co) or co.luot > 2 else "Né kiếm %d/%d" % [co.so_ne, CO.CAN]


func cho_toi() -> Vector3:
	return co.global_position if is_instance_valid(co) else so.cho


func _qua(luot: int) -> void:
	may.hoi_day()
	if luot == 2:
		cho_nhac = 1.2
		may.nguoi.hoi_kn[may.nguoi.bo_hinh][0] = 0.0
