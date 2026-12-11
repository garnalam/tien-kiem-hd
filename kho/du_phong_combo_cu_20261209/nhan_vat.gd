extends CharacterBody3D
## Nhân vật chính: mũi tên/WASD đi, Shift chạy, J chém, K chiêu, L lướt né.
## Giữ J gồng rồi thả ra kiếm khí; J-J-K hất tung quái; đang lướt bấm J thì đâm xuyên.

@export var toc_do_di := 3.5
@export var toc_do_chay := 6.5
## Giới hạn vùng được đi trên bản đồ (x, z).
@export var gioi_han_min := Vector2(-17, -12)
@export var gioi_han_max := Vector2(17, 12)
@export_group("Đánh nhau")
@export var mau_toi_da := 100.0
@export var kiem_khi_toi_da := 100.0
@export var kiem_khi_dau := 25.0      # có sẵn lúc vào trận
@export var sat_thuong := 12.0
@export var tam_chem := 2.8
@export var sat_thuong_chieu := 40.0
@export var kiem_khi_chieu := 25.0
@export var kiem_khi_chem := 4.0      # mỗi con trúng đòn 1, 2 (đòn 3 gấp đôi)
@export var kiem_khi_ne := 20.0       # né hoàn hảo
@export var cho_chieu := 1.2
@export var cho_luot := 0.8
@export var sat_kiem_khi := 24.0      # kiếm khí bay khi gồng vừa, gồng đầy gấp đôi
@export var nhan_hat := 1.5           # hất tung
@export var nhan_dam := 1.5           # lướt đâm
@export var nhan_phan_cong := 3.0     # phản công mạnh gấp mấy
@export var gio_phan_cong := 1.4      # né xong còn bao lâu để phản công

## Bộ hình đi/đứng/chạy: [ảnh, bản đồ khối]. Bấm F2 trong game để đổi qua lại.
## kim1_nam: nhân vật mới (tools/lam_bo_tt.py -> tools/dua_vao_game.py). Đòn đánh vẫn là hình cũ (combo.png).
const BO_HINH := {
	"kim1_nam": ["res://nhan_vat/kim1_nam_di_chuyen.png", "res://nhan_vat/kim1_nam_di_chuyen_khoi.png"],
	"goc": ["res://nhan_vat/di_chuyen.png", "res://nhan_vat/di_chuyen_khoi.png"],
}
@export_enum("kim1_nam", "goc") var bo_hinh := "kim1_nam"
const O := 72  # mỗi khung hình 72x72 pixel
const KIEU := ["dung", "di", "chay"]
const HUONG_TEN := ["len", "xuong", "trai"]
const SO_KHUNG := [8, 8, 8]
const DUNG_HINH := preload("res://chien_dau/dung_hinh.gd")
const COMBO := preload("res://chien_dau/combo.gd")  # giờ từng khung của 9 đòn
const THE := {"trai": 0, "xuong": 1, "len": 2}
const GIO_LUOT := 0.26
const HANG_HAT := 12   # hàng hất tung trong combo.png
const HANG_DAM := 15   # hàng đâm
const GIO_GONG := [0.4, 1.0]  # gồng bao lâu thì lên mức 1, mức 2
const TOC_DAM := 26.0
const VANG := Color(1.0, 0.8, 0.3)
const CHO_NOI := 0.35  # nghỉ lâu hơn thế này thì combo về đòn 1

enum { THUONG, CHEM, CHIEU, LUOT, DAU, CHET, GONG, DAM }

