extends SceneTree
## Đi thử với Phu Xe bằng phím thật: từ mỗi vùng xuất phát đi tới từng vùng khác rồi quay về bằng "Về Trung Châu" / bản đồ.
## Godot --headless --path . --script tools/_thu_phu_xe.gd -- 1 2 3      (các vùng xuất phát)
## hoặc một chuỗi vùng đi nối nhau, nhanh hơn:  -- 1-2-3-1-3
var B: Dictionary
var chuyen: Array = []        # [từ, tới]
var loi := 0
var xong := 0


func _initialize() -> void:
	B = load("res://canh/phu_xe/ben.gd").BEN
	for a in OS.get_cmdline_user_args():
		if "-" in a:
			var c := a.split("-")
			for i in c.size() - 1:
				chuyen.append([int(c[i]), int(c[i + 1])])
			continue
		for v: int in B:
			if v != int(a):
				chuyen.append([int(a), v])
	_chay.call_deferred()


func _phim(k: Key) -> void:
	for n in [true, false]:
		var e := InputEventKey.new()
		e.physical_keycode = k
		e.keycode = k
		e.pressed = n
		Input.parse_input_event(e)
	await process_frame
	await process_frame


func _cho(giay: float) -> void:
	await create_timer(giay, true).timeout


func _sai(s: String) -> void:
	loi += 1
	print("SAI ", s)


func _xem_cho(v: int, ten: String) -> bool:
	var c := current_scene
	if c == null or c.scene_file_path != B[v][1]:
		_sai("%s: dang o %s" % [ten, c.scene_file_path if c else "?"])
		return false
	var nv: CharacterBody3D = c.get_node("NhanVat")
	var px: Node3D = c.get_node("TramXe/PhuXe")
	var d := nv.global_position.distance_to(px.global_position)
	if d > 2.3:
		_sai("%s: cach Phu Xe %.1f" % [ten, d])
	var thoat := 0
	for h: Vector3 in [Vector3.LEFT, Vector3.RIGHT, Vector3.BACK]:
		if not nv.test_move(nv.global_transform, h * 0.8):
			thoat += 1
	if thoat < 2:
		_sai("%s: cho dung bi ket (%d huong di duoc)" % [ten, thoat])
	return true


## Từ chỗ đứng cạnh Phu Xe: E, chờ chữ, chọn câu thứ `cau`.
func _noi(cau: int, ten: String) -> bool:
	var hoi: Control = null
	for n in 40:
		var ds := root.find_children("*", "Control", true, false).filter(func(x): return x.get("gan_nhat") != null and x.has_method("_sang_doan"))
		hoi = ds[0] if ds.size() else null
		if hoi and hoi.bien_hien > 0.5:
			break
		await _cho(0.05)
	if hoi == null or hoi.gan_nhat.name != "PhuXe":
		_sai(ten + ": khong bat chuyen duoc")
		return false
	await _phim(KEY_E)
	if not hoi.mo:
		_sai(ten + ": bam E khong mo hop thoai")
		return false
	await _phim(KEY_E)
	await _phim((KEY_1 + cau) as Key)
	return true


func _toi(v: int) -> void:
	var cc := root.get_node("ChuyenCanh")
	for n in 200:
		await _cho(0.05)
		if not cc.dang:
			break
	await _cho(0.3)


func _chay() -> void:
	var cc := root.get_node("ChuyenCanh")
	for c: Array in chuyen:
		if loi > 5:
			break                             # hỏng nặng thì dừng sớm
		var ten := "%s -> %s" % [B[c[0]][0], B[c[1]][0]]
		if current_scene == null or current_scene.scene_file_path != B[c[0]][1]:
			cc.di_toi(B[c[0]][1], "TramXe")
			await _toi(c[0])
		if not _xem_cho(c[0], ten + " (luc di)"):
			continue
		if c[1] == 1:                        # về Trung Châu bằng câu trả lời nhanh
			if not await _noi(1, ten):
				continue
		else:
			if not await _noi(0, ten):
				continue
			var bd: Control = current_scene.find_children("*", "Control", true, false).filter(func(x): return "di_xa" in x).front()
			if bd == null or not bd.mo or not bd.di_xa or not paused:
				_sai(ten + ": ban do chon vung khong mo")
				continue
			await _cho(0.4)
			if c[1] % 2 == 0:                # nửa số chuyến bấm phím, nửa bấm chuột
				await _phim((KEY_0 + c[1]) as Key)
				await _phim(KEY_ENTER)
			else:
				var e := InputEventMouseButton.new()
				e.button_index = MOUSE_BUTTON_LEFT
				e.pressed = true
				e.position = bd._man(bd.TAM[c[1]])
				root.push_input(e, true)          # toạ độ theo màn hình 1280x720 của game
				await process_frame
				await process_frame
		if not cc.dang:
			_sai(ten + ": xe khong chay")
			for x in root.find_children("*", "Control", true, false):
				if "di_xa" in x:
					x.dong()
			continue
		await _toi(c[1])
		if paused:
			_sai(ten + ": game van tam dung")
		if _xem_cho(c[1], ten):
			await _cho(1.0)                    # đứng yên một giây: không được tự rơi vào cổng nào
			_xem_cho(c[1], ten + " (sau 1 giay)")
			xong += 1
			print("%5.1fs  xong %s" % [Time.get_ticks_msec() / 1000.0, ten])
	print("KET QUA: %d/%d chuyen, %d loi" % [xong, chuyen.size(), loi])
	quit(1 if loi else 0)
