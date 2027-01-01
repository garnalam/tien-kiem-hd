extends SceneTree
## Công gấp 10 thì mọi đòn (J, K, 1-5) của mọi nhân vật phải mạnh lên khoảng 10 lần; ít hơn hẳn = còn sót số sát thương cố định.
## godot --headless --fixed-fps 60 --path . -s res://tools/_thu_ty_le_cong.gd -- <phần 0..9>      (mỗi phần 2 nhân vật) hoặc tên một nhân vật
const TV := preload("res://nhan_vat/tu_vi.gd")
const DON := ["J", "K", "1", "2", "3", "4", "5"]
const PHIM := [KEY_J, KEY_K, KEY_1, KEY_2, KEY_3, KEY_4, KEY_5]
var nv: Node3D

func _initialize() -> void:
	_chay()

func _phim(k: Key, b: bool) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = k
	e.keycode = k
	e.pressed = b
	Input.parse_input_event(e)

func _doi(n: int) -> void:
	for i in n:
		await physics_frame

func _do(bo: String, d: int, cong: int, goc: Vector3) -> float:
	for c in nv.tran.get_children():
		if c is Node3D and c != nv and (c.is_in_group("quai") or c is Label3D):
			c.free()
	nv.ho_menh = null
	TV.cap = 1
	TV.cong = {"ngoai": (cong - 120) / 3, "noi": (cong - 120) / 3, "than": 0, "the": 0}
	nv._nap_hinh(bo)
	nv.tinh_chi_so()
	nv.bao_kich = 0
	nv.mau = nv.mau_toi_da
	nv.noi_luc = nv.noi_luc_toi_da
	nv.hoi_chieu = 0.0
	nv.hoi_kn[bo] = [0.0, 0.0, 0.0, 0.0, 0.0]
	nv.position = goc
	nv.van = Vector3.ZERO
	nv.huong = "trai"
	nv.hinh.flip_h = true
	nv._doi(nv.THUONG)
	seed(3)
	var ds := []
	for v in [Vector3(1.6, 0, 0), Vector3(2.4, 0, 0.7), Vector3(2.6, 0, -0.7)]:
		var q: Node3D = preload("res://chien_dau/quai.gd").new()
		q.loai = "khi"
		q.tran = nv.tran
		q.nguoi = nv
		q.position = goc + v
		nv.tran.add_child(q)
		q.mau = 1e7
		ds.append(q)
	await _doi(3)
	for lan in (3 if d == 0 else 1):
		_phim(PHIM[d], true)
		await _doi(2)
		_phim(PHIM[d], false)
		await _doi(18)
	for i in (30 if d == 0 else 150 if d == 1 else 270):
		nv.bat_tu = 1.0
		await physics_frame
	var tong := 0.0
	for q in ds:
		tong += 1e7 - q.mau
		q.free()
	nv.bat_tu = 1e6
	await _doi(60)
	for c in nv.tran.get_children():      # hiệu ứng còn bay của đòn này không được trúng quái của lượt sau
		if c.get_script() and "sat" in c:
			c.free()
	await _doi(2)
	return tong

func _chay() -> void:
	await process_frame
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
	while current_scene == null:
		await process_frame
	await _doi(20)
	nv = current_scene.get_node("NhanVat")
	var goc := nv.position
	var a0: String = OS.get_cmdline_user_args()[0]
	var ds: Array = [a0] if nv.BO_HINH.has(a0) else nv.BO_HINH.keys().slice(int(a0) * 2, int(a0) * 2 + 2)
	var hong := 0
	for bo: String in ds:
		await _do(bo, 0, 120, goc)      # lượt đầu còn nạp hình, bỏ
		var dong := ""
		for d in 7:
			if bo == "tho_riu_nu" and d == 5:      # chiêu 4 lấy nửa số máu đang còn, không theo Công
				continue
			var a := await _do(bo, d, 120, goc)
			var b := await _do(bo, d, 1200, goc)
			var ti := b / a if a > 0.0 else 0.0
			var sai: bool = (a > 0.0) != (b > 0.0) or (a > 0.0 and absf(ti - 10.0) > 2.5)
			hong += int(sai)
			dong += "  %s %.0f x%.1f%s" % [DON[d], a, ti, " <--" if sai else ""]
		print(bo, ":", dong)
	print("lệch ", hong)
	quit()
