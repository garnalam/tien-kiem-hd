extends SceneTree
# Chạy không cửa sổ: chỉ còn máu + nội lực. K tốn nội lực, thiếu thì không ra, đòn thường trúng hồi nội lực không vượt mức.
var t := 0
var dau := 0.0
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	var nv: Node = current_scene.get_node_or_null("NhanVat") if current_scene else null
	if nv == null or nv.tran == null: return false
	t += 1
	nv.bat_tu = 1.0
	if t == 10: nv.noi_luc_hoi = 0.0; nv.noi_luc = 60.0; nv.hoi_chieu = 0.0; phim(KEY_K, true)
	if t == 11: phim(KEY_K, false)
	if t == 14: print("K luc du: 60 -> ", nv.noi_luc, " dang ra chieu: ", nv.trang_thai == nv.CHIEU)
	if t == 250: nv.noi_luc = 10.0; nv.hoi_chieu = 0.0; phim(KEY_K, true)
	if t == 251: phim(KEY_K, false)
	if t == 254: print("K luc thieu: 10 -> ", nv.noi_luc, " dang ra chieu: ", nv.trang_thai == nv.CHIEU)
	if t == 300: nv.noi_luc = 99.0; nv.hoi_noi_luc(50.0); print("hoi qua muc: ", nv.noi_luc)
	return t > 305
