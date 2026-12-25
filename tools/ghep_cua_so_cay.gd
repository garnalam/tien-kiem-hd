## Ghép khung cửa sổ cây kỹ năng từ khung túi đồ, lưu ra ui/cay_ky_nang/cua_so.png.
## Chạy: Godot --headless --path . -s tools/ghep_cua_so_cay.gd   (rồi --import)
extends SceneTree


func _initialize() -> void:
	var im: Image = load("res://ui/cay_ky_nang/cua_so_rong.gd").tao()
	var ra := ProjectSettings.globalize_path("res://ui/cay_ky_nang/cua_so.png")
	print("luu ", ra, " ", im.get_size(), " -> ", im.save_png(ra))
	quit()
