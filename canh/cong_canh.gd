extends Area3D
## Cổng sang bản đồ khác. Đặt bởi tools/noi_ban_do.py (node Cong/<ten> trong mỗi bản đồ).
## Nhân vật bước vào vùng này -> ChuyenCanh.di_toi(toi, cong_den). khoa != "" -> chỉ báo chữ, không đi.

@export_file("*.tscn") var toi := ""
@export var cong_den := ""
@export var vao := Vector3(0, 0, 2.5)    # chỗ đứng khi tới qua cổng này (lệch từ tâm cổng vào trong bản đồ)
@export var huong_vao := ""              # hướng nhìn khi tới: len/xuong/trai/phai
@export var khoa := ""                   # cổng chưa mở: dòng chữ báo

var nghi := 0.3
var da_trong := false     # nhân vật đã ở trong vùng cổng (chỉ kích khi vừa bước vào)


func _ready() -> void:
	monitoring = true


func _physics_process(delta: float) -> void:
	if nghi > 0.0:
		nghi -= delta
		return
	var trong := false
	for b in get_overlapping_bodies():
		if b.name == "NhanVat":
			trong = true
	if trong and not da_trong and not ChuyenCanh.dang:
		if khoa != "":
			ChuyenCanh.bao(khoa)
		else:
			ChuyenCanh.di_toi(toi, cong_den)
	da_trong = trong
