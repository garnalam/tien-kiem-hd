extends Node
## Đòn thường phái Giáo (người dùng duyệt 31/12/2026): J chọc, JJ quét vòng trước mặt, JJJ chọc liên thanh năm nhát rồi một nhát kết xuyên hàng.
## J, JJ đứng yên mà đánh; JJJ lướt một đoạn ngắn lúc lấy đà. nhan_vat.gd gọi vào khi bảng đòn có GIAO. Đòn hất, phản công, gồng thả vẫn theo nhan_vat.gd.
const VG := preload("res://chien_dau/ve_giao.gd")
const TT := preload("res://chien_dau/than_toc.gd")
const LT := preload("res://chien_dau/loi_thuong.gd")
const MAY_CHOC := 5            # JJJ: mấy nhát chọc nhanh, khung 2, 4, 6, 8, 10
var nguoi: CharacterBody3D


## Nhát đang chém là J, JJ hay JJJ thường.
func dung() -> bool:
	return nguoi.trang_thai == nguoi.CHEM and nguoi.don < 3 and nguoi.la_tha == 0 and not nguoi.la_phan


func lao() -> float:
	if nguoi.don != 2 or nguoi.khung >= 2:
		return 0.0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := (q.position - nguoi.position) * Vector3(1, 0, 1)
		if q.con_song() and v.length() < 1.8 and v.normalized().dot(nguoi.ngam) > 0.5:
			return 0.0
	return 9.0 * nguoi.he_danh


func nhip(k: int) -> void:
	if nguoi.don == 2 and dung() and k >= 2 and k <= MAY_CHOC * 2 and k % 2 == 0:
		_choc_nhanh(k / 2 - 1)


## Mũi giáo ngang tầm nào trong hình (đòn đâm ngang của nữ cầm cao hơn nam).
func _mui() -> Vector3:
	return nguoi.position + Vector3(0, 0.98 + (0.55 if nguoi.bo_hinh.ends_with("nu") else 0.26) * absf(nguoi.ngam.x), 0) + nguoi.ngam


func _hang_quai(dai: float, rong: float) -> Array:
	return get_tree().get_nodes_in_group("quai").filter(func(q: Node3D) -> bool:
		var v := (q.position - nguoi.position) * Vector3(1, 0, 1)
		var than: float = float(q.so.get("than", 0.4)) - 0.4
		var doc := v.dot(nguoi.ngam)
		return q.con_song() and doc > -0.3 and doc < dai + than and (v - nguoi.ngam * doc).length() < rong + than)


## Một trong năm nhát chọc nhanh của JJJ: xoè nhẹ quanh hướng nhìn.
func _choc_nhanh(i: int) -> void:
	var tran: Node3D = nguoi.tran
	var ve := VG.dat(nguoi)
	var n: Vector3 = nguoi.ngam.rotated(Vector3.UP, [-0.13, 0.11, -0.05, 0.15, 0.0][i])
	var a := _mui() + Vector3(0, [0.12, -0.14, 0.2, -0.06, 0.04][i], 0)
	var loi := LT.cua(nguoi) != null
	ve.choc(a, n, 3.2, 8.0, 0.13)
	if loi:
		ve.loi(a + n * 0.4, a + n * randf_range(3.8, 4.8), 3.6, 0.11)
	if TT.cua(nguoi):
		ve.choc(a - Vector3(0, [0.2, -0.22, 0.24, -0.2, 0.22][i], 0) + n * 0.2, n, 2.6, 4.5, 0.13)
	if i % 2 == 0:
		ve.khi(a + n * 1.6, n, 0.38, 0.16)
	var trung := false
	var an: bool = tran.no_an      # hiệu ứng thép lo phần trúng đòn, tắt chùm chớp xanh chung
	tran.no_an = true
	for q: Node3D in _hang_quai(4.2, 0.95):
		var luong: float = nguoi.sat_thuong * 0.28 * randf_range(0.85, 1.2) * (LT.HE if loi else 1.0)
		if i == 0:
			q.trung_don(luong, nguoi.ngam)
		else:      # nhát sau chỉ trừ máu và toé lửa thép, để con quái khỏi trắng xoá suốt cả chuỗi
			q.trung_nhe(luong)
		trung = true
		var p := q.position + Vector3(randf_range(-0.2, 0.2), 0.95 + q.cao + randf_range(-0.25, 0.3), 0.4)
		ve.sao(p, 0.42, 5, 0.06)
		ve.toe(p, 4, 4.0, 10.0)
		if loi and i % 2 == 0:
			ve.loi_quanh(q, 1, 0.12)
	tran.no_an = an
	if trung:
		tran.rung(0.07)


