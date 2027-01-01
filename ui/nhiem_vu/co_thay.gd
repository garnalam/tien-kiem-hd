extends "res://ui/nhiem_vu/bong_thay.gd"
## Cố Thanh Loan đấu tập với Yến Sương (nhiệm vụ 1): chém năm nhát, nhát sau nhanh hơn nhát trước, chờ học trò lướt né; né đủ thì lùi ra xa,
## chờ chiêu 1 chạm được vào tay áo. Trúng nhát nào thì chỉ nhát ấy không tính.

signal ne_them(da: int)
const CAN := 5
var so_ne := 0


func _ready() -> void:
	hinh_loai = "nv_thanh_loan"
	ten_goi = "Cố Thanh Loan"
	luot = 2 if so_ne < CAN else 3
	super()
	_nhanh_len()


func _nhanh_len() -> void:
	so.lay = 0.8 - 0.05 * so_ne


func _xong_nhat() -> void:
	cho_dam = maxf(1.1 - so_ne * 0.12, 0.5)
	if luot != 2 or nghi_luot > 0.0:
		return
	if nguoi.mau < mau_nguoi:
		nguoi.mau = nguoi.mau_toi_da
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "Rách rồi. Nhát này không tính.", Color(1.0, 0.93, 0.75), 1.0)
	elif da_luot:
		so_ne += 1
		_nhanh_len()
		tran.hien_so(position + Vector3(0, so.cao - 2.0, 0), "%d" % so_ne, VANG, 1.5)
		ne_them.emit(so_ne)
		if so_ne >= CAN:
			_qua()


## Chạm được tay áo rồi: bà tra kiếm, đứng yên một lúc.
func _chao(delta: float) -> void:
	gio_ket += delta
	thanh.visible = false
	thanh_mau.visible = false
	hinh.position = Vector3(0, 0.0975 + int(so.chan) * 0.04375, 0)
	hinh.rotation.z = 0.0
	hinh.frame = so.dung[int(gio_ket * 5.0) % so.dung.size()]
	if gio_ket > 1.3:
		di_roi.emit()
		queue_free()
