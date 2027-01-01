extends Node3D
## Thứ để xem trong nhiệm vụ (dấu chân, thanh kiếm...), đứng gần bấm E, giống giá khánh (canh/khanh_da.gd); hoặc đồ chỉ bày cho thấy.
## so.hinh: "dau_chan" · "luoi" (luoi: tệp .obj, chat: nút trong bản đồ để mượn vật liệu, xoay, lua: buộc dải lụa xanh, vang: hào quang vàng)
##          "nguoi" (anh: như tuyến nhiệm vụ, hang: hàng khung trong tấm hình, nam: ngã nằm, bong: bóng vàng) · "goi_giay" · "nua_banh" · "" = không vẽ gì
##          "bep_lanh" · "manh_ao" · "so_sach" · "tui_tien"
##          "vet_don" (vết đánh khoét xuống sàn; mau, xoan: có vòng xoáy hay chỉ là vết chém thẳng)
## luoi mà bản đồ không có sẵn vật liệu: bang = tệp bang_mau.png của bản đồ gốc, khỏi cần chat.
## so.o_lai: xem rồi vẫn để đó.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const DIEM := 0.0416667
var so := {}
var hoi: Control
var chu_bien := "E  Xem"
var cao_bien := 1.9
var co := 0.35               # dấu nhiệm vụ treo thấp (ui/than_mat/dau_nhiem_vu.gd)
var xa_them := 0.0


func _ready() -> void:
	if so.has("chu"):
		add_to_group("nguoi_cho")
		set_meta("nv_vat", true)
		chu_bien = so.chu
		xa_them = so.get("xa_them", 0.0)
	match str(so.hinh):
		"dau_chan": _dau_chan()
		"vet_don": _vet_don()
		"luoi": _luoi()
		"nguoi": _nguoi()
		"goi_giay": _ve_nho(["..kkkkkk..", ".kaaaaaak.", "kaabbbbaak", "kabddddbak", "kaabbbbaak", "kaaaaaaaak", ".kkkkkkkk."])
		"bep_lanh": _ve_nho(["..........nn..........", "....n.....nmn....n....", "....nmn...nmn...nmn...", ".....nmn..nmn..nmn....", "......nmn.nmn.nmn.....", ".......nmnnmnnmn......", "..ggg...nmnnmnn...ggg.", ".gGGGg.nmmnnmmnn.gGGGg", "gGGGGGgwwnnnnnwwgGGGGg", "gGGGGgwwwwwwwwwwwgGGGg", ".gggGGGgwwwwwwwgGGGgg.", "...gGGGGGgwwwgGGGGGg..", "....ggGGgggggggGGgg...", "......ggg.....ggg....."])
		"manh_ao": _ve_nho(["....rr................", "...ruur..rrrr.........", "...ruuurruuuurr.......", "..ruuuuuuuuvuuurr.....", "..ruuvuuuuuvvuuuur....", ".ruuuvvuuuuuvuuuuur...", ".ruuuuvuuuuuvvuuuuur..", "ruuuuuvvuuuuuvuuuur...", ".rruuuuvuuvuuuuuur....", "...ruuuuuuvvuuuuuur...", "....ruu.uuuvuuu.uuur..", ".....r...ruuur...rur..", "..........rr......r..."])
		"so_sach": _ve_nho(["............", ".kkkkkkkkkk.", "kaaaakkaaaak", "kabbakkabbak", "kaaaakkaaaak", "kabbakkadaak", "kaaaakkaaaak", ".kkkkkkkkkk."])
		"tui_tien": _ve_nho(["......nn............", ".....nmmn...........", "....nmmmmn..........", "....nrrrrn..........", "...nmmmmmmn.........", "..nmmbmmbmmn........", "..nmmmmmmmmn..oo....", "..nmbmmmmbmn.oyyo.oo", "...nmmmmmmnooyyooyyo", "....nnnnnnoyyooyyoo.", "..........ooo.ooo..."])
		"nua_banh": _ve_nho(["kkkkkk....", "kccccck...", "kccecccke.", "kcccecccek", "kccccccckk", ".kkkkkkk.."])


