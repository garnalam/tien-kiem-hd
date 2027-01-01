extends SceneTree
## Mở cây kỹ năng của cả 20 nhân vật, xem lần lượt 5 chiêu: tên chiêu đúng với chien_dau/ky_nang.gd, đoạn xem trước có thật, đúng cỡ, không khung nào trống.
## Godot --path . --rendering-driver vulkan -s tools/_thu_cay_ky_nang.gd [-- thư_mục_chụp]   (có thư mục thì lưu ảnh cửa sổ từng chiêu)

const KN := preload("res://chien_dau/ky_nang.gd")
const QUAY := preload("res://ui/cay_ky_nang/du_lieu_xem.gd")
var cay: Control
var ds: Array = KN.BO.keys()
var i := 0
var so := 0
var cho := 0
var loi := 0
var ra := ""
var lau := 0


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[0] if a.size() else ""


func _bao(s: String) -> void:
	loi += 1
	print("<<< ", s)


func _soat(bo: String) -> void:
	if KN.la_moi(bo):            # bộ chiêu mới đang thử: chưa quay đoạn xem, chỉ cần tên đúng và không hiện nhầm đoạn của chiêu cũ
		for k in 5:
			if cay._tim("%dM" % k).ten != KN.BO[bo].chieu[k].ten:
				_bao("%s chiêu %d tên %s" % [bo, k + 1, cay._tim("%dM" % k).ten])
			if cay.tx["q%d" % k] != null:
				_bao("%s chiêu %d còn hiện đoạn xem của chiêu cũ" % [bo, k + 1])
		return
	if not QUAY.XEM.has(bo) or QUAY.XEM[bo].size() != 5:
		_bao("%s thiếu đoạn xem trước" % bo)
		return
	for k in 5:
		var q: Dictionary = QUAY.XEM[bo][k]
		var ten: String = cay._tim("%dM" % k).ten
		if ten != KN.BO[bo].chieu[k].ten:
			_bao("%s chiêu %d tên %s" % [bo, k + 1, ten])
		var tx: Texture2D = cay.tx["q%d" % k]
		if tx == null:
			_bao("%s chiêu %d không có hình" % [bo, k + 1])
			continue
		if tx.get_width() != q.w * q.cot or tx.get_height() != q.h * ceili(float(q.n) / q.cot):
			_bao("%s chiêu %d sai cỡ %s" % [bo, k + 1, tx.get_size()])
			continue
		if q.w > 272 or q.h > 132 or q.n < 30:
			_bao("%s chiêu %d khung %dx%d, %d khung" % [bo, k + 1, q.w, q.h, q.n])
		var im := tx.get_image()
		var trong := 0
		for f in q.n:
			var o := im.get_region(Rect2i((f % int(q.cot)) * q.w, (f / int(q.cot)) * q.h, q.w, q.h))
			if o.is_invisible():
				trong += 1
		if trong:
			_bao("%s chiêu %d có %d khung trống" % [bo, k + 1, trong])


func _process(_d: float) -> bool:
	if cay == null:            # chờ tới đây mới nạp: lúc _initialize game chưa có ChuyenCanh
		cay = load("res://ui/cay_ky_nang/cay_ky_nang.gd").new()
		if cay == null:
			return true
		root.add_child(cay)
		return false
	if cho == 0:
		if so == 0:
			root.get_node("ChuyenCanh").bo_hinh = ds[i]
			cay.mo = false            # mở thẳng nhân vật sau, không qua dong() (nó ẩn cửa sổ trễ 0,3 giây)
			var luc := Time.get_ticks_msec()
			cay.mo_ra()
			lau = maxi(lau, Time.get_ticks_msec() - luc)
			_soat(ds[i])
		cay.chon = "%dM" % so
		cho = 1
		return false
	cho += 1
	cay.t = 9.0
	cay.t_mo = 9.0
	cay.hien = 1.0
	var q: Dictionary = QUAY.XEM[ds[i]][so] if QUAY.XEM.has(ds[i]) else {"n": 60}
	cay.xem_t = q.n / 30.0 * 0.4
	if cho < 6:
		return false
	if ra != "":
		root.get_texture().get_image().save_png("%s/%s_%d.png" % [ra, ds[i], so])
	cho = 0
	so += 1
	if so == 5 or ra == "":
		so = 0
		i += 1
	if i >= ds.size():
		print("ĐÃ XEM %d nhân vật, mở cây lâu nhất %d ms, SỐ LỖI %d" % [ds.size(), lau, loi])
		return true
	return false
