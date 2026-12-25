extends SceneTree
## Cổng Đổ, thử riêng: quỷ đuổi tới chân bậc có dừng lại không; hai đàn quạ bay lên khi người tới; lửa tím ngả theo người; lính tuần đi hai chiều.
## Godot --path . --rendering-driver vulkan --script tools/_thu_cong_do_rieng.gd -- <thu_muc_anh>
var gio := 0.0
var ra := "user://"
var viec := 0
var luc := 0.0
var bac_nhat := 99.0
var lan := 0


func _initialize() -> void:
	ra = OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/hac_vuc/cong_do/cong_do.tscn")


func _chup(ten: String) -> void:
	root.get_texture().get_image().save_png(ra + ten + ".png")


func _process(delta: float) -> bool:
	gio += delta
	if gio < 2.0 or current_scene == null:
		return false
	var nv: Node3D = current_scene.get_node("NhanVat")
	var quy: Array = []
	for n in current_scene.get_node("ChienDau").get_children():
		if n is CharacterBody3D:
			quy.append(n)
	luc += delta
	match viec:
		0:
			nv.position = Vector3(0, 0.6, -0.9)
			if lan == 0:
				lan = 1
				print("so quy ", quy.size())
				for i in quy.size():
					quy[i].position = Vector3(-3.0 + i * 1.5, 0, 4.6 + i * 0.4)
					quy[i].nha = quy[i].position
			for q in quy:
				bac_nhat = minf(bac_nhat, q.position.z)
			if luc > 7.0:
				print("quy toi gan bac nhat z = %.2f, cao nhat y = %.2f" % [bac_nhat, quy.map(func(q): return q.position.y).max()])
				_chup("quy_chan_bac")
				_sang()
		1:
			nv.position = Vector3(20.4, 0.0, 22.4) if luc < 1.6 else Vector3(20.6, 0.0, 19.2)
			if luc > 1.5 and lan == 0:
				lan = 1
				_chup("qua_dat")
			if luc > 1.6 + 0.35 * lan and lan in [1, 2, 3, 4]:
				_chup("qua_bay_%d" % lan)
				lan += 1
			if luc > 5.6:
				_chup("qua_dau")
				_sang()
		2:
			nv.position = Vector3(-21.0, 4.6, -12.0) if luc < 1.2 else Vector3(-20.8, 4.6, -18.9)
			if luc > 1.2 + 0.4 * (lan + 1) and lan < 3:
				lan += 1
				_chup("qua_tuong_%d" % lan)
			if luc > 5.0:
				_chup("qua_tuong_dau")
				_sang()
		3:
			nv.position = Vector3(-8.0, 4.6, -12.9)
			if luc > 2.4:
				_chup("lua_nga_dong")
				_sang()
		4:
			nv.position = Vector3(-13.0, 4.6, -12.9)
			if luc > 2.4:
				_chup("lua_nga_tay")
				_sang()
		5:
			var l: Node3D = current_scene.get_node("LinhTuanDo")
			nv.position = l.position + Vector3(1.4, 0, 1.6)
			if luc > 4.0 * (lan + 1):
				lan += 1
				_chup("linh_tuan_%d" % lan)
				print("linh ", l.position.snapped(Vector3.ONE * 0.01))
			if lan >= 5:
				return true
	return false


func _sang() -> void:
	viec += 1
	luc = 0.0
	lan = 0
