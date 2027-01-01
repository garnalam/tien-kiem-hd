extends Control
## Màn chọn nhân vật (14/12/2026), theo bản phác gen_ai/dau_vao/ui/chon_nhan_vat_1.png.
## Trái: 5 hệ. Giữa: nhân vật đứng trên bệ đá (phóng x3, cử động), chọn nam/nữ. Dưới: 2 phái của hệ.
## Phải: bảng thông tin (tên phái, vũ khí, lời tả, 4 chỉ số, phím chiêu). Nút "Chọn" vào game với nhân vật đã chọn.
## Phím: W/S hoặc lên/xuống đổi hệ, A/D hoặc trái/phải đổi phái, Tab đổi nam/nữ, Enter chọn. Chuột bấm được mọi thứ.
## Đồ: nền + ấn + thẻ do PixelLab vẽ (tools/ui_chon_nv.py), khung/nút từ bộ khung ui/bo_khung.

const HE := [
	{ten = "Kim", an = "an_kim", mau = Color(1.0, 0.85, 0.35), phai = [
		{ten = "Thương Khách", vk = "Trường Thương", nam = "kim_giao", nu = "kim_giao_nu", chi = [3, 3, 2, 3],
			ta = "Thương pháp dũng mãnh, công thủ cân bằng, xung phong phá trận, trấn giữ tiền tuyến."},
		{ten = "Kiếm Khách", vk = "Phi Kiếm", nam = "kim_kiem_nam", nu = "kim_kiem", chi = [3, 2, 3, 4],
			ta = "Điều khiển phi kiếm từ xa, kiếm trận xoay quanh thân, sấm sét giáng xuống kẻ địch."}]},
	{ten = "Mộc", an = "an_moc", mau = Color(0.5, 0.95, 0.4), phai = [
		{ten = "Cung Thủ", vk = "Trường Cung", nam = "moc_cung", nu = "moc_cung_nu", chi = [3, 1, 3, 4],
			ta = "Bắn tên xuyên rừng, đánh từ thật xa, dây leo trói chân kẻ địch lại gần."},
		{ten = "Côn Khách", vk = "Mộc Côn", nam = "moc_gay_nam", nu = "moc_gay", chi = [2, 3, 3, 2],
			ta = "Côn pháp dẻo dai như cành liễu, quét rộng một vùng, gọi rễ cây trồi lên."}]},
	{ten = "Thủy", an = "an_thuy", mau = Color(0.45, 0.75, 1.0), phai = [
		{ten = "Pháp Trượng", vk = "Thủy Trượng", nam = "thuy_truong", nu = "thuy_truong_nu", chi = [2, 3, 2, 3],
			ta = "Trượng gọi sóng nước, đánh tầm rộng, nhốt địch trong bong bóng nước."},
		{ten = "Phiến Khách", vk = "Băng Phiến", nam = "thuy_quat_nam", nu = "thuy_quat", chi = [3, 2, 4, 3],
			ta = "Vẩy quạt mềm mại như múa, gọi lốc băng làm chậm kẻ địch."}]},
	{ten = "Hỏa", an = "an_hoa", mau = Color(1.0, 0.5, 0.25), phai = [
		{ten = "Đao Khách", vk = "Đại Đao", nam = "hoa_dai_dao", nu = "hoa_dai_dao_nu", chi = [4, 3, 1, 2],
			ta = "Đại đao nặng nề, mỗi nhát chém bùng lửa, càng đánh càng cuồng nộ."},
		{ten = "Phi Tiêu Khách", vk = "Tứ Diệp Tiêu", nam = "hoa_tieu4_nam", nu = "hoa_tieu4", chi = [3, 1, 4, 4],
			ta = "Phi tiêu bốn cánh rực lửa, ra tay nhanh như chớp, đánh từ xa."}]},
	{ten = "Thổ", an = "an_tho", mau = Color(0.85, 0.62, 0.35), phai = [
		{ten = "Phủ Khách", vk = "Cự Phủ", nam = "tho_riu", nu = "tho_riu_nu", chi = [4, 4, 1, 1],
			ta = "Rìu lớn bổ đất, đá trồi gây choáng, vững chắc như núi."},
		{ten = "Cầm Sư", vk = "Đàn Tranh", nam = "tho_dan_nam", nu = "tho_dan_nu", chi = [3, 2, 2, 4],
			ta = "Gảy đàn tranh, sóng âm đánh xa, rung chuyển cả mặt đất."}]},
]
const CHU := preload("res://ui/phong_chu/chu.gd")
const TEN_CHI := ["Công", "Thủ", "Tốc", "Tầm"]
const VANG := Color(1.0, 0.86, 0.5)
const KEM := Color(0.98, 0.93, 0.82)
const NAU := Color(0.32, 0.14, 0.08)
const VIEN := Color(0.12, 0.04, 0.03)

