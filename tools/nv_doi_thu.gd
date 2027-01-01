extends SceneTree
## Ghép bảng hình đánh nhau cho đối thủ trong nhiệm vụ từ hình người có sẵn (canh/nguoi/), tạm dùng tới khi có hình vẽ riêng:
##   Godot --headless --path . -s res://tools/nv_doi_thu.gd      rồi chạy --import
## -> chien_dau/nv_<tên>.png (+_khoi): ô 208x160, chân ở hàng 140, quay sang phải.
## 21 cột: đứng 0-3, đi 4-11, lấy đà 12-14, đánh 15-19, trúng đòn 20. Người vùng Hỏa có thêm cột 21: quỳ gối.

const RO := 208
const CO := 160
const LECH := (RO - CO) / 2
const NAU := Color8(112, 72, 46)
const NAU_DAM := Color8(70, 42, 30)
const THEP := Color8(206, 216, 230)
const THEP_DAM := Color8(126, 138, 160)
const VIEN := Color8(26, 20, 30)


func _initialize() -> void:
	_kiem("nv_van_kiem", false)
	_kiem("nv_cong_tu", true)
	_thuong("nv_thien_cuong", "linh_tuan", 0, 0, Color8(190, 40, 44))
	_thuong("nv_ma_cung", "linh_ma_cung", 50, 65, Color8(150, 30, 44))
	_hai("nv_dong_vu", "ke_cam_hai")
	_nu_kiem("nv_thanh_loan", "co_thanh_loan")
	# vùng Hỏa: cột 21 là quỳ gối
	_cam_dao("nv_dau_si", "ke_xa_que", _ve_dao.bind(44.0))
	_cam_dao("nv_dau_si_tay", "ke_xa_que", Callable())          # vừa bị móc mất đao
	_cam_dao("nv_dau_si_gia", "giao_dau", _ve_dao.bind(50.0))
	_cam_dao("nv_viem_ba", "viem_ba", _ve_dao.bind(54.0))
	_cam_dao("nv_chin_muoi_chin", "chin_muoi_chin", _ve_xich)
	_dao("nv_de_tu_dao")
	# vùng Hỏa, Mộc, Thủy, Thổ: đối thủ trên đài, bốn kẻ địch lớn và người diễn trong cảnh dựng sẵn. Người bắn xa đã có sẵn cung, tiêu, đàn, trượng trong hình
	_cam_dao("nv_tieu", "de_tu_tieu", Callable())
	_cam_dao("nv_con", "thi_sinh_nam", _ve_gay.bind(NAU, 0.0))
	_cam_dao("nv_cung", "cung_thu", Callable())
	_cam_dao("nv_truong", "de_tu_truong", Callable())
	_cam_dao("nv_quat", "de_tu_quat", _ve_quat)
	_cam_dao("nv_riu", "thi_sinh_riu", _ve_riu.bind(1.0))
	_cam_dao("nv_dan", "de_tu_dan_nam", Callable())
	_cam_dao("nv_on_hanh", "thu_sinh", _ve_gay.bind(Color8(52, 40, 58), 1.0), Vector3(0.78, 0.55, 0.62))
	_cam_dao("nv_thuy_ma", "buon_lau", _ve_dinh_ba, Vector3(0.47, 0.75, 0.9))
	_cam_dao("nv_trinh_khue", "linh_cu", _ve_riu.bind(1.35))
	_cam_dao("nv_co_bach", "co_bach", _ve_gay.bind(NAU, 0.0))
	_cam_dao("nv_phong_cuu_nuong", "phong_cuu_nuong", Callable())
	_cam_dao("nv_tram_uyen", "tram_uyen", _ve_gay.bind(Color8(96, 150, 190), 2.0))
	_cam_dao("nv_tan_hoai", "tan_hoai", Callable())
	quit()


func _doc(ten: String) -> Image:
	var a: Image = load("res://canh/nguoi/%s.png" % ten).get_image()
	if a.is_compressed():
		a.decompress()
	a.convert(Image.FORMAT_RGBA8)
	return a


