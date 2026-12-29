extends SceneTree
## Đi thử Vách Dây Leo: từ Thiên Niên Lâm sang, dọc đường, qua suối, mép vực, bậc gỗ, hiên nhà, thác, dây đu hai chiều, rồi về. Quái được cất đi (soát riêng bằng tools/_thu_vung_quai.gd).
## Mỗi việc có khung đích (x0, x1, z0, z1, y0, y1); ra ngoài là HONG. Tham số: phần a/b (chạy song song).
## Godot --headless --path . --script tools/_thu_vach.gd -- a
var gio := 0.0
var buoc := 0
var trong_buoc := 0.0
var hong := 0
var viec: Array = []
## [tên, chỗ đặt (null = đứng nguyên), hướng x, hướng y (âm = lên), giây, đích]
const A := [
	["qua_tu_thien_nien", Vector3(-41, 0, -3), -1, 0, 1.6, null],
	["toi_noi", null, 0, 0, 1.5, [38, 46, -3, 1, -.1, .1]],
	["duong_sang_tay", null, -1, 0, 2.6, [22, 35, -3, 1, -.1, .1]],
	["qua_suoi_theo_da_ke", Vector3(15, 0, -.2), -1, 0, 2.9, [-2, 6.5, -2, 2, -.1, .1]],
	["loi_suoi_nam", Vector3(14, 0, 6), -1, 0, 2.3, [1, 7, 5, 7, -.3, .1]],
	["duong_ra_cong_tay", Vector3(-28, 0, .4), -1, 0, 2.6, [-46.4, -37, -2, 3, -.1, .1]],
	["cong_tay_khoa", Vector3(-43, 0, 1.4), -1, 0, 1.2, [-46.6, -43, 0, 3, -.1, .1]],
	["mep_vuc_tay", Vector3(-28, 0, 9), 0, 1, 1.6, [-29, -27, 11.4, 14.6, -.1, .1]],
	["mep_vuc_suoi", Vector3(10, 0, 8), 0, 1, 1.8, [8, 12, 11.4, 14.4, -.4, .1]],
	["mep_vuc_dong", Vector3(33, 0, 9), 0, 1, 1.6, [32, 34, 11.4, 14.6, -.1, .1]],
	["mep_vuc_giua", Vector3(3, 0, 9), 0, 1, 1.6, [2, 4, 11.4, 14.6, -.1, .1]],
	["ve_thien_nien", Vector3(43, 0, -1.4), 1, 0, 1.6, null],
	["toi_thien_nien", null, 0, 0, 1.5, null],
]
const B := [
	["nhanh_len_nha", Vector3(-4.6, 0, -3), 0, -1, 1.8, [-5.4, -3.6, -9.9, -7.5, -.1, .3]],
	["len_bac_go", Vector3(-4.3, 0, -9.35), -1, 0, 2.0, [-15, -9.9, -10, -8.9, 2.6, 2.9]],
	["hien_nha", null, -1, 0, 1.4, [-20.6, -14, -10.7, -8.9, 2.6, 2.9]],
	["dam_lan_can", Vector3(-15, 2.7, -9.8), 0, 1, 1.0, [-16, -14, -10.4, -9.0, 2.6, 2.9]],
	["dam_tuong_nha", Vector3(-15, 2.7, -9.8), 0, -1, 1.0, [-16, -14, -10.8, -9.4, 2.6, 2.9]],
	["xuong_bac_go", Vector3(-10.6, 2.7, -9.4), 1, 0, 2.0, [-5, 3, -10.2, -8.6, -.1, .1]],
	["duoi_go_da", Vector3(-16, 0, -5), 0, -1, 1.2, [-17, -15, -8.4, -6, -.1, .1]],
	["sau_bac_go", Vector3(-7.4, 0, -7.6), 0, -1, 1.0, [-8.4, -6.4, -8.6, -7, -.1, .1]],
	["chan_vach", Vector3(-3.4, 0, -7), 0, -1, 1.2, [-4.4, -2.4, -11.4, -8.6, -.1, .1]],
	["vung_thac", Vector3(10, 0, -3.6), 0, -1, 1.4, [8.6, 11.4, -7, -5, -.4, .1]],
	["co_thu_dong", Vector3(39.4, 0, -4), 0, -1, 1.2, [38.4, 40.4, -8, -5, -.1, .1]],
	["nam_dong_bac", Vector3(31, 0, -4), 0, -1, 1.4, [30, 32, -11.4, -8.4, -.1, .1]],
	["du_sang_dong", Vector3(4.6, 0, -4.6), 0, 0, 2.6, [14.4, 17.4, -5.2, -4, -.1, .1]],
	["du_ve_tay", Vector3(15.4, 0, -4.6), 0, 0, 2.6, [2.6, 5.6, -5.2, -4, -.1, .1]],
	["du_xong_di_duoc", null, -1, 0, .8, [-3, 3.6, -5.2, -4, -.1, .1]],
]

func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	viec = A if a.is_empty() or a[0] == "a" else B
	change_scene_to_file("res://canh/moc/thien_nien_lam/thien_nien_lam.tscn" if viec == A else "res://canh/moc/vach_day_leo/vach_day_leo.tscn")


func _bam(x: int, y: int) -> void:
	for t in ["ui_left", "ui_right", "ui_up", "ui_down"]:
		Input.action_release(t)
	if x < 0: Input.action_press("ui_left")
	if x > 0: Input.action_press("ui_right")
	if y < 0: Input.action_press("ui_up")
	if y > 0: Input.action_press("ui_down")


func _process(delta: float) -> bool:
	gio += delta
	var cc := root.get_node_or_null("ChuyenCanh")
	if gio < 1.5 or (cc and cc.get("dang") == true):
		return false
	var nv: Node3D = current_scene.get_node_or_null("NhanVat") if current_scene else null
	if nv == null:
		return false
	var v: Array = viec[buoc]
	if trong_buoc == 0.0:
		if v[1] != null:
			nv.position = v[1]
		_bam(v[2], v[3])
	for q in get_nodes_in_group("quai"):
		q.queue_free()
	if v[0].begins_with("du_") and v[2] == 0 and trong_buoc < .3 and trong_buoc + delta >= .3:
		current_scene.get_node("DayDu").bam_e(nv)
	trong_buoc += delta
	if trong_buoc >= v[4]:
		var p := nv.position
		var kq := "dat"
		if v[5] != null:
			var d: Array = v[5]
			if p.x < d[0] or p.x > d[1] or p.z < d[2] or p.z > d[3] or p.y < d[4] or p.y > d[5] or current_scene.name != &"VachDayLeo":
				kq = "HONG"
				hong += 1
		print("%s %s: %s %s" % [kq, v[0], current_scene.name, p.snapped(Vector3(0.01, 0.01, 0.01))])
		_bam(0, 0)
		buoc += 1
		trong_buoc = 0.0
	if buoc >= viec.size():
		print("XONG, hong %d/%d" % [hong, viec.size()])
		return true
	return false
