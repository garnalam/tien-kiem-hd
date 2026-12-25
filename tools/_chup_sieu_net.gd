extends SceneTree
## Chụp toàn cảnh siêu nét: chia khung hình thành n x n mảnh, chụp từng mảnh rồi ghép (n = 2, mảnh 3840x2160 cho ảnh 7680x4320).
## Lúc chụp cảnh đứng yên, tắt sương, quầng sáng và mờ xa gần (chỉ trong ảnh, không đổi map).
## Godot --path . --rendering-driver vulkan --script tools/_chup_sieu_net.gd -- <canh.tscn> <anh.png> x,y,z goc_cui fov n rong_manh [mau_troi]
var gio := 0.0
var khung: SubViewport
var may: Camera3D
var anh: Image
var n := 2
var co := Vector2i(3840, 2160)
var manh := -1
var cho := 0
var luc := 0.0
const LE := 96          # chụp dư mỗi mép rồi cắt bỏ, để chỗ ghép không lộ đường nối


func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])


func _dat_manh() -> void:
	var a := OS.get_cmdline_user_args()
	var cao := 2.0 * 0.5 * tan(deg_to_rad(float(a[4])) / 2.0)
	var rong := cao * co.x / co.y
	var i := manh % n
	var j := manh / n
	may.set_frustum(cao / n * (co.y + 2.0 * LE) / co.y, Vector2((i + 0.5) / n - 0.5, 0.5 - (j + 0.5) / n) * Vector2(rong, cao), 0.5, 300.0)
	cho = 0


func _process(delta: float) -> bool:
	gio += delta
	var a := OS.get_cmdline_user_args()
	if khung == null:
		if gio < 3.0:
			return false
		n = int(a[5])
		co = Vector2i(int(a[6]), int(a[6]) * 9 / 16)
		anh = Image.create(co.x * n, co.y * n, false, Image.FORMAT_RGB8)
		khung = SubViewport.new()
		khung.size = co + Vector2i(LE, LE) * 2
		khung.world_3d = root.world_3d
		khung.msaa_3d = Viewport.MSAA_4X
		khung.positional_shadow_atlas_size = 4096
		khung.render_target_update_mode = SubViewport.UPDATE_ALWAYS
		root.add_child(khung)
		may = Camera3D.new()
		khung.add_child(may)
		var p := a[2].split(",")
		may.position = Vector3(float(p[0]), float(p[1]), float(p[2]))
		may.rotation_degrees.x = float(a[3])
		may.attributes = CameraAttributesPractical.new()
		var we := root.find_children("*", "WorldEnvironment", true, false)
		if we:
			var e: Environment = we[0].environment.duplicate()
			e.fog_enabled = false
			e.volumetric_fog_enabled = false
			e.glow_enabled = false
			if a.size() > 7:
				e.background_mode = Environment.BG_COLOR
				e.background_color = Color(a[7])
			may.environment = e
		may.make_current()
		may.fov = float(a[4])
		may.far = 300.0
		luc = gio
		return false
	if manh < 0:                                   # nhìn cả cảnh một lúc cho lửa, bụi, lá kịp chạy rồi mới dừng hình
		if gio - luc < 3.5:
			return false
		Engine.time_scale = 0.0
		manh = 0
		_dat_manh()
		return false
	cho += 1
	if cho < 12:
		return false
	var m := khung.get_texture().get_image()
	m.convert(Image.FORMAT_RGB8)
	anh.blit_rect(m, Rect2i(Vector2i(LE, LE), co), Vector2i(manh % n, manh / n) * co)
	manh += 1
	if manh < n * n:
		_dat_manh()
		return false
	anh.save_png(a[1])
	print("XONG ", anh.get_size())
	return true
