extends CanvasLayer
## Autoload "ChuyenCanh": đổi bản đồ khi bước vào cổng (canh/cong_canh.gd).
## Màn hình tối dần -> nạp bản đồ mới -> đặt nhân vật trước cổng tương ứng -> sáng dần.

const TOI := 0.35          # giây tối dần / sáng dần

var man: ColorRect
var chu: Label
var dang := false
var gio_chu := 0.0
var bo_hinh := ""         # nhân vật đang chọn (F2), giữ qua các bản đồ
var cuoi := false         # đang cưỡi ngựa
var goc_nhin := 1         # góc nhìn máy quay đang chọn (0 gần, 1 vừa, 2 xa), giữ qua các bản đồ (canh/may_quay.gd)
var nv_mo := true         # bảng nhiệm vụ đang kéo ra hay thu vào (ui/hud/hud.gd)
# HUD (ui/hud/hud.gd) giữ qua các bản đồ
var da_den := {}          # bản đồ đã tới (đường dẫn .tscn) cho nhiệm vụ khám phá
var so_quai := 0          # yêu thú đã hạ
var tin: Array = []       # dòng tin hệ thống [chữ, màu]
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
func bao(noi_dung: String) -> void:
	chu.text = noi_dung
	chu.visible = true
	gio_chu = 2.0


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
	get_tree().change_scene_to_file(canh)
	await get_tree().process_frame
	await get_tree().process_frame
	_dat_cho(cong)
	tw = create_tween()
	tw.tween_property(man, "color:a", 0.0, TOI)
	await tw.finished
	dang = false


func _dat_cho(cong: String) -> void:
	var c := get_tree().current_scene
	if c == null:
		return
	var g := c.get_node_or_null("Cong/" + cong) as Node3D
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