var he := 0
var phai := 0
var nu := false
var gio := 0.0
var tx := {}
var hop := {}
var nen: TextureRect
var vl_nen: ShaderMaterial
var hinh: AnimatedSprite2D
var co_nv := 3.0                    # cỡ hiện của người đang chọn (3 x CO_NGUOI)
var the_hinh: Array[AnimatedSprite2D] = []
var hat: CPUParticles2D
var man_den: ColorRect
var vao := 0.0                      # 0..1 các khung trượt vào lúc mở màn
var doi := 0.0                      # loé khi đổi nhân vật
var chi_hien := [0.0, 0.0, 0.0, 0.0]
var o_bam := {}                     # vùng bấm chuột: tên -> Rect2
var dang_di := false
var thu_phim := ""                  # ô đang rê chuột
# Nhân vật trên bệ: xoay 4 hướng, đi, chạy, ra đòn (lấy đúng bộ đòn trong game).
const CHAN := Vector2(640, 532)     # chỗ chân đứng giữa bệ đá (nền đại điện, bệ ở 320,267 x2)
const VONG := ["xuong", "trai", "len", "phai"]   # thứ tự xoay
const LICH := [["danh", "k"], ["dung", 1.4], ["xoay", "trai"], ["di", 1.5], ["xoay", "len"], ["dung", 0.8],
	["xoay", "phai"], ["chay", 1.4], ["danh", "j"], ["xoay", "xuong"], ["danh", "j"], ["dung", 2.2]]
