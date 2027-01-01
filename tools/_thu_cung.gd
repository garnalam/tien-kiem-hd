extends SceneTree
## Chạy ngầm (NV=moc_cung): quái lần lượt ở 8 hướng, bấm J J J rồi K, so hướng mặt với hướng bắn (góc lệch tối đa hợp lý là 51 độ vì chỉ có 4 mặt).
var t := 0
var i := 0
var p0 := Vector3.ZERO
var q: Node3D
var xau := 0.0
var hang := {}
func bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
		Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	var nv := c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	var v := Vector3.RIGHT.rotated(Vector3.UP, i * PI / 4.0)
	if t == 5:
		if i == 0:
			p0 = nv.position; nv._nap_hinh(OS.get_environment("NV")); nv.collision_mask = 0
			nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200)
		nv.position = p0; nv.trang_thai = nv.THUONG; nv.hoi_chieu = 0.0; nv.van = Vector3.ZERO
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
		hang = {}; xau = 0.0
	if t == 8:
		q = preload("res://chien_dau/quai.gd").new()
		q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv); nv.tran.add_child(q); q.mau = 90000.0
	if t > 8: q.position = p0 + v * 4.0; q.nghi = 5.0
	nv.noi_luc_toi_da = 999.0; nv.noi_luc = 999.0; nv.mau = nv.mau_toi_da
	if t in [15, 45, 75]: bam(KEY_J)
	if t == 190: nv.hoi_chieu = 0.0; bam(KEY_K)
	if t > 16 and nv.hinh_danh.visible:
		hang[nv.hinh_danh.frame / nv.hinh_danh.hframes] = maxi(hang.get(nv.hinh_danh.frame / nv.hinh_danh.hframes, 0), nv.hinh_danh.frame % nv.hinh_danh.hframes)
		xau = maxf(xau, rad_to_deg(nv.nhin().angle_to(nv.ngam)))
	if t > 300:
		print("huong ", i * 45, " do: lech mat toi da ", roundi(xau), " do, mau quai mat ", roundi(9000.0 - q.mau), ", hang:cot ", hang)
		i += 1; t = 4
	return i > 7
