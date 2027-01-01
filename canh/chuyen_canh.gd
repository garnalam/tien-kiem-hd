extends CanvasLayer
## Autoload "ChuyenCanh": đổi bản đồ khi bước vào cổng (canh/cong_canh.gd).
## Màn hình tối dần -> nạp bản đồ mới -> đặt nhân vật trước cổng tương ứng -> sáng dần.

const QUE := preload("res://nhan_vat/que.gd")
const TOI := 0.35          # giây tối dần / sáng dần

var man: ColorRect
var chu: Label
var dang := false
var gio_chu := 0.0
var bo_hinh := ""         # nhân vật đang chọn (F2), giữ qua các bản đồ
var cuoi := false         # đang cưỡi ngựa
var chay_nhanh := false   # đang bật chạy nhanh (Shift)
var goc_nhin := 1         # góc nhìn máy quay đang chọn (0 gần, 1 vừa, 2 xa), giữ qua các bản đồ (canh/may_quay.gd)
var nv_mo := true         # bảng nhiệm vụ đang kéo ra hay thu vào (ui/hud/hud.gd)
# HUD (ui/hud/hud.gd) giữ qua các bản đồ
var da_den := {}          # bản đồ đã tới (đường dẫn .tscn) cho nhiệm vụ khám phá
var so_quai := 0          # yêu thú đã hạ
var tin: Array = []       # dòng tin hệ thống [chữ, màu]
var trang_bi := {}        # đồ đang mặc, theo bộ hình nhân vật: {mu, giap, ngoc, giay, dai} (trang_bi/trang_bi.gd)
var ky_nang := {}         # cây kỹ năng đã học, theo bộ hình nhân vật (ui/cay_ky_nang/cay_ky_nang.gd)


func _ready() -> void:
	layer = 100
	process_mode = Node.PROCESS_MODE_ALWAYS
	man = ColorRect.new()
	man.color = Color(0, 0, 0, 0)
	man.mouse_filter = Control.MOUSE_FILTER_IGNORE
	man.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(man)
	chu = Label.new()
	chu.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	chu.set_anchors_preset(Control.PRESET_CENTER_TOP)
	chu.offset_left = -600.0      # khung rộng, chữ canh giữa, câu dài thì xuống dòng
	chu.offset_right = 600.0
	chu.offset_top = 120.0
	chu.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	chu.add_theme_font_size_override("font_size", 24)
	chu.add_theme_color_override("font_outline_color", Color.BLACK)
	chu.add_theme_constant_override("outline_size", 6)
	chu.visible = false
	add_child(chu)


func _process(delta: float) -> void:
	if gio_chu > 0.0:
		gio_chu -= delta
		chu.modulate.a = clampf(gio_chu / 0.5, 0.0, 1.0)
		if gio_chu <= 0.0:
			chu.visible = false


## Hiện một dòng chữ giữa trên màn hình (cổng chưa mở...).
func bao(noi_dung: String, lau := 2.0) -> void:
	chu.text = noi_dung
	chu.visible = true
	gio_chu = lau


## Sang bản đồ `canh` (đường dẫn .tscn), đứng trước cổng tên `cong` ở bản đồ đó.
func di_toi(canh: String, cong: String) -> void:
	if dang:
		return
	dang = true
	var tw := create_tween()
	tw.tween_property(man, "color:a", 1.0, TOI)
	await tw.finished
	gio_chu = 0.0                    # dòng chữ của bản đồ cũ không theo sang bản đồ mới
	chu.visible = false
	var giu := _hinh_nhan_vat()      # giữ hình nhân vật lại, bản đồ mới khỏi nạp lại từ đĩa (mất vài giây)
	get_tree().change_scene_to_file(canh)
	await get_tree().process_frame
	await get_tree().process_frame
	_dat_cho(cong)
	giu.clear()
	tw = create_tween()
	tw.tween_property(man, "color:a", 0.0, TOI)
	await tw.finished
	dang = false


## Mọi ảnh nhân vật chính đang dùng (hình đi, hình đánh, hiệu ứng).
func _hinh_nhan_vat() -> Array:
	var ra := []
	var c := get_tree().current_scene
	var nv := c.get_node_or_null("NhanVat") if c else null
	if nv == null:
		return ra
	for n in nv.find_children("*", "SpriteBase3D", true, false):
		ra.append(n.get("texture"))
		ra.append(n.get("sprite_frames"))
		var vl := n.material_override as ShaderMaterial
		if vl and vl.shader:
			for u: Dictionary in vl.shader.get_shader_uniform_list():
				ra.append(vl.get_shader_parameter(u.name))
	return ra


