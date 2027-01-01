extends SceneTree
# Thổ đàn nam rồi nữ: J-JJ-JJJ (sóng âm) rồi K (đàn trời), 4 hướng. In khung, sát thương, vị trí hiệu ứng. Không cửa sổ.
var t := 0
var i := 0
var nv: Node
var ds := []
var cu := ""
const H := ["trai", "xuong", "len", "trai"]
const V := [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1), Vector3(1, 0, 0)]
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
		nv._nap_hinh("tho_dan_nam" if i < 4 else "tho_dan_nu"); nv.huong = H[i % 4]; nv.hinh.flip_h = i % 4 == 3; nv.mau = nv.mau_toi_da; nv.trang_thai = nv.THUONG; nv.don = 0; nv.gio_noi = 0.0; nv.noi_luc = 100.0
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8:
		ds = []
		for k in 2:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
			nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
	if t > 8:
		nv.bat_tu = 1.0; nv.noi_luc = 100.0
		ds[0].position = nv.position + V[i % 4] * 1.8; ds[1].position = nv.position + V[i % 4] * 5.0
		var s := ""
		for x: Node in nv.tran.get_children():
			if x.get_script() and "song_dan" in x.get_script().resource_path:
				s += " SONG_%s(%.1f,%.1f,%.1f)h%d tan%.2f" % [x.loai, x.position.x - nv.position.x, x.position.y, x.position.z - nv.position.z, x.hinh.frame, x.tan]
			if x.get_script() and "thien_am" in x.get_script().resource_path:
				s += " DAN(%.1f,%.1f)h%d tia%d sau%.2f lui%s" % [x.position.x - nv.position.x, x.position.z - nv.position.z, x.dan.frame, x.tia.size(), x.sau, x.dan.material_override.get_shader_parameter("lui")]
		var m := "don %d khung %d tt %d mat " % [nv.don, nv.khung, nv.trang_thai] + str(ds.map(func(q): return roundi(50000.0 - q.mau)))
		if m != cu and nv.trang_thai != nv.THUONG or s != "" and t % 8 == 0: print("  t", t, " ", m, s)
		cu = m
	for b in [20, 42, 66]:
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	if t == 170: phim(KEY_K, true)
	if t == 172: phim(KEY_K, false)
	if t > 290:
		print("KQ ", i, " ", H[i % 4]); t = 0; i += 1
		for q in ds: q.queue_free()
		return i >= 8
	return false