func bam_e(_nguoi: Node3D) -> void:
	if so.get("tung_tuyet", false) and _nguoi.get("tran"):
		_nguoi.tran.bui(global_position + Vector3(0, 0.6, 0.2))
	hoi.mo_thoai(self, {"ten": NV.TUYEN[NV.bo()].TEN, "cd": "@" + NV.bo(), "goc": {"loi": so.loi, "chon": [], "sau": "nv:vat"}})


## Xem rồi: vẫn để đó nhưng thôi mời bấm E.
func tat() -> void:
	if is_in_group("nguoi_cho"):
		remove_from_group("nguoi_cho")


func _luoi() -> void:
	var m := MeshInstance3D.new()
	m.mesh = load(so.luoi)
	var chat := get_tree().current_scene.get_node_or_null(str(so.get("chat", "")))
	if so.has("bang"):
		m.material_override = chat_lieu(so.bang)
	elif chat is MeshInstance3D:
		m.material_override = chat.material_override
	m.rotation_degrees = so.get("xoay", Vector3.ZERO)
	m.scale = Vector3.ONE * float(so.get("to", 1.0))
	add_child(m)
	if so.get("lua", false):
		var a := Image.create(12, 26, false, Image.FORMAT_RGBA8)
		for y in 26:
			for x in 12:
				var giua := 5.0 + sin(y * 0.42) * 2.0
				if absf(x - giua) < (2.6 if y < 5 else 1.7) or absf(x - (giua + 3.2 - y * 0.05)) < 1.0 and y > 4 and y < 20:
					a.set_pixel(x, y, Color8(70, 190, 150) if x < giua + 0.5 else Color8(40, 140, 116))
		var s := _hinh(ImageTexture.create_from_image(a))
		s.position = Vector3(0.12, 1.5, 0.35)
	if so.get("vang", false):
		var d := OmniLight3D.new()
		d.light_color = Color(1.0, 0.78, 0.36)
		d.light_energy = 2.2
		d.omni_range = 4.5
		d.position = Vector3(0, 1.4, 0.8)
		add_child(d)


## Vật liệu cho mô hình mượn của bản đồ khác: sao một vật liệu có sẵn ở đây rồi thay bảng màu.
static func chat_lieu(bang: String) -> Material:
	for v in (Engine.get_main_loop() as SceneTree).current_scene.get_node("VatThe").get_children():
		var h := v.get_node_or_null("Hinh") as MeshInstance3D
		if h and h.material_override is ShaderMaterial and h.material_override.get_shader_parameter("anh") != null:
			var c: ShaderMaterial = h.material_override.duplicate()
			c.set_shader_parameter("anh", load(bang))
			return c
	var t := StandardMaterial3D.new()
	t.albedo_texture = load(bang)
	t.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	return t


func _nguoi() -> void:
	var a: String = so.anh
	var choi := a.begins_with("@")
	var goc := "res://nhan_vat/%s_di_chuyen" % a.substr(1) if choi else "res://canh/nguoi/" + a
	var s := Sprite3D.new()
	s.texture = load(goc + ".png")
	s.vframes = 9 if choi else s.texture.get_height() / 160
	s.hframes = s.texture.get_width() / (s.texture.get_height() / s.vframes)
	s.frame = int(so.get("hang", 1)) * s.hframes
	s.pixel_size = DIEM
	s.flip_h = so.get("lat", false)
	var ti := 1.0 if choi else 0.68
	s.scale = Vector3(0.88, 1.05, 1.0) * ti
	s.position.y = 1.41 if choi else 60.0 * DIEM * 1.05 * ti
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	var vl := ShaderMaterial.new()
	vl.shader = DUNG_HINH.SHADER
	vl.set_shader_parameter("anh", s.texture)
	vl.set_shader_parameter("khoi", load(goc + "_khoi.png"))
	vl.set_shader_parameter("lat", -1.0 if s.flip_h else 1.0)
	if so.get("bong", false):
		vl.set_shader_parameter("bong", 0.62)
		vl.set_shader_parameter("bong_mau", Color(1.0, 0.72, 0.25))
	if so.get("nam", false):
		s.rotation_degrees.z = 88.0 if not s.flip_h else -88.0
		s.position.y = 0.5
	s.material_override = vl
	add_child(s)


