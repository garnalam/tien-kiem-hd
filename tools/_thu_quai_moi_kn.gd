extends SceneTree
## Quái của các map mới gặp hiệu ứng của chiêu: cắt ngang đúng lúc đang ra đòn bằng loạng choạng, trói (mang_di), hất tung, khiêu khích, cháy, độc.
## Sau đó phải đứng dưới đất, vạch báo tắt, đánh tiếp được, và hạ được. Máu và sát thương phải cùng mức với quái cũ.
## Godot --headless --fixed-fps 60 --path . --script tools/_thu_quai_moi_kn.gd -- <loài>
var sai := 0


func _kiem(chu: String, dung: bool) -> void:
	print(("  được  " if dung else "  SAI   ") + chu)
	if not dung: sai += 1


func _initialize() -> void:
	change_scene_to_file("res://canh/tho/dong_co/dong_co.tscn")
	_chay(OS.get_cmdline_user_args()[0])


func _cho(n: int) -> void:
	for i in n: await physics_frame


func _chay(loai: String) -> void:
	await _cho(60)
	var nv: CharacterBody3D = current_scene.find_child("NhanVat", true, false)
	var tran: Node3D
	for q in get_nodes_in_group("quai"):
		tran = q.tran
		q.queue_free()
	await _cho(5)
	var goc: Vector3 = nv.position
	for viec in ["loang", "mang", "tung", "khieu", "chay"]:
		nv.mau = 9999999.0
		nv.position = goc
		var q: Node3D = tran._tha(loai, goc + Vector3(3.0, 0, 0), true)
		q.hinh.visible = true      # loài nằm giả đồ vật chỉ hiện khi người ở xa
		_kiem("%s: máu %d, sát %d cùng mức với quái cũ" % [loai, q.so.mau, q.so.sat], q.so.mau >= 400.0 and q.so.sat >= 80.0)
		var i := 0
		while i < 900 and q.trang_thai != q.DANH:
			nv.position = goc; nv.mau = 9999999.0
			await physics_frame
			i += 1
		_kiem("%s: ra đòn sau %.1f giây" % [viec, i / 60.0], i < 900)
		await _cho(int((q.so.get("lay", 0.55) + 0.15) * 60) if q.so.has("vo") else 12)
		match viec:
			"loang": q.loang_choang(1.0)
			"mang":
				for k in 40:
					q.mang_di(q.position, 1.0)
					await physics_frame
			"tung": q.hat_tung(7.0)
			"khieu": q.khieu_khich(2.0)
			"chay":
				q.bi_chay(3, 5.0); q.bi_doc(2.0, 5.0)
		await _cho(6)
		if viec in ["loang", "tung"] and q.trang_thai != q.DANH:
			_kiem("%s: vạch báo tắt" % viec, q.vach_dat == null or not q.vach_dat.visible)
		if viec == "loang":
			await _cho(24)
			_kiem("loạng choạng: ở dưới đất (cách đất %.2f)" % q.do_bay, q.do_bay < 0.1 or q.so.has("bay"))
		await _cho(150)
		i = 0
		while i < 900 and q.trang_thai != q.DANH:
			nv.position = goc; nv.mau = 9999999.0
			await physics_frame
			i += 1
		_kiem("%s: xong lại đánh tiếp" % viec, i < 900)
		var m0: float = q.mau
		q.trung_nhe(50.0)
		_kiem("%s: nhát nhẹ trừ máu" % viec, q.mau < m0)
		q.trung_don(9999999.0, Vector3(0.1, 0, 0))
		await _cho(200)
		_kiem("%s: hạ được, tan hẳn" % viec, not is_instance_valid(q))
		if is_instance_valid(q): q.queue_free()
	print("%s: sai %d" % [loai, sai])
	quit(1 if sai > 0 else 0)
