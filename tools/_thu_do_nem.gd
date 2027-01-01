extends SceneTree
## Cầu nước, quạt bay, mũi tên của người tập trong bản đồ: có người thì bay, cất người đi thì thôi, trả người về lại bay.
##   Godot --headless --fixed-fps 60 --path . -s res://tools/_thu_do_nem.gd -- [0..6]
const VIEC := [["res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn", ["ChuongDai"]], ["res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn", ["ChuongHo0", "ChuongHo1", "ChuongSan0", "ChuongSan1"]],
	["res://canh/thuy/van_dao/van_dao.tscn", ["QuatBay"]], ["res://canh/moc/dai_tuyen_moc/dai_tuyen_moc.tscn", ["TenBay"]], ["res://canh/moc/thu_oc/thu_oc.tscn", ["TenBay"]],
	["res://canh/hoa/dau_truong/dau_truong.tscn", ["PhiTieu"]], ["res://canh/hoa/hoa_vuong_cung/hoa_vuong_cung.tscn", ["PhiTieu"]]]
var sai := 0

func _kiem(t: String, dung: bool) -> void:
	print(("đạt: " if dung else "SAI: ") + t)
	sai += 0 if dung else 1

## Trong 4 giây thật có lúc nào thấy đồ ném không (đồ ném chạy theo đồng hồ thật, không theo --fixed-fps).
func _co_bay(n: Node, giay := 4.0) -> bool:
	var het := Time.get_ticks_msec() + giay * 1000.0
	while Time.get_ticks_msec() < het:
		await process_frame
		if n.get_children().any(func(c: Node) -> bool: return c is GeometryInstance3D and not c is CPUParticles3D and c.visible and c.mesh != null if c is MeshInstance3D else c is Node3D and not c is CPUParticles3D and c.visible):
			if not (n.name == "QuatBay" and not n.quat.visible):
				return true
	return false

func _init() -> void:
	await process_frame
	var a := OS.get_cmdline_user_args()      # số thứ tự bản đồ (0-6) để chạy song song; bỏ trống thì chạy hết
	for v: Array in ([VIEC[int(a[0])]] if a.size() > 0 else VIEC):
		change_scene_to_file(v[0])
		for i in 40: await physics_frame
		for t: String in v[1]:
			var n: Node = current_scene.get_node(t)
			var ten: String = v[0].get_file().get_basename() + "/" + t
			_kiem(ten + ": có người thì bay", await _co_bay(n, 6.0))
			var ds: Array = n.nguoi if n.nguoi is Array else [n.nguoi]
			_kiem("%s: biết người ném là ai: %s" % [ten, ds], ds.all(func(x: Variant) -> bool: return x != null))
			for x: Node3D in ds: x.visible = false
			for i in 3: await process_frame
			_kiem(ten + ": cất người thì thôi", not await _co_bay(n, 3.6))
			for x: Node3D in ds: x.visible = true
	print("sai ", sai)
	quit(1 if sai else 0)
