extends SceneTree
## Quay hộp thoại NPC (Vulkan): Chợ Đông, đứng cạnh Lão Bán Thuốc, bấm E, đọc, chọn "Hỏi chuyện", hỏi tiếp, tạm biệt.
## Ra gen_ai/ui/hoi_thoai/chup/k_XXX.png. Chạy ngầm để thử: thêm "-- thu" (không lưu ảnh).
var dem := 0
var gio := 0.0
var buoc := 0
var thu := false
const LICH := [[1.6, "dat"], [3.2, "E"], [6.4, "S"], [7.2, "E"], [8.4, "E"], [10.0, "E"], [12.8, "E"], [15.6, "E"],
		[17.2, "het"]]

func _initialize() -> void:
	thu = "thu" in OS.get_cmdline_user_args()
	change_scene_to_file("res://canh/trung_chau/cho_dong/cho_dong.tscn")

func _bam(k: Key) -> void:
	for p in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = p
		Input.parse_input_event(e)

func _process(delta: float) -> bool:
	gio += delta
	var c := current_scene
	if c and buoc < LICH.size() and gio >= LICH[buoc][0]:
		var v: String = LICH[buoc][1]
		var nv: Node3D = c.get_node_or_null("NhanVat")
		var ban: Node3D = c.get_node_or_null("BanThuoc")
		match v:
			"dat":
				if nv and ban:
					nv.global_position = ban.global_position + Vector3(1.5, 0, 0.9)
				print("dat ", nv != null, " ", ban != null)
			"E": _bam(KEY_E)
			"S": _bam(KEY_S)
			"W": _bam(KEY_W)
			"het": pass
		buoc += 1
		if thu:
			for h in root.find_children("*", "Control", true, false):
				if h.has_method("_sang_doan"):
					print(v, " mo=", h.mo, " trang=", h.trang, " chon=", h.chon, " gan=", h.gan_nhat.name if h.gan_nhat else "-", " loi=", String(h.doan.loi[h.trang]).left(30) if not h.doan.is_empty() else "")
	if not thu and gio >= dem * 0.1 + 1.0:
		root.get_texture().get_image().save_png("res://gen_ai/ui/hoi_thoai/chup/k_%03d.png" % dem)
		dem += 1
	return gio > 18.5
