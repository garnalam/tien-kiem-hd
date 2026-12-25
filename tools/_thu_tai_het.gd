extends SceneTree
# Nạp thử mọi script .gd của game (không tính tools) để lộ lỗi mã. Không cửa sổ.
func _initialize() -> void:
	var n := 0
	for g in ["res://canh", "res://chien_dau", "res://nhan_vat", "res://ui"]: n += _quet(g)
	print("đã nạp ", n, " tệp"); quit()
func _quet(d: String) -> int:
	var n := 0
	for f in DirAccess.get_files_at(d):
		if f.ends_with(".gd") or f.ends_with(".tscn"):
			n += 1
			var r = load(d + "/" + f)
			if r == null or (r is GDScript and not r.can_instantiate()): print("HỎNG ", d, "/", f)
	for c in DirAccess.get_directories_at(d): n += _quet(d + "/" + c)
	return n
