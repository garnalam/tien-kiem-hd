extends SceneTree
# thu bo don moi chay an: nap kim_kiem_nam, bam J 3 lan roi K, in hang/khung dang hien
var t := 0
var nv: Node
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _process(_d: float) -> bool:
	t += 1
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if t == 10:
		nv._nap_hinh(OS.get_environment("NV") if OS.get_environment("NV") != "" else "kim_kiem_nam")
		print("hframes=", nv.hinh_danh.hframes, " vframes=", nv.hinh_danh.vframes, " tex=", nv.hinh_danh.texture.get_size())
	if t in [20, 32, 44, 56]: phim(KEY_J, true)
	if t in [21, 33, 45, 57]: phim(KEY_J, false)
	if t == 150: phim(KEY_K, true)
	if t == 151: phim(KEY_K, false)
	if t >= 20 and t % 4 == 0 and t < 260 and nv.hinh_danh.visible:
		print(t, " frame=", nv.hinh_danh.frame, " hang=", nv.hinh_danh.frame / nv.hinh_danh.hframes, " cot=", nv.hinh_danh.frame % nv.hinh_danh.hframes)
	return t > 270
