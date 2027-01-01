extends SceneTree
## Dựng hình cho phái Gậy (Gậy Sống): không gen ảnh mới, chỉ ghép lại từ tấm hiệu ứng côn nam / côn nữ đã duyệt. Cây gậy thì tools/ve_gay_lon.gd vẽ.
## Ra chien_dau/gs_*.png. Chạy xong nhớ --import.
##   godot --headless --path . -s res://tools/ve_gay_song.gd [-- <chỉ những tên này>]

const VIEN := Color8(18, 26, 20)
const TRUC := [Color8(196, 226, 128), Color8(150, 200, 92), Color8(116, 172, 72), Color8(84, 138, 60), Color8(54, 92, 46)]
const LA := [Color8(150, 206, 98), Color8(92, 158, 74), Color8(58, 112, 62), Color8(36, 78, 52)]
var kho := {}


func _init() -> void:
	seed(7)
	var chi := OS.get_cmdline_user_args()
	var viec := {
		# tên: chiêu cũ, hướng, từ nhịp, tới nhịp, cách, tâm x (điểm ảnh, INF = theo người), ô, chân y trong ô, lớp nào, bỏ hình cây tùng
		"gs_quet1_sau": func() -> Image: return _phim("nam", 2, 12, 21, 1, INF, Vector2i(236, 150), 100, "sau", true),
		"gs_quet1_truoc": func() -> Image: return _phim("nam", 2, 12, 21, 1, INF, Vector2i(236, 150), 100, "truoc", true),
		"gs_quet2_sau": func() -> Image: return _phim("nam", 2, 33, 44, 1, INF, Vector2i(330, 210), 140, "sau", true),
		"gs_quet2_truoc": func() -> Image: return _phim("nam", 2, 33, 44, 1, INF, Vector2i(330, 210), 140, "truoc", true),
		"gs_go_sau": func() -> Image: return _phim("nam", 1, 55, 85, 2, INF, Vector2i(256, 190), 130, "sau", false),
		"gs_go_truoc": func() -> Image: return _phim("nam", 1, 55, 85, 2, INF, Vector2i(256, 190), 130, "truoc", false),
		"gs_coc": func() -> Image: return _phim("nam", 3, 52, 92, 2, 120.0, Vector2i(230, 270), 222, "", false),
		"gs_cay": func() -> Image: return _phim("nu", 4, 39, 78, 2, 106.0, Vector2i(140, 124), 112, "", false),
		"gs_day": func() -> Image: return _phim("nu", 4, 21, 39, 1, 106.0, Vector2i(100, 100), 92, "", false),
	}
	for ten: String in viec:
		if chi.is_empty() or ten in chi:
			var im: Image = viec[ten].call()
			im.save_png("res://chien_dau/%s.png" % ten)
			print(ten, " ", im.get_size(), " cột ", im.get_meta("cot", 1), " hàng ", im.get_meta("hang", 1), " khung ", im.get_meta("so", 1))
	quit()


func _tam(ai: String, so: int, i: int) -> Image:
	var f := "res://chien_dau/kn_con%s%d_%d.png" % ["u" if ai == "nu" else "", so, i]
	if not kho.has(f):
		kho[f] = Image.load_from_file(f)
		kho[f].convert(Image.FORMAT_RGBA8)
	return kho[f]


func _bang(ai: String, so: int) -> Dictionary:
	return load("res://chien_dau/con_%s_hu%d.gd" % [ai, so]).get_script_constant_map()


func _o(ai: String, so: int, id: int) -> Rect2i:
	var a: Array = _bang(ai, so).ANH
	return Rect2i(a[id * 5 + 1], a[id * 5 + 2], a[id * 5 + 3], a[id * 5 + 4])


func _cat(ai: String, so: int, id: int, r: Rect2i) -> Image:
	var o := _o(ai, so, id)
	return _tam(ai, so, 0).get_region(Rect2i(o.position + r.position, r.size))


## Hình cây tùng: nhiều màu nâu.
func _la_tung(ai: String, so: int, id: int) -> bool:
	var im := _tam(ai, so, 0)
	var r := _o(ai, so, id)
	var nau := 0
	var dac := 0
	for y in range(r.position.y, r.end.y, 2):
		for x in range(r.position.x, r.end.x, 2):
			var c := im.get_pixel(x, y)
			if c.a > 0.5:
				dac += 1
				nau += int(c.h * 360.0 < 45.0 and c.s > 0.3)
	return dac > 0 and nau > dac * 0.08


func _phim(ai: String, so: int, tu: int, toi: int, cach: int, giua: float, o: Vector2i, chan: int, lop: String, bo_tung: bool) -> Image:
	var hu := _bang(ai, so)
	var b: Array = hu.BUOC.trai
	var v: Array = hu.VE.trai
	var a: Array = hu.ANH
	var n := (toi - tu) / cach
	var cot := mini(n, 6)
	var hang := ceili(n / float(cot))
	var ra := Image.create(o.x * cot, o.y * hang, false, Image.FORMAT_RGBA8)
	var tung := {}
	for i in n:
		var k := tu + i * cach
		var cua := Image.create(o.x, o.y, false, Image.FORMAT_RGBA8)
		var gx: float = giua if giua != INF else hu.NGUOI.trai[k * 3] * 0.5
		var gy: float = 0.0 if giua != INF else hu.NGUOI.trai[k * 3 + 2] * 0.5
		for j in range(b[k], b[k + 1]):
			var id: int = v[j * 6]
			var dk: int = v[j * 6 + 3]
			var sau: bool = dk == 9999 or dk == 9997 or (dk < 9997 and dk < hu.NGUOI.trai[k * 3 + 2])
			if lop != "" and sau != (lop == "sau"):
				continue
			if bo_tung:
				if not tung.has(id):
					tung[id] = _la_tung(ai, so, id)
				if tung[id]:
					continue
			var r := _o(ai, so, id)
			var hinh := _tam(ai, so, a[id * 5]).get_region(r)
			var mo: float = v[j * 6 + 4] / 100.0
			if ai == "nu" and mo < 0.5:      # bóng người mờ của bản cũ
				continue
			if mo < 0.98:
				for y in r.size.y:
					for x in r.size.x:
						if fposmod(sin(x * 12.9898 + y * 78.233) * 43758.5453, 1.0) > mo:
							hinh.set_pixel(x, y, Color(0, 0, 0, 0))
			cua.blend_rect(hinh, Rect2i(Vector2i.ZERO, r.size), Vector2i(roundi(o.x * 0.5 + v[j * 6 + 1] * 0.5 - gx - r.size.x * 0.5), roundi(chan + v[j * 6 + 2] * 0.5 - gy - r.size.y * 0.5)))
		ra.blit_rect(cua, Rect2i(Vector2i.ZERO, o), Vector2i((i % cot) * o.x, (i / cot) * o.y))
	ra.set_meta("cot", cot)
	ra.set_meta("hang", hang)
	ra.set_meta("so", n)
	return ra
