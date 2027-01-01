extends "res://ui/nhiem_vu/kich_goc.gd"
## Đi qua các hàng lửa đang thở (Đan Hà 1): lửa phồng lên rồi hạ xuống, bước qua đúng lúc nó hạ; sai thì bỏng, về lại đầu.
## so.cho: chỗ bắt đầu; so.hang: số hàng; so.cach: hai hàng cách nhau (m, về phía đông); so.rong: nửa bề rộng của lối

const LUA := preload("res://canh/lua_chay.gd")
const CHU_KY := 2.6
const HA := 0.5                  # lửa thấp hơn mức này thì bước qua được

var hang: Array = []
var gio := 0.0
var bong := 0                    # đã bỏng mấy lần
var truoc := 0.0
var che := 0.0


func _ready() -> void:
	for i in int(so.hang):
		var ds := []
		for j in 5:
			var l := Node3D.new()
			l.set_script(LUA)
			l.lua_dam = true
			l.co = 2.0
			l.nang_den = 0.7 if j == 2 else 0.0
			l.tam_den = 5.0
			add_child(l)
			l.global_position = dat(Vector3(_x(i), 0, so.cho.z + lerpf(-so.rong, so.rong, j / 4.0)))
			ds.append(l)
		hang.append(ds)
	truoc = nv().global_position.x
	ChuyenCanh.bao(so.nhac, 7.0)


func _x(i: int) -> float:
	return so.cho.x + 2.4 + i * float(so.cach)


## Lửa của hàng i đang cao bao nhiêu (0..1).
func _cao(i: int) -> float:
	return 0.5 - 0.5 * cos(TAU * (gio / CHU_KY - i * 0.23))


func dong() -> String:
	var qua := 0
	for i in hang.size():
		if nv().global_position.x > _x(i):
			qua += 1
	return "Qua lửa %d/%d" % [qua, hang.size()]


func cho_toi() -> Vector3:
	return so.cho + Vector3(2.4 + hang.size() * float(so.cach) + 1.0, 0, 0)


func _process(delta: float) -> void:
	gio += delta
	che -= delta
	for i in hang.size():
		var c := _cao(i)
		for l: Node3D in hang[i]:
			l.scale = Vector3(0.55 + 0.45 * c, 0.12 + 1.1 * c, 0.55 + 0.45 * c)
	if het or ban():
		return
	var n := nv()
	var x := n.global_position.x
	var trong_loi: bool = absf(n.global_position.z - so.cho.z) < float(so.rong) + 1.6
	if not trong_loi and x > _x(0) - 0.5 and x < _x(hang.size() - 1) + 1.0 and che <= 0.0:
		_ve("Lối ở giữa hai hàng đá cơ mà.")
		return
	for i in hang.size():
		if (absf(x - _x(i)) < 0.4 or (truoc - _x(i)) * (x - _x(i)) < 0.0) and _cao(i) > HA and che <= 0.0:
			_ve("Bỏng rồi! Đợi nó hạ xuống hẵng bước.")
			return
	truoc = x
	if x > _x(hang.size() - 1) + 0.9:
		noi(n.global_position + Vector3(0, 1.2, 0), "Qua rồi!", VANG, 1.6)
		n.tran.vong_phep(n.global_position, 3.4, 0.9, Color(1.0, 0.6, 0.25))
		xong(1.8)


func _ve(chu: String) -> void:
	che = 1.2
	bong += 1
	var n := nv()
	n.tran.no(n.global_position + Vector3(0, 1.0, 0.2), 1.0, Color(1.0, 0.5, 0.2))
	n.tran.rung(0.25)
	n.van = Vector3.ZERO
	may.dat_nguoi_choi(so.cho)
	truoc = so.cho.x
	ChuyenCanh.bao(chu, 2.5)
