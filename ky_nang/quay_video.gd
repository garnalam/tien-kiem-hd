extends SceneTree
## Quay video combo kỹ năng của các class (Movie Maker của Godot):
##   Godot --path . --rendering-driver vulkan --write-movie ../video/combo_ky_nang.avi --fixed-fps 60 -s res://ky_nang/quay_video.gd
## Mỗi class: hiện tên class, đưa cụm quái tới trước mặt, đánh combo 1 → 2 → 3 → J → J → 4 → 5 (nhát kết liên hoàn), nghỉ một nhịp.
## Thêm danh sách nhân vật sau "--" để quay riêng (mặc định cả 6).

const DS := [
	["hoa_dai_dao", "HỎA ĐAO (nam)"], ["hoa_dai_dao_nu", "HỎA ĐAO (nữ)"],
	["hoa_tieu4_nam", "HỎA TIÊU (nam)"], ["hoa_tieu4", "HỎA TIÊU (nữ)"],
	["kim_kiem_nam", "KIM KIẾM (nam)"], ["kim_kiem", "KIM KIẾM (nữ)"],
	["kim_giao", "KIM GIÁO (nam)"], ["kim_giao_nu", "KIM GIÁO (nữ)"],
	["moc_cung", "MỘC CUNG (nam)"], ["moc_cung_nu", "MỘC CUNG (nữ)"],
	["moc_gay_nam", "MỘC GẬY (nam)"], ["moc_gay", "MỘC GẬY (nữ)"],
	["thuy_truong", "THỦY TRƯỢNG (nam)"], ["thuy_truong_nu", "THỦY TRƯỢNG (nữ)"],
	["thuy_quat_nam", "THỦY QUẠT (nam)"], ["thuy_quat", "THỦY QUẠT (nữ)"],
	["tho_riu", "THỔ RÌU (nam)"], ["tho_riu_nu", "THỔ RÌU (nữ)"],
	["tho_dan_nam", "THỔ ĐÀN TRANH (nam)"], ["tho_dan_nu", "THỔ ĐÀN TRANH (nữ)"],
]
var cach := 4.0   # quái đứng cách người bao nhiêu mét
const COMBO := ["1", "2", "3", "J", "J", "4", "5"]

var chu: Label


func _initialize() -> void:
	_chay()


func _chay() -> void:
	var chon := OS.get_cmdline_user_args()
	# cach=8: quái đứng cách người 8 m (quay class đánh xa)
	for a: String in chon.duplicate():
		if a.begins_with("cach="):
			cach = a.substr(5).to_float()
			chon.erase(a)
	change_scene_to_file("res://main.tscn")
	for i in 90:
		await process_frame
	var main := current_scene
	var nguoi: CharacterBody3D = main.get_node("NhanVat")
	_tao_chu()
	# quay gần hơn trong game một chút cho rõ người và chiêu
	for c: Node in main.find_children("*", "Camera3D", true, false):
		if "lech" in c:
			c.lech *= 0.62
	var goc := nguoi.position   # mỗi nhân vật đứng lại chỗ trống ban đầu (không trôi dần vào đình)
	for muc: Array in DS:
		if not chon.is_empty() and not chon.has(muc[0]):
			continue
		nguoi._nap_hinh(muc[0])
		nguoi.position = goc
		nguoi.velocity = Vector3.ZERO
		nguoi.reset_physics_interpolation()
		nguoi.mau = nguoi.mau_toi_da
		_dua_quai(nguoi)
		chu.text = muc[1]
		print("%.1f giay: %s tieu4=%s combo=%s" % [Time.get_ticks_msec() / 1000.0, muc[0], nguoi.tieu4, nguoi.ten_combo])
		chu.modulate.a = 1.0
		await create_timer(1.3).timeout
		var tw := chu.create_tween()
		tw.tween_property(chu, "modulate:a", 0.0, 0.4)
		await _danh_combo(nguoi)
		await create_timer(2.2).timeout
	quit()


func _tao_chu() -> void:
	var lop := CanvasLayer.new()
	lop.layer = 50
	root.add_child(lop)
	chu = Label.new()
	chu.add_theme_font_size_override("font_size", 46)
	chu.add_theme_color_override("font_color", Color(1.0, 0.92, 0.7))
	chu.add_theme_color_override("font_outline_color", Color(0.15, 0.08, 0.04))
	chu.add_theme_constant_override("outline_size", 12)
	chu.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	chu.set_anchors_preset(Control.PRESET_TOP_WIDE)
	chu.position.y = 40
	lop.add_child(chu)


## Cụm bốn con quái máu trâu đứng trước mặt người (để sống hết chuỗi).
func _dua_quai(nguoi: CharacterBody3D) -> void:
	var j := 0
	for q: Node3D in get_nodes_in_group("quai"):
		if q.con_song() and j < 4:
			q.position = nguoi.position + Vector3(cach + (j % 2) * 0.9, 0, -0.5 + (j / 2) * 0.9)
			q.mau = 5000.0
			j += 1
	nguoi.ngam = Vector3.RIGHT


func _danh_combo(nguoi: CharacterBody3D) -> void:
	for p: String in COMBO:
		var lenh := "chem" if p == "J" else "o%d" % (int(p) - 1)
		nguoi.kn.hoi.clear()
		nguoi.mp = nguoi.mp_toi_da
		for k in 600:
			nguoi.cho_bam = lenh
			nguoi.gio_bam = 0.35
			await physics_frame
			await physics_frame
			if nguoi.cho_bam == "":
				break
		await create_timer(0.08).timeout
	# chờ chiêu cuối múa xong
	for k in 300:
		await physics_frame
		if nguoi.trang_thai != 8:   # 8 = KY_NANG
			break
