extends SceneTree
## Ghép ZIP nhân vật PixelLab thành bảng hình NPC, cùng cách với lam() trong tools/kim_nguoi.py, cho máy không có numpy/PIL.
## Godot --headless --path . -s tools/ghep_nguoi.gd -- <tên>=<tệp.zip> [...]     thêm "@to" sau tên khi đầu/nón rộng hơn khung chân dung
## Godot --headless --path . -s tools/ghep_nguoi.gd -- --so <tên>                so hình bóng khối tự tạo với tệp có sẵn
## Ra: canh/nguoi/<tên>.png, <tên>_khoi.png, ui/hoi_thoai/cd_<tên>.png
## Hàng: đứng lên/xuống/trái, đi lên/xuống/trái, riêng (nhìn xuống). Ô 160, chân (80,140), 8 khung.
const O := 160
const CX := 80
const CY := 140


func _initialize() -> void:
	var ds := OS.get_cmdline_user_args()
	if ds.size() == 2 and ds[0] == "--so":
		_so(ds[1])
	else:
		for t in ds:
			_lam(t.get_slice("=", 0), t.get_slice("=", 1))
	quit()


func _dac(im: Image, x: int, y: int) -> bool:
	return im.get_pixel(x, y).a8 > 127


func _lam(ten: String, tep: String) -> void:
	var to := ten.ends_with("@to")
	ten = ten.trim_suffix("@to")
	var z := ZIPReader.new()
	assert(z.open(tep) == OK)
	var ds := Array(z.get_files())
	ds.sort()
	var anh := func(n: String) -> Image:
		var im := Image.new()
		im.load_png_from_buffer(z.read_file(n))
		im.convert(Image.FORMAT_RGBA8)
		return im
	var sh := Image.create(8 * O, 7 * O, false, Image.FORMAT_RGBA8)
	var hang := [["dung", "north"], ["dung", "south"], ["dung", "west"], ["di", "north"], ["di", "south"], ["di", "west"], ["rieng", "south"]]
	for r in hang.size():
		var h: String = hang[r][1]
		var g: Image = anh.call(ds.filter(func(n: String) -> bool: return n.ends_with("rotations/%s.png" % h))[0])
		var cot := []
		var gy := 0
		for y in g.get_height():
			for x in g.get_width():
				if _dac(g, x, y):
					cot.append(x)
					gy = y
		cot.sort()
		var gx: int = cot[cot.size() / 2]
		var fs := ds.filter(func(n: String) -> bool: return n.contains("/animations/%s/%s/frame_" % [hang[r][0], h]) or n.contains("/animations/%s-" % hang[r][0]) and n.contains("/%s/frame_" % h))
		assert(fs.size() >= 8, "%s thiếu khung %s" % [ten, hang[r]])
		fs = fs.slice(fs.size() - 8)      # 9 khung = khung đầu là hình đứng yên, bỏ
		for i in 8:
			var k: Image = anh.call(fs[i])
			var o := Image.create(O, O, false, Image.FORMAT_RGBA8)
			o.blit_rect(k, Rect2i(Vector2i.ZERO, k.get_size()), Vector2i(CX - gx - (k.get_width() - g.get_width()) / 2, CY - gy - (k.get_height() - g.get_height()) / 2))
			sh.blit_rect(o, Rect2i(0, 0, O, O), Vector2i(i * O, r * O))
		if r == 1:
			_chan_dung(g, "res://ui/hoi_thoai/cd_%s.png" % ten, to)
	sh.save_png("res://canh/nguoi/%s.png" % ten)
	_khoi(sh).save_png("res://canh/nguoi/%s_khoi.png" % ten)
	_nhap("res://canh/nguoi/%s.png" % ten, 2)
	_nhap("res://canh/nguoi/%s_khoi.png" % ten, 1)
	_nhap("res://ui/hoi_thoai/cd_%s.png" % ten, 2)
	print(ten, " ", sh.get_size())


func _chan_dung(g: Image, ra: String, to: bool) -> void:
	var b := g.get_used_rect()
	var cot := []
	for y in range(b.position.y, mini(b.position.y + 40, g.get_height())):
		for x in g.get_width():
			if _dac(g, x, y):
				cot.append(x)
	cot.sort()
	var x: int = cot[cot.size() / 2]
	var o := Image.create(O, O, false, Image.FORMAT_RGBA8)
	var canh := 73 if to else 53
	var t := Image.create(canh, canh, false, Image.FORMAT_RGBA8)
	t.blit_rect(g, Rect2i(Vector2i.ZERO, g.get_size()), -Vector2i(x - canh / 2, b.position.y - (1 if to else 3)))
	t.resize(160 if to else 159, 160 if to else 159, Image.INTERPOLATE_NEAREST)
	o.blit_rect(t, Rect2i(Vector2i.ZERO, t.get_size()), Vector2i.ZERO)
	o.save_png(ra)


