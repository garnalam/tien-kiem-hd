extends SceneTree
# Thủy quạt nữ: quái trước mặt và sau lưng; J chỉ trúng trước, JJ trúng cả hai, JJJ sen nước trúng trước. 3 hướng. Không cửa sổ.
var t := 0
var i := 0
var nv: Node
var ds := []
const H := ["trai", "xuong", "len"]
const V := [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1)]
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
		nv._nap_hinh("thuy_quat"); nv.huong = H[i]; nv.mau = nv.mau_toi_da
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8:
		ds = []
		for k in 2:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
			nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
	if t > 8:
		nv.bat_tu = 1.0
		if t in [20, 45, 75, 110]: print("   t", t, " truoc/sau mat: ", ds.map(func(q): return roundi(50000.0 - q.mau)), " don ", nv.don, " khung ", nv.khung)
		if t < 76:
			ds[0].position = nv.position + V[i] * 1.8; ds[1].position = nv.position - V[i] * 2.4
	for b in [20, 40, 64, 70]:
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	if t > 130:
		print("KQ ", H[i]); t = 0; i += 1
		for q in ds: q.queue_free()
		return i >= 3
	return false
