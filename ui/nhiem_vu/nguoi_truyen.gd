extends "res://canh/nguoi_cho.gd"
## Người chỉ có mặt trong nhiệm vụ. Dùng hình người trong chợ, hoặc hình nhân vật chơi được (Bạch Nhạn, Yến Sương...):
## tấm ấy có 9 hàng (đứng, đi, chạy x lên, xuống, trái), 16 khung mỗi hàng, vẽ đúng cỡ sẵn.

const TOC_DI := 5.5
var nv_choi := false
var bo_di := Vector3.ZERO       # khác 0: nói xong thì chạy về phía này rồi mất
var con := 0.0
var tu_lai := false


func _ready() -> void:
	super()
	if nv_choi:
		so_hang = 6                       # không có động tác riêng
		var o := anh.get_height() / 9
		hinh.vframes = 9
		hinh.hframes = anh.get_width() / o
		hinh.scale = Vector3(0.88, 1.05, 1.0) * co
		hinh.position.y = 1.41 * co       # như nhân vật chính (nhan_vat.gd _nap_tam)


## Chạy đi rồi biến mất.
func di(huong_di: Vector3) -> void:
	bo_di = huong_di.normalized()
	con = 2.2
	dang_noi = false
	remove_from_group("nguoi_cho")


## Người do việc riêng điều khiển (tu_lai = true): bước một nhịp theo hướng h, hoặc đứng run khi h = 0.
func buoc(h: Vector3, toc_di: float, delta: float) -> void:
	if h == Vector3.ZERO:
		khung = fmod(khung + delta * 6.0, 8.0)
		huong = "xuong"
		phai = false
		hinh.position.x = 0.04 if int(khung * 6.0) % 2 == 0 else -0.04
	else:
		position += h.normalized() * toc_di * delta
		position.y = MatCao.cao_tai(position.x, position.z)
		huong = "trai" if absf(h.x) >= absf(h.z) else "len" if h.z < 0.0 else "xuong"
		phai = huong == "trai" and h.x > 0.0
		khung = fmod(khung + delta * 14.0, 8.0)
		hinh.position.x = 0.0
	hinh.frame = (HANG[huong] + (0 if h == Vector3.ZERO else 3)) * hinh.hframes + (int(khung * hinh.hframes / 8.0) if nv_choi else int(khung))
	hinh.flip_h = phai
	vl.set_shader_parameter("lat", -1.0 if phai else 1.0)


func _process(delta: float) -> void:
	if tu_lai:
		return
	if con > 0.0:
		con -= delta
		position += bo_di * TOC_DI * delta
		position.y = MatCao.cao_tai(position.x, position.z)
		huong = "trai" if absf(bo_di.x) >= absf(bo_di.z) else "len" if bo_di.z < 0.0 else "xuong"
		phai = huong == "trai" and bo_di.x > 0.0
		khung = fmod(khung + delta * 16.0, 8.0)
		hinh.frame = (HANG[huong] + 3) * hinh.hframes + (int(khung * hinh.hframes / 8.0) if nv_choi else int(khung))
		hinh.flip_h = phai
		vl.set_shader_parameter("lat", -1.0 if phai else 1.0)
		if con <= 0.0:
			queue_free()
		return
	super(delta)
	if nv_choi:
		hinh.frame = int(hinh.frame / hinh.hframes) * hinh.hframes + int(khung * hinh.hframes / 8.0) % hinh.hframes