func _nhap(p: String, normal: int) -> void:
	if not FileAccess.file_exists(p + ".import"):
		FileAccess.open(p + ".import", FileAccess.WRITE).store_string('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ncompress/normal_map=%d\ndetect_3d/compress_to=0\n' % normal)


func _mo(a: PackedFloat32Array, w: int, h: int, sig: float) -> PackedFloat32Array:      # làm mờ Gauss như scipy (cắt ở 4 sigma)
	var r := int(4.0 * sig + 0.5)
	var k := []
	var tong := 0.0
	for i in range(-r, r + 1):
		k.append(exp(-0.5 * i * i / (sig * sig)))
		tong += k[-1]
	for lan in 2:
		var b := PackedFloat32Array()
		b.resize(a.size())
		var buoc := 1 if lan == 0 else w
		for i in a.size():
			if a[i] == 0.0:
				continue
			for j in range(-r, r + 1):
				var q := i + j * buoc
				if q >= 0 and q < a.size():
					b[q] += a[i] * k[j + r] / tong
		a = b
	return a


## Hình bóng khối (normal map), cùng công thức với khoi() trong tools/nhan_vat_kho.py.
func _khoi(im: Image) -> Image:
	var w := im.get_width()
	var h := im.get_height()
	var m := PackedByteArray()
	m.resize(w * h)
	var sang := PackedFloat32Array()
	sang.resize(w * h)
	for y in h:
		for x in w:
			var c := im.get_pixel(x, y)
			if c.a8 > 127:
				m[y * w + x] = 1
				sang[y * w + x] = c.r * 0.3 + c.g * 0.59 + c.b * 0.11
	var vong := []
	for y in range(-7, 8):
		for x in range(-7, 8):
			if x * x + y * y < 49 and (x != 0 or y != 0):
				vong.append([x * x + y * y, x, y])
	vong.sort()
	var d := PackedFloat32Array()
	d.resize(w * h)
	for y in h:
		for x in w:
			if m[y * w + x] == 0:
				continue
			var e := 7.0
			for v: Array in vong:
				var qx: int = x + v[1]
				var qy: int = y + v[2]
				if qx >= 0 and qx < w and qy >= 0 and qy < h and m[qy * w + qx] == 0:
					e = sqrt(v[0])
					break
			d[y * w + x] = sqrt(e / 7.0) * 7.0
	d = _mo(d, w, h, 0.9)
	sang = _mo(sang, w, h, 0.7)
	for i in d.size():
		d[i] += sang[i] * 2.0
	var ra := Image.create(w, h, false, Image.FORMAT_RGB8)
	for y in h:
		for x in w:
			var gx := (d[y * w + mini(x + 1, w - 1)] - d[y * w + maxi(x - 1, 0)]) * 0.5
			var gy := (d[mini(y + 1, h - 1) * w + x] - d[maxi(y - 1, 0) * w + x]) * 0.5
			var n := Vector3(-gx * 0.8, gy * 0.8, 1.0).normalized() * 0.5 + Vector3.ONE * 0.5
			ra.set_pixel(x, y, Color8(int(n.x * 255.0), int(n.y * 255.0), int(n.z * 255.0)))
	return ra


func _so(ten: String) -> void:
	var im := Image.load_from_file("res://canh/nguoi/%s.png" % ten)
	im.convert(Image.FORMAT_RGBA8)
	var a := _khoi(im)
	var b := Image.load_from_file("res://canh/nguoi/%s_khoi.png" % ten)
	var lon := 0
	var lech := 0
	for y in a.get_height():
		for x in a.get_width():
			var p := a.get_pixel(x, y)
			var q := b.get_pixel(x, y)
			var l := maxi(absi(p.r8 - q.r8), maxi(absi(p.g8 - q.g8), absi(p.b8 - q.b8)))
			lon = maxi(lon, l)
			lech += int(l > 2)
	print("so %s: lệch lớn nhất %d/255, số điểm lệch quá 2: %d" % [ten, lon, lech])
