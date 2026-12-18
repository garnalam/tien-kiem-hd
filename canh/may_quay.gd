extends Camera3D
## Máy quay chéo từ trên xuống, bám theo nhân vật, hơi ngó trước hướng đang đi.
## F6 hoặc nút góc phải trên: đổi góc nhìn gần / vừa / xa (kéo máy quay lùi theo đúng hướng nhìn).

@export var muc_tieu: CharacterBody3D
@export var muot := 7.0
## Ngó trước bao xa khi nhân vật chạy (giây).
@export var ngo_truoc := 0.14
## Vật liệu chung của vật thể, cần biết chỗ nhân vật để không che mất.
@export var vat_lieu: ShaderMaterial
## Vật liệu vật thể khác trong cảnh (bảng màu riêng của từng bản đồ).
@export var vat_lieu_phu: Array[ShaderMaterial] = []
const MUC_NHIN := [["Gần", 0.75], ["Vừa", 1.0], ["Xa", 1.4]]
var lech: Vector3
var ngo := Vector3.ZERO
var muc := 1                # đang ở mức nhìn nào
var ti_le := 1.0            # độ xa hiện tại, đổi từ từ cho mượt
var nut := Button.new()


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	lech = position - muc_tieu.position
	var nho := get_node_or_null("/root/ChuyenCanh")      # sang bản đồ khác vẫn giữ góc nhìn đã chọn, vào là đúng độ xa luôn
	if nho:
		muc = clampi(nho.goc_nhin, 0, MUC_NHIN.size() - 1)
		ti_le = MUC_NHIN[muc][1]
	var lop := CanvasLayer.new()
	add_child(lop)
	nut.focus_mode = Control.FOCUS_NONE        # không giữ phím, phím đánh vẫn về nhân vật
	nut.anchor_left = 1.0
	nut.anchor_right = 1.0
	nut.offset_left = -176.0
	nut.offset_right = -12.0
	nut.offset_top = 286.0       # dưới bảng nhiệm vụ của HUD
	nut.offset_bottom = 314.0
	nut.add_theme_font_size_override("font_size", 12)
	nut.pressed.connect(doi_goc)
	lop.add_child(nut)
	_ghi_nut()


func doi_goc() -> void:
	muc = (muc + 1) % MUC_NHIN.size()
	var nho := get_node_or_null("/root/ChuyenCanh")
	if nho:
		nho.goc_nhin = muc
	_ghi_nut()


func ten_goc() -> String:
	return MUC_NHIN[muc][0]


func _ghi_nut() -> void:
	nut.text = "Góc nhìn: %s (F6)" % ten_goc()


func _unhandled_key_input(event: InputEvent) -> void:
	if event.pressed and not event.echo and event.keycode == KEY_F6:
		doi_goc()


func _process(delta: float) -> void:
	ti_le = lerpf(ti_le, MUC_NHIN[muc][1], 1.0 - exp(-5.0 * delta))
	# Vị trí đã nội suy giữa hai nhịp vật lý, nên nhân vật không giật so với máy quay
	var p := muc_tieu.get_global_transform_interpolated().origin
	ngo = ngo.lerp(muc_tieu.velocity.limit_length(7.0) * ngo_truoc, 1.0 - exp(-3.0 * delta))
	position = position.lerp(p + ngo + lech * ti_le, 1.0 - exp(-muot * delta))
	if vat_lieu:
		vat_lieu.set_shader_parameter("nhan_vat", p)
	for v in vat_lieu_phu:
		v.set_shader_parameter("nhan_vat", p)
