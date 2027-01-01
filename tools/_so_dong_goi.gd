extends SceneTree
## Ghi mọi thuộc tính lưu trong các bản đồ (SceneState) ra tệp, để so bản gốc với bản đóng gói (tools/dong_goi.sh gọi hai lần rồi diff).
## Godot_console --headless [--path . | --main-pack x.pck] --script .../_so_dong_goi.gd -- <ra.txt> <canh.tscn>...
func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var f := FileAccess.open(a[0], FileAccess.WRITE)
	for m in a.slice(1):
		var p: PackedScene = load(m)
		if p == null:
			f.store_line(m + " KHONG NAP DUOC")
			continue
		var s := p.get_state()
		for i in s.get_node_count():
			for j in s.get_node_property_count(i):
				var v: Variant = s.get_node_property_value(i, j)
				if v is Object or v is Array or v is Dictionary:
					v = "(%s)" % type_string(typeof(v))
				f.store_line("%s|%s|%s|%s %s" % [m.get_file(), s.get_node_path(i), s.get_node_property_name(i, j), type_string(typeof(v)), str(v).left(160)])
	f.close()
	quit()
