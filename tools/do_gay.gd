extends SceneTree
## Đo cây gậy nằm đâu trong từng khung hình của Mộc côn nam / nữ, để hình cây gậy lớn dần (chien_dau/gay_song.gd) bám đúng tay người.
## Ghi chien_dau/gay_cho_<bộ>.gd. Chạy từng tấm một (nhiều tấm chạy song song), xong thì gộp:
##   godot --headless --path . -s res://tools/do_gay.gd -- <thư mục tạm> <bộ> <tấm>          tấm: combo, cheo, kn1..kn5, di
##   godot --headless --path . -s res://tools/do_gay.gd -- <thư mục tạm> <bộ> gop
const TAM := ["combo", "cheo", "kn1", "kn2", "kn3", "kn4", "kn5", "di"]
var nam := false
var im: Image
var ra: Image
var phia := 0          # 0 ngang, 1 xuống, 2 lên, 3 đi lại


func _init() -> void:
	var a := OS.get_cmdline_user_args()
	nam = a[1] == "moc_gay_nam"
	if a[2] == "gop":
		_gop(a[0], a[1])
	else:
		_do(a[0], a[1], a[2])
	quit()


func _gop(tam: String, bo: String) -> void:
	var s := "extends RefCounted\n## Do tools/do_gay.gd tự tạo: cây gậy nằm đâu trong từng khung hình của \"%s\". Mỗi khung 4 số: đầu gậy x, y; đuôi gậy x, y\n" % bo
	s += "## (điểm ảnh, tính từ tâm ô, y đi xuống). Bốn số 0: gậy bị thân che, không thấy.\n## SAU: 1 = khung này thân người che gậy (gậy nằm sau).\n\nconst CHO := {\n"
	var cho := {}
	for t: String in TAM:
		cho[t] = str_to_var(FileAccess.get_file_as_string("%s/%s_%s.txt" % [tam, bo, t]))
		s += "\t\"%s\": %s,\n" % [t, cho[t]]
	s += "}\n\nconst SAU := {\n"
	for t: String in TAM:
		s += "\t\"%s\": %s,\n" % [t, _lop(bo, t, cho[t])]
	FileAccess.open("res://chien_dau/gay_cho_%s.gd" % bo, FileAccess.WRITE).store_string(s + "}\n")


## Dò dọc đoạn giữa cây gậy: phần lớn không phải màu gậy mà vẫn có hình người ở đó thì gậy nằm sau người.
func _lop(bo: String, t: String, cho: Array) -> Array:
	var c := _mo_tam(bo, t)
	var kq := []
	for i in cho.size() / 4:
		var o := Vector2((i % c.x) + 0.5, (i / c.x) + 0.5) * Vector2(im.get_width() / c.x, im.get_height() / c.y)
		var dau := Vector2(cho[i * 4], cho[i * 4 + 1])
		var duoi := Vector2(cho[i * 4 + 2], cho[i * 4 + 3])
		var gay := 0
		var nguoi := 0
		for k in range(15, 75, 2):
			var p := o + duoi.lerp(dau, k / 100.0)
			var m := im.get_pixelv(Vector2i(p).clamp(Vector2i.ZERO, im.get_size() - Vector2i.ONE))
			if m.a < 0.5:
				continue
			if _mau_gay(m):
				gay += 1
			else:
				nguoi += 1
		kq.append(1 if dau != duoi and nguoi > gay * 1.3 else 0)
	return kq


func _mau_gay(m: Color) -> bool:
	if nam:
		return m.r > m.b * 1.25 and m.r < 0.68 and m.g < m.r * 0.86 and m.g > m.r * 0.6
	return m.g > 0.3 and m.b < m.g * 0.62 and m.g > m.r * 1.12


## Mở tấm hình, trả về (số cột, số hàng).
func _mo_tam(bo: String, t: String) -> Vector2i:
	var f := "res://chien_dau/%s_%s.png" % [bo, {"combo": "combo", "cheo": "combo_cheo"}.get(t, t)] if t != "di" else "res://nhan_vat/%s_di_chuyen_8h.png" % bo
	im = Image.load_from_file(f)
	im.convert(Image.FORMAT_RGBA8)
	var cot := 0
	var hang := 0
	if t in ["combo", "cheo"]:
		var cb: Dictionary = load("res://chien_dau/%s_%s.gd" % [bo, {"combo": "combo", "cheo": "combo_cheo"}[t]]).get_script_constant_map()
		cot = cb.COT
		hang = cb.HANG
	elif t == "di":
		hang = 15
		cot = im.get_width() / (im.get_height() / 15)
	else:
		var k: Dictionary = load("res://chien_dau/%s_kn.gd" % bo).get_script_constant_map().CHIEU[int(t.right(1)) - 1]
		cot = k.cot
		hang = k.mot * 3
	return Vector2i(cot, hang)


