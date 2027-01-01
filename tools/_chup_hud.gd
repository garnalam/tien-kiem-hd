extends SceneTree
## Quay HUD trong game (Vulkan, có cửa sổ): vào bản đồ, giả vài tình huống cho HUD động
## (đánh trúng quái -> thanh máu quái, dùng K -> đếm hồi chiêu, máu thấp -> khung mặt đập đỏ, tin hệ thống).
## Ra gen_ai/ui/hud/chup/k_XXX.png. Chạy: Godot --rendering-driver vulkan -s tools/_chup_hud.gd [-- <canh.tscn>]

var dem := 0
var gio := 0.0
var da := {}
var canh := "res://canh/trung_chau/quang_truong/quang_truong.tscn"

func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		canh = a[0]
	change_scene_to_file(canh)

func _nguoi() -> Node:
	return current_scene.get_node_or_null("NhanVat") if current_scene else null

func _mot_lan(ten: String, luc: float) -> bool:
	if gio >= luc and not da.has(ten):
		da[ten] = true
		return true
	return false

func _process(delta: float) -> bool:
	gio += delta
	var n := _nguoi()
	if n == null:
		return false
	if _mot_lan("k", 1.5):
		n.hoi_chieu = n.cho_chieu
		n.noi_luc = 60.0
	for i in 3:
		if _mot_lan("danh%d" % i, 2.5 + i * 0.9):
			var ds := current_scene.get_tree().get_nodes_in_group("quai")
			if not ds.is_empty():
				ds[0].trung_don(140.0, Vector3(2, 0, 0))
	if _mot_lan("dau", 4.5):
		n.mau = 220.0
	if _mot_lan("hoi", 7.0):
		n.mau = n.mau_toi_da
	if gio >= dem * 0.1 + 0.6:
		root.get_texture().get_image().save_png("res://gen_ai/ui/hud/chup/k_%03d.png" % dem)
		dem += 1
	return dem >= 85