var huong := "xuong"
var trang_thai := THUONG
var dong_ho := 0.0        # thời gian trong trạng thái hiện tại
var khung := 0
var van := Vector3.ZERO   # vận tốc đang có, đổi từ từ cho mượt
var dung := 0.0           # khựng khi chém trúng
var t_chieu := 0.0
var don := 0              # đòn thứ mấy trong combo: 0, 1 ngang; 2 nhảy bổ
var gio_noi := 0.0        # còn bao lâu để bấm nối đòn
var cho_bam := ""         # phím bấm sớm, làm ngay khi rảnh
var gio_bam := 0.0
var da_trung := false
var ngam := Vector3.BACK  # hướng đang nhắm đánh, góc nào cũng được
var dich: Node3D          # con quái đang nhắm
var phan_cong := 0.0      # còn bao lâu được phản công
var la_phan := false      # nhát đang chém là phản công
var giu_j := 0.0          # đã giữ phím J bao lâu
var muc := 0              # đang gồng tới mức mấy
var la_tha := 0           # nhát đang chém thả kiếm khí mức mấy
var da_dam := {}          # các con đã bị đâm trong lần này
var dau_dam := Vector3.ZERO
var t_dam := 0.0
var vet_dam: MeshInstance3D
var da_ne := false        # lần lướt này đã tính né hoàn hảo chưa
var huong_luot := Vector3.ZERO
var bong_mo := 0.0
var day := Vector3.ZERO   # bị đẩy lùi
var bat_tu := 0.0
var nhay := 0.0           # còn nhấp nháy bao lâu
var mau := 100.0
var kiem_khi := 0.0
var hoi_chieu := 0.0
var hoi_luot := 0.0
var cho_dau := Vector3.ZERO
var tran: Node3D          # chien_dau.gd tự gán

@onready var hinh: AnimatedSprite3D = $Hinh
var hinh_danh: Sprite3D
var vet: Sprite3D
var vl_danh: ShaderMaterial
var vl_vet: ShaderMaterial


func _ready() -> void:
	_nap_hinh(bo_hinh)
	hinh.play("dung_xuong")

	collision_layer = 2
	collision_mask = 1
	add_to_group("nhan_vat")
	cho_dau = position
	mau = mau_toi_da
	kiem_khi = kiem_khi_dau
	# Ô 150x150, chân ở (75, 112): cao 1.716 thì chân trùng với hình đi.
	hinh_danh = DUNG_HINH.tao("combo", COMBO.COT, COMBO.HANG, true)
	hinh_danh.position.y = 1.716
	hinh_danh.visible = false
	add_child(hinh_danh)
	vl_danh = hinh_danh.material_override
	vet = DUNG_HINH.tao("combo_vet", COMBO.COT, COMBO.HANG_VET, false)
	vet.position.y = 1.716
	vet.visible = false
	add_child(vet)
	vl_vet = vet.material_override
	vl_vet.set_shader_parameter("phat", 1.15)


## Cắt ảnh thành 9 animation: dung_len, dung_xuong, dung_trai, di_len, ...
func _nap_hinh(ten_bo: String) -> void:
	bo_hinh = ten_bo
	var anh: Texture2D = load(BO_HINH[ten_bo][0])
	var bo := SpriteFrames.new()
	for k in 3:
		for h in 3:
			var ten: String = KIEU[k] + "_" + HUONG_TEN[h]
			bo.add_animation(ten)
			bo.set_animation_speed(ten, [6.0, 12.0, 17.0][k])
			for i: int in SO_KHUNG[k]:
				var khung_anh := AtlasTexture.new()
				khung_anh.atlas = anh
				khung_anh.region = Rect2(i * O, (k * 3 + h) * O, O, O)
				bo.add_frame(ten, khung_anh)
	var dang := String(hinh.animation)
	var khung_cu := hinh.frame
	hinh.sprite_frames = bo
	var vl: ShaderMaterial = hinh.material_override
	vl.set_shader_parameter("anh", anh)
	vl.set_shader_parameter("khoi", load(BO_HINH[ten_bo][1]))
	if bo.has_animation(dang):
		hinh.play(dang)
		hinh.frame = khung_cu


func _unhandled_key_input(e: InputEvent) -> void:
	if not e.pressed or e.echo:
		return
	if e.physical_keycode == KEY_F2:
		_nap_hinh("goc" if bo_hinh == "kim1_nam" else "kim1_nam")
		return
	match e.physical_keycode:
		KEY_J: cho_bam = "chem"
		KEY_K: cho_bam = "chieu"
		KEY_L: cho_bam = "luot"
		_: return
	gio_bam = 0.35