var NV: Dictionary                  # hằng số của nhan_vat.gd: BO_HINH, CO_NGUOI, CO_DI
var danh: Sprite2D                  # hình ra đòn (ảnh combo 150x150)
var vet: Sprite2D                   # vệt chém đi kèm
var cb: Dictionary                  # bộ đòn của nhân vật đang xem
var huong := "xuong"
var dich := "xuong"                 # hướng đang xoay tới
var lam := "dung"                   # dung / di / chay / danh
var t_xoay := 0.0
var hang_danh: Array = []
var k_danh := 0
var t_danh := 0.0
var viec: Array = []                # lịch tự diễn
var t_viec := 0.0
var ranh := 99.0                    # giây từ lần người chơi chạm vào nhân vật
var keo := 0.0


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	texture_filter = TEXTURE_FILTER_NEAREST
	for n in ["an_kim", "an_moc", "an_thuy", "an_hoa", "an_tho", "the", "nut_gioi"]:
		tx[n] = load("res://ui/chon_nv/%s.png" % n)
	for n in ["nut_nut", "nut_hover", "nut_pressed", "khung_lon", "thanh_kiem_khi", "bang_cuon", "gach_ngang"]:
		tx[n] = load("res://ui/bo_khung/%s.png" % n)
	for n in ["bien_ten", "bt_j_chem", "bt_k_kiem", "bt_l_luot", "bt_n_ngua"]:
		tx[n] = load("res://ui/hud/%s.png" % n)
	hop.nut = _hop(tx.nut_nut, 14, 14, 10, 10)
	hop.nut_sang = _hop(tx.nut_hover, 14, 14, 10, 10)
	hop.nut_bam = _hop(tx.nut_pressed, 14, 14, 10, 10)
	hop.khung = _hop(tx.khung_lon, 40, 40, 44, 26)
	hop.cuon = _hop(tx.bang_cuon, 30, 30, 14, 14)
	hop.bien = _hop(tx.bien_ten, 26, 26, 8, 8)
	if ChuyenCanh.bo_hinh != "":
		_tim(ChuyenCanh.bo_hinh)
	nen = TextureRect.new()
	nen.texture = load("res://ui/chon_nv/nen.png")
	nen.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	nen.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	nen.set_anchors_preset(Control.PRESET_FULL_RECT)
	nen.mouse_filter = Control.MOUSE_FILTER_IGNORE
	vl_nen = ShaderMaterial.new()
	vl_nen.shader = load("res://ui/chon_nv/nen.gdshader")
	nen.material = vl_nen
	nen.show_behind_parent = true      # khung UI (vẽ ở _draw) nằm trên nền
	add_child(nen)
	_tao_hoa()
	hat = CPUParticles2D.new()
	hat.amount = 40
	hat.lifetime = 2.2
	hat.position = CHAN
	hat.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	hat.emission_rect_extents = Vector2(200, 30)
	hat.direction = Vector2(0, -1)
	hat.spread = 8.0
	hat.gravity = Vector2.ZERO
	hat.initial_velocity_min = 30.0
	hat.initial_velocity_max = 70.0
	hat.scale_amount_min = 1.0
	hat.scale_amount_max = 2.5
	hat.texture = _cham()
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	hat.material = m
	hat.show_behind_parent = true
	add_child(hat)
	NV = load("res://nhan_vat/nhan_vat.gd").get_script_constant_map()
	hinh = AnimatedSprite2D.new()
	hinh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	hinh.scale = Vector2(3, 3)
	hinh.position = CHAN
	hinh.offset = Vector2(0, -32)       # chân cách tâm ô 32 điểm ảnh
	add_child(hinh)
	danh = Sprite2D.new()
	danh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	danh.position = CHAN
	danh.offset = Vector2(0, -37)       # ô 150: chân ở (75, 112)
	danh.visible = false
	add_child(danh)
	vet = Sprite2D.new()
	vet.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	vet.position = CHAN
	vet.offset = Vector2(0, -37)
	vet.visible = false
	var mv := CanvasItemMaterial.new()
	mv.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	vet.material = mv
	add_child(vet)
	for i in 2:
		# nhân vật trong thẻ: cắt gọn trong lòng thẻ
		var cat := Control.new()
		cat.clip_contents = true
		cat.mouse_filter = Control.MOUSE_FILTER_IGNORE
		cat.size = Vector2(89, 106)
		add_child(cat)
		var s := AnimatedSprite2D.new()
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		s.position = Vector2(44, 104)    # chân sát trên biển tên
		s.offset = Vector2(0, -32)
		s.scale = Vector2(1.25, 1.25)
		cat.add_child(s)
		the_hinh.append(s)
	man_den = ColorRect.new()
	man_den.color = Color.BLACK
	man_den.mouse_filter = Control.MOUSE_FILTER_IGNORE
	man_den.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(man_den)
	_doi_nv(false)
	create_tween().tween_property(man_den, "color:a", 0.0, 0.8)
	create_tween().tween_property(self, "vao", 1.0, 1.1).set_delay(0.2).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)


func _hop(t: Texture2D, l: int, r: int, tr: int, d: int) -> StyleBoxTexture:
	var s := StyleBoxTexture.new()
	s.texture = t
	s.texture_margin_left = l
	s.texture_margin_right = r
	s.texture_margin_top = tr
	s.texture_margin_bottom = d
	return s


func _cham() -> GradientTexture2D:
	var t := GradientTexture2D.new()
	t.width = 8
	t.height = 8
	t.fill = GradientTexture2D.FILL_RADIAL
	t.fill_from = Vector2(0.5, 0.5)
	t.fill_to = Vector2(1.0, 0.5)
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1))
	g.set_color(1, Color(1, 1, 1, 0))
	t.gradient = g
	return t


