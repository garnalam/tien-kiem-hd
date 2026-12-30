extends Node3D
## Rễ thông đâm từ dưới đất lên (tinh rễ thông, Rừng Thông Núi): đất nứt báo trước dưới chân người, một nhịp sau rễ mới trồi. Bước ra khỏi vết nứt là tránh được.

const CHO := 0.72        # đất nứt bấy nhiêu giây rồi rễ mới lên
const TAM := 1.05        # đứng cách tâm vết nứt trong khoảng này thì trúng
const DUNG := 0.62       # rễ đứng lại bấy nhiêu giây rồi rút xuống
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")

var tran: Node3D
var nguoi: CharacterBody3D
var chu: Node3D            # con đã cắm tay xuống đất (có thể đã chết khi rễ chưa lên)
var sat := 12.0
var gio := 0.0
var da_len := false
var nut: MeshInstance3D
var re: Sprite3D


func _ready() -> void:
	position.y = MatCao.cao_tai(position.x, position.z)
	nut = tran.mat_phang("re_nut", self, Vector3.RIGHT.rotated(Vector3.UP, randf() * TAU), Vector2(2.7, 2.7), 0.0)
	nut.position.y = 0.05
	nut.scale = Vector3.ONE * 0.2
	re = DUNG_HINH.tao("re_troi", 6, 1, false)
	re.position.y = 31.0 * 0.04375 - 0.1        # gốc rễ ở hàng 71 của ô 80
	re.visible = false
	add_child(re)


## Sắp đâm lên ngay chỗ người đứng: lướt lúc này là né hoàn hảo.
func sap_len() -> bool:
	return not da_len and gio > CHO - 0.35 and _cach() < TAM + 0.3


func _cach() -> float:
	return Vector2(nguoi.position.x - position.x, nguoi.position.z - position.z).length()


func _physics_process(delta: float) -> void:
	delta *= tran.nhip_quai()                      # né hoàn hảo thì rễ cũng lên chậm lại
	gio += delta
	if not da_len:
		nut.scale = Vector3.ONE * lerpf(0.2, 1.0, smoothstep(0.0, CHO * 0.8, gio))
		nut.position.x = 0.03 * sin(gio * 70.0) * gio / CHO      # đất rung, càng gần lúc lên càng mạnh
		if int(gio / 0.16) != int((gio - delta) / 0.16):
			tran.bui(position + Vector3(randf_range(-0.6, 0.6), 0, randf_range(-0.2, 0.5)))
		if gio < CHO:
			return
		da_len = true
		re.visible = true
		tran.rung(0.12)
		tran.no(position + Vector3(0, 0.4, 0.2), 0.7, Color(0.8, 0.6, 0.4))
		if _cach() < TAM and nguoi.mau > 0.0:
			var ra := nguoi.position - position
			ra.y = 0.0
			nguoi.trung_don(sat * randf_range(0.85, 1.15), (ra.normalized() if ra.length() > 0.1 else Vector3.BACK) * 7.0, chu if is_instance_valid(chu) else null)
	var t := gio - CHO
	if t < DUNG:
		re.frame = mini(int(t / 0.05), 2) if t < 0.15 else 3 + int(t * 8.0) % 2
	elif t < DUNG + 0.2:
		re.frame = 5 if t < DUNG + 0.08 else 1 if t < DUNG + 0.14 else 0
		nut.scale = Vector3.ONE * (1.0 - (t - DUNG) * 3.0)
	else:
		queue_free()