## Một ô của tấm người, đặt giữa ô rộng; lat: lật cho quay sang phải; nghieng: đẩy phần trên theo chiều ngang (điểm ảnh ở đỉnh đầu).
func _o(a: Image, hang: int, cot: int, lat: bool, dx := 0, nghieng := 0.0, xoa := Vector2i.ZERO) -> Image:
	var g := a.get_region(Rect2i(cot * CO, hang * CO, CO, CO))
	if xoa != Vector2i.ZERO:
		g.fill_rect(Rect2i(xoa.x, 0, xoa.y - xoa.x, 116), Color(0, 0, 0, 0))
	if lat:
		g.flip_x()
	var ra := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	for y in CO:
		var d := roundi(nghieng * clampf((140.0 - y) / 105.0, 0.0, 1.0))
		ra.blit_rect(g, Rect2i(0, y, CO, 1), Vector2i(LECH + dx + d, y))
	return ra


func _ghep(ten: String, o: Array, k: Array) -> void:
	for t in [["", o], ["_khoi", k]]:
		var w := Image.create(RO * t[1].size(), CO, false, Image.FORMAT_RGBA8)
		for i in t[1].size():
			w.blit_rect(t[1][i], Rect2i(0, 0, RO, CO), Vector2i(i * RO, 0))
		w.save_png("res://chien_dau/%s%s.png" % [ten, t[0]])
	print(ten, ": ", o.size(), " cột")


## Tấm khối đi kèm: lật ngang thì đổi dấu trục x. Vũ khí vẽ thêm coi như phẳng.
func _khoi(hinh: Image, k: Image, lat: bool) -> Image:
	for y in CO:
		for x in RO:
			if hinh.get_pixel(x, y).a < 0.5:
				k.set_pixel(x, y, Color(0.5, 0.5, 1.0, 0.0))
				continue
			var c := k.get_pixel(x, y)
			if c.a < 0.5:
				c = Color(0.5, 0.5, 1.0)
			elif lat:
				c.r = 1.0 - c.r
			c.a = 1.0
			k.set_pixel(x, y, c)
	return k


func _hang_di(a: Image, k: Image, o: Array, kk: Array) -> void:
	for i in 4:
		o.append(_o(a, 2, i * 2, true))
		kk.append(_khoi(o[-1], _o(k, 2, i * 2, true), true))
	for i in 8:
		o.append(_o(a, 5, i, true))
		kk.append(_khoi(o[-1], _o(k, 5, i, true), true))


## Đệ tử kiếm: hàng 6 của hình có sẵn là một nhát đâm sang phải. vang: nhuộm áo xanh thành áo gấm vàng.
func _kiem(ten: String, vang: bool) -> void:
	var a := _doc("de_tu_nam")
	var k := _doc("de_tu_nam_khoi")
	if vang:
		for y in a.get_height():
			for x in a.get_width():
				var c := a.get_pixel(x, y)
				if c.a > 0.5 and c.h > 0.54 and c.h < 0.72 and c.s > 0.22:
					a.set_pixel(x, y, Color.from_hsv(0.115, clampf(c.s * 1.15, 0.35, 0.85), minf(c.v * 1.55, 1.0), 1.0))
	var o := []
	var kk := []
	_hang_di(a, k, o, kk)
	for b: Array in [[1, -2, -2.0], [2, -4, -5.0], [2, -7, -9.0], [3, 4, 4.0], [4, 12, 8.0], [5, 10, 6.0], [6, 4, 0.0], [7, 0, 0.0]]:
		o.append(_o(a, 6, b[0], false, b[1], b[2]))
		kk.append(_khoi(o[-1], _o(k, 6, b[0], false, b[1], b[2]), false))
	o.append(_o(a, 2, 0, true, -6, -12.0))
	kk.append(_khoi(o[-1], _o(k, 2, 0, true, -6, -12.0), true))
	_ghep(ten, o, kk)