func _tao_hoa() -> void:
	# bụi vàng lơ lửng trong ánh nến / ánh trăng của đại điện
	for i in 2:
		var h := CPUParticles2D.new()
		h.texture = _cham()
		h.amount = [26, 18][i]
		h.lifetime = 9.0
		h.preprocess = 9.0
		h.position = [Vector2(640, 400), Vector2(640, 250)][i]
		h.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
		h.emission_rect_extents = [Vector2(600, 300), Vector2(180, 170)][i]
		h.direction = Vector2(0.3, -1)
		h.spread = 40.0
		h.gravity = Vector2.ZERO
		h.initial_velocity_min = 4.0
		h.initial_velocity_max = 14.0
		h.scale_amount_min = 0.25
		h.scale_amount_max = 0.6
		h.color = [Color(1.0, 0.75, 0.4, 0.8), Color(0.7, 0.8, 1.0, 0.7)][i]
		var g := Gradient.new()
		g.set_color(0, Color(1, 1, 1, 0))
		g.add_point(0.3, Color(1, 1, 1, 1))
		g.add_point(0.7, Color(1, 1, 1, 0.6))
		g.set_color(g.get_point_count() - 1, Color(1, 1, 1, 0))
		h.color_ramp = g
		var m := CanvasItemMaterial.new()
		m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		h.material = m
		h.show_behind_parent = true
		add_child(h)


func _tim(bo: String) -> void:
	for i in HE.size():
		for j in 2:
			if HE[i].phai[j].nam == bo or HE[i].phai[j].nu == bo:
				he = i
				phai = j
				nu = HE[i].phai[j].nu == bo


func _bo() -> String:
	var p: Dictionary = HE[he].phai[phai]
	return p.nu if nu else p.nam


## Cắt ảnh đi/đứng/chạy 9 hàng như trong game: dung_len, dung_xuong, dung_trai, di_..., chay_...
func _khung(bo: String) -> SpriteFrames:
	var anh: Texture2D = load("res://nhan_vat/%s_di_chuyen.png" % bo)
	var o: int = anh.get_height() / 9
	var so: int = anh.get_width() / o
	var f := SpriteFrames.new()
	f.remove_animation("default")
	for k in 3:
		for h in 3:
			var ten: String = ["dung", "di", "chay"][k] + "_" + ["len", "xuong", "trai"][h]
			f.add_animation(ten)
			f.set_animation_speed(ten, [6.0, 12.0, 17.0][k] * so / 8.0)
			for i in so:
				var a := AtlasTexture.new()
				a.atlas = anh
				a.region = Rect2(i * o, (k * 3 + h) * o, o, o)
				f.add_frame(ten, a)
	return f


func _nap_danh(bo: String) -> void:
	var ten: String = NV.BO_HINH[bo][2]
	cb = load("res://chien_dau/%s.gd" % ten).get_script_constant_map()
	danh.texture = load("res://chien_dau/%s.png" % ten)
	danh.hframes = cb.COT
	danh.vframes = cb.HANG
	var p_vet := "res://chien_dau/%s_vet.png" % ten
	vet.texture = load(p_vet if ResourceLoader.exists(p_vet) else "res://chien_dau/combo_vet.png")
	vet.hframes = cb.COT
	vet.vframes = cb.HANG_VET
	vet.modulate = cb.get("MAU", Color(0.25, 0.75, 1.3))
	# trong game hình đòn phóng theo CO_NGUOI, hình đi theo CO_DI: giữ đúng tỉ lệ đó
	var cn: float = NV.CO_NGUOI.get(bo, 1.0)
	var cd: float = NV.CO_DI.get(bo, cn)
	co_nv = 3.0 * cd      # cỡ hiện của người đang chọn: ai cũng cao như nhau, đúng như trong game
	hinh.scale = Vector2(co_nv, co_nv)
	danh.scale = Vector2(3, 3) * cn
	vet.scale = danh.scale