func trung() -> void:
	var tran: Node3D = nguoi.tran
	var ve := VG.dat(nguoi)
	var don: int = nguoi.don
	var n: Vector3 = nguoi.ngam
	var nhanh := TT.cua(nguoi) != null
	var loi := LT.cua(nguoi) != null
	var tay := nguoi.position + Vector3(0, 0.98, 0)
	var may := 0
	var dai: float = [3.7, 3.1, 4.8][don]
	if don == 1:
		var g := atan2(n.z, n.x)
		var b := -1.0 if n.x < -0.3 else 1.0
		ve.vung(tay + Vector3(0, 0.12, 0), g - 1.7 * b, g + 1.7 * b, 2.45, 0.09, 15.0, 0.1)
		ve.vung_v[-1]["trong"] = true
		if loi:      # sét nhảy theo đường quét
			for i in 5:
				var g0 := g + b * lerpf(-1.5, 1.2, i / 4.0)
				ve.loi(ve._tron(tay + Vector3(0, 0.12, 0), g0, 2.6), ve._tron(tay + Vector3(0, 0.12, 0), g0 + b * 0.62, 2.9), 3.6, 0.13, 0.016 * i)
		if nhanh:
			ve.vung(tay + Vector3(0, 0.5, 0), g - 1.4 * b, g + 1.9 * b, 1.95, 0.11, 9.0, 0.1)
			ve.vung_v[-1]["trong"] = true
	else:
		var to := don == 2
		var a := _mui() - Vector3(0, 0.26 * absf(n.x) if to and not nguoi.bo_hinh.ends_with("nu") else 0.0, 0)      # nhát kết của nam đâm thấp hơn
		ve.choc(a, n, dai - 0.5, 14.0 if to else 9.0, 0.2 if to else 0.16)
		ve.khi(a + n * 1.5, n, 0.75 if to else 0.45, 0.22)
		if loi:
			for i in (3 if to else 2):
				ve.loi(a + n * 0.3, a + n * (dai + 0.6) + Vector3(0, [0.0, 0.45, -0.4][i], 0), [5.5, 3.4, 3.4][i] if to else 4.0, 0.2 if to else 0.15, 0.02 * i)
		if to:
			ve.khi(a + n * 2.7, n, 0.55, 0.26)
			for i in 4:
				ve.khoi(nguoi.position + n * (0.4 + 0.5 * i) + Vector3(0, 0.1, 0), -n * 2.0 + Vector3(-n.z, 0, n.x) * randf_range(-2.0, 2.0), randf_range(0.12, 0.2), 0.4)
		if nhanh:      # đang Thần Tốc: hai vệt chọc phụ hai bên
			var ng := Vector3(-n.z, 0, n.x) * 0.3 * absf(n.z) + Vector3(0, 0.26, 0) * (1.0 - absf(n.z))
			for k: float in [-1.0, 1.0]:
				ve.choc(a + ng * k + n * 0.3, n, dai - 1.4, 5.0, 0.16)
	var an: bool = tran.no_an
	tran.no_an = true
	for q: Node3D in (_hang_quai(dai, 0.95 if don == 2 else 0.8) if don != 1 else get_tree().get_nodes_in_group("quai")):
		var v := (q.position - nguoi.position) * Vector3(1, 0, 1)
		if don == 1 and (v.length() > dai + float(q.so.get("than", 0.4)) - 0.4 or (v.length() > 1.0 and v.normalized().dot(n) < -0.25)):
			continue
		var luc: Vector3 = (n if don != 1 else (n + v.normalized()).normalized()) * [3.0, 4.0, 8.0][don]
		if not q.trung_don(nguoi.sat_thuong * [0.75, 0.75, 0.6][don] * (LT.HE if loi else 1.0) * randf_range(0.85, 1.2), luc, don == 2):
			continue
		may += 1
		if loi:
			ve.loi_quanh(q, 4 if don == 2 else 2, 0.2)
		var p := q.position + Vector3(0, 0.95 + q.cao, 0.4)
		ve.sao(p, 0.6 if don == 2 else 0.4, 6, 0.07)
		ve.toe(p, 9 if don == 2 else 5, 4.0, 10.0)
		if don == 2:
			ve.bung(p, n, 0.7, 6, 0.7, 0.26)
	tran.no_an = an
	if nhanh:
		nguoi._de_bong(0.2, 0.3, Color(0.62, 0.74, 1.0))
	if may > 0:
		nguoi.hoi_noi_luc(nguoi.noi_luc_chem * (2.0 if don == 2 else 1.0) * mini(may, 3))
		tran.rung([0.1, 0.14, 0.28][don])
		nguoi.dung = 0.05 if don == 2 else 0.025