## Lính cầm thương: đứng, đi theo hình có sẵn; đâm thì vẽ thêm cây thương nằm ngang. x0, x1: khoảng cột có cây thương dựng đứng cần xóa trong lúc đâm.
func _thuong(ten: String, nguon: String, x0: int, x1: int, tua: Color) -> void:
	var a := _doc(nguon)
	var k := _doc(nguon + "_khoi")
	var o := []
	var kk := []
	_hang_di(a, k, o, kk)
	for b: Array in [[-2, -2.0, -22], [-4, -5.0, -30], [-6, -8.0, -36], [4, 6.0, -4], [10, 12.0, 14], [10, 12.0, 14], [6, 7.0, 2], [0, 0.0, -18]]:
		var g := _o(a, 5, 2, true, b[0], b[1], Vector2i(x0, x1))
		kk.append(_o(k, 5, 2, true, b[0], b[1], Vector2i(x0, x1)))
		var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
		var x: int = RO / 2 + int(b[2])
		_doan(v, Vector2(x - 34, 103), Vector2(x + 62, 97), NAU, 1.3)
		_doan(v, Vector2(x + 60, 97), Vector2(x + 64, 97), Color8(214, 170, 84), 2.6)
		_doan(v, Vector2(x + 56, 98), Vector2(x + 58, 103), tua, 1.8)
		for i in 15:
			_doan(v, Vector2(x + 65 + i, 97 - 0.06 * i), Vector2(x + 65 + i, 97 - 0.06 * i), THEP if i % 5 else THEP_DAM, 3.0 * (1.0 - i / 15.0) + 0.4)
		_de(g, v)
		o.append(g)
		_khoi(g, kk[-1], true)
	o.append(_o(a, 5, 2, true, -6, -12.0, Vector2i(x0, x1)))
	kk.append(_khoi(o[-1], _o(k, 5, 2, true, -6, -12.0, Vector2i(x0, x1)), true))
	_ghep(ten, o, kk)


## Cố Thanh Loan: rút kiếm giơ lên rồi chém ngang.
func _nu_kiem(ten: String, nguon: String) -> void:
	var a := _doc(nguon)
	var k := _doc(nguon + "_khoi")
	var o := []
	var kk := []
	_hang_di(a, k, o, kk)
	for b: Array in [[-2, -2.0, 70.0], [-3, -4.0, 105.0], [-4, -6.0, 128.0], [5, 5.0, 40.0], [10, 9.0, 4.0], [10, 9.0, -14.0], [6, 5.0, -8.0], [1, 1.0, 40.0]]:
		o.append(_o(a, 2, 0, true, b[0], b[1]))
		kk.append(_o(k, 2, 0, true, b[0], b[1]))
		var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
		var tay := Vector2(RO / 2 + 14 + b[0] + b[1] * 0.4, 96)
		var h := Vector2(cos(deg_to_rad(b[2])), -sin(deg_to_rad(b[2])))
		var p := Vector2(-h.y, h.x)
		_doan(v, tay - h * 8.0, tay, NAU_DAM, 1.4)
		_doan(v, tay - p * 4.0, tay + p * 4.0, Color8(214, 170, 84), 1.3)
		_doan(v, tay + h * 2.0, tay + h * 50.0, THEP_DAM, 1.8)
		_doan(v, tay + h * 2.0, tay + h * 53.0, THEP, 0.9)
		_de(o[-1], v)
		_khoi(o[-1], kk[-1], true)
	o.append(_o(a, 2, 0, true, -4, -8.0))
	kk.append(_khoi(o[-1], _o(k, 2, 0, true, -4, -8.0), true))
	_ghep(ten, o, kk)


## Đệ tử Phượng Hoàng Sơn: hàng 6 của hình có sẵn là một nhát chém thật.
func _dao(ten: String) -> void:
	var a := _doc("de_tu_dao")
	var k := _doc("de_tu_dao_khoi")
	var o := []
	var kk := []
	_hang_di(a, k, o, kk)
	for b: Array in [[0, 0, 0.0], [1, -2, -2.0], [2, -4, -4.0], [3, -2, -2.0], [4, 6, 3.0], [5, 8, 3.0], [6, 5, 0.0], [7, 0, 0.0]]:
		o.append(_o(a, 6, b[0], false, b[1], b[2]))
		kk.append(_khoi(o[-1], _o(k, 6, b[0], false, b[1], b[2]), false))
	o.append(_o(a, 2, 0, true, -6, -12.0))
	kk.append(_khoi(o[-1], _o(k, 2, 0, true, -6, -12.0), true))
	o.append(_quy(o[0]))
	kk.append(_khoi(o[-1], _quy(kk[0]), false))
	_ghep(ten, o, kk)


