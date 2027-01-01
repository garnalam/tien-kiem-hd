extends Node3D
## Nhiệm vụ 6 của Chu Dã, phần sau: nhảy ra chặn Chín Mươi Chín. Không thắng được: gục, bấm J liên tục để đứng dậy, lại gục; lần thứ ba thì thôi.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const ROI := preload("res://ui/nhiem_vu/con_roi.gd")
const LAN := 3
const MOI_NHAT := 0.11              # mỗi lần bấm J được bấy nhiêu
const TUT := 0.16                   # mỗi giây tụt bấy nhiêu
const LAU_NHAT := 20.0              # né giỏi tới đâu thì chừng này giây hắn cũng đánh gục
const NOI := ["Nằm yên đó đi.", "Mày đâu phải trận của tao.", "..."]

var may: Node3D
var so: Dictionary
var han: Node3D
var viem: Node3D
var chu: Label3D
var da := 0
var nam := false
var day := 0.0
var gio := 0.0
var het := false
var giu_j := false


func _ready() -> void:
	da = clampi(int(NV._t().dem), 0, LAN - 1)
	viem = ROI.tao("nv_viem_ba", so.cho + Vector3(-4.6, 0, -1.0), true)
	add_child(viem)
	viem.lam("nam")
	han = may.nguoi.tran._tha("nv_chin_muoi_chin", so.cho + Vector3(2.0, 0, 0), true)
	han._doi(han.DUOI)
	may.quai.append(han)
	chu = Label3D.new()
	chu.font = preload("res://ui/phong_chu/ark_pixel_12.ttf")
	chu.font_size = 48
	chu.outline_size = 12
	chu.pixel_size = 0.0125
	chu.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	chu.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	chu.no_depth_test = true
	chu.modulate = Color(1.0, 0.8, 0.4)
	chu.visible = false
	add_child(chu)
	ChuyenCanh.bao("Chặn hắn lại!", 3.0)


func _exit_tree() -> void:
	if nam and is_instance_valid(may.nguoi) and may.nguoi.trang_thai == may.nguoi.KEO:
		may.nguoi._doi(may.nguoi.THUONG)
		may.nguoi.bat_tu = 1.0


func dong() -> String:
	return "Bấm J để đứng dậy" if nam else "Chặn Chín Mươi Chín"


func cho_toi() -> Vector3:
	return han.global_position if is_instance_valid(han) else so.cho


## viec_nv.gd gọi khi nhân vật hết máu.
func guc() -> void:
	if nam or het:
		return
	nam = true
	day = 0.0
	gio = 0.0
	var nv: CharacterBody3D = may.nguoi
	nv.mau = 1.0
	nv.bat_tu = 99.0
	nv.day = Vector3.ZERO
	nv._doi(nv.KEO)
	nv.tran.rung(0.4)
	nv.tran.bui(nv.position)
	_dung_han(true)
	da += 1
	NV.ghi_kich(mini(da, LAN - 1))
	nv.tran.hien_so(han.position + Vector3(0, han.so.cao - 1.8, 0), NOI[da - 1], Color(1.0, 0.93, 0.75), 1.5)
	if da >= LAN:
		_ket()


func _dung_han(co: bool) -> void:
	if is_instance_valid(han):
		han.set_deferred("process_mode", Node.PROCESS_MODE_DISABLED if co else Node.PROCESS_MODE_INHERIT)
		if co:
			han.vl.set_shader_parameter("nhuom", Color.BLACK)


func _process(delta: float) -> void:
	if het or not is_instance_valid(han):
		return
	var nv: CharacterBody3D = may.nguoi
	if not nam:
		han.mau = han.so.mau
		han._ve_thanh()
		if may.dang_noi():
			return
		gio += delta
		if gio > LAU_NHAT and nv.trang_thai == nv.THUONG:
			nv.tran.song_dat(nv.position, 1.4)
			nv.bat_tu = 0.0
			nv.trung_don(99999.0, Vector3.ZERO)
		return
	han.hinh.frame = int(Time.get_ticks_msec() / 200) % 4       # đứng thở, nhìn xuống
	var j := Input.is_physical_key_pressed(KEY_J)
	if j and not giu_j and gio > 0.6:
		day += MOI_NHAT
		nv.tran.bui(nv.position)
	giu_j = j
	gio += delta
	day = maxf(day - TUT * delta, 0.0)
	chu.visible = gio > 0.6
	chu.text = "Bấm J liên tục\n" + "|".repeat(int(day * 20.0)) + ".".repeat(20 - mini(int(day * 20.0), 20))
	chu.global_position = nv.global_position + Vector3(0, 2.4, 0.3)
	if day >= 1.0:
		_day()


func _day() -> void:
	nam = false
	gio = 0.0
	chu.visible = false
	var nv: CharacterBody3D = may.nguoi
	nv._doi(nv.THUONG)
	nv.cho_bam = ""
	nv.mau = nv.mau_toi_da * 0.6
	nv.noi_luc = nv.noi_luc_toi_da
	nv.bat_tu = 1.5
	nv.tran.vong_phep(nv.position, 3.0, 0.6, Color(1.0, 0.5, 0.2))
	_dung_han(false)
	ChuyenCanh.bao("Đứng dậy được rồi. Chặn hắn lại!", 2.0)


func _ket() -> void:
	het = true
	chu.visible = false
	var nv: CharacterBody3D = may.nguoi
	may.dang_do = true
	nv.set_meta("dang_noi", true)
	await get_tree().create_timer(1.8).timeout
	await ChuyenCanh._man_toi(1.0)
	han.queue_free()
	may.quai.clear()
	may.dat_nguoi_choi(so.lui)
	nv._doi(nv.THUONG)
	nam = false
	await get_tree().create_timer(0.7).timeout
	may.hoi_day()
	nv.remove_meta("dang_noi")
	nv.bat_tu = 1.0
	may.dang_do = false
	NV.xong_kich()
	await ChuyenCanh._man_toi(0.0)