func _dat_hinh() -> void:
	var h := "trai" if huong == "phai" else huong
	var ten := ("dung" if lam == "danh" else lam) + "_" + h
	if hinh.animation != ten:
		var k := hinh.frame
		hinh.play(ten)
		hinh.frame = k
	hinh.flip_h = huong == "phai"


func _ra_don(loai: String) -> void:
	var goc := 0 if huong in ["trai", "phai"] else (3 if huong == "xuong" else 6)
	if loai == "j":
		hang_danh = [goc, goc + 1, goc + 2]
	else:
		hang_danh = [9 + goc / 3]
	hang_danh = hang_danh.filter(func(h): return h < cb.DON.size())
	if hang_danh.is_empty():
		return
	lam = "danh"
	k_danh = 0
	t_danh = 0.0
	hinh.visible = false
	danh.visible = true
	danh.flip_h = huong == "phai"
	vet.flip_h = danh.flip_h
	_khung_danh()


func _khung_danh() -> void:
	var h: int = hang_danh[0]
	danh.frame = h * cb.COT + k_danh
	var co_vet: bool = h < cb.HANG_VET and cb.DON[h].vet[k_danh]
	vet.visible = co_vet
	if co_vet:
		vet.frame = h * cb.COT + k_danh


func _xoay(buoc: int) -> void:
	dich = VONG[wrapi(VONG.find(dich) + buoc, 0, 4)]


func _cham_tay() -> void:
	ranh = 0.0
	viec.clear()
	if lam in ["di", "chay"]:
		lam = "dung"


func _doi_nv(loe := true) -> void:
	var mau: Color = HE[he].mau
	vl_nen.set_shader_parameter("mau_he", Vector3(mau.r, mau.g, mau.b))
	hat.color = mau
	hinh.sprite_frames = _khung(_bo())
	_nap_danh(_bo())
	huong = "xuong"
	dich = "xuong"
	lam = "dung"
	hang_danh.clear()
	hinh.visible = true
	danh.visible = false
	vet.visible = false
	hinh.play("dung_xuong")
	hinh.flip_h = false
	# đổi nhân vật thì diễn lại từ đầu
	viec = LICH.duplicate(true)
	t_viec = 0.45
	ranh = 99.0
	for j in 2:
		var p: Dictionary = HE[he].phai[j]
		var s := the_hinh[j]
		var bo: String = p.nu if nu else p.nam
		s.sprite_frames = _khung(bo)
		s.scale = Vector2(1.25, 1.25) * NV.CO_DI.get(bo, NV.CO_NGUOI.get(bo, 1.0))
		s.play("dung_xuong")
		s.frame = j * 2
	if loe:
		doi = 1.0
		hinh.scale = Vector2(3.4, 2.6) * co_nv / 3.0
		var tw := create_tween()
		tw.tween_property(hinh, "scale", Vector2(co_nv, co_nv), 0.35).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
		hat.restart()
	for i in 4:
		chi_hien[i] = 0.0


func _process(delta: float) -> void:
	gio += delta
	doi = maxf(doi - delta * 1.8, 0.0)
	vl_nen.set_shader_parameter("doi", doi)
	var p: Dictionary = HE[he].phai[phai]
	for i in 4:
		chi_hien[i] = move_toward(chi_hien[i], float(p.chi[i]), delta * 6.0)
	hinh.modulate = Color(1, 1, 1).lerp(Color(1.6, 1.6, 1.6), doi * 0.6)
	danh.modulate = hinh.modulate
	_dien(delta)
	# hai thẻ phái ở dưới
	for j in 2:
		var r := _o_the(j)
		the_hinh[j].get_parent().position = r.position + Vector2(6, 6)
		the_hinh[j].modulate = Color.WHITE if j == phai else Color(0.6, 0.6, 0.65)
	queue_redraw()