## Người đứng nghiêng tay không: vẽ thêm vũ khí cho mọi khung. ve(hình, tay, góc độ, khung đánh 0-7 hoặc -1); hình gốc không có bước chân nên lúc đi thì nhún, đưa chân.
## nhuom khác 0: áo xanh đổi sang sắc (x), độ đậm nhân y, độ sáng nhân z.
func _cam_dao(ten: String, nguon: String, ve: Callable, nhuom := Vector3.ZERO) -> void:
	var a := _doc(nguon)
	if nhuom != Vector3.ZERO:
		for y in range(320, 480):
			for x in CO:
				var c := a.get_pixel(x, y)
				if c.a > 0.5 and c.h > 0.42 and c.h < 0.72 and c.s > 0.12:
					a.set_pixel(x, y, Color.from_hsv(nhuom.x, clampf(maxf(c.s, 0.3) * nhuom.y, 0.0, 1.0), c.v * nhuom.z))
	var k := _doc(nguon + "_khoi")
	var o := []
	var kk := []
	for i in 12:
		var g := _o(a, 2, 0, true, 0, 0.0 if i < 4 else 3.0)
		var h := _o(k, 2, 0, true, 0, 0.0 if i < 4 else 3.0)
		if i >= 4:
			g = _buoc_chan(g, i - 4)
			h = _buoc_chan(h, i - 4)
		var len_ := (1 if i == 2 or i == 3 else 0) if i < 4 else -(i % 4) / 2
		if ve.is_valid():
			ve.call(g, Vector2(RO / 2 + 6 + (0 if i < 4 else 2), 99 + len_), 40.0 if i < 4 else 34.0, -1)
		o.append(g)
		kk.append(_khoi(g, h, true))
	for i in 8:
		var b: Array = [[-2, -2.0, 95.0], [-4, -6.0, 122.0], [-6, -9.0, 142.0], [6, 6.0, 46.0], [12, 11.0, 4.0], [12, 11.0, -22.0], [7, 6.0, -12.0], [1, 1.0, 34.0]][i]
		var g := _o(a, 2, 0, true, b[0], b[1])
		var h := _o(k, 2, 0, true, b[0], b[1])
		if ve.is_valid():
			ve.call(g, Vector2(RO / 2 + 10 + b[0] + b[1] * 0.4, 96), b[2], i)
		o.append(g)
		kk.append(_khoi(g, h, true))
	var d := _o(a, 2, 0, true, -5, -11.0)
	kk.append(_o(k, 2, 0, true, -5, -11.0))
	if ve.is_valid():
		ve.call(d, Vector2(RO / 2, 99), 112.0, -1)
	o.append(d)
	_khoi(d, kk[-1], true)
	var q := _quy(_o(a, 2, 0, true, 0, 6.0))
	kk.append(_quy(_o(k, 2, 0, true, 0, 6.0)))
	if ve.is_valid():
		ve.call(q, Vector2(RO / 2 + 8, 116), -58.0, -1)
	o.append(q)
	_khoi(q, kk[-1], true)
	_ghep(ten, o, kk)


## Nhún người và đưa chân tới lui theo nhịp bước i (0-7).
func _buoc_chan(g: Image, i: int) -> Image:
	var ra := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	var len_ := (i % 4) / 2
	for y in CO:
		var chan := clampf((y - 116.0) / 24.0, 0.0, 1.0)
		var d := roundi(sin(i / 8.0 * TAU) * 5.0 * chan)
		ra.blit_rect(g, Rect2i(0, y, RO, 1), Vector2i(d, y - (len_ if y < 130 else 0)))
	return ra


## Quỳ gối: thân hạ thấp, giấu ống chân.
func _quy(g: Image) -> Image:
	var ra := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	ra.blit_rect(g, Rect2i(0, 122, RO, 38), Vector2i(-7, 122))      # bàn chân ở phía sau
	ra.blend_rect(g, Rect2i(0, 0, RO, 124), Vector2i(0, 15))
	return ra