func _physics_process(delta: float) -> void:
	gio_bam -= delta
	if dung > 0.0:
		dung -= delta
		return
	dong_ho += delta
	if gio_bam <= 0.0:
		cho_bam = ""
	giu_j = giu_j + delta if Input.is_physical_key_pressed(KEY_J) else 0.0
	if trang_thai != CHEM:
		gio_noi -= delta
	bat_tu = maxf(bat_tu - delta, 0.0)
	nhay = maxf(nhay - delta, 0.0)
	hoi_chieu = maxf(hoi_chieu - delta, 0.0)
	hoi_luot = maxf(hoi_luot - delta, 0.0)
	phan_cong = maxf(phan_cong - delta, 0.0)
	day = day.move_toward(Vector3.ZERO, 40.0 * delta)

	var d := _doc_phim()
	_nhan_lenh(d)
	_thu_gong(d)
	match trang_thai:
		THUONG: _thuong(d, delta)
		CHEM: _chem(delta)
		CHIEU: _chieu(delta)
		LUOT: _luot(delta)
		GONG: _gong(d)
		DAM: _dam(delta)
		DAU: _dau()
		CHET: _chet()
	velocity = van + day
	velocity.y = 0.0
	move_and_slide()
	position.x = clampf(position.x, gioi_han_min.x, gioi_han_max.x)
	position.z = clampf(position.z, gioi_han_min.y, gioi_han_max.y)
	position.y = 0.0
	hinh.material_override.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)
	# Vừa bị đánh thì nhấp nháy, nhưng đang ra đòn thì luôn hiện rõ
	hinh.visible = nhay <= 0.0 or trang_thai != THUONG or int(nhay * 16.0) % 2 == 0
	hinh_danh.visible = trang_thai != THUONG
	hinh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if trang_thai == THUONG \
		else GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY


func _nhan_lenh(d: Vector2) -> void:
	if cho_bam == "" or trang_thai in [DAU, CHET]:
		return
	# Lướt cắt ngang được đòn chém; các lệnh khác phải đợi đòn gần xong.
	if cho_bam == "luot":
		if hoi_luot > 0.0 or trang_thai == LUOT:
			return
		cho_bam = ""
		if d != Vector2.ZERO:
			_quay(d)
		huong_luot = Vector3(d.x, 0, d.y).normalized() if d != Vector2.ZERO else nhin()
		hoi_luot = cho_luot
		bat_tu = maxf(bat_tu, 0.28)
		bong_mo = 0.0
		da_ne = false
		_doi(LUOT)
		tran.bui(position)
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			if q.sap_trung():
				_ne_hoan_hao(q)
				break
		return
	if cho_bam == "chem" and phan_cong > 0.0 and trang_thai != CHIEU and (trang_thai != LUOT or dong_ho > 0.08):
		if _phan_cong():
			return
	# Đang lướt mà bấm chém: đâm xuyên qua cả hàng quái
	if trang_thai == LUOT:
		if cho_bam == "chem" and dong_ho > 0.1:
			cho_bam = ""
			_vao_dam(d)
		return
	# J-J-K: hất tung, không tốn kiếm khí
	if cho_bam == "chieu" and sap_hat():
		if trang_thai == THUONG or khung > _don_nay().trung + 1:
			cho_bam = ""
			_ngam(d, 4.5)
			don = 3
			_doi(CHEM)
			_dat_khung(0)
		return
	if trang_thai != THUONG and not (trang_thai == CHEM and khung >= _don_nay().gio.size() - 3) \
			and not (trang_thai == DAM and t_dam > 0.26):
		return
	if cho_bam == "chem":
		cho_bam = ""
		_ngam(d, 4.5)
		don = don + 1 if don < 2 and (trang_thai in [CHEM, DAM] or gio_noi > 0.0) else 0
		_doi(CHEM)
		_dat_khung(0)
	elif cho_bam == "chieu":
		if hoi_chieu > 0.0:
			return
		cho_bam = ""
		if kiem_khi < kiem_khi_chieu:
			tran.hien_so(position, "Thiếu kiếm khí", Color(0.5, 0.85, 1.0), 0.8)
			return
		_ngam(d, 7.5)
		kiem_khi -= kiem_khi_chieu
		hoi_chieu = cho_chieu
		_doi(CHIEU)
		khung = 0
		t_chieu = 0.0
		tran.vong_phep(position, 3.4, 0.75)


