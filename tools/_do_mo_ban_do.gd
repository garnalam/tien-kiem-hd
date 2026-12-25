extends SceneTree
var gio := 0.0
var b := 0
var t0 := 0
var h: Node
var dai := 0
var cu := 0
func _initialize() -> void:
	change_scene_to_file(OS.get_cmdline_user_args()[0])
func _tim(x: Node) -> Node:
	if x.has_method("_dau_cong"): return x
	for c in x.get_children():
		var r := _tim(c)
		if r: return r
	return null
func _process(d: float) -> bool:
	gio += d
	var n := Time.get_ticks_msec()
	if b % 2 == 1: dai = maxi(dai, n - cu)
	cu = n
	if gio < 1.5: return false
	gio = 0.0
	if b % 2 == 0:
		h = _tim(root); t0 = Time.get_ticks_msec(); h.ban_do_map.mo_ra(); print("mo_ra ham: ", Time.get_ticks_msec() - t0, " ms"); dai = 0
	else:
		print("khung dai nhat sau khi mo: ", dai, " ms"); h.ban_do_map.dong()
	b += 1
	return b >= 6
