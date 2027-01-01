extends "res://chien_dau/quai.gd"
## Cọc để tập chiêu (kich_coc.gd): cọc gỗ phủ tuyết, vòng vàng, hoặc ụ tuyết. Đứng yên, không ai đẩy được, nhớ lần ra chiêu nào đã trúng mình.

var chieu := 1                # tập chiêu nào (0 = chiêu 1)
var kieu := "go"
var trung_boi := 0            # mã của lần ra chiêu vừa trúng
var luc_trung := 0             # lần trúng gần nhất (khung vật lí), đòn nào cũng tính
var da_du := false             # bài đánh từng cọc: trúng rồi thì thôi, để nhân vật tự ngắm sang cọc khác
var xa_nguoi := 0.0           # lúc trúng thì nhân vật cách bao xa
var tuyet: MeshInstance3D
var chat: Material


func _ready() -> void:
	loai = "ma"
	super()
	so = so.duplicate()
	so.ten = {"vong": "Vòng Vàng", "tuyet": "Ụ Tuyết"}.get(kieu, "Cọc Gỗ")
	so.mau = 9999999.0
	mau = so.mau
	so.li = true
	hinh.visible = false
	match kieu:
		"vong": _vong()
		"tuyet": _u_tuyet()
		_: _coc()


func _vong() -> void:
	collision_layer = 0                    # bay xuyên qua được
	tuyet = MeshInstance3D.new()
	var c := TorusMesh.new()
	c.inner_radius = 0.92
	c.outer_radius = 1.04
	c.rings = 40
	c.ring_segments = 6
	tuyet.mesh = c
	var v := StandardMaterial3D.new()
	v.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	v.albedo_color = Color(1.0, 0.82, 0.38)
	tuyet.material_override = v
	tuyet.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	tuyet.rotation = Vector3(0, 0.45, PI * 0.5)      # dựng đứng, hơi quay về máy quay cho thấy lòng vòng
	tuyet.position.y = 1.25
	add_child(tuyet)
	bong.visible = false


func _u_tuyet() -> void:
	tuyet = MeshInstance3D.new()
	var c := SphereMesh.new()
	c.radius = 0.75
	c.height = 1.1
	c.radial_segments = 9
	c.rings = 5
	tuyet.mesh = c
	var v := StandardMaterial3D.new()
	v.albedo_color = Color(0.88, 0.93, 1.0)
	v.roughness = 1.0
	tuyet.material_override = v
	tuyet.position.y = 0.2
	add_child(tuyet)


func _coc() -> void:
	var m := MeshInstance3D.new()
	m.mesh = preload("res://canh/kim/vo_duong/nguoi_go.obj")
	m.material_override = chat
	add_child(m)
	tuyet = MeshInstance3D.new()
	var c := SphereMesh.new()
	c.radius = 0.42
	c.height = 0.5
	c.radial_segments = 10
	c.rings = 5
	tuyet.mesh = c
	var v := StandardMaterial3D.new()
	v.albedo_color = Color(0.93, 0.95, 1.0)
	v.roughness = 1.0
	tuyet.material_override = v
	tuyet.position.y = m.mesh.get_aabb().end.y
	add_child(tuyet)


func _physics_process(_delta: float) -> void:
	velocity = Vector3.ZERO


func con_song() -> bool:
	return not da_du and super()


func sap_trung() -> bool:
	return false


func trung_don(luong: float, _luc: Vector3, to := false, loai_sat := "") -> bool:
	_ghi_trung()
	var r := super(luong, Vector3.ZERO, to, loai_sat)
	mau = so.mau
	_doi(DAO)
	thanh.visible = false
	thanh_mau.visible = false
	return r


## Bị hút lực từ từ (Dải Suối): cũng tính là trúng, cọc không gãy.
func hut_mau(luong: float, mau_chu: Color, co := 0.8) -> void:
	_ghi_trung()
	super(luong, mau_chu, co)
	mau = so.mau
	thanh.visible = false
	thanh_mau.visible = false


func _ghi_trung() -> void:
	if nguoi.trang_thai == nguoi.KY_NANG and is_instance_valid(nguoi.chieu_nay) and nguoi.chieu_nay.so == chieu:
		trung_boi = nguoi.chieu_nay.get_instance_id()
		xa_nguoi = Vector2(nguoi.position.x - position.x, nguoi.position.z - position.z).length()
	luc_trung = Engine.get_physics_frames()


## Tuyết trên đầu cọc rơi xuống; vòng vàng vỡ; ụ tuyết bẹp dí.
func roi_tuyet() -> void:
	if kieu == "vong":
		tran.no_vang(position + Vector3(0, 1.2, 0), 0.9)
		tuyet.visible = false
		return
	tran.bui(position + Vector3(0, 0, 0.3))
	var tw := create_tween()
	tw.tween_property(tuyet, "position:y", 0.1, 0.35).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	tw.tween_property(tuyet, "scale", Vector3(1.5, 0.2, 1.5), 0.15)


# cọc chôn chặt: chiêu nào cũng không mang đi, không hất lên được
func mang_di(_cho: Vector3, _len: float, _goc := 0.0, _dau := true) -> void: pass
func dang(_ten: String, _u: float, _giay := 0.1, _day_len := false, _tinh := false, _lac := 0.0) -> void: pass
func hat_tung(_luc: float) -> void: pass
func nhot_nuoc(_giay: float, _cao: float) -> void: pass
func lam_cham(_giay: float, _mau := Color.WHITE) -> void: pass
func troi_chan(_giay: float) -> void: pass
func hoa_nuoc(_muc: float) -> void: pass
func bi_chay(_tang: int, _sat: float) -> void: pass
func bi_doc(_giay: float, _sat: float) -> void: pass
func loang_choang(_giay: float) -> void: pass
func khieu_khich(_giay: float) -> void: pass