## Nhắm con quái hợp ý nhất: đang bấm hướng nào thì tìm phía đó, không bấm thì con gần nhất.
## Không có con nào thì đánh theo hướng bấm.
func _ngam(d: Vector2, tam: float) -> void:
	var muon := Vector3(d.x, 0, d.y).normalized() if d != Vector2.ZERO else nhin()
	dich = null
	ngam = muon
	var tot := INF
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		if not q.con_song() or xa > tam or xa < 0.05:
			continue
		var thang := v.normalized().dot(muon)
		if d != Vector2.ZERO and thang < 0.35:
			continue
		if xa - 1.5 * thang < tot:
			tot = xa - 1.5 * thang
			dich = q
			ngam = v.normalized()
	_quay(Vector2(ngam.x, ngam.z))


func _con_dich() -> bool:
	return is_instance_valid(dich) and dich.con_song()


## Lướt đúng lúc quái chớp đỏ: quái chậm hẳn lại, được một nhát phản công.
func _ne_hoan_hao(q: Node3D) -> void:
	da_ne = true
	dich = q
	phan_cong = gio_phan_cong
	bat_tu = maxf(bat_tu, tran.GIO_CHAM)
	hoi_luot = minf(hoi_luot, 0.35)
	kiem_khi = minf(kiem_khi + kiem_khi_ne, kiem_khi_toi_da)
	dung = 0.06
	tran.lam_cham()
	tran.vong_phep(position, 2.8, 0.6)
	tran.hien_so(position, "Né hoàn hảo!", Color(1.0, 0.85, 0.35), 1.1)
	_khung_danh(COMBO.HANG_LUOT, THE[huong] * 4)
	_de_bong(0.7, 0.0, VANG)


## Áp sát con vừa né rồi bổ một nhát thật nặng. Không còn con nào gần thì thôi.
func _phan_cong() -> bool:
	if not _con_dich() or position.distance_to(dich.position) > 8.0:
		_ngam(Vector2.ZERO, 8.0)
	if not _con_dich():
		return false
	cho_bam = ""
	phan_cong = 0.0
	ngam = (dich.position - position).normalized()
	_quay(Vector2(ngam.x, ngam.z))
	don = 2
	_doi(CHEM)
	la_phan = true
	bong_mo = 0.0
	bat_tu = maxf(bat_tu, 0.6)
	vl_vet.set_shader_parameter("bong", 0.8)
	vl_vet.set_shader_parameter("bong_mau", VANG)
	_dat_khung(_don_nay().trung - 7)
	return true


## Vừa chém xong nhát 2, bấm K lúc này là hất tung.
func sap_hat() -> bool:
	return don == 1 and la_tha == 0 and (trang_thai == CHEM or (trang_thai == THUONG and gio_noi > 0.0))


func them_kiem_khi(luong: float) -> void:
	kiem_khi = minf(kiem_khi + luong, kiem_khi_toi_da)


## Chém xong mà vẫn giữ J thì chuyển sang gồng.
func _thu_gong(d: Vector2) -> void:
	if cho_bam != "" or giu_j < 0.22:
		return
	if trang_thai == THUONG or (trang_thai == CHEM and not la_phan and khung >= _don_nay().gio.size() - 3):
		_ngam(d, 12.0)
		don = 0
		gio_noi = 0.0
		muc = 0
		bong_mo = 0.0
		_doi(GONG)


