extends SceneTree
# Thử Thủy trượng (NV=...): J-JJ-JJJ liền tay, J muộn, K, J-J-K với quái thật, 3 hướng. Không cửa sổ.
var t := 0
var h := 0
var nv: Node
var q: Node3D
var log_k := []
const H := ["trai", "xuong", "len"]
const V := [Vector3(-5, 0, 0), Vector3(0, 0, 5), Vector3(0, 0, -5)]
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
		nv._nap_hinh(OS.get_environment("NV")); nv.huong = H[h]; nv.hoi_chieu = 0.0
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8:
		q = preload("res://chien_dau/quai.gd").new()
		q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
		nv.tran.add_child(q); q.position = nv.position + V[h]
	if t > 8 and is_instance_valid(q):
		q.mau = 50000.0
		if t in [15, 120, 400, 560]: q.position = nv.position + V[h]
	nv.noi_luc_toi_da = 999.0; nv.noi_luc = 999.0; nv.mau = nv.mau_toi_da; nv.bat_tu = 1.0
	for b in [20, 34, 52, 130, 175, 560, 574]:
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	for b in [400, 590]:
		if t == b: nv.hoi_chieu = 0.0; phim(KEY_K, true)
		if t == b + 1: phim(KEY_K, false)
	if t in [20, 130, 400, 560]: log_k.append("|")
	if t > 10 and nv.hinh_danh.visible:
		var s := "%d:%d" % [nv.hinh_danh.frame / nv.hinh_danh.hframes, nv.hinh_danh.frame % nv.hinh_danh.hframes]
		if log_k.is_empty() or log_k[-1] != s: log_k.append(s)
	if is_instance_valid(q) and t > 15 and q.get_meta("m", 50000.0) != q.mau: pass
	for n in nv.tran.get_children():
		if n.has_meta("da"): continue
		n.set_meta("da", true)
		if t > 12 and n.get_script() and not n.is_in_group("quai"): log_k.append("<%s%s>" % [n.get_script().resource_path.get_file().get_basename(), ""])
		elif t > 12 and n is Sprite3D and n.texture: log_k.append("<%s>" % n.texture.resource_path.get_file().get_basename())
	if t > 700:
		print("KQ ", H[h], " ", " ".join(log_k)); log_k = []; t = 0; h += 1
		if h > 2: return true
	return false