## Nhân vật tự diễn theo LICH (người chơi chạm vào thì thôi, 8 giây sau diễn lại).
func _dien(delta: float) -> void:
	ranh += delta
	if lam == "danh":
		t_danh += delta
		var h: int = hang_danh[0]
		var gio_k: Array = cb.DON[h].gio
		if t_danh >= gio_k[k_danh] * 1.2:
			t_danh = 0.0
			k_danh += 1
			if k_danh >= gio_k.size():
				k_danh = 0
				hang_danh.pop_front()
				if hang_danh.is_empty():
					lam = "dung"
					danh.visible = false
					vet.visible = false
					hinh.visible = true
					_dat_hinh()
					return
			_khung_danh()
		return
	if huong != dich:
		t_xoay -= delta
		if t_xoay <= 0.0:
			# xoay từng nấc 90 độ theo chiều gần nhất
			var a := VONG.find(huong)
			var b := VONG.find(dich)
			huong = VONG[wrapi(a + (1 if wrapi(b - a, 0, 4) <= 2 else -1), 0, 4)]
			t_xoay = 0.12
			_dat_hinh()
		return
	if viec.is_empty() and ranh > 8.0:
		viec = LICH.duplicate(true)
	if viec.is_empty() or ranh < 8.0:
		return
	t_viec -= delta
	if t_viec > 0.0:
		return
	var v: Array = viec.pop_front()
	match v[0]:
		"dung", "di", "chay":
			lam = v[0]
			t_viec = v[1]
			_dat_hinh()
		"xoay":
			lam = "dung"
			dich = v[1]
			t_viec = 0.0
			_dat_hinh()
		"danh":
			_ra_don(v[1])
			t_viec = 0.15


func _o_nguoi() -> Rect2:
	return Rect2(CHAN - Vector2(110, 270), Vector2(220, 280))


func _o_the(j: int) -> Rect2:
	# hai thẻ phái nằm dưới bảng thông tin bên phải
	return Rect2(Vector2(942 + j * 120 + (1.0 - vao) * 440.0, 528), Vector2(101, 136))


# ---------------------------------------------------------------- vẽ

