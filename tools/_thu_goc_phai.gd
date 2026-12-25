extends SceneTree
## Bấm chuột thật ở góc phải trên: nút góc nhìn, tay nắm nhiệm vụ, bản đồ nhỏ; chụp từng bước.
## Godot --path . --rendering-driver vulkan --script tools/_thu_goc_phai.gd -- <canh.tscn> <thu_muc_anh>
var loi := 0
var ra := ""


func _chuot(p: Vector2, nut: int, bam: bool) -> void:
	var e := InputEventMouseButton.new()
	e.position = root.get_final_transform() * p
	e.global_position = e.position
	e.button_index = nut
	e.pressed = bam
	if bam and nut == MOUSE_BUTTON_LEFT:
		e.button_mask = MOUSE_BUTTON_MASK_LEFT
	Input.parse_input_event(e)


func _di_chuot(p: Vector2, giu := false) -> void:
	var e := InputEventMouseMotion.new()
	e.position = root.get_final_transform() * p
	e.global_position = e.position
	if giu:
		e.button_mask = MOUSE_BUTTON_MASK_LEFT
	Input.parse_input_event(e)


func _bam(p: Vector2, nut := MOUSE_BUTTON_LEFT) -> void:
	_di_chuot(p)
	await process_frame
	_chuot(p, nut, true)
	await process_frame
	_chuot(p, nut, false)
	await create_timer(0.8).timeout
	if not root.has_focus():
		print("     (cua so mat tieu diem luc bam)")


func _kiem(ten: String, dung: bool, gi) -> void:
	print("OK   " if dung else "LOI  ", ten, "  ", gi)
	loi += 0 if dung else 1
	await process_frame
	root.get_texture().get_image().save_png(ra + "gp_" + ten + ".png")


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[1].trim_suffix("/") + "/"
	change_scene_to_file(a[0])
	await create_timer(2.5).timeout
	var may = current_scene.get_node("MayQuay")
	var h = current_scene.get_node("ChienDau").bang
	var cc = root.get_node("ChuyenCanh")
	var g: Vector2 = may.nut.global_position + may.nut.size * 0.5
	await _kiem("dau", may.muc == 1 and h.nv_hien == 1.0, may.nut.text)
	await _bam(g)
	await _kiem("xa", may.ti_le > 1.36, may.nut.text)
	await _bam(g)
	await _kiem("gan", may.ti_le < 0.8, may.nut.text)
	var f6 := InputEventKey.new()
	f6.keycode = KEY_F6
	f6.pressed = true
	Input.parse_input_event(f6)
	await create_timer(0.2).timeout
	await _kiem("f6_da_bo", may.muc == 0, may.nut.text)
	await _bam(g)
	await _kiem("vua", absf(may.ti_le - 1.0) < 0.05 and cc.goc_nhin == 1, may.nut.text)
	await _bam(h._o_nam().get_center())
	await _kiem("thu_vao", h.nv_hien == 0.0 and not cc.nv_mo, h._o_nam())
	h.nhay_nv[1] = 1.2
	await create_timer(0.13).timeout
	await _kiem("nhay", true, "")
	await _bam(h._o_nam().get_center())
	await _kiem("keo_ra", h.nv_hien == 1.0 and cc.nv_mo, h._o_nv())
	await _bam(h._o_ban_do() + h.TAM_BD)
	await _kiem("mo_ban_do", h.ban_do_map.mo, "")
	print("XONG loi ", loi)
	quit()
