extends SceneTree
## Kiểm (không cửa sổ) vũ khí đang đeo có hiện trong 5 chiêu: từng người, từng tấm, đủ 6 bậc; chạy với CHIEU=cu thì không được hiện.
const TB := preload("res://trang_bi/trang_bi.gd")
const KN := preload("res://chien_dau/ky_nang.gd")
func _initialize() -> void:
	var cu := OS.get_environment("CHIEU") == "cu"; var sai := 0; var so := 0; var co := {}
	for phai: String in KN.PHAI:
		for bo: String in KN.PHAI[phai]:
			for t: String in ["kn1", "kn2", "kn3", "kn4", "kn5", "mot_tay"]:
				var p := "res://trang_bi/%s/tay_%s.png" % [bo, t]
				if not ResourceLoader.exists(p): continue
				co[bo] = co.get(bo, 0) + 1
				var tam: Texture2D = load("res://chien_dau/%s_%s.png" % [bo, t]); var v: Texture2D = load(p); var s: Texture2D = load(p.replace(".png", "_so.png"))
				if v.get_size() != tam.get_size(): sai += 1; print("SAI cỡ ", bo, " ", t, v.get_size(), tam.get_size())
				var a := s.get_image(); var o := 0
				for y in range(1, a.get_height()):
					for x in range(0, a.get_width(), 2):
						if a.get_pixel(x, y).g8 > 0: o = maxi(o, a.get_pixel(x, y).r8)
				for b in range(1, 7):
					so += 1; var c: Texture2D = load("res://trang_bi/%s/cay_%d.png" % [bo, b])
					if (o / 8 + 1) * 116 > c.get_height(): sai += 1; print("SAI thiếu ô ", bo, " ", t, " bậc ", b, " ô ", o)
				var vl := ShaderMaterial.new(); vl.shader = load("res://chien_dau/hinh.gdshader")
				if TB._cam_duoc(bo, t) == cu: sai += 1; print("SAI bộ chiêu ", bo, " ", t)
	print("XONG người ", co.size(), " ", co, " lượt ", so, " sai ", sai); quit()