## Đao bản to, sống cong. dai: dài lưỡi (điểm ảnh).
func _ve_dao(g: Image, tay: Vector2, goc: float, _k: int, dai: float) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	var p := Vector2(-h.y, h.x)
	_doan(v, tay - h * 11.0, tay, NAU_DAM, 1.6)
	_doan(v, tay - h * 13.0, tay - h * 12.0, Color8(170, 40, 40), 1.8)
	_doan(v, tay - p * 4.0 + h, tay + p * 4.0 + h, Color8(214, 170, 84), 1.4)
	for i in int(dai):
		var t := i / dai
		var q := tay + h * (3.0 + i) - p * 4.0 * t * t
		var rong := lerpf(2.2, 4.8, minf(t * 1.25, 1.0)) * (1.0 if t < 0.84 else (1.0 - t) / 0.16 + 0.05)
		_doan(v, q, q, THEP_DAM, rong)
		_doan(v, q + p * rong * 0.4, q + p * rong * 0.4, THEP, rong * 0.55)
	_de(g, v)


## Gậy hai đầu bằng nhau. dau: 1 = đầu gậy ám khói tím, 2 = đầu gậy viên ngọc nước.
func _ve_gay(g: Image, tay: Vector2, goc: float, k: int, mau: Color, dau: float) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	if k < 0 and goc < 60.0:
		goc = 78.0
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	_doan(v, tay - h * 30.0, tay + h * 46.0, mau.darkened(0.3), 1.9)
	_doan(v, tay - h * 30.0 + Vector2(0, -0.6), tay + h * 46.0 + Vector2(0, -0.6), mau.lightened(0.15), 0.8)
	if dau > 0.0:
		_doan(v, tay + h * 48.0, tay + h * 48.0, Color8(150, 70, 200) if dau < 1.5 else Color8(120, 210, 250), 3.6)
		_doan(v, tay + h * 48.0 + Vector2(-1, -1), tay + h * 48.0 + Vector2(-1, -1), Color8(226, 170, 255) if dau < 1.5 else Color8(232, 250, 255), 1.3)
	_de(g, v)


## Rìu cán dài một lưỡi.
func _ve_riu(g: Image, tay: Vector2, goc: float, k: int, to: float) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	if k < 0 and goc < 60.0:
		goc = 66.0
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	var p := Vector2(-h.y, h.x)
	_doan(v, tay - h * 14.0, tay + h * 32.0 * to, NAU_DAM, 1.6)
	for i in 13:                                   # lưỡi loe dần ra ngoài
		var t := i / 12.0
		var q := tay + h * 26.0 * to + p * 13.0 * to * t
		var rong := (3.0 + 7.0 * t * t) * to
		_doan(v, q - h * rong, q + h * rong, THEP if i > 9 else THEP_DAM, 0.9)
	_de(g, v)


## Cây quạt xòe.
func _ve_quat(g: Image, tay: Vector2, goc: float, k: int) -> void:
	if k < 0:
		return
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	for i in 15:
		var a := deg_to_rad(goc + (i - 7) * 7.0)
		var h := Vector2(cos(a), -sin(a))
		_doan(v, tay, tay + h * 25.0, Color8(236, 244, 252) if i % 2 else Color8(120, 176, 224), 1.0)
		_doan(v, tay + h * 23.0, tay + h * 25.0, Color8(60, 110, 176), 1.1)
	_de(g, v)


## Đinh ba của kẻ trồi lên từ dưới nước.
func _ve_dinh_ba(g: Image, tay: Vector2, goc: float, k: int) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	if k < 0 and goc < 60.0:
		goc = 80.0
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	var p := Vector2(-h.y, h.x)
	_doan(v, tay - h * 30.0, tay + h * 40.0, Color8(40, 66, 74), 1.6)
	_doan(v, tay + h * 40.0 - p * 8.0, tay + h * 40.0 + p * 8.0, THEP_DAM, 1.4)
	for i in [-1, 0, 1]:
		_doan(v, tay + h * 40.0 + p * 8.0 * i, tay + h * (56.0 if i == 0 else 52.0) + p * 8.0 * i, THEP, 1.2)
	_de(g, v)


## Sợi xích ở cổ tay Chín Mươi Chín: đứng thì buông thõng, đánh thì quất thẳng ra.
func _ve_xich(g: Image, tay: Vector2, goc: float, k: int) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	var dai := 34.0 if k < 0 else [40.0, 48.0, 54.0, 60.0, 76.0, 74.0, 56.0, 38.0][k] as float
	var n := int(dai / 4.5)
	for i in n + 1:
		var t := float(i) / n
		var q := tay + h * dai * t + Vector2(0, 5.0 * sin(t * PI) + 7.0 * t * t)
		if k < 0:
			q = tay + Vector2(10.0 * t + 2.0 * sin(t * 6.0), minf(dai * t * 1.15, 139.0 - tay.y))
		_doan(v, q, q, THEP_DAM if i % 2 else Color8(92, 98, 116), 2.2 if i % 2 else 1.5)
		if i % 2:
			_doan(v, q + Vector2(-0.6, -0.6), q + Vector2(-0.6, -0.6), THEP, 0.7)
	_de(g, v)