func _hinh(t: Texture2D) -> Sprite3D:
	var s := Sprite3D.new()
	s.texture = t
	s.pixel_size = DIEM
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.shaded = true
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	add_child(s)
	return s


func _ve_nho(hang: Array) -> void:
	var mau := {"o": Color8(150, 98, 30), "y": Color8(244, 200, 84), "k": Color8(74, 50, 36), "a": Color8(214, 188, 142), "b": Color8(180, 148, 104), "d": Color8(168, 52, 44), "c": Color8(240, 214, 150), "e": Color8(150, 74, 40),
		"n": Color8(66, 42, 30), "m": Color8(118, 80, 54), "g": Color8(96, 100, 114), "G": Color8(140, 146, 162), "w": Color8(226, 234, 246), "u": Color8(34, 28, 40), "v": Color8(58, 48, 66), "r": Color8(150, 32, 44)}
	var a := Image.create(hang[0].length(), hang.size(), false, Image.FORMAT_RGBA8)
	for y in hang.size():
		for x in hang[y].length():
			if mau.has(hang[y][x]):
				a.set_pixel(x, y, mau[hang[y][x]])
	var s := _hinh(ImageTexture.create_from_image(a))
	s.position.y = hang.size() * DIEM * 0.5 + 0.06
	s.scale = Vector3.ONE * 1.6


func _vet_don() -> void:
	var a := Image.create(96, 64, false, Image.FORMAT_RGBA8)
	var mau: Color = so.get("mau", Color(0.10, 0.13, 0.17))
	for y in 64:
		for x in 96:
			var v := Vector2(x - 47.5, (y - 31.5) * 1.5)
			var r := v.length()
			var co_vet := false
			if so.get("xoan", true):
				co_vet = r < 5.0 or (r < 44.0 and absf(wrapf(v.angle() * 3.0 - r * 0.16, -PI, PI)) < 0.62 - r * 0.009)
			else:
				co_vet = absf(v.x + v.y * 0.5) < 40.0 and absf(v.y + v.x * 0.12) < 3.4 * (1.0 - absf(v.x) / 46.0)
			if co_vet:
				a.set_pixel(x, y, Color(mau, 0.92) if (x + y) % 5 > 0 else Color(mau.lightened(0.25), 0.9))
	var s := Sprite3D.new()
	s.texture = ImageTexture.create_from_image(a)
	s.axis = Vector3.AXIS_Y
	s.pixel_size = DIEM
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.shaded = true
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	s.position.y = 0.05
	add_child(s)


## Nhiều hàng dấu chân dẫm quanh một khoảng tuyết bẹp.
func _dau_chan() -> void:
	var a := Image.create(120, 84, false, Image.FORMAT_RGBA8)
	var r := RandomNumberGenerator.new()
	r.seed = 7
	for i in 46:
		var g := r.randf() * TAU
		var p := Vector2(60, 42) + Vector2(cos(g) * 50.0, sin(g) * 34.0) * sqrt(r.randf())
		var h := g + PI * 0.5 + r.randf_range(-0.5, 0.5)
		for b in 2:                             # một bước: hai bàn chân so le
			var q := p + Vector2(cos(h), sin(h)) * 5.0 * b + Vector2(-sin(h), cos(h)) * (2.0 if b == 0 else -2.0)
			for y in range(-3, 4):
				for x in range(-2, 3):
					var v := Vector2(x, y).rotated(-h - PI * 0.5)
					if absf(v.x) <= 1.1 and absf(v.y) <= 2.6:
						var o := Vector2i(q) + Vector2i(x, y)
						if Rect2i(0, 0, 120, 84).has_point(o):
							a.set_pixelv(o, Color(0.36, 0.44, 0.58, 0.85) if v.y > -1.5 else Color(0.26, 0.33, 0.47, 0.9))
	var s := Sprite3D.new()
	s.texture = ImageTexture.create_from_image(a)
	s.axis = Vector3.AXIS_Y
	s.pixel_size = DIEM
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	s.shaded = true
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	s.position.y = 0.04
	add_child(s)
