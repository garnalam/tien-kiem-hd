extends SceneTree
## Thử nhanh hệ kỹ năng (nhánh skill) trên cả 20 nhân vật, chạy ngầm: mỗi nhân vật bấm 1..5 lần lượt,
## báo chiêu nào ra được (vào thời gian hồi) và nhân vật có kẹt ở trạng thái chiêu không.
var nv: Node
var ds: Array = []
var i_nv := -1
var o := 0
var gio := 0.0
var ket := {}

func _initialize() -> void:
	Engine.time_scale = 3.0
	change_scene_to_file("res://main.tscn")

func _bam(k: Key) -> void:
	for p in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = p
		Input.parse_input_event(e)

func _process(delta: float) -> bool:
	gio += delta
	if nv == null:
		if current_scene and current_scene.get_node_or_null("NhanVat") and gio > 1.0:
			nv = current_scene.get_node("NhanVat")
			ds = nv.BO_HINH.keys()
			gio = 0.0
		return false
	if i_nv < 0 or (o >= 5 and gio > 18.0):
		if i_nv >= 0:
			var kn = nv.kn
			var ra := 0
			for id in kn.thanh:
				if id != "" and kn.hoi.has(id):
					ra += 1
			print("%-16s ra %d/5 chieu, trang thai cuoi %d, dang chieu rieng: %s" % [ds[i_nv], ra, nv.trang_thai, ResourceLoader.exists("res://chien_dau/%s_combo_kn_bat_dao.png" % ds[i_nv]) or not Array(DirAccess.get_files_at("res://chien_dau")).filter(func(f): return f.begins_with(ds[i_nv] + "_combo_kn_")).is_empty()])
		i_nv += 1
		if i_nv >= ds.size():
			return true
		nv._nap_hinh(ds[i_nv])
		o = 0
		gio = 0.0
		return false
	if o < 5 and gio > 0.4 + o * 3.5:
		nv.mp = nv.mp_toi_da
		nv.mau = nv.mau_toi_da
		_bam([KEY_1, KEY_2, KEY_3, KEY_4, KEY_5][o])
		o += 1
	return false
