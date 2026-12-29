extends SceneTree
# Đo mỗi nhịp của chiêu 1-5 tốn bao nhiêu mili giây, và nạp hình bộ chiêu tốn bao lâu. NV=<bộ hình>
var t := 0
var so := 0
var nv: Node
func _initialize() -> void: change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	var c := current_scene
	nv = c.get_node_or_null("NhanVat") if c else null
	if nv == null or nv.tran == null: return false
	t += 1
	if t == 5 and so == 0:
		var kn = load("res://chien_dau/ky_nang.gd").BO[OS.get_environment("NV")].ra
		var giu := []
		var a := Time.get_ticks_usec()
		for ten in kn.TAM: giu.append(load("res://chien_dau/%s.png" % ten))
		print("nạp hình: ", (Time.get_ticks_usec() - a) / 1000.0, " ms, ", giu.size(), " tấm")
		nv._nap_hinh(OS.get_environment("NV"))
	if t == 6:
		nv.noi_luc = 100.0; nv.hoi_kn[nv.bo_hinh] = [0.0, 0.0, 0.0, 0.0, 0.0]; nv.trang_thai = nv.THUONG
		nv._ra_ky_nang(so, Vector2.ZERO)
	if t > 6 and t % 15 == 0 and t < 240 and is_instance_valid(nv.chieu_nay):
		var a := Time.get_ticks_usec()
		for i in 10: nv.chieu_nay._chay(0.0001)
		print("chiêu ", so + 1, " nhịp ", t, ": ", (Time.get_ticks_usec() - a) / 10000.0, " ms, lớp ", nv.chieu_nay.hinh.size())
	if t == 300:
		t = 5; so += 1
	return so > 4
