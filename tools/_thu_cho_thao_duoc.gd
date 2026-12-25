extends SceneTree
## Đi thử Chợ Thảo Dược: từ Cổng Chính lên, lối giữa, thềm nhà thuốc, giữa các sạp, đâm từng vật cản, bốn góc, cổng bắc khóa, rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cho_thao_duoc.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_tu_cong_chinh", Vector3(0.0, 0, -27.0), 0, -1, 2.0],
	["toi_noi", null, 0, 0, 2.0],
	["loi_nam", null, 0, -1, 3.0],
	["giua_san", null, 0, -1, 3.0],
	["len_them", Vector3(13.6, 0, -8.6), 0, -1, 1.2],
	["sat_quay", null, 0, -1, 1.0],
	["them_mep_dong", Vector3(13.6, 0.6, -12.2), 1, 0, 1.2],
	["them_mep_tay", Vector3(11.0, 0.6, -12.2), -1, 0, 1.2],
	["dam_them_ngoai", Vector3(7.2, 0, -9.6), 0, -1, 1.0],
	["dam_ban_gia", Vector3(11.6, 0, -3.0), 0, -1, 1.0],
	["truoc_sap_lo", Vector3(-13.0, 0, 4.4), -1, -1, 1.2],
	["giua_hai_sap_tay", Vector3(-12.6, 0, 4.6), -1, 0, 2.2],
	["dam_sap_nam", Vector3(-12.0, 0, 11.0), -1, 0, 1.4],
	["truoc_sap_nam", Vector3(-16.0, 0, 16.2), -1, 0, 2.0],
	["goc_tay_nam", null, -1, 1, 1.6],
	["sau_sap_nam", Vector3(-20.0, 0, 5.0), 0, 1, 0.8],
	["duoi_gian", Vector3(-12.0, 0, -6.4), 0, -1, 1.2],
	["giua_hai_gian", Vector3(-6.0, 0, -7.6), -1, -1, 1.4],
	["goc_tay_bac", Vector3(-23.6, 0, -6.4), -1, -1, 1.4],
	["dam_nia", Vector3(-4.0, 0, -10.2), -1, 0, 1.0],
	["truoc_sap_sam", Vector3(13.4, 0, 8.0), 1, -1, 1.4],
	["giua_hai_sap_dong", Vector3(14.0, 0, 7.4), 1, 0, 2.6],
	["dam_sap_hoa", Vector3(12.0, 0, 10.6), 1, 0, 1.4],
	["xem_go", Vector3(25.6, 0, 0.0), 0, -1, 1.2],
	["dam_day_thung", Vector3(22.0, 0, -3.4), 0, -1, 1.2],
	["goc_dong_bac", Vector3(28.4, 0, 0.4), 1, -1, 1.2],
	["goc_dong_nam", Vector3(24.4, 0, 16.9), 1, 1, 1.4],
	["xem_cho", Vector3(11.0, 0, 18.0), 1, 0, 1.2],
	["bui_nam", Vector3(-9.6, 0, 17.0), 0, 1, 1.2],
	["den_nam", Vector3(4.0, 0, 19.6), 1, 0, 1.0],
	["loi_truc", Vector3(0.0, 0, -15.0), 0, -1, 2.6],
	["truc_trai", null, -1, 0, 1.2],
	["cong_bac_khoa", Vector3(0.0, 0, -26.6), 0, -1, 1.8],
	["sau_khi_khoa", null, 0, 0, 1.0],
	["ve_cong_chinh", Vector3(0.0, 0, 25.4), 0, 1, 1.6],
	["toi_cong_chinh", null, 0, 0, 2.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/moc/cong_chinh/cong_chinh.tscn")


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _process(delta: float) -> bool:
	gio += delta
	if gio < 2.0:
		return false
	if ChuyenCanh_dang():
		return false
	var nv: Node3D = current_scene.get_node_or_null("NhanVat") if current_scene else null
	var v: Array = VIEC[buoc]
	if trong_buoc == 0.0 and nv:
		if v[1] != null:
			nv.position = v[1]
		_bam(v[2], v[3])
	trong_buoc += delta
	if trong_buoc >= v[4] and nv:
		root.get_texture().get_image().save_png(ra + "%s.png" % v[0])
		print("CHUP %s: %s %s" % [v[0], current_scene.name, nv.position.snapped(Vector3(0.01, 0.01, 0.01))])
		_bam(0, 0)
		buoc += 1
		trong_buoc = 0.0
	return buoc >= VIEC.size()


## Đang đổi bản đồ thì chờ (mã chạy ngoài cảnh không gọi thẳng autoload được).
func ChuyenCanh_dang() -> bool:
	var c := root.get_node_or_null("ChuyenCanh")
	return c != null and c.dang
