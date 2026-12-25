extends MatCao
## Các gò tuyết thoải: mặt cong trơn, đi lên từ mọi phía. Mỗi gò: (x, z, bán kính x, bán kính z), độ cao ở `cao_go`.
## Công thức phải khớp với lưới gò trong tools/kim_dong_tuyet.py.

@export var go: PackedVector4Array = []
@export var cao_go: PackedFloat32Array = []


func lay(x: float, z: float) -> float:
	var y := 0.0
	for i in go.size():
		var g := go[i]
		var k := 1.0 - pow((x - g.x) / g.z, 2.0) - pow((z - g.y) / g.w, 2.0)
		if k > 0.0:
			y = maxf(y, cao_go[i] * pow(k, 1.5))
	return y
