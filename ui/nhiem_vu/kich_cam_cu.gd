extends Node3D
## Nhiệm vụ 6 của bốn người vùng Kim, phần hai (giu: phải đứng quanh chỗ ấy thì mới có người ra, Hàn Liệt): giữ chân Đồng Vũ tới khi mọi người ra hết. Trận này không thắng được.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const TONG := 20                  # bằng TONG trong hoang_loan.gd: số trên bảng đúng bằng số người đang chạy trong sân
const NHIP := 2.1                 # mỗi bấy nhiêu giây có thêm một người ra khỏi sân
const GIU_CHO := 3.6
const GIU_XA := 9.0               # bỏ hắn xa hơn thế này thì hắn quay sang đám đông, số người thôi giảm

var may: Node3D
var so: Dictionary
var han: Node3D
var con := TONG
var gio := 0.0
var xong := false


func _ready() -> void:
	con = TONG - clampi(int(NV._t().dem), 0, TONG - 1)
	han = may.nguoi.tran._tha("nv_dong_vu", so.cho, true)
	may.quai.append(han)
	if is_instance_valid(may.hoang):
		may.hoang.con_lai(con)
	ChuyenCanh.bao(so.get("bao", "Không thắng được hắn đâu. Giữ chân hắn tới khi mọi người ra hết."), 5.0)
	if so.has("giu"):
		add_child(preload("res://ui/nhiem_vu/vong_dung.gd").tao(so.giu, GIU_CHO))


func dong() -> String:
	return "Còn %d người trong sân" % con if _dang_giu() else "Về đứng đầu hàng" if so.has("giu") else "Lại gần giữ chân hắn"


func cho_toi() -> Vector3:
	return so.get("giu", so.cho)


func _dang_giu() -> bool:
	if so.has("giu"):
		return may.nguoi.global_position.distance_to(so.giu) < GIU_CHO
	return is_instance_valid(han) and han.global_position.distance_to(may.nguoi.global_position) < GIU_XA


func _process(delta: float) -> void:
	if xong or not is_instance_valid(han):
		return
	han.mau = han.so.mau
	han._ve_thanh()
	if so.has("giu") and han.trang_thai == han.DAO:      # hắn đi thẳng tới chỗ đầu hàng
		han._doi(han.DUOI)
	if may.dang_noi() or not _dang_giu():
		return
	gio += delta
	if gio < NHIP:
		return
	gio = 0.0
	con -= 1
	NV._t().dem = TONG - con
	if is_instance_valid(may.hoang):
		may.hoang.cho_ra()
	if con <= 0:
		_don_cuoi()


## Hắn tung đòn cuối: màn hình trắng lên rồi tối, Thẩm Dạ ngã, hắn quay đi.
func _don_cuoi() -> void:
	xong = true
	var nv: CharacterBody3D = may.nguoi
	may.dang_do = true
	nv.bat_tu = 99.0
	nv.set_meta("dang_noi", true)
	nv.tran.song_dat(nv.position, 1.6)
	nv.tran.rung(0.6)
	nv.mau = 1.0
	nv._doi(nv.DAU)
	await ChuyenCanh._man_toi(1.0)
	han.queue_free()
	may.quai.clear()
	may.dat_nguoi_choi(so.lui)
	nv._doi(nv.THUONG)
	await get_tree().create_timer(0.7).timeout
	may.hoi_day()
	nv.remove_meta("dang_noi")
	nv.bat_tu = 1.0
	may.dang_do = false
	NV.xong_kich()
	await ChuyenCanh._man_toi(0.0)