func _draw() -> void:
	o_bam.clear()
	var lx := (1.0 - vao) * -260.0
	# tiêu đề
	draw_style_box(hop.cuon, Rect2(Vector2(28 + lx, 22), Vector2(300, 60)))
	_chu(Vector2(28 + lx, 62), "Chọn Nhân Vật", 26, NAU, 300, 0)
	# 5 hệ bên trái
	for i in HE.size():
		var chon := i == he
		var x := 48.0 + lx * (1.0 + i * 0.15) + (10.0 if chon else 0.0)
		var r := Rect2(Vector2(x + 24, 112 + i * 74), Vector2(196, 54))
		var hb: StyleBoxTexture = hop.nut_sang if chon or thu_phim == "he%d" % i else hop.nut
		if chon:
			var a := 0.35 + 0.2 * sin(gio * 4.0)
			draw_rect(r.grow(3), Color(HE[i].mau, a), false, 2.0)
		draw_style_box(hb, r)
		var an: Texture2D = tx[HE[i].an]
		var s := 1.0 + (0.06 * sin(gio * 3.0) if chon else 0.0)
		var c := Vector2(x + 24, r.get_center().y)
		draw_set_transform(c, 0.0, Vector2(s, s))
		draw_texture(an, -an.get_size() / 2.0)
		draw_set_transform(Vector2.ZERO)
		_chu(Vector2(r.position.x + 40, r.position.y + 36), HE[i].ten, 24, KEM if chon else Color(0.85, 0.78, 0.7), r.size.x - 40, 2)
		o_bam["he%d" % i] = r
	# ấn hệ lơ lửng trên vòng sáng
	var an2: Texture2D = tx[HE[he].an]
	var y := 150.0 + sin(gio * 1.5) * 6.0      # lơ lửng giữa cửa trăng
	draw_circle(Vector2(CHAN.x, y), 40 + 4 * sin(gio * 2.0), Color(HE[he].mau, 0.18 + doi * 0.3))
	draw_texture(an2, Vector2(CHAN.x, y) - an2.get_size() / 2.0)
	# nam / nữ
	var g := Rect2(Vector2(CHAN.x - 70, 608 + (1.0 - vao) * 120.0), Vector2(141, 42))
	draw_texture(tx.nut_gioi, g.position)
	var nua := Rect2(g.position + Vector2(5 + (70 if nu else 0), 5), Vector2(62, 32))
	draw_rect(nua, Color(1, 0.85, 0.45, 0.25 + 0.1 * sin(gio * 4.0)))
	_chu(Vector2(g.position.x, g.position.y + 28), "Nam", 24, KEM if not nu else Color(0.75, 0.68, 0.6), 72, 0)
	_chu(Vector2(g.position.x + 70, g.position.y + 28), "Nữ", 24, KEM if nu else Color(0.75, 0.68, 0.6), 72, 0)
	o_bam["nam"] = Rect2(g.position, Vector2(70, 42))
	o_bam["nu"] = Rect2(g.position + Vector2(70, 0), Vector2(71, 42))
	# 2 thẻ phái
	for j in 2:
		var r := _o_the(j)
		if j == phai:
			draw_rect(r.grow(4), Color(1, 0.85, 0.4, 0.4 + 0.3 * sin(gio * 4.0)), false, 3.0)
		draw_texture(tx.the, r.position)
		_chu(Vector2(r.position.x + 4, r.position.y + 130), HE[he].phai[j].ten, 12, KEM if j == phai else Color(0.8, 0.72, 0.62), 93, 0)
		o_bam["phai%d" % j] = r
	# nút Chọn
	var cy := 658.0 + (1.0 - vao) * 120.0
	var nc := Rect2(Vector2(CHAN.x - 105, cy), Vector2(210, 54))
	var nhip := 1.0 + 0.03 * sin(gio * 3.5)
	var nc2 := Rect2(nc.get_center() - nc.size * nhip / 2.0, nc.size * nhip)
	draw_style_box(hop.nut_sang if thu_phim == "chon" else hop.nut, nc2)
	_chu(Vector2(nc.position.x, nc.position.y + 37), "Chọn", 28, KEM, nc.size.x, 0)
	o_bam["chon"] = nc
	draw_texture(tx.gach_ngang, Vector2(nc.position.x - 262, cy + 18))
	draw_texture(tx.gach_ngang, Vector2(nc.end.x + 6, cy + 18))
	_ve_bang(Vector2(846 + (1.0 - vao) * 440.0, 40))


func _ve_bang(o: Vector2) -> void:
	var p: Dictionary = HE[he].phai[phai]
	var r := Rect2(o, Vector2(412, 470))
	draw_style_box(hop.khung, r)
	draw_style_box(hop.bien, Rect2(o + Vector2(86, 56), Vector2(240, 34)))
	_chu(Vector2(o.x + 86, o.y + 81), p.ten, 24, KEM, 240, 0)
	_chu(Vector2(o.x + 30, o.y + 128), "Vũ khí: " + p.vk, 24, NAU, 352, 0)
	draw_texture(tx.gach_ngang, Vector2(o.x + 78, o.y + 142))
	_doan(Vector2(o.x + 36, o.y + 182), p.ta, 24, NAU, 340)
	draw_texture(tx.gach_ngang, Vector2(o.x + 78, o.y + 292))
	var bien := [[15, 74], [77, 134], [137, 194], [197, 254]]
	for i in 4:
		var y := o.y + 326 + i * 31
		_chu(Vector2(o.x + 42, y + 6), TEN_CHI[i], 24, NAU, 60, 1)
		var bp := Vector2(o.x + 106, y - 14)
		draw_texture(tx.thanh_kiem_khi, bp)
		var v: float = chi_hien[i]
		for k in 4:
			var t := clampf(v - k, 0.0, 1.0)
			var rr := Rect2(bp.x + bien[k][0], bp.y + 3, bien[k][1] - bien[k][0], 13)
			draw_rect(Rect2(rr.position.x + rr.size.x * t, rr.position.y, rr.size.x * (1.0 - t), rr.size.y), Color(0.2, 0.1, 0.07, 0.92))


