extends SceneTree
## Kiem tra headless: moi nhan vat trong BO_HINH nap duoc anh di chuyen, anh don danh, combo.gd va so khung khop.
## Chay: godot --headless --path . -s tools/kiem_tra_nv.gd
func _init() -> void:
	var nv = load("res://nhan_vat/nhan_vat.gd")
	var bo: Dictionary = nv.get_script_constant_map()["BO_HINH"]
	var loi := 0
	for ten in bo:
		var d = bo[ten]
		var anh: Texture2D = load(d[0])
		var khoi = load(d[1])
		var cb_s = load("res://chien_dau/%s.gd" % d[2])
		var anh_danh: Texture2D = load("res://chien_dau/%s.png" % d[2])
		if anh == null or khoi == null or cb_s == null or anh_danh == null:
			print("LOI ", ten, " thieu tep"); loi += 1; continue
		var cb: Dictionary = cb_s.get_script_constant_map()
		var o: int = anh.get_height() / 9
		var msg := "%s: o di %d, combo %dx%d" % [ten, o, anh_danh.get_width(), anh_danh.get_height()]
		if cb.has("DON"):
			var cot: int = cb["COT"]
			for dn in cb["DON"]:
				if dn["gio"].size() > cot or dn["trung"] >= dn["gio"].size():
					print("LOI ", ten, " don sai so khung"); loi += 1
			if anh_danh.get_width() != cot * 150: print("LOI ", ten, " be ngang combo"); loi += 1
			msg += ", %d don, CHIEU=%s" % [cb["DON"].size(), cb.get("CHIEU", "")]
		print(msg)
	print("XONG, loi: ", loi)
	quit()
