extends SceneTree
## Kiểm bản đóng gói (không cửa sổ), chạy ở thư mục trống để chắc chắn chỉ dùng tệp .pck:
## Godot_console --headless --main-pack <TienKiemHD.pck> --script <đường dẫn đủ>/_thu_ban_dong_goi.gd -- dau            : tiêu đề -> chọn nhân vật -> vào game
## ... -- res://canh/a.tscn res://canh/b.tscn : mở từng bản đồ, xem có nhân vật và người đứng trong đó không
var loi := 0


func _initialize() -> void:
	_chay.call_deferred()


func _cho(g: float) -> void:
	await create_timer(g, true).timeout


func _phim(k: Key) -> void:
	for b in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = b
		Input.parse_input_event(e)
		await process_frame
	await process_frame


func _chay() -> void:
	var ds := OS.get_cmdline_user_args()
	if ds[0] == "dau":
		await _dau()
	else:
		for m in ds:
			var kq := change_scene_to_file(m)
			if kq != OK:
				loi += 1
				print("SAI khong mo duoc ", m)
				continue
			await process_frame
			await process_frame
			await _cho(0.5)
			var c := current_scene
			if c == null or c.scene_file_path != m or c.get_node_or_null("NhanVat") == null:
				loi += 1
				print("SAI canh hong ", m)
	print("DONG GOI: %d muc, %d loi" % [ds.size(), loi])
	quit(1 if loi else 0)


func _dau() -> void:
	change_scene_to_file(ProjectSettings.get_setting("application/run/main_scene"))
	await _cho(1.5)
	var qua := [current_scene.scene_file_path]
	for n in 12:
		await _phim(KEY_ENTER)
		await _cho(1.5)
		if current_scene and current_scene.scene_file_path != qua[-1]:
			qua.append(current_scene.scene_file_path)
		if current_scene and current_scene.get_node_or_null("NhanVat"):
			break
	print("DUONG VAO GAME: ", qua)
	if current_scene == null or current_scene.get_node_or_null("NhanVat") == null:
		loi += 1
		print("SAI khong vao duoc game")