func _doan(p: Vector2, chu: String, co: int, mau: Color, rong: float) -> void:
	var f := get_theme_default_font()
	draw_multiline_string(f, p, chu, HORIZONTAL_ALIGNMENT_CENTER, rong, CHU.co(co), -1, mau)


func _chu(p: Vector2, chu: String, co: int, mau: Color, rong: float, can := 0) -> void:
	var f := get_theme_default_font()
	var cc: HorizontalAlignment = [HORIZONTAL_ALIGNMENT_CENTER, HORIZONTAL_ALIGNMENT_LEFT, HORIZONTAL_ALIGNMENT_LEFT][can]
	var c := CHU.vua(f, chu, co, rong)
	if mau != NAU:
		draw_string_outline(f, p, chu, cc, rong, c, 6, VIEN)
	draw_string(f, p, chu, cc, rong, c, mau)


# ---------------------------------------------------------------- điều khiển

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseMotion and e.button_mask & MOUSE_BUTTON_MASK_LEFT and _o_nguoi().has_point(e.position):
		keo += e.relative.x
		if absf(keo) > 45.0:
			_cham_tay()
			_xoay(1 if keo > 0 else -1)
			keo = 0.0
	if e is InputEventMouseMotion:
		thu_phim = ""
		for k in o_bam:
			if o_bam[k].has_point(e.position):
				thu_phim = k
	if e is InputEventMouseButton and not e.pressed and e.button_index == MOUSE_BUTTON_LEFT and _o_nguoi().has_point(e.position):
		if absf(keo) < 6.0 and lam != "danh":
			_cham_tay()
			_ra_don("j")
		keo = 0.0
	if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		for k in o_bam:
			if o_bam[k].has_point(e.position):
				_bam(k)
				return


func _bam(k: String) -> void:
	if k.begins_with("he"):
		_chon_he(int(k.substr(2)))
	elif k.begins_with("phai"):
		_chon_phai(int(k.substr(4)))
	elif k == "nam" or k == "nu":
		if nu != (k == "nu"):
			nu = k == "nu"
			_doi_nv()
	elif k == "chon":
		_vao_game()


func _chon_he(i: int) -> void:
	if i != he:
		he = wrapi(i, 0, HE.size())
		phai = 0
		_doi_nv()


func _chon_phai(j: int) -> void:
	if j != phai:
		phai = wrapi(j, 0, 2)
		_doi_nv()


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo or dang_di:
		return
	match e.physical_keycode:
		KEY_W, KEY_UP: _chon_he(he - 1)
		KEY_S, KEY_DOWN: _chon_he(he + 1)
		KEY_A, KEY_LEFT: _chon_phai(phai - 1)
		KEY_D, KEY_RIGHT: _chon_phai(phai + 1)
		KEY_Q:
			_cham_tay()
			_xoay(-1)
		KEY_E:
			_cham_tay()
			_xoay(1)
		KEY_J, KEY_K:
			if lam != "danh":
				_cham_tay()
				_ra_don("j" if e.physical_keycode == KEY_J else "k")
		KEY_TAB:
			nu = not nu
			_doi_nv()
		KEY_ENTER, KEY_KP_ENTER, KEY_SPACE: _vao_game()


func _vao_game() -> void:
	if dang_di:
		return
	dang_di = true
	ChuyenCanh.bo_hinh = _bo()
	doi = 1.0
	viec.clear()
	hang_danh.clear()
	danh.visible = false
	vet.visible = false
	hinh.visible = true
	huong = "xuong"
	dich = "xuong"
	lam = "chay"
	_dat_hinh()
	var tw := create_tween()
	tw.tween_interval(0.5)
	tw.tween_property(man_den, "color:a", 1.0, 0.7)
	await tw.finished
	ChuyenCanh.ve_que()