func _do(tam: String, bo: String, t: String) -> void:
	var o_ := _mo_tam(bo, t)
	var cot := o_.x
	var hang := o_.y
	var w := im.get_width() / cot
	var h := im.get_height() / hang
	ra = Image.create(im.get_width(), im.get_height(), false, Image.FORMAT_RGBA8)
	ra.fill(Color(0.85, 0.85, 0.9))
	ra.blend_rect(im, Rect2i(0, 0, im.get_width(), im.get_height()), Vector2i.ZERO)
	var so := PackedInt32Array()
	var thay := 0
	var truoc := Vector2.ZERO
	var huong_cu := -1
	for i in cot * hang:
		var hg := i / cot
		phia = 3 if t == "di" else 0 if t == "cheo" else _huong_hang(hg) if t == "combo" else hg * 3 / hang
		if phia != huong_cu or t == "di" or (t in ["combo", "cheo"] and i % cot == 0):
			truoc = Vector2.ZERO
		huong_cu = phia
		var o := Vector2i((i % cot) * w, (i / cot) * h)
		var d := _nam(o, w, h) if nam else _nu(o, w, h, truoc)
		if not d.is_empty() and not nam:
			d[1] = _noi_dai(o, w, h, d[0], d[1])
		if d.is_empty():
			so.append_array([0, 0, 0, 0])
			continue
		thay += 1
		truoc = (d[0] - d[1]).normalized()
		for p: Vector2 in d:
			so.append(roundi(p.x - w * 0.5))
			so.append(roundi(p.y - h * 0.5))
		var n := int(d[0].distance_to(d[1]))
		for k in n + 1:
			var p: Vector2 = d[0].lerp(d[1], k / float(maxi(n, 1)))
			ra.set_pixelv(o + Vector2i(p), Color.RED if k > 6 else Color.BLUE)
	so = _bo_nhay(so)
	ra.save_png("%s/%s_%s.png" % [tam, bo, t])
	FileAccess.open("%s/%s_%s.txt" % [tam, bo, t], FileAccess.WRITE).store_string(str(so))
	print("%s %s: %d khung có gậy" % [bo, t, thay])


static func _huong_hang(h: int) -> int:
	return h / 3 if h < 9 else h % 3 if h < 18 else 0


## Khung nào đo ra hướng khác hẳn cả khung trước lẫn khung sau thì là đo nhầm: lấy ở giữa hai khung ấy.
func _bo_nhay(so: PackedInt32Array) -> PackedInt32Array:
	var kq := so.duplicate()
	var lay := func(i: int) -> Vector2: return Vector2(so[i * 4] - so[i * 4 + 2], so[i * 4 + 1] - so[i * 4 + 3])
	for i in range(1, so.size() / 4 - 1):
		var a: Vector2 = lay.call(i - 1)
		var b: Vector2 = lay.call(i)
		var c: Vector2 = lay.call(i + 1)
		if a == Vector2.ZERO or b == Vector2.ZERO or c == Vector2.ZERO:
			continue
		if absf(a.angle_to(c)) < 0.35 and absf(a.angle_to(b)) > 0.8 and absf(c.angle_to(b)) > 0.8:
			for k in 4:
				kq[i * 4 + k] = (so[i * 4 - 4 + k] + so[i * 4 + 4 + k]) / 2
	return kq


## Gậy trúc: màu xanh nõn đậm, tìm đường thẳng có nhiều điểm ấy nhất.
func _nu(o: Vector2i, w: int, h: int, truoc: Vector2) -> Array:
	var ds := PackedVector2Array()
	var tam := Vector2.ZERO
	var dac := 0
	for y in h:
		for x in w:
			var c := im.get_pixel(o.x + x, o.y + y)
			if c.a < 0.5:
				continue
			tam += Vector2(x, y)
			dac += 1
			var m := c.h * 360.0
			if m > 80.0 and m < 112.0 and c.s > 0.44 and c.v > 0.46:
				ds.append(Vector2(x, y))
	if ds.size() < 14:
		return []
	tam /= dac
	var tot := 0.0
	var g_tot := 0.0
	var r_tot := 0.0
	for g in 60:
		var n := Vector2.from_angle(PI * g / 60.0 + PI * 0.5)
		var dem := PackedFloat32Array()
		dem.resize(400)
		for p in ds:
			dem[int(p.dot(n)) + 200] += 1.0
		for k in range(1, 399):
			var v := dem[k] + 0.7 * (dem[k - 1] + dem[k + 1])
			if v > tot:
				tot = v
				g_tot = PI * g / 60.0
				r_tot = k - 200 + 0.5
	if tot < 14.0:
		return []
	return _hai_dau(ds, Vector2.from_angle(g_tot), r_tot, tam, truoc)


