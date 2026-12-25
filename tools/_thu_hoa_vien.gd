extends SceneTree
## Đi thử Hoa Viên Cung: từ Đài Tuyển Người sang, lên cung, dọc hiên, qua hai cầu, đâm hồ và vật cản, bốn góc, rồi về.
## Godot --path . --rendering-driver vulkan --script tools/_thu_hoa_vien.gd -- <thu_muc_anh>
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var ra := "user://"
## [tên, chỗ đặt nhân vật (null = đứng nguyên), hướng x, hướng y (âm = lên), số giây]
const VIEC := [
	["qua_tu_dai_tuyen", Vector3(0.0, 0, -27.0), 0, -1, 2.0],
	["toi_noi", null, 0, 0, 2.0],
	["duong_truc", null, 0, -1, 4.0],
	["len_bac_giua", Vector3(0.0, 0, -9.0), 0, -1, 1.6],
	["vao_gian_giua", null, 0, -1, 1.4],
	["trong_gian_dong", Vector3(5.0, 1.3, -19.0), 1, 0, 1.6],
	["trong_gian_tay", Vector3(-5.0, 1.3, -19.0), -1, -1, 1.6],
	["doc_hien_tay", Vector3(-1.0, 1.3, -15.8), -1, 0, 5.2],
	["sang_thuy_ta", null, -1, 0, 1.6],
	["thuy_ta_xuong_bac", Vector3(-30.2, 1.3, -15.4), 0, 1, 1.4],
	["hien_dam_lan_can", Vector3(-12.0, 1.3, -15.8), 0, 1, 1.0],
	["hien_mep_dong", Vector3(6.0, 1.3, -15.8), 1, 0, 1.6],
	["len_hien_dong", Vector3(20.8, 0, -10.6), 0, -1, 1.5],
	["doc_hien_dong", null, 1, 0, 2.6],
	["cau_tay_len", Vector3(-12.6, 0, -2.4), -1, 0, 1.4],
	["cau_tay_qua", null, -1, 0, 1.8],
	["cau_tay_dam_thanh", Vector3(-19.2, 1.2, -2.4), 0, 1, 1.0],
	["cau_dong_qua", Vector3(29.0, 0, 2.2), -1, 0, 3.0],
	["dam_ho_tay_nam", Vector3(-20.0, 0, 19.4), 0, -1, 1.4],
	["dam_ho_tay_dong", Vector3(-12.2, 0, 2.6), -1, 0, 1.4],
	["dam_ho_tay_bac", Vector3(-12.0, 0, -8.4), -1, 0, 1.6],
	["dam_ho_tay_tay", Vector3(-30.0, 0, 5.0), 1, 0, 1.4],
	["dam_ho_dong_tay", Vector3(14.0, 0, -1.4), 1, 0, 1.6],
	["dam_ho_dong_nam", Vector3(12.0, 0, 17.8), 1, -1, 1.8],
	["dam_ho_dong_dong", Vector3(30.0, 0, 8.0), -1, 0, 1.4],
	["dam_ho_nho", Vector3(27.0, 0, -9.8), 0, -1, 1.4],
	["dam_ho_dong_bac", Vector3(22.0, 0, -9.6), 0, 1, 1.4],
	["dam_nen_cung", Vector3(-7.0, 0, -10.6), 0, -1, 1.2],
	["dam_goc_co_thu", Vector3(13.6, 0, -8.6), 0, -1, 1.6],
	["ghe_tay", Vector3(-7.6, 0, 2.6), 0, -1, 1.2],
	["ghe_dong_sau", Vector3(8.6, 0, -2.4), 0, 1, 1.0],
	["duong_vong_tay", Vector3(-29.6, 0, -6.0), 0, 1, 4.6],
	["duong_vong_dong", Vector3(30.2, 0, 4.0), 0, 1, 2.4],
	["goc_tay_nam", Vector3(-24.0, 0, 18.4), -1, 1, 1.8],
	["goc_dong_nam", Vector3(24.0, 0, 18.4), 1, 1, 1.8],
	["tuong_nam", Vector3(-14.0, 0, 18.6), 0, 1, 1.6],
	["goc_tay_bac", Vector3(-30.0, 0, -9.0), -1, -1, 1.6],
	["goc_dong_bac", Vector3(29.0, 0, -9.4), 1, -1, 1.6],
	["cong_nam_hong", Vector3(3.0, 0, 26.4), 1, 0, 1.2],
	["ve_dai_tuyen", Vector3(0.0, 0, 26.0), 0, 1, 1.6],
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
