extends SceneTree
## Kiểm (không cửa sổ) nhân vật dùng đúng hình gốc: đi, cưỡi ngựa, đòn thường, 5 chiêu, túi đồ. PHAN=0..3, mỗi phần 5 người.
var t := 0
var loi := 0
var dem := 0
var ds: Array
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func kiem(d: bool, s: String) -> void:
	dem += 1
	if not d: loi += 1; print("SAI ", s)
func _process(_d: float) -> bool:
	t += 1
	if t < 5: return false
	var nv: Node = current_scene.get_node("NhanVat")
	var ph := int(OS.get_environment("PHAN"))
	ds = nv.BO_HINH.keys().slice(ph * 5, ph * 5 + 5)
	var ui: Control
	for c in root.find_children("*", "Control", true, false):
		if c.has_method("_nap_nguoi") and c.has_method("mo_ra"): ui = c
	kiem(ui != null, "khong thay tui do")
	for ten: String in ds:
		nv._nap_hinh(ten)
		for h: Array in [[nv.hinh, "_di_chuyen_8h.png"], [nv.hinh_ngua, "_cuoi_ngua_8h.png"]]:
			var a: Texture2D = h[0].material_override.get_shader_parameter("anh")
			kiem(a and a.resource_path == "res://nhan_vat/" + ten + h[1], ten + h[1])
			for dt: String in h[0].sprite_frames.get_animation_names(): kiem(dt == "default" or h[0].sprite_frames.get_frame_count(dt) > 0, ten + " trong " + dt)
		kiem(nv.vl_danh.get_shader_parameter("anh").resource_path.begins_with("res://chien_dau/"), ten + " don thuong")
		for i in 5:
			nv.don = i + 1
			var ct: Dictionary = load("res://chien_dau/%s_kn.gd" % ten).CHIEU[i]
			var p := "%s_kn%d" % [ten, i + 1]
			var anh: Texture2D = load("res://chien_dau/" + p + ".png")
			nv._gan_tam(p, ct.cot, anh.get_height() / int(ct.cao), 0.0)
			kiem(nv.vl_danh.get_shader_parameter("anh").resource_path == "res://chien_dau/" + p + ".png" and nv.vl_danh.get_shader_parameter("khoi") != null, p)
		nv.don = 0
		if ui: ui.mo_ra(); ui._loc(1); kiem(ui.hinh.sprite_frames != null and ui.mac.size() == 6, ten + " tui do"); ui.mo = false
	paused = false
	print("KQ hinh goc: phan %d, %s, %d muc, sai %d" % [ph, ds, dem, loi])
	return true
