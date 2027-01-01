extends Node3D
## Nhiệm vụ 5 của Chu Dã, trận cuối: đối thủ đã quỳ, cả sân hò chém. Bỏ tay khỏi phím đánh đủ lâu thì xong; đánh thêm nhát nào thì tính lại từ đầu.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const LAU := 5.0
const HO := ["Chém đi!", "Chém!", "Kết liễu đi!", "Sao đứng im thế?", "Chém đi chứ!"]
const PHIM := [KEY_J, KEY_K, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]

var may: Node3D
var so: Dictionary
var han: Node3D
var gio := 0.0
var cho_ho := 0.3
var cho_ngung := 0.8                 # vừa hạ xong còn đang dở nhát chém: chưa tính
var xong := false


func _ready() -> void:
	for q in get_tree().get_nodes_in_group("quai"):
		if q.so.has("quy") and not q.con_song():
			han = q
	if not is_instance_valid(han):                       # vào lại bản đồ giữa chừng
		han = may.nguoi.tran._tha("nv_dau_si_gia", so.cho, true)
		han.mau = 0.0
		han._doi(han.CHET)
		han.collision_layer = 0
	han.remove_from_group("quai")
	ChuyenCanh.bao("Hắn ngã rồi. Bỏ tay khỏi phím đánh.", 4.0)


func _exit_tree() -> void:
	if is_instance_valid(han):
		han.queue_free()


func dong() -> String:
	return "Đừng chém nữa %d/%d" % [int(gio), int(LAU)]


func cho_toi() -> Vector3:
	return han.global_position if is_instance_valid(han) else so.cho


func _dang_danh() -> bool:
	var nv: CharacterBody3D = may.nguoi
	return nv.trang_thai in [nv.CHEM, nv.CHIEU, nv.GONG, nv.DAM, nv.KY_NANG] or PHIM.any(func(k: Key) -> bool: return Input.is_physical_key_pressed(k))


func _process(delta: float) -> void:
	if xong or may.dang_noi():
		return
	cho_ho -= delta
	if cho_ho <= 0.0:
		cho_ho = 0.55
		# khán đài ở ngoài khung hình: tiếng hò hiện quanh mép đài
		var g := randf() * TAU
		may.nguoi.tran.hien_so(han.position + Vector3(cos(g) * randf_range(4.0, 6.5), 1.2, sin(g) * 3.4 - 0.6), HO.pick_random(), Color(1.0, 0.88, 0.7), 1.25)
	cho_ngung -= delta
	if cho_ngung > 0.0:
		return
	if _dang_danh():
		if gio > 0.3 or cho_ngung > -0.1:
			ChuyenCanh.bao("Hắn ngã rồi mà. Bỏ tay ra.", 2.5)
		gio = 0.0
		cho_ngung = 0.3
		return
	gio += delta
	if gio >= LAU:
		xong = true
		may.nguoi.tran.hien_so(han.position + Vector3(0, 1.4, 0), "Cậu... không chém à?", Color(1.0, 0.93, 0.75), 1.5)
		await get_tree().create_timer(2.0, false).timeout
		if is_inside_tree():
			NV.xong_kich()
