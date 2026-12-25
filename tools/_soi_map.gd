extends SceneTree
## Soi khắp một bản đồ như người chơi: đưa nhân vật tới từng điểm (giữa, 4 góc, các mép), chụp góc nhìn vừa + xa.
## Godot --path . --rendering-driver vulkan --script tools/_soi_map.gd -- <canh.tscn> <thu_muc_anh> x,z x,z ...
## Ảnh: <thu_muc>/soi_<i>_<vua|xa>.png. Sau đó thử đi thẳng vào từng hướng 1.2 giây để xem va chạm (in vị trí).
var gio := 0.0
var diem: Array[Vector2] = []
var ra := "user://"
var i := 0
var pha := 0
var cho := 0.0
var nv: Node3D


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[1].trim_suffix("/") + "/"
	for s in a.slice(2):
		var p := s.split(",")
		diem.append(Vector2(float(p[0]), float(p[1])))
	change_scene_to_file(a[0])


func _process(delta: float) -> bool:
	gio += delta
	if gio < 1.5:
		return false
	if nv == null:
		nv = current_scene.get_node("NhanVat")

	cho -= delta
	if cho > 0.0:
		return false
	if i >= diem.size():
		return true
	match pha:
		0:
			nv.position = Vector3(diem[i].x, 0, diem[i].y)
			current_scene.get_node("MayQuay").muc = 1
			cho = 1.6
			pha = 1
		1:
			root.get_texture().get_image().save_png(ra + "soi_%d_vua.png" % i)
			current_scene.get_node("MayQuay").muc = 2
			cho = 1.6
			pha = 2
		2:
			root.get_texture().get_image().save_png(ra + "soi_%d_xa.png" % i)
			print("diem %d (%.1f, %.1f) -> y=%.2f" % [i, diem[i].x, diem[i].y, nv.position.y])
			i += 1
			pha = 0
	return false
