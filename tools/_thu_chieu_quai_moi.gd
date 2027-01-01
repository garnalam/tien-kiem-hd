extends SceneTree
# 20 nhân vật x 5 chiêu đánh vào mọi loài quái (cả loài có tấm hình riêng, loài to không hất lên được). Không cửa sổ.
# PHAN=0..9: mỗi phần 2 nhân vật. In ca nào quái còn kẹt dáng, kẹt mặt nạ, nghiêng, lơ lửng.
const QUAI := preload("res://chien_dau/quai.gd")
var t := 0
var i := 0
var nv: Node
var ds := []
var p0 := Vector3.ZERO
var CA := []
var xau := 0
func bam(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = b
		Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	nv = current_scene.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	if CA.is_empty():
		var ten: Array = nv.KN.BO.keys()
		var phan := int(OS.get_environment("PHAN"))
		for n in [phan * 2, phan * 2 + 1]:
			for k in 5: CA.append([ten[n], k, n * 5 + k])
		p0 = nv.position; nv.collision_layer = 0; nv.mau_toi_da = 1e6
		return false
	if i >= CA.size():
		print("xong ", CA.size(), " ca, xấu ", xau); return true
	var bo: String = CA[i][0]; var so: int = CA[i][1]
	t += 1
	if t == 1:
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
		if nv.bo_hinh != bo: nv._nap_hinh(bo)
		nv.position = p0; nv.trang_thai = nv.THUONG; nv.mau = 1e6; nv.noi_luc = 100.0; nv.hoi_kn[bo] = [0.0, 0.0, 0.0, 0.0, 0.0]
		nv.huong = "trai"; nv.hinh.flip_h = false
		if nv.co_cheo: nv.cheo = ["", "cheo_len", "cheo_xuong"][so % 3]
		ds = []
	if t == 4:
		var ten: Array = QUAI.LOAI.keys()
		for k in 5:
			var q: Node3D = QUAI.new()
			q.loai = ten[(CA[i][2] * 5 + k) % ten.size()]; q.tran = nv.tran; q.nguoi = nv
			q.position = nv.position + nv.nhin() * (1.8 + 0.5 * k) + Vector3(0, 0, (k % 3 - 1) * 0.8)
			nv.tran.add_child(q); ds.append(q)
	if t == 6:
		for q in ds:
			if is_instance_valid(q):
				if q.trang_thai >= QUAI.NAP:
					q.trang_thai = QUAI.DUOI; q.hinh.visible = true; q.collision_layer = 4; q.collision_mask = 5; q.cao = 0.0
				if so != 4: q.mau = 50000.0
	if t == 9: bam([KEY_1, KEY_2, KEY_3, KEY_4, KEY_5][so])
	if t == 14 and nv.trang_thai != nv.KY_NANG: print("KHÔNG RA CHIÊU ", bo, " ", so + 1, " tt ", nv.trang_thai)
	if t > [420, 420, 620, 560, 880][so]:
		for q in ds:
			if is_instance_valid(q) and q.con_song():
				var loi := []
				if q.mang > 0.0: loi.append("bị mang")
				if q.cao > 0.0: loi.append("lơ lửng")
				if q.pu_giay > 0.0: loi.append("kẹt dáng")
				if absf(q.hinh.rotation.z) > 0.01: loi.append("nghiêng")
				if q.collision_mask != 5: loi.append("mặt nạ")
				if q.hinh.hframes != int(q.so.get("cot", 12)): loi.append("sai tấm")
				if not loi.is_empty(): xau += 1; print("XẤU ", bo, " ", so + 1, " ", q.loai, " ", loi)
		print("ca ", bo, " ", so + 1, " quái ", ds.map(func(q): return [q.loai, roundi(50000 - q.mau)] if is_instance_valid(q) else ["gục"]))
		t = 0; i += 1
	return false
