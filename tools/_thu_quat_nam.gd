extends SceneTree
# Thủy quạt nam: J-JJ-JJJ (quạt bay), 3 hướng; lượt sau: bấm J dồn lúc quạt đang bay, rồi lướt cắt ngang. Không cửa sổ.
var t := 0
var i := 0
var nv: Node
var ds := []
var cu := ""
const H := ["trai", "xuong", "len", "trai", "trai", "trai"]
const V := [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1), Vector3(1, 0, 0), Vector3(-1, 0, 0), Vector3(-1, 0, 0)]
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5:
		nv._nap_hinh("thuy_quat_nam"); nv.huong = H[i]; nv.hinh.flip_h = i == 3; nv.mau = nv.mau_toi_da; nv.trang_thai = nv.THUONG; nv.don = 0; nv.gio_noi = 0.0
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8:
		ds = []
		for k in 2:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
			nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
	if t > 8:
		nv.bat_tu = 1.0
		ds[0].position = nv.position + V[i] * 3.6; ds[1].position = nv.position - V[i] * 2.4
		if i == 5 and t < 100: ds[0].position = nv.position + V[i] * 1.8
		var s := ""
		for x: Node in nv.tran.get_children():
			if x.get_script() and x.get_script().resource_path.ends_with("quat_bay.gd"):
				s += " QUAT(%.1f cao %.1f sau %.1f) h%d" % [x.position.x - nv.position.x, x.position.y, x.position.z - nv.position.z, x.hinh.frame]
		var m := "don %d khung %d tt %d mat " % [nv.don, nv.khung, nv.trang_thai] + str(ds.map(func(q): return roundi(50000.0 - q.mau)))
		if m != cu and nv.trang_thai != nv.THUONG or s != "" and t % 4 == 0: print("  t", t, " ", m, s)
		cu = m
	for b in [20, 40, 64, 70] + ([88, 96] if i == 4 else []):
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	if i == 5 and t == 95: phim(KEY_SPACE, true); phim(KEY_SHIFT, true); phim(KEY_L, true)
	if i == 5 and t == 97: phim(KEY_SPACE, false); phim(KEY_SHIFT, false); phim(KEY_L, false)
	if t > 175:
		print("KQ ", i, " ", H[i]); t = 0; i += 1
		for q in ds: q.queue_free()
		return i >= 6
	return false
