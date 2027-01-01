extends SceneTree
# Chiêu 5 trượng nữ: trời tối rồi có sáng lại không, quái gục trong hình nước, quái sống trở lại hình cũ, cô gục giữa chiêu; chiêu 3: quái bị tượng dụ. Không cửa sổ.
var t := 0
var nv: Node
var ds := []
var goc := Vector3.ZERO
func bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
		Input.parse_input_event(e)
func _initialize() -> void: change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func sang() -> String:
	var d: Array = nv.tran.get_parent().find_children("*", "DirectionalLight3D", true, false)
	return "nền %.3f nắng %.3f" % [nv.tran.moi_truong.ambient_light_energy, d[0].light_energy]
func nuoc() -> Array: return ds.map(func(q): return "mất" if not is_instance_valid(q) else str(snappedf(q.vl.get_shader_parameter("nuoc") if q.vl.get_shader_parameter("nuoc") != null else -1.0, 0.1)) + ("" if q.con_song() else " gục"))
func tha(mau: Array, loai: Array) -> void:
	for x: Node in get_nodes_in_group("quai"): x.queue_free()
	ds = []
	for k in mau.size():
		var q: Node3D = preload("res://chien_dau/quai.gd").new()
		q.loai = loai[k]; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = mau[k]; ds.append(q)
		q.position = nv.position + Vector3(-3.0 - k * 1.2, 0, 0.5 - k * 0.5)
	nv.huong = "trai"; nv.hinh.flip_h = false; nv.trang_thai = nv.THUONG; nv.noi_luc = 100.0; nv.mau = nv.mau_toi_da; nv.hoi_kn["thuy_truong_nu"] = [0.0, 0.0, 0.0, 0.0, 0.0]
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	match t:
		5: nv._nap_hinh("thuy_truong_nu"); nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200); nv.collision_mask = 0
		20: tha([10.0, 5000.0, 10.0], ["ma", "khi", "coc"]); print("đầu: ", sang())
		24: bam(KEY_5)
		210: print("giữa: ", sang(), " nước ", nuoc())
		250: print("bắt đầu vỡ: nước ", nuoc())
		300: print("vỡ xong: nước ", nuoc())
		420: print("cuối: ", sang())
		440: tha([5000.0, 5000.0], ["ma", "coc"])
		444: bam(KEY_5)
		630: print("giữa lần 2: ", sang(), " nước ", nuoc()); nv.bat_tu = 0.0; nv.chieu_nay.mien = false; nv.trung_don(5000.0, Vector3(3, 0, 0))
		634: print("cô gục: tt ", nv.trang_thai, " ", sang(), " nước ", nuoc())
		900: nv.position = Vector3(nv.position); tha([5000.0, 5000.0], ["ma", "coc"]); goc = nv.position
		904: bam(KEY_3)
		990: print("tượng dụ: cách tượng ", ds.map(func(q): return snappedf((q.position - goc).length(), 0.1)), " cô đang ở ", (nv.position - goc).snapped(Vector3.ONE * 0.1), " máu cô ", nv.mau)
		1065: print("tượng nổ: mất máu ", ds.map(func(q): return roundi(50000 - q.mau)), " máu cô ", nv.mau); return true
	return false
