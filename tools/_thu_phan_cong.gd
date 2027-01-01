extends SceneTree
# Thử phản công, sóng JJJ trúng nhiều quái, gục ngã cho Thủy trượng nam + nữ, 3 hướng. Không cửa sổ.
var t := 0
var i := 0
var nv: Node
var ds := []
var da := {}
var hang := []
const NV := ["tho_dan_nam", "tho_dan_nu", "hoa_dai_dao_nu", "thuy_truong"]
const H := ["trai", "xuong", "len"]
const V := [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1)]
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _xep() -> void:
	for k in 3:
		ds[k].mau = 50000.0
		ds[k].position = nv.position + V[i % 3] * (3.0 + 1.5 * k)
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5:
		nv._nap_hinh(NV[i / 3]); nv.huong = H[i % 3]; nv.mau = nv.mau_toi_da
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8:
		ds = []
		for k in 3:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
			nv.tran.add_child(q); ds.append(q)
		_xep()
	if t > 8 and t < 400: nv.bat_tu = 1.0
	# phản công
	if t == 20: _xep(); nv._ne_hoan_hao(ds[0])
	if t == 24: phim(KEY_J, true)
	if t == 25: phim(KEY_J, false)
	# J JJ JJJ
	if t == 200: _xep()
	for b in [200, 216, 236]:
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	if t in [130, 225, 254, 330]: print("  ", t, " mau mat: ", ds.map(func(q): return roundi(50000.0 - q.mau)))
	if t == 420: nv.bat_tu = 0.0; nv.mau = 1.0; nv.trung_don(500.0, Vector3(1, 0, 0))
	if t > 10 and nv.hinh_danh.visible:
		var s := "%d:%d" % [nv.hinh_danh.frame / nv.hinh_danh.hframes, nv.hinh_danh.frame % nv.hinh_danh.hframes]
		if hang.is_empty() or hang[-1] != s: hang.append(s)
	if t in [200, 420]: hang.append("|")
	for n in nv.tran.get_children():
		if n.has_meta("da"): continue
		n.set_meta("da", true)
		if t > 20 and n.get_script() and not n.is_in_group("quai"): hang.append("<%s>" % n.get_script().resource_path.get_file().get_basename())
	if t > 470:
		print("KQ ", NV[i / 3], " ", H[i % 3], " ", " ".join(hang)); hang = []; t = 0; i += 1
		for q in ds: q.queue_free()
		if nv.trang_thai == nv.CHET: nv.mau = nv.mau_toi_da; nv._doi(nv.THUONG)
		return i >= NV.size() * 3
	return false