func _gong(d: Vector2) -> void:
	van = van.move_toward(Vector3.ZERO, 1.2)
	# Đứng yên, chỉ xoay hướng ngắm
	if d != Vector2.ZERO:
		_ngam(d, 12.0)
	elif _con_dich():
		ngam = (dich.position - position).normalized()
		_quay(Vector2(ngam.x, ngam.z))
	_khung_danh(_hang_don(), 2 + int(dong_ho * 8.0) % 2)
	for i in 2:
		if muc == i and dong_ho >= GIO_GONG[i]:
			muc = i + 1
			vl_danh.set_shader_parameter("trang", 0.75)
			create_tween().tween_method(DUNG_HINH.chinh.bind(vl_danh, "trang"), 0.75, 0.0, 0.2)
			if muc == 2:
				tran.vong_phep(position, 3.0, 0.7)
				tran.rung(0.12)
	var sang := (0.5 + 0.5 * sin(dong_ho * 22.0)) * (0.25 + 0.45 * muc)
	vl_danh.set_shader_parameter("nhuom", Color(0.25, 0.75, 1.3) * sang)
	hinh_danh.position.x = (0.025 if int(dong_ho * 30.0) % 2 == 0 else -0.025) if muc == 2 else 0.0
	bong_mo -= get_physics_process_delta_time()
	if bong_mo <= 0.0:
		bong_mo = 0.05 - 0.01 * muc
		tran.hut_khi(position + Vector3(0, 1.1, 0.1))
	if giu_j <= 0.0:
		if muc == 0:
			_doi(THUONG)
			return
		var m := muc
		don = 0
		_doi(CHEM)
		la_tha = m
		_dat_khung(_don_nay().trung - 4)


func _vao_dam(d: Vector2) -> void:
	var muon := d if d != Vector2.ZERO else Vector2(huong_luot.x, huong_luot.z)
	_ngam(muon, 6.5)
	# Quái sát người quá thì đâm thẳng theo hướng bấm, khỏi lệch sang bên
	if _con_dich() and position.distance_to(dich.position) < 1.5:
		ngam = Vector3(muon.x, 0, muon.y).normalized()
		_quay(muon)
	don = 0
	_doi(DAM)
	khung = 0
	t_dam = 0.0
	bong_mo = 0.0
	da_dam.clear()
	dau_dam = position
	bat_tu = maxf(bat_tu, 0.32)
	vet_dam = tran.mat_phang("vet_dam", tran, ngam, Vector2(1.0, 1.1), 0.0)
	vet_dam.visible = false


func _dam(delta: float) -> void:
	t_dam += delta
	var dang_lao := t_dam > 0.04 and t_dam < 0.22
	if dang_lao:
		van = ngam * TOC_DAM
	else:
		van = van.move_toward(Vector3.ZERO, 200.0 * delta)
	if t_dam < 0.26:
		bong_mo -= delta
		if bong_mo <= 0.0:
			bong_mo = 0.05
			_de_bong(0.25, 0.1)
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if da_dam.has(q) or v.length() > 1.5:
				continue
			da_dam[q] = true
			if q.trung_don(sat_thuong * nhan_dam * randf_range(0.9, 1.15), ngam * 3.0, false):
				them_kiem_khi(kiem_khi_chem)
				tran.rung(0.15)
				dung = 0.03
	if is_instance_valid(vet_dam):
		var v := position - dau_dam
		v.y = 0.0
		if v.length() > 0.5:
			vet_dam.visible = true
			vet_dam.position = dau_dam + v * 0.5 + Vector3(0, 0.95, 0)
			vet_dam.scale.x = v.length() + 1.2
		if not dang_lao and t_dam > 0.1:
			_tan_vet_dam()
	var hang: int = HANG_DAM + THE[huong]
	var dn: Dictionary = COMBO.DON[hang]
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			gio_noi = CHO_NOI
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung)


func _tan_vet_dam() -> void:
	if not is_instance_valid(vet_dam):
		return
	var m := vet_dam
	vet_dam = null
	var tw := m.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(m.material_override, "tan"), 0.0, 1.0, 0.25)
	tw.tween_callback(m.queue_free)


