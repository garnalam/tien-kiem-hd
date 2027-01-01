extends SceneTree
## Thử quái ở Đồng Tuyết Trắng: quỷ nằm dưới khe, tới gần thì vọt lên; sói đuổi, cắn; đánh chết, ngã, mọc lại; bỏ chạy thì sói về ổ; thỏ chạy.
## Godot --path . --rendering-driver vulkan --script tools/_thu_quai_tuyet.gd -- <thu_muc_anh>
const TEN := ["DAO", "DUOI", "DANH", "NGHI", "DAU", "BAY", "CHET"]
var ra := ""
var nv: Node3D
var cd: Node3D


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/kim/dong_tuyet/dong_tuyet.tscn")
	_chay()


func _doi(s: float) -> void:
	await create_timer(s).timeout


func _anh(ten: String) -> void:
	await process_frame
	root.get_texture().get_image().save_png(ra + "q_" + ten + ".png")


func _quai(loai: String) -> Array:
	return cd.get_children().filter(func(q): return "loai" in q and q.loai == loai)


func _tt(ds: Array) -> String:
	return ", ".join(ds.map(func(q): return "%d@(%.1f,%.1f,%.1f)%s" % [q.trang_thai, q.position.x, q.position.y, q.position.z, "" if q.hinh.visible else " an"]))


func _chay() -> void:
	await _doi(2.0)
	nv = current_scene.get_node("NhanVat")
	cd = current_scene.get_node("ChienDau")
	current_scene.get_node("MayQuay").muc = 1
	print("luc dau  soi: ", _tt(_quai("soi")), "\n         quy: ", _tt(_quai("quy")))
	nv.position = Vector3(28.6, 0, 6)
	for i in 5:
		await _doi(0.22)
		await _anh("nhay_%d" % i)
	print("tới gần khe  quy: ", _tt(_quai("quy")))
	var q: Node3D = _quai("quy")[0]
	var k: Vector3 = q.khe
	q.trung_don(9999, Vector3(2, 0, 0), true)
	await _doi(0.35)
	await _anh("quy_chet")
	nv.position = Vector3(-26, 0, 9)
	nv.mau = nv.mau_toi_da
	await _doi(0.9)
	await _anh("soi_duoi")
	await _doi(0.9)
	await _anh("soi_can")
	print("tới ổ  soi: ", _tt(_quai("soi")), "  máu ", nv.mau)
	var s: Node3D = _quai("soi")[0]
	s.trung_don(9999, Vector3(2, 0, 0), true)
	for i in 3:
		await _doi(0.3)
		await _anh("soi_nga_%d" % i)
	nv.mau = nv.mau_toi_da
	nv.position = Vector3(-14, 0, 22)
	await _doi(0.5)
	await _anh("tho")
	nv.position = Vector3(0, 0, -20)
	await _doi(9.0)
	print("bỏ đi  soi: ", _tt(_quai("soi")), "\n       quy: ", _tt(_quai("quy")))
	await _doi(6.5)
	var con := _quai("quy").filter(func(x): return x.khe.distance_to(k) < 0.1)
	print("mọc lại: soi ", _quai("soi").size(), " quy ", _quai("quy").size(), "  quỷ ở khe cũ: ", _tt(con))
	Input.action_press("di_xuong" if InputMap.has_action("di_xuong") else "ui_down")
	await _doi(2.4)
	Input.action_release("di_xuong" if InputMap.has_action("di_xuong") else "ui_down")
	quit()