## Tới quê của nhân vật đang chọn (nhan_vat/que.gd): lúc bắt đầu chơi, và khi hồi sinh tại nơi sinh ra (phan > 0: phần máu có lại).
func ve_que(phan := 0.0) -> void:
	if dang:
		return
	dang = true
	await _man_toi(1.0)
	var bo := bo_hinh if QUE.QUE.has(bo_hinh) else "kim_giao"
	var canh: String = QUE.cua(bo)[0]
	if get_tree().current_scene == null or get_tree().current_scene.scene_file_path != canh:
		gio_chu = 0.0
		chu.visible = false
		get_tree().change_scene_to_file(canh)
		await get_tree().process_frame
		while get_tree().current_scene == null:      # bản đồ nặng nạp lâu, chưa vào cây ngay
			await get_tree().process_frame
		await get_tree().process_frame
	var nv := get_tree().current_scene.get_node_or_null("NhanVat") as Node3D
	if nv == null:
		push_warning("ChuyenCanh: không thấy NhanVat ở " + canh)
	else:
		var o: Variant = QUE.cua(bo)[1]
		var cho := QUE.cho_dung(nv, bo)
		if o is Vector3:
			nv.global_position = cho
			nv.reset_physics_interpolation()
			_dat_may_quay(cho)
		elif o != "":
			_dat_cho(o)
		if phan > 0.0:
			nv.song_lai(cho, phan)
			_dat_may_quay(cho)
	await _man_toi(0.0)
	dang = false


## Hồi sinh cạnh bé con tên `nut` ở bản đồ `canh` (mốc 1 của Hội Nhóc).
func hoi_sinh_ben_be(canh: String, nut: String, phan: float) -> void:
	if dang:
		return
	dang = true
	await _man_toi(1.0)
	if get_tree().current_scene.scene_file_path != canh:
		gio_chu = 0.0
		chu.visible = false
		get_tree().change_scene_to_file(canh)
		await get_tree().process_frame
		while get_tree().current_scene == null:      # bản đồ nặng nạp lâu, chưa vào cây ngay
			await get_tree().process_frame
	var c := get_tree().current_scene
	var nv := c.get_node_or_null("NhanVat") as Node3D
	for i in 60:                     # đợi HUD tạo xong phần của các bé, rồi va chạm sẵn sàng, mới tìm được chỗ đứng
		if nv == null or is_instance_valid(nv.be):
			break
		await get_tree().physics_frame
	for i in 3:
		await get_tree().physics_frame
	var be := c.get_node_or_null(nut) as Node3D
	if nv == null:
		push_warning("ChuyenCanh: không thấy NhanVat ở " + canh)
	else:
		var cho: Vector3 = nv.cho_dau
		if be and is_instance_valid(nv.be):
			cho = nv.be.cho_canh(be.global_position)
		else:
			push_warning("ChuyenCanh: không thấy bé " + nut + ", đứng ở chỗ vào bản đồ")
		nv.song_lai(cho, phan)
		_dat_may_quay(cho)
		if be and is_instance_valid(nv.be):
			nv.be.chu_noi(be.global_position, nv.be._goi("Huynh ơi, dậy đi!"), Color(1.0, 0.8, 0.85))
	await _man_toi(0.0)
	dang = false


func _man_toi(a: float) -> void:
	var tw := create_tween()
	tw.tween_property(man, "color:a", a, TOI)
	await tw.finished


func _dat_may_quay(cho: Vector3) -> void:
	var cam := get_tree().current_scene.get_node_or_null("MayQuay") as Node3D
	if cam and "lech" in cam:
		cam.global_position = cho + cam.lech
		if "ngo" in cam:
			cam.ngo = Vector3.ZERO
		cam.reset_physics_interpolation()


func _dat_cho(cong: String) -> void:
	var c := get_tree().current_scene
	if c == null:
		return
	var g := c.get_node_or_null("Cong/" + cong) as Node3D
	if g == null:
		g = c.get_node_or_null(cong) as Node3D       # bến xe của Phu Xe (canh/phu_xe/tram_xe.gd)
	var nv := c.get_node_or_null("NhanVat") as Node3D
	if g == null or nv == null:
		push_warning("ChuyenCanh: không thấy cổng " + cong)
		return
	var den: Vector3 = g.global_position + g.vao
	den.y = nv.global_position.y
	nv.global_position = den
	if "huong" in nv and g.huong_vao != "":          # hình nhân vật chỉ có len/xuong/trai; phải = trái lật ngang
		nv.huong = "trai" if g.huong_vao == "phai" else g.huong_vao
		if "hinh" in nv and nv.hinh:
			nv.hinh.flip_h = g.huong_vao == "phai"
	nv.reset_physics_interpolation()
	var cam := c.get_node_or_null("MayQuay") as Node3D
	if cam and "lech" in cam:
		cam.global_position = den + cam.lech
		if "ngo" in cam:
			cam.ngo = Vector3.ZERO
		cam.reset_physics_interpolation()
	g.nghi = 0.8