func _thuong(d: Vector2, delta: float) -> void:
	var chay := Input.is_physical_key_pressed(KEY_SHIFT)
	var muc := Vector3(d.x, 0, d.y) * (toc_do_chay if chay else toc_do_di)
	# Tăng tốc, phanh và đổi hướng trong khoảng 0,1 giây
	van = van.move_toward(muc, (65.0 if d != Vector2.ZERO else 45.0) * delta)
	if d != Vector2.ZERO:
		_quay(d)
	var nhanh := van.length()
	if nhanh < 0.7:
		_dien("dung", 1.0)
	elif nhanh > (toc_do_di + toc_do_chay) * 0.5:
		_dien("chay", nhanh / toc_do_chay)
	else:
		_dien("di", maxf(nhanh / toc_do_di, 0.5))


## Đổi animation mà giữ nhịp chân, để quay hướng hay đi sang chạy không bị khựng.
func _dien(kieu: String, nhip: float) -> void:
	hinh.speed_scale = nhip
	var ten := kieu + "_" + huong
	if hinh.animation == ten:
		return
	var cu := String(hinh.animation)
	var khung_cu := hinh.frame
	var le := hinh.frame_progress
	hinh.play(ten)
	if not cu.begins_with("dung") and kieu != "dung":
		hinh.set_frame_and_progress(khung_cu, le)


func _don_nay() -> Dictionary:
	return COMBO.DON[_hang_don()]


func _hang_don() -> int:
	if don == 3:
		return HANG_HAT + THE[huong]
	return THE[huong] * 3 + don


func _chem(delta: float) -> void:
	var dn := _don_nay()
	if la_phan and khung < dn.trung:
		_ap_sat(dn, delta)
	else:
		# Lao tới lúc vung đao rồi hãm dần; đòn 3 lao suốt lúc nhảy.
		var lao := 0.0
		if don == 2:
			lao = 6.5 if khung >= 2 and khung <= dn.trung and not la_phan else 0.0
		elif la_tha == 0 and khung >= dn.trung - 3 and khung <= dn.trung + 1:
			lao = 9.0 if _con_dich() else 7.5
		# Tới sát quái thì dừng, không lao xuyên qua
		var sat := false
		for q: Node3D in get_tree().get_nodes_in_group("quai"):
			var v := q.position - position
			v.y = 0.0
			if q.con_song() and v.length() < 1.5 and v.dot(ngam) > 0.0:
				sat = true
		if sat:
			lao = 0.0
		van = van.move_toward(ngam * lao, (300.0 if sat or la_phan else 110.0 if lao > 0.0 else 50.0) * delta)
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			# Đòn 3 xong thì combo về đầu
			gio_noi = CHO_NOI if don < 2 else 0.0
			_de_bong(0.18, 0.25)
			_doi(THUONG)
			return
		_dat_khung(khung + 1)
		if khung == dn.trung:
			_chem_trung()
			return


## Phản công: bay tới vừa kịp lúc đao bổ xuống.
func _ap_sat(dn: Dictionary, delta: float) -> void:
	if _con_dich():
		var v := dich.position - position
		v.y = 0.0
		var con := -dong_ho
		for i in range(khung, dn.trung):
			con += dn.gio[i]
		ngam = v.normalized()
		van = ngam * clampf((v.length() - 1.4) / maxf(con, 0.02), 0.0, 36.0)
	bong_mo -= delta
	if bong_mo <= 0.0:
		bong_mo = 0.04
		_de_bong(0.35, 0.0, VANG)


func _dat_khung(k: int) -> void:
	khung = k
	var hang := _hang_don()
	_khung_danh(hang, k)
	_khung_vet(hang, k)


func _khung_vet(hang: int, k: int) -> void:
	var dn: Dictionary = COMBO.DON[hang]
	vet.visible = dn.vet[k]
	if vet.visible:
		vet.frame = hang * COMBO.COT + k
		vet.flip_h = hinh.flip_h
		vet.position.z = 0.04 if dn.truoc else -0.04