## Đồng Vũ: vẽ thêm lưỡi hái ở tay cho mọi khung. goc: hướng cán (độ, 90 = dựng đứng).
func _hai(ten: String, nguon: String) -> void:
	var a := _doc(nguon)
	var k := _doc(nguon + "_khoi")
	var o := []
	var kk := []
	_hang_di(a, k, o, kk)
	for i in o.size():
		_ve_hai(o[i], Vector2(RO / 2 + 9, 100 + int(i % 4 == 2)), 82.0)
	for b: Array in [[-2, -3.0, 105.0], [-4, -8.0, 128.0], [-6, -12.0, 145.0], [6, 8.0, 50.0], [12, 14.0, 8.0], [12, 14.0, -18.0], [8, 8.0, -10.0], [2, 2.0, 50.0]]:
		var g := _o(a, 2, 0, true, b[0], b[1])
		kk.append(_o(k, 2, 0, true, b[0], b[1]))
		_ve_hai(g, Vector2(RO / 2 + 9 + b[0] + b[1] * 0.4, 99), b[2])
		o.append(g)
	o.append(_o(a, 2, 0, true, -5, -10.0))
	kk.append(_o(k, 2, 0, true, -5, -10.0))
	_ve_hai(o[-1], Vector2(RO / 2 + 2, 100), 112.0)
	for i in o.size():
		if i >= 12:
			_khoi(o[i], kk[i], true)
		else:
			kk[i] = _khoi(o[i], _o(k, 2 if i < 4 else 5, i * 2 if i < 4 else i - 4, true), true)
	_ghep(ten, o, kk)


func _ve_hai(g: Image, tay: Vector2, goc: float) -> void:
	var v := Image.create(RO, CO, false, Image.FORMAT_RGBA8)
	var h := Vector2(cos(deg_to_rad(goc)), -sin(deg_to_rad(goc)))
	var p := Vector2(-h.y, h.x)                    # phía lưỡi: trước mặt khi cán dựng đứng
	_doan(v, tay - h * 32.0, tay + h * 46.0, NAU_DAM, 1.5)
	var goc_luoi := tay + h * 46.0
	for i in 41:                                   # lưỡi cong như trăng khuyết, thon dần
		var t := i / 40.0
		var q := goc_luoi + p * 40.0 * t + h * (9.0 * sin(t * PI * 0.62) - 15.0 * t * t)
		var day := 4.6 * (1.0 - t) + 0.6
		_doan(v, q, q, THEP_DAM, day)
		_doan(v, q - h * day * 0.45, q - h * day * 0.45, THEP, day * 0.5)
	_doan(v, goc_luoi - h * 3.0, goc_luoi + h * 3.0, Color8(130, 26, 40), 2.6)
	_de(g, v)


func _doan(v: Image, a: Vector2, b: Vector2, mau: Color, day: float) -> void:
	var n := maxi(int(a.distance_to(b) * 2.0), 1)
	for i in n + 1:
		var c := a.lerp(b, float(i) / n)
		for y in range(floori(c.y - day), ceili(c.y + day) + 1):
			for x in range(floori(c.x - day), ceili(c.x + day) + 1):
				if Vector2(x, y).distance_to(c) <= day and x >= 0 and y >= 0 and x < RO and y < CO:
					v.set_pixel(x, y, mau)


## Đè lớp vũ khí lên người, viền tối một điểm ảnh như hình có sẵn.
func _de(g: Image, v: Image) -> void:
	for y in CO:
		for x in RO:
			if v.get_pixel(x, y).a > 0.5:
				g.set_pixel(x, y, v.get_pixel(x, y))
				continue
			for d: Vector2i in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
				var q := Vector2i(x, y) + d
				if q.x >= 0 and q.y >= 0 and q.x < RO and q.y < CO and v.get_pixelv(q).a > 0.5:
					g.set_pixel(x, y, VIEN)
					break
