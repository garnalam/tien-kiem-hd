extends SceneTree
## Đo nhấp nháy (hai mặt trùng nhau, bóng tự đổ): đóng băng thời gian, nhích vật từng chút nhỏ hơn 1/10 điểm ảnh, chụp mỗi bước.
## Điểm ảnh nào lật màu qua lại nhiều lần là nhấp nháy. Đếm bằng tools/dem_nhap_nhay.py.
## Nút dạng x,z thì rung máy quay tại chỗ đó (soát phần tĩnh của bản đồ).
## Godot --path . --rendering-driver vulkan --script tools/_do_nhap_nhay.gd -- <canh.tscn> <thu_muc_anh> <nut> <nut> ...
const BUOC := 14
var ra := ""
var ten: PackedStringArray
var gio := 0.0
var i := 0
var bong := true
var k := -3
var cam: Camera3D
var vat: Node3D
var goc: Transform3D


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	ra = a[1].trim_suffix("/") + "/"
	ten = a.slice(2)
	change_scene_to_file(a[0])


func _process(delta: float) -> bool:
	gio += delta
	if cam == null:
		if gio < 2.0 or current_scene == null:
			return false
		Engine.time_scale = 0.0
		current_scene.process_mode = Node.PROCESS_MODE_DISABLED
		for n in get_nodes_in_group("nguoi_cho"):
			n.visible = false
		for c in current_scene.find_children("*", "CanvasLayer", true, false):
			(c as CanvasLayer).visible = false
		cam = Camera3D.new()
		root.add_child(cam)
		cam.fov = 22.0
		cam.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		cam.make_current()
	if i >= ten.size():
		return true
	if k == -3:
		var p := ten[i].split(",")
		vat = cam if p.size() == 2 else current_scene.get_node(NodePath(ten[i])) as Node3D
		var tam := Vector3(float(p[0]), 0, float(p[1])) if p.size() == 2 else vat.global_position
		cam.global_transform = Transform3D(Basis(Vector3.RIGHT, deg_to_rad(-33.0)), tam + Vector3(0, 20.4, 32.6))
		goc = vat.transform
		(current_scene.get_node("MatTroi") as DirectionalLight3D).shadow_enabled = bong
	if k > 0:
		root.get_texture().get_image().save_png(ra + "%s_%s_%02d.png" % [ten[i], "bong" if bong else "khong", k])
	vat.transform = Transform3D(goc.basis.rotated(Vector3.BACK, 0.0 if vat == cam else 0.0001 * maxi(k, 0)), goc.origin + Vector3(0, 0.0012 * maxi(k, 0), 0))
	k += 1
	if k > BUOC:
		vat.transform = goc
		k = -3
		if bong:
			bong = false
		else:
			bong = true
			i += 1
	return false
