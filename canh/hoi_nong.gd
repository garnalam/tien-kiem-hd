extends "res://canh/lua_chay.gd"
## Hơi nước bốc từ nồi mì, lồng hấp: cụm hơi trắng tròn bay lên rồi tan, không lửa, không đèn.


func _ready() -> void:
	var p := _hat(9, 2.0, Vector2(0.55, 0.9), 0.14, 0.42,
		_mau([Color(1, 1, 1, 0.0), Color(1, 1, 1, 0.5), Color(1, 1, 1, 0.28), Color(1, 1, 1, 0.0)]), false, 0.12)
	var g := Gradient.new()
	g.offsets = PackedFloat32Array([0.0, 0.55, 1.0])
	g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.8), Color(1, 1, 1, 0)])
	var a := GradientTexture2D.new()               # chấm tròn 12 điểm, lọc gần: ra cụm hơi kiểu điểm ảnh
	a.gradient = g
	a.width = 12
	a.height = 12
	a.fill = GradientTexture2D.FILL_RADIAL
	a.fill_from = Vector2(0.5, 0.5)
	a.fill_to = Vector2(1.0, 0.5)
	var vl: StandardMaterial3D = (p.draw_pass_1 as QuadMesh).material
	vl.albedo_texture = a
	vl.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST


func _process(_delta: float) -> void:
	pass
