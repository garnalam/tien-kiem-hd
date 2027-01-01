extends SceneTree
## Shift bấm một cái là chạy nhanh, bấm nữa là đi thường; giữ hay nhả không đổi; sang bản đồ khác vẫn còn.
##   Godot --headless --fixed-fps 60 --path . -s res://tools/_thu_shift.gd
var sai := 0
var nv: CharacterBody3D

func _kiem(t: String, dung: bool) -> void:
	print(("đạt: " if dung else "SAI: ") + t)
	sai += 0 if dung else 1

func _nhan(k: Key, co: bool, lap := false, alt := false) -> void:
	var e := InputEventKey.new()
	e.physical_keycode = k; e.keycode = k; e.pressed = co; e.echo = lap; e.alt_pressed = alt
	Input.parse_input_event(e)

func _cho(n: int) -> void:
	for i in n: await physics_frame

func _vao(c: String) -> void:
	change_scene_to_file(c)
	await _cho(60)
	nv = current_scene.get_node("NhanVat")
	nv.bat_tu = 9999.0

## Tốc độ khi đi sang phải rồi trả lại chỗ cũ.
func _toc() -> float:
	var p := nv.position
	_nhan(KEY_D, true)
	await _cho(25)
	var v := Vector2(nv.velocity.x, nv.velocity.z).length()
	_nhan(KEY_D, false)
	await _cho(15)
	nv.position = p
	return v

func _bam(alt := false) -> void:
	_nhan(KEY_SHIFT, true, false, alt)
	await _cho(3)
	_nhan(KEY_SHIFT, false)
	await _cho(3)

func _init() -> void:
	await process_frame
	root.get_node("ChuyenCanh").bo_hinh = "thuy_quat"
	await _vao("res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn")
	var di: float = nv.toc_do_di; var chay: float = nv.toc_do_chay
	_kiem("mới vào: đi thường", absf(await _toc() - di) < 0.3)
	await _bam()
	_kiem("bấm rồi nhả Shift: chạy nhanh", absf(await _toc() - chay) < 0.3)
	_nhan(KEY_SHIFT, true)
	await _cho(3)
	for i in 20:
		_nhan(KEY_SHIFT, true, true)
		await _cho(1)
	_kiem("giữ lì Shift chỉ tính một lần bấm: về đi thường", absf(await _toc() - di) < 0.3)
	_nhan(KEY_SHIFT, false)
	await _cho(3)
	_kiem("nhả Shift không đổi gì", absf(await _toc() - di) < 0.3)
	await _bam(true)
	_kiem("Alt+Shift không bật", absf(await _toc() - di) < 0.3)
	await _bam()
	nv.len_ngua()
	await _bam()
	nv.xuong_ngua()
	_kiem("đang cưỡi ngựa bấm Shift không đổi", nv.chay_nhanh)
	await _vao("res://canh/thuy/ben_cang/ben_cang.tscn")
	_kiem("sang bản đồ khác vẫn chạy nhanh", absf(await _toc() - chay) < 0.3)
	print("sai ", sai)
	quit(1 if sai else 0)
