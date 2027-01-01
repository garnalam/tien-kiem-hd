extends SceneTree
# Thổ đàn nam, 5 chiêu phím 1-5, các ca khó: bầy 8 con, một con máu trâu, quái gục giữa trời, đứng sát tường, anh gục giữa chiêu, không có quái. Không cửa sổ.
var t := 0
var i := 0
var nv: Node
var ds := []
var p0 := Vector3.ZERO
var cao_max := 0.0
var lech_max := 0.0
var CA := []
func bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
		Input.parse_input_event(e)
func if_mien() -> void:
	if is_instance_valid(nv.chieu_nay): nv.chieu_nay.mien = false
func _initialize() -> void:
	for k in ([int(OS.get_environment("SO")) - 1] if OS.get_environment("SO") != "" else range(5)):
		for ca in ["bay8", "chet", "tuong", "guc", "khong", "xa", "sat"]:
			for h in ["trai", "xuong", "len"]: CA.append([k, ca, h])
	if OS.get_environment("CHI") != "": CA = CA.filter(func(c): return c[1] == OS.get_environment("CHI"))
	if OS.get_environment("NUA") != "": CA = CA.filter(func(c): return CA.find(c) % 2 == int(OS.get_environment("NUA")))
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 2 and i == 0:
		nv._nap_hinh("tho_dan_nam"); p0 = nv.position; nv.collision_layer = 0
	var chi := OS.get_cmdline_user_args()      # thêm "-- 3": chỉ thử chiêu 3, để chạy năm phần cùng lúc
	while i < CA.size() and not chi.is_empty() and CA[i][0] != int(chi[0]) - 1: i += 1
	if i >= CA.size(): return true
	var so: int = CA[i][0]; var ca: String = CA[i][1]
	if t == 5:
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
		nv.position = p0; nv.trang_thai = nv.THUONG; nv.mau = nv.mau_toi_da; nv.noi_luc = 100.0; nv.hoi_kn["tho_dan_nam"] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.van = Vector3.ZERO; nv.day = Vector3.ZERO
		if ca == "tuong": nv.position.x = nv.gioi_han_min.x + 2.5
		nv.huong = CA[i][2]; nv.hinh.flip_h = false; ds = []; cao_max = 0.0; lech_max = 0.0
	if t == 8 and ca != "khong":
		for k in {"bay8": 8, "chet": 3, "tuong": 2, "guc": 3, "xa": 1, "sat": 2}[ca]:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = ["coc", "ma", "khi"][k % 3]; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q)
			q.mau = 80.0 if ca == "chet" else 50000.0; ds.append(q)
			var truoc: float = (0.9 if ca == "sat" else 7.0 if ca == "xa" else 2.2) + k * 0.5
			var ben_: float = (k % 3 - 1) * 0.8
			q.position = nv.position + (Vector3(-truoc, 0, ben_) if CA[i][2] == "trai" else Vector3(ben_, 0, truoc if CA[i][2] == "xuong" else -truoc))
	if t == 12: bam([KEY_1, KEY_2, KEY_3, KEY_4, KEY_5][so])
	if OS.get_environment("KY") != "" and t > 12 and t % 12 == 0: print("  ", ca, " ", t, " tt ", nv.trang_thai, " chỗ ", (nv.position - p0).snapped(Vector3.ONE * 0.1), " quái ", ds.map(func(q): return [(q.position - p0).snapped(Vector3.ONE * 0.1), roundi(50000 - q.mau)]))
	if t > 12:
		for q in ds:
			if is_instance_valid(q): cao_max = maxf(cao_max, q.cao); lech_max = maxf(lech_max, (q.position - nv.position).length())
	if t == [90, 100, 90, 90, 110][so] and ca == "guc": nv.bat_tu = 0.0; if_mien(); nv.trung_don(5000.0, Vector3(3, 0, 0)); print("   gục: tt ", nv.trang_thai, " máu ", nv.mau, " mất máu ", ds.map(func(q): return roundi(50000 - q.mau)))
	if t > [380, 380, 620, 540, 860][so]:
		var song := ds.filter(func(q): return is_instance_valid(q))
		print("chiêu ", so + 1, " ", ca, " ", CA[i][2], ": trong bản đồ ", nv.position.x >= nv.gioi_han_min.x - 0.01, " cách mép ", snappedf(nv.position.x - nv.gioi_han_min.x, 0.01), " anh đi ", (nv.position - p0).snapped(Vector3.ONE * 0.1), " tt ", nv.trang_thai, " | quái còn ", song.size(), "/", ds.size(), " mất máu ", song.map(func(q): return roundi(50000 - q.mau)), " cao nhất ", snappedf(cao_max, 0.1), " xa nhất ", snappedf(lech_max, 0.1),
			" | còn bị mang ", song.filter(func(q): return q.mang > 0.0).size(), " còn lơ lửng ", song.filter(func(q): return q.cao > 0.0).size(), " nghiêng ", song.filter(func(q): return absf(q.hinh.rotation.z) > 0.01).size(), " mặt nạ ", song.filter(func(q): return q.collision_mask != 5).size(), " bạc ", nv.bac, " tốc ", nv.he_toc, " nắng ", snappedf(nv.tran.moi_truong.ambient_light_energy, 0.01), " tối ", nv.tran.get_meta("so_toi", {}), " sót ", nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size())
		t = 0 if ca != "guc" else -200; i += 1
	return false
