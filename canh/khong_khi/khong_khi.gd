extends Node3D
## Không khí của cảnh: hoa rơi, hạt sáng, bụi chân, bướm, đèn lung linh. F5 tắt/bật.

@export var muc_tieu: CharacterBody3D
## Ảnh cánh rơi riêng của cảnh (6 khung x 3 màu như canh_hoa.png); để trống thì dùng cánh hoa đào.
@export var anh_hoa: Texture2D
## Cây nào rụng hoa/lá: tên nút bắt đầu bằng một trong các tên này. Cảnh không có cây nào như vậy thì không rơi.
@export var cay_roi: PackedStringArray = ["anh_dao", "cay_dao", "cay_hoa", "dao_co_thu", "ngan_hanh", "phong"]
## Có bướm bay không (cảnh tuyết thì tắt).
@export var co_buom := true
## Có vệt nắng xiên không (cảnh chiều tối, ban đêm thì tắt).
@export var co_tia := true
## Gió đẩy lá rơi: 1 = sang đông, âm = sang tây (số lớn hơn 1 thì bay xiết hơn).
@export var chieu_gio := 1.0
## Màu hạt sáng lơ lửng; trong suốt = giữ màu nắng vàng sẵn có.
@export var mau_hat := Color(0, 0, 0, 0)
const ANH_BUOM := preload("res://canh/khong_khi/buom.png")
## Chỗ bướm bay (tối đa 5 con); để trống thì dùng chỗ của Kinh Thành.
@export var cho_buom: PackedVector3Array
const CHO_BUOM := [Vector3(9.4, 1.3, 6), Vector3(-9.4, 1.2, 6), Vector3(16.8, 1.3, 6), Vector3(-13, 1.3, -3.4), Vector3(12.5, 1.2, -3.2)]

## Map có cát, tuyết xen đường lát: tự in dấu chân ở chỗ đất mềm (canh/dau_chan_tuyet.gd).
const CO_CAT := ["phe_tich_co_quoc", "cho_sa_mac", "oc_dao_tran", "pho_da_do", "dau_truong"]
const CO_TUYET := ["doanh_trai", "cho_tuyet", "lang_tho_mo", "dai_tuyen_nguoi", "pho_ren_kiem", "vo_duong", "kim_dien", "kiem_trung_dinh"]

var bat := true
var t := 0.0
var buom: Array[Sprite3D] = []
var den: Array[Node] = []
@onready var hoa: GPUParticles3D = $HoaRoi
@onready var sang: GPUParticles3D = $HatSang
var bui: MultiMeshInstance3D      # bụi tung theo bước chạy, vó ngựa (canh/bui_chay.gd)


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	bui = MultiMeshInstance3D.new()
	bui.name = "BuiChay"
	bui.set_script(preload("res://canh/bui_chay.gd"))
	bui.nv = muc_tieu
	add_child(bui)
	_dau_chan()
	den = get_parent().find_children("Den", "OmniLight3D", true, false)
	if mau_hat.a > 0.0:
		var q: QuadMesh = sang.draw_pass_1.duplicate()
		var vl: StandardMaterial3D = q.material.duplicate()
		vl.albedo_color = mau_hat
		q.material = vl
		sang.draw_pass_1 = q
	if not co_tia:
		for n in find_children("TiaNang*", "MeshInstance3D", false):
			(n as Node3D).visible = false
	var cay := PackedVector4Array()
	for n in get_parent().get_children():
		if n is Node3D and cay.size() < 24:
			for ten in cay_roi:
				if String(n.name).begins_with(ten):
					var g := (n as Node3D).global_position
					cay.append(Vector4(g.x, g.y, g.z, 1.6))
					break
	var pm := (hoa.process_material as ShaderMaterial)
	pm.set_shader_parameter("so_cay", cay.size())
	if chieu_gio != 1.0:
		pm = pm.duplicate() as ShaderMaterial
		hoa.process_material = pm
		pm.set_shader_parameter("chieu", chieu_gio)
	if cay.size() > 0:
		cay.resize(24)
		pm.set_shader_parameter("cay", cay)
	if anh_hoa:
		var q := (hoa.draw_pass_1 as QuadMesh).duplicate() as QuadMesh
		var m := (q.material as ShaderMaterial).duplicate() as ShaderMaterial
		m.set_shader_parameter("anh", anh_hoa)
		q.material = m
		hoa.draw_pass_1 = q
	if cho_buom.is_empty():
		cho_buom = PackedVector3Array(CHO_BUOM)
	for i in (cho_buom.size() if co_buom else 0):
		var s := Sprite3D.new()
		s.texture = ANH_BUOM
		s.hframes = 4
		s.pixel_size = 0.04
		s.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		add_child(s)
		buom.append(s)


func _dau_chan() -> void:
	var ten := get_parent().scene_file_path.get_file().get_basename()
	var v := bui.material_override as ShaderMaterial
	var anh := v.get_shader_parameter("dat") as Texture2D
	if anh == null or not (ten in CO_CAT or ten in CO_TUYET):
		return
	var nho := anh.get_image()
	if nho.is_compressed():
		nho.decompress()
	nho.resize(maxi(nho.get_width() / 4, 1), maxi(nho.get_height() / 4, 1), Image.INTERPOLATE_NEAREST)
	var d := MultiMeshInstance3D.new()
	d.name = "DauChan"
	d.set_script(preload("res://canh/dau_chan_tuyet.gd"))
	d.nhan_vat = NodePath("")
	if ten in CO_CAT:
		d.mau = Color(0.70, 0.49, 0.30)
	d.anh_dat = nho
	d.vung = v.get_shader_parameter("vung")
	add_child(d)
	d.nv = muc_tieu


func _process(delta: float) -> void:
	t += delta
	var p := muc_tieu.position
	(hoa.process_material as ShaderMaterial).set_shader_parameter("tam", p)
	sang.position = p + Vector3(0, 1.8, -1)
	for i in buom.size():
		var k := t * 0.8 + i * 2.1
		buom[i].position = cho_buom[i] + Vector3(sin(k) * 1.4 + sin(k * 2.7) * 0.4, sin(k * 3.1) * 0.3, cos(k * 0.8) * 1.0)
		buom[i].frame = (i % 2) * 2 + int(t * 9.0 + i) % 2
	for i in den.size():
		den[i].light_energy = 0.8 + 0.12 * sin(t * 7.0 + i * 2.0) + 0.08 * sin(t * 13.7 + i)


func doi() -> void:
	bat = not bat
	visible = bat
	bui.bat = bat
	hoa.emitting = bat
	sang.emitting = bat
