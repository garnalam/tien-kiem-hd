extends SceneTree
## Đi thử Thụ Ốc: từ Đài Tuyển Người sang, leo thang, qua hai cầu treo lên mặt gốc cây rồi về, đâm từng vật cản, bốn góc, cổng tây khóa, rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_thu_oc.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_tu_dai_tuyen", Vector3(-31.4, 0, 5.0), -1, 0, 1.4],
	["toi_noi", null, 0, 0, 2.0],
	["duong_giua", null, -1, 0, 4.0],
	["leo_thang", Vector3(-19.4, 0, -1.4), 0, -1, 2.2],
	["san1_tay", null, -1, 0, 2.2],
	["san1_goc_tay", null, -1, -1, 1.6],
	["san1_dong", Vector3(-19.4, 4.2, -8.9), 1, 0, 1.4],
	["qua_cau_1", null, 1, -1, 2.6],
	["san2_giua", null, 1, 1, 1.6],
	["san2_dong", null, 1, 0, 1.2],
	["dau_cau_2", null, 0, -1, 0.7],
	["qua_cau_2", null, 1, 0, 5.5],
	["tren_goc_1", null, 1, 1, 1.2],
	["goc_1_mep_nam", null, 0, 1, 1.2],
	["goc_1_mep_bac", null, -1, -1, 1.4],
	["ve_cau_2", Vector3(13.0, 3.0, -20.9), -1, 0, 2.4],
	["ve_san_2", null, -1, 0, 2.2],
	["ve_cau_1", Vector3(-8.2, 4.9, -16.0), -1, 1, 2.0],
	["xuong_thang", Vector3(-19.4, 4.2, -8.8), 0, 1, 2.2],
	["canh_thang_dam", Vector3(-16.9, 0, -4.4), -1, 0, 1.0],
	["duoi_san", Vector3(-24.0, 0, -5.4), 0, -1, 1.2],
	["goc_tay_bac", Vector3(-30.6, 0, -4.4), -1, -1, 1.4],
	["cau_gay", Vector3(-.4, 0, -9.0), 1, -1, 1.4],
	["duoi_cau_2", Vector3(6.0, 0, -12.0), 0, -1, 1.6],
	["dam_goc_2", Vector3(17.4, 0, -2.2), 0, -1, 1.2],
	["dam_cay_con", Vector3(7.2, 0, -1.6), 0, -1, 1.0],
	["sau_goc_2", Vector3(24.0, 0, -9.0), -1, -1, 1.8],
	["giua_hai_than_do", Vector3(26.6, 0, -18.4), 1, -1, 1.8],
	["truoc_than_do_2", Vector3(31.8, 0, -14.2), 1, 0, 1.6],
	["dam_van_xe", Vector3(30.6, 0, -7.6), 0, -1, 1.0],
	["canh_xe_cay", Vector3(9.4, 0, 9.8), -1, 0, 1.2],
	["sau_goc_lon", Vector3(20.0, 0, 7.8), 0, 1, 1.0],
	["truoc_goc_lon", Vector3(20.0, 0, 23.4), 0, -1, 1.0],
	["goc_dong_nam", Vector3(31.4, 0, 18.6), 1, 1, 1.6],
	["goc_dong_bac", Vector3(34.0, 0, -9.0), 1, -1, 1.4],
	["bai_cung", Vector3(-16.0, 0, 13.0), 1, 0, 1.4],
	["truoc_ghe", Vector3(-19.4, 0, 20.4), 0, 1, 1.0],
	["goc_tay_nam", Vector3(-29.6, 0, 19.6), -1, 1, 1.6],
	["mep_nam", Vector3(-8.0, 0, 23.4), 0, 1, 1.2],
	["cong_tay_khoa", Vector3(-30.6, 0, 4.2), -1, 0, 1.6],
	["sau_khi_khoa", null, 0, 0, 1.0],
	["ve_dai_tuyen", Vector3(32.0, 0, 4.2), 1, 0, 1.4],
	["toi_dai_tuyen", null, 0, 0, 2.0],
]


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	if a.size() > 0:
		ra = a[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn")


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
