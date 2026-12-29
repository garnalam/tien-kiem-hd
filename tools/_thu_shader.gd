extends SceneTree
# Soát mã shader chien_dau/hinh.gdshader (chạy không cửa sổ): in danh sách thông số; bản cố tình làm hỏng phải báo lỗi.
func _initialize() -> void:
	var s: Shader = load("res://chien_dau/hinh.gdshader")
	print("tot: ", s.get_shader_uniform_list().map(func(x): return x.name))
	print("mo: ", load("res://chien_dau/hinh_mo.gdshader").get_shader_uniform_list().map(func(x): return x.name))
	print("dat: ", load("res://chien_dau/mat_dat.gdshader").get_shader_uniform_list().map(func(x): return x.name))
	var h := Shader.new(); h.code = s.code.replace("vec3 v = VERTEX * lui;", "vec3 v = VERTEX * luii;")
	print("hong: ", h.get_shader_uniform_list().map(func(x): return x.name))
	quit()
