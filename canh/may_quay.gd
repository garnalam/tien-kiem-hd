extends Camera3D
## Máy quay chéo từ trên xuống, bám theo nhân vật, hơi ngó trước hướng đang đi.
## Bấm nút dưới bản đồ nhỏ: đổi góc nhìn gần / vừa / xa (kéo máy quay lùi theo đúng hướng nhìn).

@export var muc_tieu: CharacterBody3D
@export var muot := 7.0
## Ngó trước bao xa khi nhân vật chạy (giây).
@export var ngo_truoc := 0.14
## Vật liệu chung của vật thể, cần biết chỗ nhân vật để không che mất.
@export var vat_lieu: ShaderMaterial
## Vật liệu vật thể khác trong cảnh (bảng màu riêng của từng bản đồ).
@export var vat_lieu_phu: Array[ShaderMaterial] = []
## Trong khung này (x0, z0, rộng, sâu) thì lùi ra thêm `lui_them` lần, để thấy trọn công trình cao (nhà trên cây).
@export var vung_lui := Rect2()
@export var lui_them := 1.25
## Map có vách cao ở bắc, vực ở nam: (z0, z1, dời z khi người ở z0, dời z khi ở z1). Người càng gần vách thì máy ngó lên bắc, gần vực thì ngó xuống nam. Để 0 = không dời.
@export var ngo_z := Vector4.ZERO
## Máy quay không ra quá x0 (tây) và x1 (đông) khi nhìn xa hết cỡ, để không lộ khoảng trống ngoài mép map; nhìn gần thì được ra thêm. Để 0 = không chặn.
@export var mep_x := Vector2.ZERO
const MUC_NHIN := [["Gần", 0.75], ["Vừa", 1.0], ["Xa", 1.7]]
var lech: Vector3
var ngo := Vector3.ZERO
var ngo_chieu := Vector3.ZERO      # chiêu đánh xa kéo máy quay ngó theo (m)
var ngo_chieu_nay := Vector3.ZERO
var xa_chieu := 1.0         # chiêu có hình cao, rộng thì kéo máy quay lùi xa bấy nhiêu lần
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
	nut.offset_left = -172.0
	nut.offset_right = -10.0
	nut.offset_top = 186.0       # ngay dưới bản đồ nhỏ của HUD
	nut.offset_bottom = 212.0
	nut.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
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
	nut.text = "Góc nhìn: " + ten_goc()


func _process(delta: float) -> void:
	var dich: float = MUC_NHIN[muc][1]
	var cham := 5.0
	if vung_lui.has_area():
		cham = 2.2
		if vung_lui.has_point(Vector2(muc_tieu.position.x, muc_tieu.position.z)):
			dich *= lui_them
	if xa_chieu != 1.0:
		dich *= xa_chieu
		cham = 5.0
	ti_le = lerpf(ti_le, dich, 1.0 - exp(-cham * delta))
	# Vị trí đã nội suy giữa hai nhịp vật lý, nên nhân vật không giật so với máy quay
	var p := muc_tieu.get_global_transform_interpolated().origin
	ngo = ngo.lerp(muc_tieu.velocity.limit_length(7.0) * ngo_truoc, 1.0 - exp(-3.0 * delta))
	ngo_chieu_nay = ngo_chieu_nay.lerp(ngo_chieu, 1.0 - exp(-3.0 * delta))
	var doi := Vector3.ZERO
	if ngo_z.x != ngo_z.y:
		doi.z = lerpf(ngo_z.z, ngo_z.w, smoothstep(ngo_z.x, ngo_z.y, p.z))
	var toi := p + ngo + ngo_chieu_nay + doi + lech * ti_le
	if mep_x.x != mep_x.y:
		var ra := (MUC_NHIN[-1][1] - ti_le) * 12.6      # nửa bề ngang khung nhìn ở chỗ nhân vật là 12,6 m mỗi lần xa
		toi.x = clampf(toi.x, mep_x.x - ra, mep_x.y + ra)
	position = position.lerp(toi, 1.0 - exp(-muot * delta))
	if vat_lieu:
		vat_lieu.set_shader_parameter("nhan_vat", p)
	for v in vat_lieu_phu:
		v.set_shader_parameter("nhan_vat", p)