func _hai_dau(ds: PackedVector2Array, u: Vector2, r: float, tam: Vector2, truoc: Vector2) -> Array:
	var n := Vector2.from_angle(u.angle() + PI * 0.5)
	var ts := PackedFloat32Array()
	for p in ds:
		if absf(p.dot(n) - r) < 2.6:
			ts.append(p.dot(u))
	ts.sort()
	# bỏ những điểm lẻ cách xa: lấy đoạn dài nhất không đứt quá 14 điểm ảnh (chỗ tay nắm, tay áo che)
	var a := 0
	var dai := -1.0
	var kq := Vector2.ZERO
	for i in ts.size():
		if i == ts.size() - 1 or ts[i + 1] - ts[i] > 14.0:
			if ts[i] - ts[a] > dai:
				dai = ts[i] - ts[a]
				kq = Vector2(ts[a], ts[i])
			a = i + 1
	if dai < 9.0:
		return []
	var p1 := u * kq.x + n * r
	var p2 := u * kq.y + n * r
	if phia == 2 and dai < 26.0 and absf((p1.x + p2.x) * 0.5 - tam.x) < 13.0 and (p1.y + p2.y) * 0.5 > tam.y + 4.0:
		return []      # nhìn từ sau lưng: đấy là vạt váy, không phải gậy
	var d1 := p1.distance_to(tam)
	var d2 := p2.distance_to(tam)
	if phia == 3:      # đi lại: gậy đeo lưng, đầu gậy là đầu ở trên
		return [p1, p2] if p1.y < p2.y else [p2, p1]
	if phia == 0:      # nhìn ngang: nắm giữa gậy thì đầu gậy là đầu phía trước mặt
		d1 += 16.0 if p1.x < p2.x else 0.0
		d2 += 16.0 if p2.x < p1.x else 0.0
	elif absf(d1 - d2) < 14.0 and truoc != Vector2.ZERO:      # nắm giữa gậy: theo khung trước
		return [p1, p2] if (p1 - p2).normalized().dot(truoc) > 0.0 else [p2, p1]
	return [p1, p2] if d1 > d2 else [p2, p1]


static func _nau(c: Color) -> bool:
	var m := c.h * 360.0
	return c.a > 0.5 and m > 12.0 and m < 32.0 and c.s > 0.32 and c.v > 0.28 and c.v < 0.72