func _khung_danh(hang: int, cot: int) -> void:
	hinh_danh.frame = hang * COMBO.COT + cot
	hinh_danh.flip_h = hinh.flip_h
	vl_danh.set_shader_parameter("lat", -1.0 if hinh.flip_h else 1.0)


func _chem_trung() -> void:
	var n := ngam
	var bo := don == 2
	var hat := don == 3
	if la_tha > 0:
		tran.ban_kiem_khi(position + n * 0.8, n, la_tha, sat_kiem_khi * la_tha)
	var sat := sat_thuong * (nhan_phan_cong if la_phan else 2.0 if bo else nhan_hat if hat else 1.0)
	if bo:
		tran.song_dat(position + n * 1.5)
		tran.rung(0.22)
	var trung := 0
	for q: Node3D in get_tree().get_nodes_in_group("quai"):
		var v := q.position - position
		v.y = 0.0
		var xa := v.length()
		# Đòn 3 nổ một vùng tròn trước mặt, hai đòn đầu quét hình quạt
		if bo:
			if (v - n * 1.5).length() > 2.3:
				continue
		elif xa > tam_chem or (xa > 1.0 and v.normalized().dot(n) < 0.2):
			continue
		if q.trung_don(sat * randf_range(0.85, 1.2), (n + v.normalized()).normalized() * (17.0 if la_phan else 14.0 if bo else 2.0 if hat else 7.0), bo or hat):
			trung += 1
			if hat:
				q.hat_tung(8.5)
	if trung > 0:
		# Chém trúng mới có kiếm khí, trúng nhiều con được nhiều hơn (tối đa tính 3 con)
		them_kiem_khi(kiem_khi_chem * (2.0 if bo else 1.0) * mini(trung, 3))
		if la_phan:
			tran.het_cham()
			tran.hien_so(position + n + Vector3(0, 0.9, 0), "Phản công!", VANG, 1.3)
		tran.rung(0.5 if la_phan else 0.32 if bo else 0.22 if hat else 0.1)
		dung = 0.12 if la_phan else 0.07 if bo or hat else 0.035  # chỉ người và quái khựng, cảnh vẫn trôi


func _chieu(delta: float) -> void:
	van = van.move_toward(Vector3.ZERO, 50.0 * delta)
	var hang: int = 9 + THE[huong]
	var dn: Dictionary = COMBO.DON[hang]
	# Thả kiếm sớm để kiếm chạm đất đúng lúc đao quật xuống
	var t := 0.0
	for i: int in dn.trung:
		t += dn.gio[i]
	t_chieu += delta
	if not da_trung and t_chieu >= t - tran.GIO_ROI:
		da_trung = true
		tran.tha_kiem(_dich_chieu(), sat_thuong_chieu)
	while dong_ho >= dn.gio[khung]:
		dong_ho -= dn.gio[khung]
		if khung == dn.gio.size() - 1:
			_de_bong(0.2, 0.25)
			_doi(THUONG)
			return
		khung += 1
	_khung_danh(hang, khung)
	_khung_vet(hang, khung)


func _dich_chieu() -> Vector3:
	return dich.position if _con_dich() else position + ngam * 3.5


func _luot(delta: float) -> void:
	# Bung nhanh rồi hãm dần, hết lướt thì chảy thẳng vào dáng chạy
	var t := clampf(dong_ho / GIO_LUOT, 0.0, 1.0)
	van = huong_luot * lerpf(19.0, toc_do_chay, t * t)
	_khung_danh(COMBO.HANG_LUOT, THE[huong] * 4 + mini(int(t * 4.6), 3))
	bong_mo -= delta
	if bong_mo <= 0.0:
		bong_mo = 0.06
		_de_bong(0.3, 0.0)
	if t >= 1.0:
		_doi(THUONG)


