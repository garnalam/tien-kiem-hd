extends Node3D
## Nhiệm vụ 1 của Thẩm Dạ: ba lượt với cái bóng (bong_thay.gd). Lưu lại đang ở lượt nào; không thua được.

const NV := preload("res://ui/nhiem_vu/nhiem_vu.gd")
const KN := preload("res://chien_dau/ky_nang.gd")
const BONG := preload("res://ui/nhiem_vu/bong_thay.gd")
const VIEC := ["Đánh J ba lần liền", "Kiếm đỏ lên thì lướt L", "Dùng chiêu 1 từ xa"]
const NHAC := ["Nó đứng chờ. Bấm J ba lần liền.", "Nó giơ kiếm lên. Kiếm đỏ lên thì bấm L để lướt né.", "Nó lùi ra xa. Bấm 1: %s, lướt xuyên qua."]
static var da_mo_man := false

var may: Node3D
var so: Dictionary
var bong: Node3D
var cho_nhac := 1.4
var toi_den := false            # đang ở màn đen mở đầu


func _ready() -> void:
	bong = BONG.new()
	bong.tran = may.nguoi.tran
	bong.nguoi = may.nguoi
	bong.position = so.cho
	bong.luot = clampi(int(NV._t().dem) + 1, 1, 3)
	may.nguoi.tran.add_child(bong)
	bong.qua_luot.connect(_qua)
	bong.di_roi.connect(func() -> void: NV.xong_kich())
	if bong.luot == 1 and not da_mo_man:
		da_mo_man = true
		cho_nhac = 4.4
		_mo_man()


func _exit_tree() -> void:
	if is_instance_valid(bong):
		bong.queue_free()


func _process(delta: float) -> void:
	if toi_den and ChuyenCanh.gio_chu > 0.0:            # lời giới thiệu bản đồ không chen vào màn đen
		ChuyenCanh.gio_chu = 0.0
		ChuyenCanh.chu.visible = false
	if cho_nhac > 0.0:
		cho_nhac -= delta
		if cho_nhac <= 0.0 and bong.luot <= 3:
			may.cho_bao.clear()
			var c: String = NHAC[bong.luot - 1]
			ChuyenCanh.bao(c % KN.chieu(may.nguoi.bo_hinh)[0].ten if "%s" in c else c, 5.0)


func dong() -> String:
	return VIEC[clampi(bong.luot, 1, 3) - 1] if is_instance_valid(bong) else str(so.hud)


## Gục thì đứng dậy tại chỗ, bóng chờ.
func vap() -> void:
	pass


func _qua(luot: int) -> void:
	may.hoi_day()
	if luot < 3:
		NV.ghi_kich(luot)
		cho_nhac = 1.2
		if luot == 2:                    # sắp dùng chiêu 1: đừng bắt chờ hồi chiêu
			may.nguoi.hoi_kn[may.nguoi.bo_hinh][0] = 0.0


## Màn hình đen, một dòng chữ, rồi sáng dần lên.
func _mo_man() -> void:
	var lop := CanvasLayer.new()
	lop.layer = 90
	add_child(lop)
	var den := ColorRect.new()
	den.color = Color.BLACK
	den.set_anchors_preset(Control.PRESET_FULL_RECT)
	lop.add_child(den)
	var chu := Label.new()
	chu.text = "Đêm thứ bốn nghìn ba trăm tám mươi."
	chu.set_anchors_preset(Control.PRESET_FULL_RECT)
	chu.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	chu.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	chu.add_theme_font_size_override("font_size", 28)
	chu.add_theme_color_override("font_color", Color(1.0, 0.9, 0.68))
	chu.modulate.a = 0.0
	den.add_child(chu)
	may.nguoi.set_meta("dang_noi", true)
	toi_den = true
	var tw := create_tween()
	tw.tween_property(chu, "modulate:a", 1.0, 0.5).set_delay(0.5)
	tw.tween_property(chu, "modulate:a", 0.0, 0.4).set_delay(1.7)
	tw.tween_callback(func() -> void: _het_den())
	tw.tween_property(den, "color:a", 0.0, 0.9)
	tw.tween_callback(lop.queue_free)


func _het_den() -> void:
	toi_den = false
	may.nguoi.remove_meta("dang_noi")