## Gậy gỗ: tìm cái mấu cuộn tròn ở đầu (đám màu nâu đặc, gần rìa hình) rồi dò hướng thân gậy từ đó.
func _nam(o: Vector2i, w: int, h: int) -> Array:
	var b := PackedByteArray()      # 0 trống, 1 có hình, 2 màu nâu
	b.resize(w * h)
	for y in h:
		for x in w:
			var c := im.get_pixel(o.x + x, o.y + y)
			b[y * w + x] = 0 if c.a < 0.5 else 2 if _nau(c) else 1
	var tot := 0.0
	var dau := Vector2.ZERO
	# bảng cộng dồn: số điểm nâu, tổng x, tổng y của chúng, số điểm có hình -> cộng một ô vuông chỉ tốn bốn phép tính
	var r := w + 1
	var bg: Array[PackedInt32Array] = []
	for k in 4:
		var m := PackedInt32Array()
		m.resize(r * (h + 1))
		for y in h:
			var hang := 0
			for x in w:
				var v := b[y * w + x]
				hang += int(v > 0) if k == 3 else 0 if v != 2 else 1 if k == 0 else x if k == 1 else y
				m[(y + 1) * r + x + 1] = m[y * r + x + 1] + hang
		bg.append(m)
	var o_vuong := func(m: PackedInt32Array, x: int, y: int, k: int) -> int:
		var x0 := maxi(x - k, 0)
		var y0 := maxi(y - k, 0)
		var x1 := mini(x + k + 1, w)
		var y1 := mini(y + k + 1, h)
		return m[y1 * r + x1] - m[y0 * r + x1] - m[y1 * r + x0] + m[y0 * r + x0]
	for y in range(5, h - 5):
		for x in range(5, w - 5):
			if b[y * w + x] == 0:
				continue
			var nau: int = o_vuong.call(bg[0], x, y, 4)
			if nau < 26:
				continue
			var rong: int = (169 - o_vuong.call(bg[3], x, y, 6)) - (81 - o_vuong.call(bg[3], x, y, 4))
			var d := nau + rong * 0.32
			if rong >= 22 and d > tot:
				tot = d
				dau = Vector2(o_vuong.call(bg[1], x, y, 4), o_vuong.call(bg[2], x, y, 4)) / nau
	if tot == 0.0:
		return []
	var day_ := 0      # điểm thấp nhất của hình: giày sát đất cũng nâu sẫm, đừng tính
	for i in b.size():
		if b[i] > 0:
			day_ = i / w
	var hay := 0.0
	var duoi := Vector2.ZERO
	for k in 240:
		var u := Vector2.from_angle(TAU * k / 240.0)
		var n := Vector2(-u.y, u.x)
		var diem := 0.0
		var trong := 0
		var thay := 0
		var nau := 0
		var lien := 0
		for s in range(6, 78):
			var co := false
			var go := false
			var hinh := false
			for l: float in [0.0, 1.0, -1.0, 2.0, -2.0]:
				var p := Vector2i((dau + u * s + n * l).round())
				var v := b[p.y * w + p.x] if p.x >= 0 and p.x < w and p.y >= 0 and p.y < h else 0
				co = co or v == 2
				go = go or v == 2 or v > 0 and p.y < day_ - 9 and _go_sam(im.get_pixelv(o + p))
				hinh = hinh or v > 0
			if not hinh:
				trong += 1
				diem -= 0.8
				if trong > 3:
					break
				continue
			trong = 0
			# que mảnh thò ra ngoài người thì chắc chắn là gậy, gỗ sẫm gần như viền cũng tính; nâu nằm giữa người có khi chỉ là thắt lưng, túi
			var le := go and _le_loi(b, w, h, dau + u * s, n)
			thay += int(le)
			lien = lien + 1 if le else 0
			nau += int(co)
			diem += 1.5 if lien > 4 else (18.0 if s > 34 else 6.0) if lien == 4 else 0.4 if co else -0.2
			if diem > hay and (thay >= 7 or nau >= 34):
				hay = diem
				duoi = dau + u * s
	return [dau, duoi] if hay > 9.0 else []


## Gỗ nằm trong bóng tối, gần bằng màu viền.
func _go_sam(m: Color) -> bool:
	return m.a > 0.5 and m.r < 0.62 and m.r > m.b + 0.03 and m.r >= m.g


## Chỗ này là que mảnh nằm riêng: hai bên đều trống.
func _le_loi(b: PackedByteArray, w: int, h: int, p: Vector2, n: Vector2) -> bool:
	for k: float in [-7.0, 7.0]:
		var q := Vector2i((p + n * k).round())
		if q.x >= 0 and q.x < w and q.y >= 0 and q.y < h and b[q.y * w + q.x] > 0:
			return false
	return true


## Thân người che mất khúc giữa thì mới đo được nửa cây: dò tiếp qua người, thấy gậy ló ra bên kia thì lấy tới đó.
func _noi_dai(o: Vector2i, w: int, h: int, dau: Vector2, duoi: Vector2) -> Vector2:
	var b := PackedByteArray()
	b.resize(w * h)
	for y in h:
		for x in w:
			var c := im.get_pixel(o.x + x, o.y + y)
			b[y * w + x] = 0 if c.a < 0.5 else 2 if _mau_gay(c) else 1
	var goc := (duoi - dau).angle()
	var dai := dau.distance_to(duoi)
	var hay := 4
	var kq := duoi
	for k in range(-24, 25):
		var u := Vector2.from_angle(goc + deg_to_rad(k * 0.5))
		var n := Vector2(-u.y, u.x)
		var thay := 0
		var cuoi := 0.0
		var trong := 0
		for s in range(int(dai) + 1, 92):
			var p := dau + u * s
			var q := Vector2i(p.round())
			var v := b[q.y * w + q.x] if q.x >= 0 and q.x < w and q.y >= 0 and q.y < h else 0
			if v == 0:
				trong += 1
				if trong > 2:
					break
				continue
			trong = 0
			if v == 2 and _le_loi(b, w, h, p, n):
				thay += 1
				cuoi = s
		if thay > hay:
			hay = thay
			kq = dau + u * cuoi
	return kq