## Để lại bóng xanh của dáng hiện tại rồi tan thành bụi pixel.
func _de_bong(giay: float, tan_dau: float, mau_bong := Color(0.35, 0.7, 1.0)) -> void:
	var b := DUNG_HINH.tao("combo", COMBO.COT, COMBO.HANG, false)
	b.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	b.frame = hinh_danh.frame
	b.flip_h = hinh_danh.flip_h
	b.material_override.set_shader_parameter("bong", 1.0)
	b.material_override.set_shader_parameter("bong_mau", mau_bong)
	tran.add_child(b)
	b.position = position + Vector3(0, hinh_danh.position.y, -0.06)
	var tw := b.create_tween()
	tw.tween_method(DUNG_HINH.chinh.bind(b.material_override, "tan"), tan_dau, 1.0, giay)
	tw.tween_callback(b.queue_free)


## Quái gọi khi đánh trúng nhân vật.
func trung_don(luong: float, luc: Vector3, ai: Node3D = null) -> bool:
	# Đòn quật tới đúng lúc đang lướt cũng tính là né hoàn hảo
	if trang_thai == LUOT and not da_ne and ai != null:
		_ne_hoan_hao(ai)
		return false
	if bat_tu > 0.0 or trang_thai == CHET:
		return false
	mau = maxf(mau - luong, 0.0)
	day = luc
	bat_tu = 0.8
	nhay = 0.8
	tran.hien_so(position, str(roundi(luong)), Color(1.0, 0.35, 0.3), 1.0)
	tran.rung(0.2)
	if absf(luc.x) > 0.1:
		huong = "trai"
		hinh.flip_h = luc.x < 0.0  # quay mặt về phía quái
	_doi(CHET if mau <= 0.0 else DAU)
	vl_danh.set_shader_parameter("trang", 1.0)
	create_tween().tween_method(DUNG_HINH.chinh.bind(vl_danh, "trang"), 1.0, 0.0, 0.15)
	return true


func _dau() -> void:
	van = Vector3.ZERO
	_khung_danh(COMBO.HANG_NGA, 0 if dong_ho < 0.12 else 1)
	if dong_ho > 0.25:
		_doi(THUONG)


func _chet() -> void:
	van = Vector3.ZERO
	_khung_danh(COMBO.HANG_NGA, 0 if dong_ho < 0.15 else 2 if dong_ho < 0.45 else 3)
	if dong_ho > 2.5:
		position = cho_dau
		reset_physics_interpolation()
		mau = mau_toi_da
		kiem_khi = kiem_khi_dau
		bat_tu = 2.0
		nhay = 2.0
		huong = "xuong"
		hinh.flip_h = false
		_doi(THUONG)


func _doi(tt: int) -> void:
	trang_thai = tt
	dong_ho = 0.0
	da_trung = false
	la_phan = false
	la_tha = 0
	hinh_danh.position.x = 0.0
	if tt != DAM:
		_tan_vet_dam()
	vl_vet.set_shader_parameter("bong", 0.0)
	vl_danh.set_shader_parameter("nhuom", Color.BLACK)
	if tt != CHEM:
		vet.visible = false
	if tt == THUONG:
		_dien("dung" if van.length() < 0.7 else "chay", 1.0)


func _quay(d: Vector2) -> void:
	# Đi chéo thì giữ hướng cũ, khỏi lật qua lật lại
	var ngang := absf(d.x) * (1.25 if huong == "trai" else 0.8) >= absf(d.y)
	if ngang:
		huong = "trai"
		hinh.flip_h = d.x > 0  # hình gốc quay trái, đi phải thì lật lại
	else:
		huong = "len" if d.y < 0 else "xuong"
		hinh.flip_h = false


## Hướng đang nhìn trên mặt đất.
func nhin() -> Vector3:
	match huong:
		"len": return Vector3.FORWARD
		"xuong": return Vector3.BACK
	return Vector3.RIGHT if hinh.flip_h else Vector3.LEFT


func _doc_phim() -> Vector2:
	if trang_thai == CHET:
		return Vector2.ZERO
	var d := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	d.x += float(Input.is_physical_key_pressed(KEY_D)) - float(Input.is_physical_key_pressed(KEY_A))
	d.y += float(Input.is_physical_key_pressed(KEY_S)) - float(Input.is_physical_key_pressed(KEY_W))
	return d.limit_length(1.0)
