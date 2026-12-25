extends SceneTree
## Kiểm bản đồ nhỏ và tên bản đồ.
## 1. Mọi bản đồ trong canh/<vùng>/ đều có tên trong hud.gd và tên vừa biển (115 điểm ảnh).
## 2. Đi tám hướng: mũi tên phải chỉ đúng hướng đi; đứng yên giữ hướng. Lưu ảnh từng hướng.
## Godot --path . --rendering-driver vulkan --script tools/_thu_ban_do_nho.gd -- <thư mục ảnh> <canh.tscn> x,z [canh2.tscn ...]
const HUONG := [["bac", 0, -1, 0], ["dong_bac", 1, -1, 45], ["dong", 1, 0, 90], ["dong_nam", 1, 1, 135], ["nam", 0, 1, 180], ["tay_nam", -1, 1, -135], ["tay", -1, 0, -90], ["tay_bac", -1, -1, -45]]
var ra := ""
var canh: PackedStringArray = []
var cho := Vector3.ZERO
var gio := 0.0
var buoc := -1
var i_canh := 0
var loi := 0


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[0].trim_suffix("/") + "/"
	var p := a[2].split(",")
	cho = Vector3(float(p[0]), 0.1, float(p[1]))
	canh = PackedStringArray([a[1]]) + a.slice(3)
	_kiem_ten()
	change_scene_to_file(canh[0])


func _kiem_ten() -> void:
	var hud: GDScript = load("res://ui/hud/hud.gd")
	var ten: Dictionary = hud.get_script_constant_map()["TEN_BAN_DO"]
	var f: Font = ThemeDB.get_project_theme().default_font if ThemeDB.get_project_theme() else load(ProjectSettings.get_setting("gui/theme/custom_font"))
	var n := 0
	for v in ["trung_chau", "kim", "moc", "thuy", "hoa", "tho"]:
		if not DirAccess.dir_exists_absolute("res://canh/" + v):
			continue
		for d in DirAccess.get_directories_at("res://canh/" + v):
			if not FileAccess.file_exists("res://canh/%s/%s/%s.tscn" % [v, d, d]):
				continue
			n += 1
			if not ten.has(d):
				print("THIEU TEN: ", v, "/", d)
				loi += 1
			else:
				var w := f.get_string_size(ten[d], HORIZONTAL_ALIGNMENT_LEFT, -1, 12).x
				if w > 115.0:
					print("TEN DAI %d: %s" % [w, ten[d]])
					loi += 1
	print("TEN: soat %d ban do, loi %d" % [n, loi])


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _hud() -> Node:
	for c in root.find_children("*", "Control", true, false):
		if c.get_script() and c.get_script().resource_path == "res://ui/hud/hud.gd":
			return c
	return null


func _cat(ten: String) -> void:
	var im := root.get_texture().get_image()
	im.get_region(Rect2i(im.get_width() - 150, 0, 150, 160)).save_png(ra + ten + ".png")


func _process(delta: float) -> bool:
	gio += delta
	var h := _hud()
	if h == null or gio < 2.0:
		return false
	var nv: Node3D = h.nguoi
	if i_canh == 0:
		if buoc < 0:
			print("CANH %s | vung %d | bien: %s | tin: %s" % [h.ten_canh, h.vung, h.ten_ban_do(), root.get_node("ChuyenCanh").tin[-1].chu])
			buoc = 0
			gio = 1.0
			nv.position = cho
			_bam(HUONG[0][1], HUONG[0][2])
			return false
		if buoc < 8:
			var g := rad_to_deg(h.goc_mui)
			var lech := absf(rad_to_deg(angle_difference(h.goc_mui, deg_to_rad(HUONG[buoc][3]))))
			print("HUONG %-9s mui ten %4d do, lech %.1f %s" % [HUONG[buoc][0], roundi(g), lech, "OK" if lech < 4.0 else "SAI"])
			_cat(HUONG[buoc][0])
			buoc += 1
			gio = 1.0
			if buoc < 8:
				nv.position = cho
				_bam(HUONG[buoc][1], HUONG[buoc][2])
			else:
				_bam(0, 0)
			return false
		var lech2 := absf(rad_to_deg(angle_difference(h.goc_mui, deg_to_rad(-45.0))))
		print("DUNG YEN sau khi di tay bac: lech %.1f %s" % [lech2, "OK" if lech2 < 4.0 else "SAI"])
		h.the_gioi.mo_ra()
		i_canh = 1
		gio = 0.0
		return false
	# lần lượt: chụp bản đồ thế giới của cảnh này rồi sang cảnh sau
	root.get_texture().get_image().save_png(ra + "the_gioi_%s.png" % h.ten_canh)
	h.the_gioi.dong()
	if i_canh > 1 or canh.size() == 1:
		print("CANH %s | vung %d | bien: %s | tin: %s" % [h.ten_canh, h.vung, h.ten_ban_do(), root.get_node("ChuyenCanh").tin[-1].chu])
	if i_canh >= canh.size():
		return true
	if not has_meta("doi"):
		set_meta("doi", true)
		change_scene_to_file(canh[i_canh])
		gio = 0.0
		return false
	remove_meta("doi")
	i_canh += 1
	h.the_gioi.mo_ra()
	gio = 0.0
	return false
