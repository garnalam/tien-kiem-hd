extends SceneTree
## Vệt sáng cam vẽ liền trong khung đòn của Chu Dã (hoa_dai_dao_combo.png): tìm từng vệt, đổi thành nét mực đen mép than đỏ,
## xếp các ô có vệt vào một tấm nhỏ hoa_dai_dao_vet_muc.png + bảng khung (hoa_dai_dao_vet_muc.gd). Hình gốc không bị sửa.
## Chạy: godot --headless --path . -s res://tools/tach_vet_dao.gd
const COT := 20
const TAM := [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 1), Vector2i(-1, -1), Vector2i(1, -1), Vector2i(-1, 1)]
var im: Image
var w: int
var ra := {}
var khoa := Mutex.new()


func _initialize() -> void:
	im = Image.load_from_file("res://chien_dau/hoa_dai_dao_combo.png")
	im.convert(Image.FORMAT_RGBA8)
	w = im.get_width() / COT
	var hang := im.get_height() / w
	var viec := WorkerThreadPool.add_group_task(_o, COT * hang, 6)
	WorkerThreadPool.wait_for_group_task_completion(viec)
	var ks := ra.keys()
	ks.sort()
	var cot := ceili(sqrt(ks.size()))
	var tam := Image.create(cot * w, ceili(float(ks.size()) / cot) * w, false, Image.FORMAT_RGBA8)
	for i in ks.size():
		tam.blit_rect(ra[ks[i]], Rect2i(0, 0, w, w), Vector2i(i % cot, i / cot) * w)
	tam.save_png("res://chien_dau/hoa_dai_dao_vet_muc.png")
	var f := FileAccess.open("res://chien_dau/hoa_dai_dao_vet_muc.gd", FileAccess.WRITE)
	f.store_string("extends RefCounted\n## Do tools/tach_vet_dao.gd tạo. Khung thứ i của tấm hoa_dai_dao_vet_muc.png ứng với khung KHUNG[i] của hoa_dai_dao_combo.png.\n\nconst COT := %d\nconst O := %d\nconst KHUNG := %s\n" % [cot, w, str(ks)])
	print("vet: ", ks.size(), " khung, tam ", tam.get_size())
	quit()


func _o(k: int) -> void:
	var x0 := k % COT * w
	var y0 := k / COT * w
	var la := {}
	for y in w:
		for x in w:
			var c := im.get_pixel(x0 + x, y0 + y)
			if c.a > 0.5 and c.r > 0.72 and c.g > 0.16 and c.b < 0.5 and c.r - c.b > 0.42:
				la[Vector2i(x, y)] = 1
	var xet := {}
	var lon := {}
	for p: Vector2i in la:
		if xet.has(p):
			continue
		var ds: Array[Vector2i] = [p]
		xet[p] = 1
		var i := 0
		while i < ds.size():
			for d: Vector2i in TAM:
				var q := ds[i] + d
				if la.has(q) and not xet.has(q):
					xet[q] = 1
					ds.append(q)
			i += 1
		if ds.size() > 160:
			for q in ds:
				lon[q] = 1
	if lon.is_empty():
		return
	for lan in 7:      # ruột trắng của vệt nằm sát phần cam
		for q: Vector2i in lon.keys():
			for d: Vector2i in TAM.slice(0, 4):
				var e := q + d
				if not lon.has(e) and e.x >= 0 and e.y >= 0 and e.x < w and e.y < w:
					var c := im.get_pixel(x0 + e.x, y0 + e.y)
					if c.a > 0.5 and c.get_luminance() > 0.72:
						lon[e] = 1
	for lan in 16:      # mũi vệt ngả vàng xanh
		for q: Vector2i in lon.keys():
			for d: Vector2i in TAM.slice(0, 4):
				var e := q + d
				if not lon.has(e) and e.x >= 0 and e.y >= 0 and e.x < w and e.y < w:
					var c := im.get_pixel(x0 + e.x, y0 + e.y)
					if c.a > 0.5 and c.g > c.r - 0.03 and c.g > c.b + 0.07 and c.r > 0.45:
						lon[e] = 1
	var kq := Image.create(w, w, false, Image.FORMAT_RGBA8)
	for q: Vector2i in lon:
		var mep := false
		var sat := false
		for d: Vector2i in [Vector2i(1, 0), Vector2i(0, 1), Vector2i(1, 1)]:
			var e := q + d
			mep = mep or e.x >= w or e.y >= w or im.get_pixel(x0 + e.x, y0 + e.y).a < 0.5
			sat = sat or not lon.has(q + d * 2)
		kq.set_pixel(q.x, q.y, Color("ffe2a0") if mep else Color("ff6a1c") if sat else Color("2a1619") if (q.x + q.y * 3) % 11 == 0 else Color("140a0e"))
	khoa.lock()
	ra[k] = kq
	khoa.unlock()
