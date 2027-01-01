extends SceneTree
## Đi thử Chiến Trường Cổ bằng phím như người chơi: các lối phải thông, chỗ chặn phải chặn, cổng Đông còn khóa.
## Godot --headless --path . --script tools/_thu_chien_truong_co.gd
const LOI := {
	"giua": [Vector2(39, -3.2), Vector2(31, 2.6), Vector2(16, 9.6), Vector2(2, 8), Vector2(-6.4, -1), Vector2(-6.4, -7.6), Vector2(-9, -13.4), Vector2(-22, -14.6), Vector2(-30, -11.6), Vector2(-34.6, -11)],
	"dong_bac": [Vector2(38, -3.4), Vector2(31, -5), Vector2(28.8, -12), Vector2(23.4, -18.4), Vector2(17.6, -21.8), Vector2(6, -21), Vector2(-5, -17), Vector2(-9, -13.4)],
	"nam": [Vector2(2, 8), Vector2(-8, 10), Vector2(-22, 9), Vector2(-33, 10.4)],
	"goc_tay_nam": [Vector2(-8, 10), Vector2(-14, 24.4), Vector2(-28, 26), Vector2(-39, 22.8)],
	"goc_dong_nam": [Vector2(6, 11), Vector2(17, 17.4), Vector2(30, 24), Vector2(36, 14), Vector2(39, -1)],
	"tay": [Vector2(-34.6, -10), Vector2(-39, -5), Vector2(-39.6, 2), Vector2(-33, 3.4)],
}
## tên: chỗ đứng, hướng đi, trục phải bị chặn ("x"/"z"), giá trị không được vượt qua, 1 = không được lớn hơn, -1 = không được nhỏ hơn
const CHAN := {
	"khe_tay_tu_nam": [Vector2(-22, 6), Vector2(0, -1), "z", -0.6, -1], "khe_tay_tu_bac": [Vector2(-20, -5), Vector2(0, 1), "z", 0.0, 1], "khe_dong_tu_nam": [Vector2(8, -11), Vector2(0, -1), "z", -15.8, -1], "khe_dong_tu_bac": [Vector2(10, -20.4), Vector2(0, 1), "z", -16.4, 1],
	"ho_tu_tay": [Vector2(28, -14), Vector2(1, 0), "x", 32.4, 1], "ho_tu_nam": [Vector2(41, -4), Vector2(0, -1), "z", -8.4, -1], "ho_tu_bac": [Vector2(38, -22), Vector2(0, 1), "z", -20.2, 1],
	"so_quy": [Vector2(-17, -16.8), Vector2(0, -1), "z", -20.6, -1], "lo_lua": [Vector2(8.5, -20), Vector2(0, -1), "z", -24.6, -1], "thanh": [Vector2(26.6, -20), Vector2(0, -1), "z", -25.4, -1], "vach_bac": [Vector2(15.6, -21), Vector2(0, -1), "z", -26.4, -1], "thap_go": [Vector2(-1, -20), Vector2(0, -1), "z", -25.2, -1],
	"mep_tay": [Vector2(-41, 14), Vector2(-1, 0), "x", -44.8, -1], "mep_nam": [Vector2(-15.4, 25), Vector2(0, 1), "z", 29.4, 1], "mep_dong": [Vector2(40, 14), Vector2(1, 0), "x", 45.0, 1], "goc_tay": [Vector2(-40, -9), Vector2(-0.3, -1), "z", -13.4, -1], "trong": [Vector2(19.6, 27), Vector2(0, -1), "z", 23.0, -1],
}
var nv: CharacterBody3D
var loi := 0

func _di(h: Vector2) -> void:
	for t in [["ui_left", -h.x], ["ui_right", h.x], ["ui_up", -h.y], ["ui_down", h.y]]:
		if t[1] > 0.01: Input.action_press(t[0], t[1])
		else: Input.action_release(t[0])

func _initialize() -> void:
	change_scene_to_file("res://canh/kim/chien_truong_co/chien_truong_co.tscn")
	await create_timer(1.5).timeout
	nv = current_scene.get_node("NhanVat")
	for q in current_scene.get_node("ChienDau").get_children():
		if "loai" in q: q.queue_free()
	Engine.time_scale = 4.0
	Engine.physics_ticks_per_second = 240
	for ten in LOI:
		var ds: Array = LOI[ten]
		nv.position = Vector3(ds[0].x, 0.1, ds[0].y)
		await physics_frame
		var toi := 0
		for i in range(1, ds.size()):
			var het: float = Vector2(nv.position.x, nv.position.z).distance_to(ds[i]) / 3.0 + 2.5
			while het > 0.0:
				var v: Vector2 = ds[i] - Vector2(nv.position.x, nv.position.z)
				if v.length() < 0.5: break
				_di(v.normalized())
				await physics_frame
				het -= 1.0 / 60.0
			if Vector2(nv.position.x, nv.position.z).distance_to(ds[i]) > 0.8:
				print("  <<< KẸT ở %s, đang tới %s" % [nv.position.snapped(Vector3(.1, .1, .1)), ds[i]])
				break
			toi = i
		_di(Vector2.ZERO)
		if toi < ds.size() - 1: loi += 1
		print("LỐI %s: %d/%d" % [ten, toi, ds.size() - 1])
	for ten in CHAN:
		var c: Array = CHAN[ten]
		nv.position = Vector3(c[0].x, 0.1, c[0].y)
		await physics_frame
		_di(c[1])
		for i in 200: await physics_frame
		_di(Vector2.ZERO)
		var g: float = nv.position.x if c[2] == "x" else nv.position.z
		var ok: bool = g <= c[3] if c[4] > 0 else g >= c[3]
		var di: float = Vector2(nv.position.x, nv.position.z).distance_to(c[0])
		if not ok: loi += 1
		print("CHẶN %s: dừng ở %s, đi được %.1f %s" % [ten, nv.position.snapped(Vector3(.1, .1, .1)), di, "" if ok else "<<< LỌT QUA"])
	for c in [["Dong", Vector2(40, -2.8), Vector2(1, 0)]]:      # cổng TayBac đã thông, thử ở tools/_thu_kiem_trung_chan.gd
		nv.position = Vector3(c[1].x, 0.1, c[1].y)
		await physics_frame
		_di(c[2])
		var xa := nv.position; var cao := 0.0
		for i in 420:
			await physics_frame
			cao = maxf(cao, nv.position.y)
			if (nv.position - xa).length() > (nv.position - Vector3(c[1].x, 0, c[1].y)).length() * 9: pass
		_di(Vector2.ZERO)
		print("CỔNG %s: đứng ở %s, bước lên cao nhất %.1f, cảnh %s" % [c[0], nv.position.snapped(Vector3(.1, .1, .1)), cao, current_scene.name])
	print("SỐ LỖI ", loi)
	quit()
