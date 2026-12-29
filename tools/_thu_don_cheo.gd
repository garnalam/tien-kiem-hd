extends SceneTree
## Thử đòn thường 8 hướng: J-JJ-JJJ, J-J-K (hất tung), K, lướt đâm, gồng; in LOI khi sai tấm hình / sai hàng / sai lật gương.
## Godot --path . --rendering-driver vulkan --script tools/_thu_don_cheo.gd -- <thư mục ảnh> <phần 0-3> [nhân vật]
const H := {"phai": Vector2(1, 0), "xuong_phai": Vector2(1, 1), "xuong": Vector2(0, 1), "xuong_trai": Vector2(-1, 1),
	"trai": Vector2(-1, 0), "len_trai": Vector2(-1, -1), "len": Vector2(0, -1), "len_phai": Vector2(1, -1)}
var nv: Node3D
var viec := []
var i := -1
var gio := 0.0
var t := 0.0
var buoc := 0
var cu := -1
var so := 0
var dat := 0
var loi := 0
var a := OS.get_cmdline_user_args()


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")
	var k := 0
	for h: String in H:
		for m in ["jjj", "hat", "k", "dam", "gong"]:
			if k / 2 % 4 == int(a[1]): viec.append([h, m])
		k += 1


func _phim(d: Vector2) -> void:
	for p in [["ui_left", d.x < 0], ["ui_right", d.x > 0], ["ui_up", d.y < 0], ["ui_down", d.y > 0]]:
		if p[1]: Input.action_press(p[0])
		else: Input.action_release(p[0])


func _bao(dung: bool, chu: String) -> void:
	if dung: dat += 1
	else:
		loi += 1
		print("LOI ", viec[i], " ", chu)


func _xet() -> void:
	var tt: int = nv.trang_thai
	if tt not in [nv.CHEM, nv.CHIEU, nv.DAM, nv.GONG]: return
	if nv.hinh_danh.frame == cu or not nv.hinh_danh.visible: return
	cu = nv.hinh_danh.frame
	var h: Vector2 = H[viec[i][0]]
	var c: bool = h.x != 0 and h.y != 0 and nv.co_cheo and not nv.cb_cheo.is_empty() and tt != nv.CHIEU
	var hang: int = cu / nv.hinh_danh.hframes
	if c:
		var mong: int = (5 if h.y < 0 else 0) + (4 if tt == nv.DAM else nv.don)
		_bao(nv.ten_dang.ends_with("_cheo") and hang == mong and nv.hinh_danh.flip_h == (h.x > 0), "tam=%s hang=%d mong=%d lat=%s" % [nv.ten_dang, hang, mong, nv.hinh_danh.flip_h])
	else:
		_bao(not nv.ten_dang.ends_with("_cheo") and (h.x == 0 or nv.hinh_danh.flip_h == (h.x > 0)), "tam=%s hang=%d lat=%s" % [nv.ten_dang, hang, nv.hinh_danh.flip_h])
	if a[0] == "-": return          # chạy --headless: chỉ soát luật, không chụp
	var im := root.get_texture().get_image()
	var p: Vector2 = nv.get_viewport().get_camera_3d().unproject_position(nv.position + Vector3(0, 1.0, 0))
	im.get_region(Rect2i(int(p.x) - 170, int(p.y) - 150, 340, 270)).save_png("%s/don_%s_%s_%03d.png" % [a[0], viec[i][0], viec[i][1], so])
	so += 1


func _process(delta: float) -> bool:
	gio += delta
	if gio < 3.5: return false
	if nv == null:
		nv = current_scene.find_child("NhanVat", true, false)
		if a.size() > 2:
			while nv.bo_hinh != a[2]: nv._nap_hinh(nv.BO_HINH.keys()[(nv.BO_HINH.keys().find(nv.bo_hinh) + 1) % nv.BO_HINH.size()])
	t += delta
	if i >= 0: _xet()
	if i < 0 or (buoc == 99 and nv.trang_thai == nv.THUONG and t > 0.25):
		if i >= 0:
			var h: Vector2 = H[viec[i][0]]
			if h.x != 0 and h.y != 0 and nv.co_cheo and not nv.cb_cheo.is_empty() and viec[i][1] != "k":
				_bao(nv.cheo == ("cheo_len" if h.y < 0 else "cheo_xuong"), "het don khong giu mat cheo: " + nv.cheo + " " + str(nv.hinh.animation))
		i += 1; so = 0; cu = -1; buoc = 0; t = 0.0
		if i >= viec.size():
			print("XONG dat=", dat, " loi=", loi); quit(); return true
		nv.position = Vector3(0, 0.1, 5); nv.reset_physics_interpolation(); nv.noi_luc = nv.noi_luc_toi_da; nv.hoi_chieu = 0.0; nv.hoi_luot = 0.0; nv.gio_noi = 0.0; nv.giu_j = 0.0
		_phim(H[viec[i][0]])
		return false
	var m: String = viec[i][1]
	if buoc == 0 and t > 0.3:                                        # đang chạy theo hướng thử thì ra đòn
		if m != "gong": _bam(KEY_L if m == "dam" else KEY_K if m == "k" else KEY_J)
		buoc = 1; t = 0.0
		if m == "gong": _j(true)
	elif m in ["jjj", "hat"] and buoc in [1, 2] and nv.trang_thai == nv.CHEM and nv.don == buoc - 1 and nv.khung >= nv._don_nay().trung + 1:
		if m == "hat" and buoc == 2: _bam(KEY_K); buoc = 3
		else: _bam(KEY_J); buoc += 1
		t = 0.0
	elif m == "dam" and buoc == 1 and nv.trang_thai == nv.LUOT and nv.dong_ho > 0.05: _bam(KEY_J); buoc = 3; t = 0.0
	elif m == "gong" and buoc == 1 and t > 1.0: _j(false); buoc = 3; t = 0.0
	elif m == "k" and buoc == 1: buoc = 3
	if buoc == 3 and t > 0.12: _phim(Vector2.ZERO); buoc = 99; t = 0.0
	if t > 4.0: _bao(false, "ket o buoc %d tt=%d" % [buoc, nv.trang_thai]); _phim(Vector2.ZERO); buoc = 99; t = 0.3; nv._doi(nv.THUONG)
	return false


func _j(bam: bool) -> void:
	var e := InputEventKey.new(); e.keycode = KEY_J; e.physical_keycode = KEY_J; e.pressed = bam; Input.parse_input_event(e)


func _bam(k: Key) -> void:
	for bam: bool in [true, false]:
		var e := InputEventKey.new(); e.keycode = k; e.physical_keycode = k; e.pressed = bam; Input.parse_input_event(e)
