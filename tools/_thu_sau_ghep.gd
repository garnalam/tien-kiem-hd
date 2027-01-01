extends SceneTree
## Soát nhanh sau khi ghép nhánh: từng nhân vật đi chéo, đánh J J J, K, chiêu 1-5 ở hai hướng; báo lỗi mã, kẹt trạng thái, độ cao chiêu bị đè.
## --headless --fixed-fps 60 --script tools/_thu_sau_ghep.gd -- <nv>
var nv: Node3D
var gio := 0.0
var viec: Array = []
var i := -1
var t := 0.0
var loi := 0
var dat := 0
var ra := false
var p0 := Vector3.ZERO      # về chỗ cũ sau mỗi đòn, kẻo lướt mãi thì qua cổng sang bản đồ khác
var cao_truoc := 99.0


func _initialize() -> void:
	change_scene_to_file("res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn")
	for h: Vector2 in [Vector2(1, 0), Vector2(-1, -1)]:
		for k: Key in [KEY_J, KEY_K, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]: viec.append([h, k])


func _bam(k: Key) -> void:
	for b: bool in [true, false]:
		var e := InputEventKey.new(); e.keycode = k; e.physical_keycode = k; e.pressed = b; Input.parse_input_event(e)


func _process(delta: float) -> bool:
	gio += delta
	if gio < 1.5: return false
	if nv == null:
		nv = current_scene.find_child("NhanVat", true, false)
		nv._nap_hinh(OS.get_cmdline_user_args()[0])
		p0 = nv.position
	t += delta
	nv.mau = nv.mau_toi_da; nv.noi_luc = nv.noi_luc_toi_da
	if i >= 0 and nv.trang_thai != nv.THUONG: ra = true
	if i >= 0 and nv.trang_thai == nv.KY_NANG and is_instance_valid(nv.chieu_nay) and nv.hinh_danh.position.y < minf(nv.cao_kn + nv.chieu_nay.cao, cao_truoc) - 0.02:
		loi += 1; if loi < 6: print("LOI ", nv.bo_hinh, " ", viec[i], " dim cao ", nv.hinh_danh.position.y, " ", nv.cao_kn + nv.chieu_nay.cao)
	cao_truoc = nv.cao_kn + nv.chieu_nay.cao if nv.trang_thai == nv.KY_NANG and is_instance_valid(nv.chieu_nay) else 99.0      # hình đặt trước khi chiêu tính độ cao: trễ một khung là thường
	if i < 0 or (t > 0.4 and nv.trang_thai == nv.THUONG) or t > 14.0:
		if i >= 0:
			if ra and t <= 14.0: dat += 1
			else: loi += 1; print("LOI ", nv.bo_hinh, " ", viec[i], " ra=", ra, " t=", snappedf(t, 0.1), " tt=", nv.trang_thai)
		i += 1; t = 0.0; ra = false
		if i >= viec.size():
			print("XONG ", nv.bo_hinh, " dat=", dat, " loi=", loi); quit(); return true
		nv._doi(nv.THUONG); nv.hoi_chieu = 0.0; nv.hoi_kn[nv.bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]
		nv.position = p0
		nv._quay(viec[i][0])
		_bam(viec[i][1])
	return false
