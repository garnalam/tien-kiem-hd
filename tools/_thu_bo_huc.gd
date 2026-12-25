extends SceneTree
## Xem trọn một hiệp hai bò mộng húc nhau ở Đồng Cỏ Chăn Thả: chụp từng giai đoạn, in vị trí; soát hai con không xuyên qua nhau, không ra khỏi khoảng đất trọc.
## Godot --path . --rendering-driver vulkan --script tools/_thu_bo_huc.gd -- <thu_muc_anh>
const TEN := ["guom", "lao", "va", "day", "giat", "truot", "duoi", "ve"]
const CHO := [1.6, 0.55, 0.10, 0.9, 0.27, 0.5, 0.35, 1.6]


func _initialize() -> void:
	var ra := OS.get_cmdline_user_args()[0].trim_suffix("/") + "/"
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	await create_timer(2.0).timeout
	var nv: Node3D = current_scene.get_node("NhanVat")
	var h: Node3D = current_scene.get_node("BoHuc")
	nv.position = h.position + Vector3(0, 0.1, 5.2)
	var cu := -1
	var dem := {}
	var gan := 99.0
	var xa := 0.0
	var dau := Time.get_ticks_msec()
	while Time.get_ticks_msec() - dau < 46000:
		await physics_frame
		gan = minf(gan, h.x[1] - h.x[0])
		xa = maxf(xa, maxf(absf(h.x[0]), absf(h.x[1])))
		if h.viec != cu:
			cu = h.viec
			dem[cu] = dem.get(cu, 0) + 1
			print("  %5.1fs %-5s x %.2f %.2f  tựa %.2f" % [(Time.get_ticks_msec() - dau) / 1000.0, TEN[cu], h.x[0], h.x[1], h.tua])
			if dem[cu] <= 2:
				await create_timer(CHO[cu]).timeout
				await process_frame
				root.get_texture().get_image().save_png(ra + "h_%s_%d.png" % [TEN[cu], dem[cu]])
			if cu == 0 and dem[cu] == 2:
				break
	print("HUC gần nhau nhất ", "%.2f" % gan, " (sừng chạm = 4.84), xa tâm nhất ", "%.2f" % xa, " (nửa sân ", h.nua_san, "), số lần mỗi giai đoạn ", dem)
	quit()
